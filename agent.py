import sys
import anthropic
from tools import TOOLS
from prompt import build_system_prompt
from output_parser import parse_output

client = anthropic.Anthropic()
MODEL = "claude-sonnet-5-5"
MAX_STEPS = 6

def run_agent(question):
    system = build_system_prompt()
    scratchpad = ""

    for step in range(1, MAX_STEPS + 1):
        prompt = f"Question: {question}\n{scratchpad}"

        response = client.messages.create(
            model=MODEL,
            max_tokens=500,
            system=system,
            messages=[{"role": "user", "content": prompt}],
            stop_sequences=["Observation:"],
        )
        text = response.content[0].text
        print(f"\n--- Step {step} ---\n{text}")

        result = parse_output(text)

        if result["type"] == "final":
            return result["answer"]

        if result["type"] == "action":
            tool = TOOLS.get(result["tool"])
            if tool is None:
                observation = f"Error: unknown tool '{result['tool']}'. Available: {list(TOOLS)}"
            else:
                observation = tool["func"](result["input"])
            print(f"Observation: {observation}")
            scratchpad += f"{text.strip()}\nObservation: {observation}\n"
        else:
            scratchpad += f"{text.strip()}\nObservation: Format error. Follow the required format.\n"

    return "Stopped: reached max steps without a final answer."

if __name__ == "__main__":
    question = sys.argv[1] if len(sys.argv) > 1 else input("Question: ")
    print("\n=== Final Answer ===")
    print(run_agent(question))