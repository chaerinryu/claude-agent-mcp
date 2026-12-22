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

# Codex는 출력을 UTF-8로 읽는다. Windows에서 파이프 출력은 기본이 CP949라 한글이 깨지므로 고정한다.
for _stream in (sys.stdout, sys.stderr):
    _stream.reconfigure(encoding="utf-8", errors="replace")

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


# 서버와 Claude의 python이 쓰는 패키지: 불러올 이름 → pip 이름
REQUIRED_MODULES = {
    "mcp.server.mcpserver": "mcp",
    "pptx": "python-pptx",
    "docx": "python-docx",
    "openpyxl": "openpyxl",
    "matplotlib": "matplotlib",
}


def missing_packages() -> list[str]:
    """가상환경에서 불러오지 못하는 패키지의 pip 이름 목록."""
    code = (
        "import importlib, sys\n"
        f"mods = {REQUIRED_MODULES!r}\n"
        "for m, p in mods.items():\n"
        "    try:\n"
        "        importlib.import_module(m)\n"
        "    except Exception:\n"
        "        print(p)\n"
    )
    proc = subprocess.run([VENV_PY, "-c", code], capture_output=True, text=True)
    return [line.strip() for line in proc.stdout.splitlines() if line.strip()]


def ensure_packages(req_path: str) -> bool:
    """빠진 패키지가 있으면 requirements.txt로 설치하고 다시 확인한다."""
    missing = missing_packages()
    if not missing:
        say("패키지 확인: 모두 설치되어 있습니다.")
        return True
    say(f"빠진 패키지: {', '.join(missing)} → 설치합니다.")
    proc = subprocess.run(
        [VENV_PY, "-m", "pip", "install", "--disable-pip-version-check", "-q", "-r", req_path]
    )
    still = missing_packages()
    if proc.returncode != 0 or still:
        say(f"패키지 설치 실패: {', '.join(still) or '위 오류 확인'}. Codex를 종료한 뒤 $claude-agent:setup 을 다시 실행하세요.")
        return False
    say("패키지 설치 완료.")
    return True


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
    market_plugin = os.path.join(market, "plugins", PLUGIN)
    new = read_version(market_plugin)
    if new == old:
        say(f"이미 최신 버전({old})입니다.")
        return 0 if ensure_packages(os.path.join(ROOT, "requirements.txt")) else 1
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
    # 3. 패키지 확인: 실제로 불러와 보고 빠진 것만 설치한다.
    #    새 플러그인 경로를 출력에서 못 찾으면 같은 버전인 마켓플레이스 폴더의 requirements.txt를 쓴다.
    new_root = find_line(out, "Installed plugin root:") or market_plugin
    req = os.path.join(new_root, "requirements.txt")
    if not os.path.isfile(req):
        req = os.path.join(market_plugin, "requirements.txt")
    if not ensure_packages(req):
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
