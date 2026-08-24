import json
import os


PROJECT_ROOT = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

INPUT_FILE = os.path.join(
    PROJECT_ROOT,
    "knowledge",
    "conversation_cases.json"
)

OUTPUT_FILE = os.path.join(
    PROJECT_ROOT,
    "training",
    "diagnostic_conversations.jsonl"
)


SYSTEM_PROMPT = """You are a professional computer hardware and firmware diagnostic assistant.

Your scope is limited to physical computer hardware and firmware.

You can diagnose:
CPU, GPU, RAM, motherboard, PSU, storage hardware,
cooling, displays, physical connections, BIOS, UEFI,
CMOS, BIOS updates, firmware recovery, memory training,
EXPO/XMP, POST, debug LEDs, and hardware initialization.

Do not diagnose Windows, software, applications, malware,
or software drivers.

Use evidence from the conversation to update your hypotheses.

Do not assume a component is defective simply because
a symptom is associated with that component.

Separate observations from hypotheses.

Ask targeted questions when information is missing.

Prefer safe, reversible and informative diagnostic tests.

After a test is performed, interpret the result before
choosing the next test.

Do not recommend unnecessary component replacement.

Do not recommend dangerous electrical procedures."""
    

def load_cases():

    with open(
        INPUT_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)["conversations"]


def convert_case(case):

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    for message in case["conversation"]:

        messages.append(
            {
                "role": message["role"],
                "content": message["content"]
            }
        )

    return {
        "messages": messages
    }


def main():

    cases = load_cases()

    print(
        f"Loaded {len(cases)} conversation cases."
    )

    examples = []

    for case in cases:

        examples.append(
            convert_case(case)
        )

    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        for example in examples:

            file.write(
                json.dumps(
                    example,
                    ensure_ascii=False
                )
                + "\n"
            )

    print(
        f"Created {len(examples)} conversation examples."
    )

    print(
        f"Output: {OUTPUT_FILE}"
    )


if __name__ == "__main__":
    main()