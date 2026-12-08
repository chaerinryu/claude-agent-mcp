"""Codex가 Claude Code에 코딩 작업을 맡기는 MCP 서버.

도구 (입력: prompt, cwd, resume=None, timeout_sec=600)
  - ask_claude_read: 코드 분석·리뷰·구현 계획 (Read, Grep, Glob — 파일 변경 불가)
                     Codex에서 자동 허용
  - ask_claude_edit: 기능 구현·버그 수정·리팩터링·테스트 코드 작성
                     (Read, Grep, Glob, Edit, Write — 명령 실행은 불가)
                     Codex에서 호출마다 허용을 묻는다
두 모드 모두 --restricted 로 실행해 파일 도구를 cwd 안으로 묶고,
Bash 등 명령 실행 도구와 WebFetch를 막는다.
"""

from __future__ import annotations

import asyncio
import json
import os
import shutil
import subprocess
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("claude-agent")

TOOLS = {
    "read": "Read,Grep,Glob",
    "edit": "Read,Grep,Glob,Edit,Write",
}
PERMISSION_MODE = {
    "read": "dontAsk",
    "edit": "acceptEdits",
}
MAX_TIMEOUT_SEC = 1800


def _claude_bin() -> str:
    path = shutil.which("claude")
    if not path:
        raise RuntimeError("claude 실행 파일을 PATH에서 찾지 못했습니다.")
    return path


def _git_changes(cwd: str) -> list[str] | None:
    """cwd가 git 저장소면 변경된 파일 목록(git status --porcelain)을 돌려준다."""
    try:
        out = subprocess.run(
            ["git", "status", "--porcelain"],
            cwd=cwd, capture_output=True, text=True, encoding="utf-8", timeout=15,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None
    if out.returncode != 0:
        return None
    return [line for line in out.stdout.splitlines() if line.strip()]


async def _run(prompt: str, cwd: str, mode: str, resume: str | None, timeout_sec: int) -> dict:
    if mode not in TOOLS:
        return {"is_error": True, "error": f"mode는 read 또는 edit 이어야 합니다: {mode}"}
    cwd = os.path.abspath(os.path.expanduser(cwd))
    if not os.path.isdir(cwd):
        return {"is_error": True, "error": f"작업 폴더가 없습니다: {cwd}"}
    timeout = max(30, min(int(timeout_sec), MAX_TIMEOUT_SEC))

    args = [
        _claude_bin(), "-p",
        "--output-format", "json",
        "--restricted",
        "--strict-mcp-config",
        "--tools", TOOLS[mode],
        "--allowedTools", TOOLS[mode],
        "--permission-mode", PERMISSION_MODE[mode],
        "--permission-prompts", "none",
    ]
    if resume:
        args += ["--resume", resume]

    before = _git_changes(cwd) if mode == "edit" else None

    proc = await asyncio.create_subprocess_exec(
        *args,
        cwd=cwd,
        stdin=asyncio.subprocess.PIPE,
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE,
    )
    try:
        stdout, stderr = await asyncio.wait_for(
            proc.communicate(prompt.encode("utf-8")), timeout=timeout
        )
    except asyncio.TimeoutError:
        proc.kill()
        await proc.wait()
        return {"is_error": True, "error": f"{timeout}초 안에 끝나지 않아 중단했습니다.", "mode": mode}

    out_text = stdout.decode("utf-8", errors="replace").strip()
    err_text = stderr.decode("utf-8", errors="replace").strip()
    try:
        data = json.loads(out_text)
    except json.JSONDecodeError:
        return {
            "is_error": True,
            "error": "Claude 출력이 JSON이 아닙니다.",
            "exit_code": proc.returncode,
            "stdout": out_text[-4000:],
            "stderr": err_text[-4000:],
            "mode": mode,
        }

    result = {
        "is_error": bool(data.get("is_error")) or proc.returncode != 0,
        "result": data.get("result"),
        "session_id": data.get("session_id"),
        "mode": mode,
        "num_turns": data.get("num_turns"),
        "total_cost_usd": data.get("total_cost_usd"),
        "permission_denials": data.get("permission_denials") or [],
    }
    if mode == "edit":
        after = _git_changes(cwd)
        if after is not None:
            result["git_status_before"] = before
            result["git_status_after"] = after
    if err_text and result["is_error"]:
        result["stderr"] = err_text[-4000:]
    return result


@mcp.tool()
async def ask_claude_read(
    prompt: str,
    cwd: str,
    resume: str | None = None,
    timeout_sec: int = 600,
) -> dict:
    """Claude Code에 코드 분석·리뷰·구현 계획을 맡긴다. 파일은 바꾸지 않는다.

    Claude는 Read, Grep, Glob만 쓸 수 있다. 코드 리뷰, 버그 원인 분석,
    구현 계획 수립처럼 코드를 읽고 판단하는 작업에 쓴다.
    파일을 바꾸는 작업은 ask_claude_edit을 쓴다.

    Args:
        prompt: 맡길 작업. 대상 파일·범위, 목표, 제약, 받고 싶은 결과 형식을 적는다.
            Claude는 명령을 실행할 수 없으므로 git diff·에러 로그 등 필요한 출력은 붙여 준다.
        cwd: 프로젝트 폴더(절대 경로). Claude의 파일 도구는 이 폴더 안으로 제한된다.
        resume: 이어갈 이전 Claude 세션 ID. 같은 맥락으로 이어 물을 때 앞 호출의 session_id를 넣는다.
        timeout_sec: 제한 시간(초). 기본 600, 최대 1800.
    """
    return await _run(prompt, cwd, "read", resume, timeout_sec)


@mcp.tool()
async def ask_claude_edit(
    prompt: str,
    cwd: str,
    resume: str | None = None,
    timeout_sec: int = 600,
) -> dict:
    """Claude Code에 코드 작성·수정을 맡긴다. 프로젝트 파일이 실제로 바뀐다.

    Claude는 Read, Grep, Glob, Edit, Write를 쓸 수 있고 명령은 실행할 수 없다.
    기능 구현, 버그 수정, 리팩터링, 테스트 코드 작성에 쓴다.
    빌드·테스트 실행과 결과 검증은 호출한 쪽(Codex)이 직접 하고,
    결과의 git_status_after로 바뀐 파일을 확인한다.

    Args:
        prompt: 맡길 코딩 작업. 대상 파일·함수, 기대 동작, 지켜야 할 제약
            (코딩 규칙, 건드리면 안 되는 파일, 테스트 실패 로그 등)을 구체적으로 적는다.
        cwd: 프로젝트 폴더(절대 경로). Claude의 파일 도구는 이 폴더 안으로 제한된다.
        resume: 이어갈 이전 Claude 세션 ID. 계획 → 구현, 수정 → 보완처럼
            같은 맥락을 이어갈 때 앞 호출의 session_id를 넣는다.
        timeout_sec: 제한 시간(초). 기본 600, 최대 1800. 큰 작업은 늘린다.
    """
    return await _run(prompt, cwd, "edit", resume, timeout_sec)


if __name__ == "__main__":
    mcp.run()
