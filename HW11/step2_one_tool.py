"""Step 2: give the model ONE tool and look at the raw request it writes.
Nothing is executed here. The model only *asks*; our code decides what happens."""
import anthropic

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

client = anthropic.Anthropic()
calculator_schema = {
    "name": "calculator",
    "description": "Evaluate an arithmetic expression like '2*(3+4)'.",
    "input_schema": {"type": "object",
                     "properties": {"expression": {"type": "string"}},
                     "required": ["expression"]},
}
resp = client.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=300,
    tools=[calculator_schema],
    messages=[{"role": "user", "content": "What is 1234 * 5678?"}],
)
print("stop_reason:", resp.stop_reason)   # expect 'tool_use'
for block in resp.content:
    print(block)
