"""claude-agent 플러그인의 MCP 서버 실행 환경을 준비한다.

setup 스킬이 실행한다: python "<플러그인 폴더>/scripts/setup.py"
샌드박스 밖에서 실행해야 한다(사용자 홈 폴더 쓰기, 패키지 내려받기, 사용자 PATH의 python 사용).
다시 실행해도 안전하다. 이미 된 단계는 건너뛰거나 같은 결과로 덮어쓴다.

종료 코드
  0 = 준비 완료
  1 = 실패
  3 = 준비 완료, 단 ~/.codex/config.toml 에 예전 방식 등록([mcp_servers.claude-agent])이 남아 있음
      (스킬이 사용자에게 지울지 묻고 'codex mcp remove claude-agent' 를 실행한다)
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys

# Codex는 출력을 UTF-8로 읽는다. Windows에서 파이프 출력은 기본이 CP949라 한글이 깨지므로 고정한다.
for _stream in (sys.stdout, sys.stderr):
    _stream.reconfigure(encoding="utf-8", errors="replace")

SERVER_NAME = "claude-agent"
MIN_PYTHON = (3, 10)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.environ.get("CLAUDE_AGENT_MCP_HOME") or os.path.join(
    os.path.expanduser("~"), ".claude-agent-mcp"
)
VENV_DIR = os.path.join(DATA, "venv")
VENV_PY = (
    os.path.join(VENV_DIR, "Scripts", "python.exe")
    if os.name == "nt"
    else os.path.join(VENV_DIR, "bin", "python")
)
CODEX_CONFIG = os.path.join(
    os.environ.get("CODEX_HOME") or os.path.join(os.path.expanduser("~"), ".codex"),
    "config.toml",
)


def say(msg: str) -> None:
    print(f"[claude-agent setup] {msg}", flush=True)


def check() -> bool:
    """0. 확인: Python 버전, Claude Code, 플러그인 파일."""
    ver = sys.version_info
    say(f"Python {ver.major}.{ver.minor}.{ver.micro} ({sys.executable})")
    if ver[:2] < MIN_PYTHON:
        say(f"Python {MIN_PYTHON[0]}.{MIN_PYTHON[1]} 이상이 필요합니다. 설치한 뒤 다시 실행하세요.")
        return False

    claude = shutil.which("claude")
    if not claude:
        say("claude 명령을 찾지 못했습니다. Claude Code를 설치하고 로그인한 뒤 다시 실행하세요.")
        return False
    say(f"Claude Code: {claude}")

    for name in ("launch.py", "server.py", "requirements.txt"):
        if not os.path.isfile(os.path.join(ROOT, name)):
            say(f"플러그인 파일이 없습니다: {os.path.join(ROOT, name)}")
            return False
    return True


def make_venv() -> bool:
    """1. 가상환경."""
    if os.path.isfile(VENV_PY):
        say(f"가상환경이 이미 있습니다: {VENV_DIR}")
        return True
    say(f"가상환경을 만듭니다: {VENV_DIR}")
    os.makedirs(DATA, exist_ok=True)
    proc = subprocess.run([sys.executable, "-m", "venv", VENV_DIR])
    if proc.returncode != 0 or not os.path.isfile(VENV_PY):
        say("가상환경을 만들지 못했습니다.")
        return False
    return True


def install_packages() -> bool:
    """2. 패키지 설치와 확인."""
    req = os.path.join(ROOT, "requirements.txt")
    say("패키지를 설치합니다.")
    proc = subprocess.run([VENV_PY, "-m", "pip", "install", "--disable-pip-version-check", "-q", "-r", req])
    if proc.returncode != 0:
        say("패키지 설치에 실패했습니다. 위 오류 메시지를 확인하세요.")
        return False
    proc = subprocess.run(
        [
            VENV_PY,
            "-c",
            "import mcp.server.mcpserver, pptx, docx, openpyxl, matplotlib, importlib.metadata as m; "
            "print(', '.join(f'{p} {m.version(p)}' for p in "
            "('mcp', 'python-pptx', 'python-docx', 'openpyxl', 'matplotlib')))",
        ],
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0:
        say("패키지를 불러오지 못했습니다:")
        print(proc.stderr.strip()[-2000:])
        return False
    say(f"설치 확인: {proc.stdout.strip()}")
    return True


def legacy_entry() -> bool:
    """3. 예전 방식(config.toml 직접 등록)이 남아 있는지 확인한다."""
    try:
        with open(CODEX_CONFIG, encoding="utf-8") as f:
            text = f.read()
    except OSError:
        return False
    pattern = rf'^\s*\[mcp_servers\.(?:"{re.escape(SERVER_NAME)}"|{re.escape(SERVER_NAME)})\]\s*$'
    return re.search(pattern, text, re.MULTILINE) is not None


def main() -> int:
    if not (check() and make_venv() and install_packages()):
        return 1
    if legacy_entry():
        say(f"{CODEX_CONFIG} 에 예전 방식 등록 [mcp_servers.{SERVER_NAME}] 이 남아 있습니다.")
        say("플러그인 서버와 이름이 겹치므로 지우는 것이 좋습니다: codex mcp remove claude-agent")
        say("준비 완료(예전 등록 정리 필요). Codex를 다시 시작해야 claude-agent 서버가 연결됩니다.")
        return 3
    say("준비 완료. Codex를 다시 시작해야 claude-agent 서버가 연결됩니다. /mcp 로 확인하세요.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:  # noqa: BLE001
        say(f"오류: {type(e).__name__}: {e}")
        sys.exit(1)
