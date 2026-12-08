"""MCP 서버 실행기.

플러그인 폴더는 업데이트할 때마다 교체되므로 가상환경은 밖에 둔다.
  기본 위치: ~/.claude-agent-mcp/venv  (환경변수 CLAUDE_AGENT_MCP_HOME 으로 변경 가능)
가상환경은 setup 스킬이 만든다. 없으면 안내를 남기고 종료한다.
"""

import os
import subprocess
import sys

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
        "Codex에서 claude-agent 플러그인의 setup 스킬을 먼저 실행하세요.\n"
    )
    sys.exit(1)

sys.exit(subprocess.call([VENV_PY, SERVER]))
