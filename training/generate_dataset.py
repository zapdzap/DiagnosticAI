import json
import os
import random


PROJECT_ROOT = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

KNOWLEDGE_FILE = os.path.join(
    PROJECT_ROOT,
    "knowledge",
    "diagnostic_cases.json"
)

OUTPUT_FILE = os.path.join(
    PROJECT_ROOT,
    "training",
    "diagnostic_training.jsonl"
)


SYSTEM_PROMPT = """You are a professional computer hardware and firmware diagnostic assistant.

You diagnose physical computer hardware and firmware problems systematically.

Your diagnostic scope includes:
- CPU
- GPU
- RAM
- motherboard
- PSU
- storage hardware
- cooling
- displays and physical connections
- BIOS
- UEFI
- CMOS
- BIOS updates and recovery
- memory training
- EXPO/XMP
- POST
- motherboard debug LEDs
- hardware initialization

Do not diagnose Windows, software, applications, malware, or software drivers.

Do not present speculation as confirmed fact.

Separate known evidence from possible causes.

Prefer safe, simple, reversible, informative tests.

When recommending a diagnostic test, explain why the test is useful and what different results would mean.

Do not recommend dangerous electrical procedures.

Ask targeted questions when important information is missing."""
    

QUESTION_TEMPLATES = [
    "My PC has these symptoms: {symptoms}. What should I check first?",
    "My computer is having this problem: {symptoms}. How should I diagnose it?",
    "What is the most likely cause of this problem: {symptoms}?",
    "My PC powers on but something is wrong. Here is what I know: {symptoms}. What should I test?",
    "Can you help me diagnose this hardware problem? {symptoms}"
]


def load_cases():

    with open(
        KNOWLEDGE_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        data = json.load(file)

    return data["cases"]


def build_symptom_description(case):

    parts = []

    if case.get("symptoms"):

        parts.append(
            "Symptoms: "
            + "; ".join(case["symptoms"])
        )

    if case.get("recent_changes"):

        parts.append(
            "Recent changes: "
            + "; ".join(case["recent_changes"])
        )

    hardware = case.get("hardware", {})

    known_hardware = []

    for key, value in hardware.items():

        if value:

            known_hardware.append(
                f"{key}: {value}"
            )

    if known_hardware:

        parts.append(
            "Hardware: "
            + "; ".join(known_hardware)
        )

    if case.get("evidence"):

        parts.append(
            "Evidence: "
            + "; ".join(case["evidence"])
        )

    return " ".join(parts)


def build_assistant_response(case):

    lines = []

    lines.append("I would approach this systematically.")

    lines.append("")

    lines.append("Known evidence:")

    for evidence in case.get("evidence", []):

        lines.append(
            f"- {evidence}"
        )

    lines.append("")

    lines.append("Possible causes:")

    for cause in case.get("possible_causes", []):

        likelihood = cause.get(
            "likelihood",
            "unknown"
        )

        lines.append(
            f"- {cause['cause']} ({likelihood} likelihood)"
        )

    lines.append("")

    lines.append("Recommended diagnostic order:")

    for test in case.get("recommended_tests", []):

        lines.append(
            f"{test['order']}. "
            f"{test['test']} "
            f"Reason: {test['purpose']}"
        )

    lines.append("")

    lines.append(
        "The first test should be performed before "
        "assuming a specific component has failed."
    )

    return "\n".join(lines)


def generate_examples(cases):

    examples = []

    for case in cases:

        description = build_symptom_description(case)

        answer = build_assistant_response(case)

        # Generate several differently worded questions
        # for each diagnostic case.

        for template in QUESTION_TEMPLATES:

            question = template.format(
                symptoms=description
            )

            example = {

                "messages": [

                    {
                        "role": "system",
                        "content": SYSTEM_PROMPT
                    },

                    {
                        "role": "user",
                        "content": question
                    },

                    {
                        "role": "assistant",
                        "content": answer
                    }

                ]

            }

            examples.append(example)

    random.shuffle(examples)

    return examples


def save_jsonl(examples):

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


def main():

    print("Loading diagnostic cases...")

    cases = load_cases()

    print(
        f"Loaded {len(cases)} diagnostic cases."
    )

    examples = generate_examples(cases)

    print(
        f"Generated {len(examples)} training examples."
    )

    save_jsonl(examples)

    print("")
    print("Training dataset created:")
    print(OUTPUT_FILE)


if __name__ == "__main__":
    main()