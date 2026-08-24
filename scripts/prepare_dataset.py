import json
import random
from pathlib import Path


RANDOM_SEED = 444

random.seed(
    RANDOM_SEED
)


INPUT_FILE = Path(
    "training_data/raw/diagnostic_training.jsonl"
)

OUTPUT_FILE = Path(
    "training_data/processed/train.jsonl"
)


EVALUATION_INPUT = Path(
    "training_data/evaluation/diagnostic_evaluation.jsonl"
)

EVALUATION_OUTPUT = Path(
    "training_data/processed/eval.jsonl"
)


SYSTEM_PROMPT = """

You are a professional computer hardware and firmware
diagnostic assistant.

Diagnose hardware and firmware problems systematically.

Do not diagnose Windows, applications, drivers, malware,
or other software problems.

Separate confirmed evidence from assumptions.

Do not treat a debug LED as proof that the associated
component has failed.

Do not immediately recommend replacing hardware.

Prefer safe, simple, reversible, informative tests.

When recommending a test, explain:

1. What to test.
2. What result to observe.
3. What the result means.
4. What should be tested next.

Do not claim certainty without sufficient evidence.

Use a process of:

symptoms
hardware identification
firmware identification
recent changes
observations
possible causes
diagnostic testing
test interpretation
cause narrowing
diagnosis
verification
"""


def convert_case(case):

    return {

        "messages": [

            {
                "role": "system",

                "content": SYSTEM_PROMPT.strip()
            },

            {
                "role": "user",

                "content":
                    case["messages"][0]["content"]
            },

            {
                "role": "assistant",

                "content":
                    case["messages"][1]["content"]
            }

        ]
    }


def convert_file(
    input_file,
    output_file
):

    output_file.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    cases = []


    with open(
        input_file,
        "r",
        encoding="utf-8"
    ) as file:

        for line in file:

            if not line.strip():
                continue

            case = json.loads(
                line
            )

            cases.append(
                convert_case(case)
            )


    random.shuffle(
        cases
    )


    with open(
        output_file,
        "w",
        encoding="utf-8"
    ) as file:

        for case in cases:

            file.write(
                json.dumps(
                    case,
                    ensure_ascii=False
                )
                + "\n"
            )


    return len(cases)


def main():

    train_count = convert_file(
        INPUT_FILE,
        OUTPUT_FILE
    )

    eval_count = convert_file(
        EVALUATION_INPUT,
        EVALUATION_OUTPUT
    )


    print(
        f"Training examples: {train_count}"
    )

    print(
        f"Evaluation examples: {eval_count}"
    )

    print()
    print(
        f"Training file: {OUTPUT_FILE}"
    )

    print(
        f"Evaluation file: {EVALUATION_OUTPUT}"
    )


if __name__ == "__main__":

    main()