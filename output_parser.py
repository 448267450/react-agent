import re

def parse_output(text):
    action = re.search(r"Action:\s*(.+)", text)
    action_input = re.search(r"Action Input:\s*(.*)", text)
    if action and action_input:
        return {
            "type": "action",
            "tool": action.group(1).strip(),
            "input": action_input.group(1).strip(),
        }

    final = re.search(r"Final Answer:\s*(.*)", text, re.DOTALL)
    if final:
        return {"type": "final", "answer": final.group(1).strip()}

    return {"type": "error", "raw": text}

if __name__ == "__main__":
    t1 = "Thought: I need to calculate.\nAction: calculator\nAction Input: (123+456)*7"
    t2 = "Thought: I now know the final answer\nFinal Answer: The result is 1351."
    t3 = "I'm just chatting without following the format."
    for t in (t1, t2, t3):
        print(parse_output(t))