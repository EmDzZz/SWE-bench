"""Print each agent step from a mini-SWE-agent trajectory: the command it ran and the result."""

import argparse
import json
from pathlib import Path


def read_steps(traj_path: Path) -> list[dict]:
    messages = json.loads(traj_path.read_text())["messages"]
    steps = []
    for i, message in enumerate(messages):
        if message["role"] != "assistant":
            continue
        actions = message.get("extra", {}).get("actions", [])
        observation = messages[i + 1] if i + 1 < len(messages) else {}
        steps.append(
            {
                "step": len(steps) + 1,
                "thought": message["content"],
                "commands": [a["command"] for a in actions],
                "returncode": observation.get("extra", {}).get("returncode"),
                "output": observation.get("content", ""),
            }
        )
    return steps


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("traj", type=Path, help="Path to a .traj.json file")
    args = parser.parse_args()

    for step in read_steps(args.traj):
        print(f"=== Step {step['step']} ===")
        print(f"Query:    {' ; '.join(step['commands']) or '(no command)'}")
        print(f"Response (returncode={step['returncode']}):")
        print(step["output"])
        print()


if __name__ == "__main__":
    main()
