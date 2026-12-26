from tools import TOOLS

def build_system_prompt():
    tool_desc = "\n".join(
        f"- {name}: {t['description']}" for name, t in TOOLS.items()
    )
    tool_names = ", ".join(TOOLS.keys())
    return f"""Answer the following question as best you can. You have access to these tools:

{tool_desc}

Use exactly this format:

Question: the input question you must answer
Thought: think about what to do next
Action: the tool to use, must be one of [{tool_names}]
Action Input: the input to the tool
Observation: the result of the tool (this will be provided to you)
... (Thought/Action/Action Input/Observation can repeat)
Thought: I now know the final answer
Final Answer: the final answer to the original question

Rules:
- After writing "Action Input", STOP and wait. Never write "Observation" yourself.
- Use a tool whenever you need facts or calculation. Do not guess."""