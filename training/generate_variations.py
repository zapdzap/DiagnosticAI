import json
import os
import random


PROJECT_ROOT = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

INPUT_FILE = os.path.join(
    PROJECT_ROOT,
    "knowledge",
    "scenario_templates.json"
)

OUTPUT_FILE = os.path.join(
    PROJECT_ROOT,
    "training",
    "scenario_variations.jsonl"
)


USER_TEMPLATES = [
    "My PC powers on but I have no display.",
    "My computer turns on but nothing appears on the monitor.",
    "The fans spin but I get no video.",
    "The system powers up but I cannot get a display.",
    "My computer starts but I see nothing on the screen."
]


def load_scenarios():

    with open(
        INPUT_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)["scenarios"]


def build_example(scenario):

    symptoms = scenario["primary_symptoms"]

    evidence = scenario["key_evidence"]

    information = scenario[
        "first_information_to_collect"
    ]

    tests = scenario["preferred_tests"]

    user_template = random.choice(
        USER_TEMPLATES
    )

    assistant = (
        "I would diagnose this systematically rather "
        "than assuming a component has failed.\n\n"
    )

    assistant += "Based on the symptoms, the first information I would collect is:\n"

    for item in information:

        assistant += f"- {item}\n"

    assistant += "\n"

    assistant += "The main areas to investigate are:\n"

    for item in scenario["likely_areas"]:

        assistant += f"- {item}\n"

    assistant += "\n"

    assistant += "Useful diagnostic tests include:\n"

    for item in tests:

        assistant += f"- {item}\n"

    assistant += "\n"

    assistant += (
        "The motherboard's POST/debug information should "
        "be used to narrow the failure before replacing "
        "hardware."
    )

    return {
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are a computer hardware and firmware "
                    "diagnostic assistant. Diagnose systematically "
                    "and do not treat symptoms as proof of component failure."
                )
            },
            {
                "role": "user",
                "content": user_template
            },
            {
                "role": "assistant",
                "content": assistant
            }
        ]
    }


def main():

    scenarios = load_scenarios()

    examples = []

    # Create multiple language variations.
    for scenario in scenarios:

        for _ in range(25):

            examples.append(
                build_example(scenario)
            )

    random.shuffle(examples)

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
        f"Generated {len(examples)} examples."
    )

    print(
        OUTPUT_FILE
    )


if __name__ == "__main__":
    main()