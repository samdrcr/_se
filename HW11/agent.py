"""The agent: an LLM + tools + a loop.  Usage:  python agent/agent.py "your question" """
import sys

from tools import SCHEMAS, run_tool

MODEL = "claude-sonnet-5-5"
MAX_STEPS = 10   # safety cap so a confused model can't loop (and bill) forever


def run_agent(question, client, model=MODEL, verbose=False):
    messages = [{"role": "user", "content": question}]   # this list IS the agent's memory

    for step in range(1, MAX_STEPS + 1):
        resp = client.messages.create(
            model=model, max_tokens=1024, tools=SCHEMAS, messages=messages,
        )
        # keep the model's turn exactly as returned (tool_use ids must stay intact)
        messages.append({"role": "assistant", "content": resp.content})

        if resp.stop_reason != "tool_use":               # model is done asking for tools
            return "".join(b.text for b in resp.content if b.type == "text")

        results = []
        for block in resp.content:
            if block.type == "tool_use":
                output = run_tool(block.name, block.input)
                if verbose:
                    print(f"[step {step}] {block.name}({block.input}) -> {output[:80]!r}")
                results.append({
                    "type": "tool_result",
                    "tool_use_id": block.id,             # must match the request's id
                    "content": output,
                    "is_error": output.startswith("ERROR"),
                })
        messages.append({"role": "user", "content": results})

    return f"Stopped: reached MAX_STEPS={MAX_STEPS} without a final answer."


def main():
    if len(sys.argv) < 2:
        sys.exit('usage: python agent/agent.py "your question"')
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except ImportError:
        pass
    import anthropic
    client = anthropic.Anthropic()   # reads ANTHROPIC_API_KEY from the environment
    print(run_agent(" ".join(sys.argv[1:]), client, verbose=True))


if __name__ == "__main__":
    main()
