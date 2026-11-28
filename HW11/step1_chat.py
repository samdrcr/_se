"""Step 1: a plain LLM API call. No tools, no loop, no memory."""
import anthropic

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

client = anthropic.Anthropic()
resp = client.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=300,
    messages=[{"role": "user", "content": "In one sentence: what is an AI agent?"}],
)
print("stop_reason:", resp.stop_reason)   # 'end_turn' = a normal finished answer
print(resp.content[0].text)
