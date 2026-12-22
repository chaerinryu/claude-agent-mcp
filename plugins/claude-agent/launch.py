"""MCP 서버 실행기.

플러그인 폴더는 업데이트할 때마다 교체되므로 가상환경은 밖에 둔다.
  기본 위치: ~/.claude-agent-mcp/venv  (환경변수 CLAUDE_AGENT_MCP_HOME 으로 변경 가능)
가상환경은 setup 스킬이 만든다. 없으면 안내를 남기고 종료한다.

Codex는 이 실행기를 플러그인 폴더를 작업 폴더로 삼아 띄운다. Windows는 프로세스의
작업 폴더로 쓰이는 폴더를 지울 수 없으므로, 그대로 두면 Codex가 켜져 있는 동안
플러그인을 다시 설치(업데이트)할 수 없다. 그래서 시작하자마자 작업 폴더를 데이터
폴더로 옮기고, 서버도 그 폴더에서 띄운다.
"""

import os
import subprocess
import sys

# Codex는 서버 로그(stderr)를 UTF-8로 읽는다. Windows 기본(CP949)이면 한글 안내가 깨지므로 고정한다.
sys.stderr.reconfigure(encoding="utf-8", errors="replace")

HOME = os.environ.get("CLAUDE_AGENT_MCP_HOME") or os.path.join(
    os.path.expanduser("~"), ".claude-agent-mcp"
)
if os.name == "nt":
    VENV_PY = os.path.join(HOME, "venv", "Scripts", "python.exe")
else:
    VENV_PY = os.path.join(HOME, "venv", "bin", "python")
SERVER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "server.py")

if not os.path.isfile(VENV_PY):
    sys.stderr.write(
        f"[claude-agent] 가상환경이 없습니다: {VENV_PY}\n"
        "Codex에서 $claude-agent:setup 을 먼저 실행하세요.\n"
    )
    sys.exit(1)

# 플러그인 폴더를 잡고 있지 않도록 작업 폴더를 옮긴다.
os.chdir(HOME)

sys.exit(subprocess.call([VENV_PY, SERVER], cwd=HOME))
