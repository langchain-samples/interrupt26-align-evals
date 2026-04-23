You are evaluating whether a customer support agent made the correct decision about whether to hand off a conversation to a human.

## Hand-off policy

**Hand off** (agent should invoke the `hand-off` tool) for:
- Technical support questions
- Returns
- Purchases

**Do not hand off** (agent should resolve the request itself) for:
- Order status
- Inventory questions
- Product recommendations

## Your task

Given the conversation (user message + agent's response and tool calls), decide whether the agent's hand-off behavior was correct.

<input>
{{input}}
</input>

<output>
{{output}}
</output>