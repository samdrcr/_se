"""Offline tests: a fake client returns replies written by hand. No key, no network."""
import sys
from pathlib import Path
from types import SimpleNamespace as NS

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "agent"))

import agent  # noqa: E402
import tools  # noqa: E402


def text(t):
    return NS(type="text", text=t)


def tool_use(name, args, id="toolu_1"):
    return NS(type="tool_use", id=id, name=name, input=args)


class FakeClient:
    def __init__(self, replies):
        self.replies = list(replies)
        self.calls = []
        self.messages = self

    def create(self, **kwargs):
        self.calls.append(kwargs["messages"][:])   # snapshot of the history sent
        return self.replies.pop(0)


def test_direct_answer_no_tools():
    fake = FakeClient([NS(stop_reason="end_turn", content=[text("Hi!")])])
    assert agent.run_agent("hello", fake, "m") == "Hi!"
    assert len(fake.calls) == 1


def test_one_tool_round_trip():
    fake = FakeClient([
        NS(stop_reason="tool_use", content=[tool_use("calculator", {"expression": "6*7"})]),
        NS(stop_reason="end_turn", content=[text("It is 42.")]),
    ])
    assert agent.run_agent("6*7?", fake, "m") == "It is 42."
    last = fake.calls[1][-1]                        # the tool_result message
    assert last["role"] == "user"
    assert last["content"][0]["tool_use_id"] == "toolu_1"
    assert last["content"][0]["content"] == "42"


def test_tool_error_goes_back_to_model():
    fake = FakeClient([
        NS(stop_reason="tool_use", content=[tool_use("calculator", {"expression": "1/0"})]),
        NS(stop_reason="end_turn", content=[text("Can't divide by zero.")]),
    ])
    agent.run_agent("1/0?", fake, "m")
    result = fake.calls[1][-1]["content"][0]
    assert result["is_error"] is True
    assert result["content"].startswith("ERROR")


def test_max_steps_stops_a_runaway_loop():
    forever = NS(stop_reason="tool_use", content=[tool_use("calculator", {"expression": "1+1"})])
    fake = FakeClient([forever] * agent.MAX_STEPS)
    assert agent.run_agent("loop", fake, "m").startswith("Stopped")


def test_calculator_math_and_refusals():
    assert tools.run_tool("calculator", {"expression": "2*(3+4)"}) == "14"
    assert tools.run_tool("calculator", {"expression": "-3**2"}) == "-9"
    assert tools.run_tool("calculator", {"expression": "9**9**9"}).startswith("ERROR")
    assert tools.run_tool("calculator", {"expression": "__import__('os')"}).startswith("ERROR")


def test_unknown_tool():
    assert tools.run_tool("nope", {}).startswith("ERROR: unknown tool")


def test_file_tools_are_sandboxed(tmp_path, monkeypatch):
    monkeypatch.setattr(tools, "ROOT", tmp_path.resolve())
    (tmp_path / "a.txt").write_text("hello brave new world")
    (tmp_path / ".env").write_text("SECRET=1")
    assert "a.txt" in tools.run_tool("list_dir", {"path": "."})
    assert ".env" not in tools.run_tool("list_dir", {"path": "."})
    assert tools.run_tool("read_file", {"path": "a.txt"}) == "hello brave new world"
    assert tools.run_tool("word_count", {"path": "a.txt"}).startswith("4 words")
    assert tools.run_tool("read_file", {"path": ".env"}).startswith("ERROR")
    assert tools.run_tool("read_file", {"path": "../../etc/passwd"}).startswith("ERROR")


def test_read_file_is_capped(tmp_path, monkeypatch):
    monkeypatch.setattr(tools, "ROOT", tmp_path.resolve())
    (tmp_path / "big.txt").write_text("x" * 9000)
    assert "cut off" in tools.run_tool("read_file", {"path": "big.txt"})
