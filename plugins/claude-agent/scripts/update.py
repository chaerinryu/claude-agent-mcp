"""claude-agent 플러그인을 GitHub 최신 버전으로 업데이트한다.

update 스킬이 실행한다: python "<플러그인 폴더>/scripts/update.py"
샌드박스 밖에서 실행해야 한다(~/.codex 쓰기, GitHub 내려받기).

종료 코드: 0 = 업데이트 완료 또는 이미 최신, 1 = 실패, 2 = 파일 잠금(수동 설치 필요)
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys

MARKETPLACE = "claude-agent-mcp"
PLUGIN = "claude-agent"

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.environ.get("CLAUDE_AGENT_MCP_HOME") or os.path.join(
    os.path.expanduser("~"), ".claude-agent-mcp"
)
VENV_PY = (
    os.path.join(DATA, "venv", "Scripts", "python.exe")
    if os.name == "nt"
    else os.path.join(DATA, "venv", "bin", "python")
)


def say(msg: str) -> None:
    print(f"[claude-agent update] {msg}", flush=True)


def read_version(plugin_dir: str) -> str:
    path = os.path.join(plugin_dir, ".codex-plugin", "plugin.json")
    with open(path, encoding="utf-8") as f:
        return json.load(f)["version"]


def read_text(path: str) -> str | None:
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except OSError:
        return None


def run_codex(*args: str) -> tuple[int, str]:
    codex = shutil.which("codex")
    if not codex:
        raise RuntimeError("codex 명령을 PATH에서 찾지 못했습니다. 샌드박스 밖에서 실행했는지 확인하세요.")
    proc = subprocess.run([codex, *args], capture_output=True, timeout=300)
    out = (proc.stdout + proc.stderr).decode("utf-8", errors="replace")
    return proc.returncode, out


def find_line(text: str, label: str) -> str | None:
    m = re.search(rf"{re.escape(label)}\s*(.+)", text)
    return m.group(1).strip() if m else None


def marketplace_root(upgrade_output: str) -> str | None:
    """마켓플레이스 폴더를 찾는다.

    upgrade가 새 커밋을 받았을 때만 'Installed marketplace root:' 줄을 출력하고,
    이미 최신이면 출력하지 않는다. 그때는 'codex plugin marketplace list'에서 찾는다.
    """
    root = find_line(upgrade_output, "Installed marketplace root:")
    if root:
        return root
    code, out = run_codex("plugin", "marketplace", "list")
    if code != 0:
        return None
    for line in out.splitlines():
        parts = line.split(None, 1)
        if len(parts) == 2 and parts[0] == MARKETPLACE:
            return parts[1].strip()
    return None


def main() -> int:
    # 0. 확인
    if not os.path.isfile(VENV_PY):
        say(f"가상환경이 없습니다: {VENV_PY}")
        say("$claude-agent:setup 을 먼저 실행하세요.")
        return 1
    old = read_version(ROOT)
    old_req = read_text(os.path.join(ROOT, "requirements.txt"))
    say(f"현재 버전: {old}")

    # 1. 최신 버전 내려받기
    code, out = run_codex("plugin", "marketplace", "upgrade", MARKETPLACE)
    if code != 0:
        say("마켓플레이스 업그레이드 실패:")
        print(out)
        return 1
    market = marketplace_root(out)
    if not market:
        say("마켓플레이스 경로를 찾지 못했습니다:")
        print(out)
        return 1
    new = read_version(os.path.join(market, "plugins", PLUGIN))
    if new == old:
        say(f"이미 최신 버전({old})입니다.")
        return 0
    say(f"새 버전: {new}")

    # 2. 플러그인 다시 설치
    code, out = run_codex("plugin", "add", f"{PLUGIN}@{MARKETPLACE}")
    if code != 0:
        if "os error 32" in out:
            say("플러그인 폴더가 사용 중이라 다시 설치하지 못했습니다. 아래 순서로 직접 설치하세요.")
            say("  1. Codex를 완전히 종료")
            say("  2. 터미널에서: codex app-server daemon stop")
            say(f"  3. 터미널에서: codex plugin add {PLUGIN}@{MARKETPLACE}")
            return 2
        say("플러그인 설치 실패:")
        print(out)
        return 1
    new_root = find_line(out, "Installed plugin root:") or ""

    # 3. 패키지 확인 (requirements.txt가 바뀐 경우만)
    new_req = read_text(os.path.join(new_root, "requirements.txt")) if new_root else None
    if new_req is not None and new_req != old_req:
        say("requirements.txt가 바뀌어 패키지를 다시 설치합니다.")
        proc = subprocess.run(
            [VENV_PY, "-m", "pip", "install", "-r", os.path.join(new_root, "requirements.txt")]
        )
        if proc.returncode != 0:
            say("패키지 설치 실패. Codex를 종료한 뒤 $claude-agent:setup 을 다시 실행하세요.")
            return 1

    # 4. 완료
    say(f"{old} → {new} 업데이트 완료. Codex를 다시 시작해야 적용됩니다.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:  # noqa: BLE001
        say(f"오류: {type(e).__name__}: {e}")
        sys.exit(1)
