import json
import os


PROJECT_ROOT = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

FILES = [

    os.path.join(
        PROJECT_ROOT,
        "training",
        "diagnostic_training.jsonl"
    ),

    os.path.join(
        PROJECT_ROOT,
        "training",
        "diagnostic_conversations.jsonl"
    )
]


def validate_file(path):

    print("")
    print(f"Checking: {path}")

    if not os.path.exists(path):

        print("ERROR: File does not exist.")

        return False

    valid = 0
    invalid = 0

    with open(
        path,
        "r",
        encoding="utf-8"
    ) as file:

        for line_number, line in enumerate(
            file,
            start=1
        ):

            try:

                example = json.loads(line)

                if "messages" not in example:

                    raise ValueError(
                        "Missing 'messages'"
                    )

                messages = example["messages"]

                if not isinstance(
                    messages,
                    list
                ):

                    raise ValueError(
                        "'messages' must be a list"
                    )

                if len(messages) < 2:

                    raise ValueError(
                        "Not enough messages"
                    )

                for message in messages:

                    if "role" not in message:

                        raise ValueError(
                            "Message missing role"
                        )

                    if "content" not in message:

                        raise ValueError(
                            "Message missing content"
                        )

                valid += 1

            except Exception as error:

                invalid += 1

                print(
                    f"Line {line_number}: {error}"
                )

    print(
        f"Valid: {valid}"
    )

    print(
        f"Invalid: {invalid}"
    )

    return invalid == 0


def main():

    all_valid = True

    for path in FILES:

        if not validate_file(path):

            all_valid = False

    print("")

    if all_valid:

        print("DATASET VALIDATION PASSED")

    else:

        print("DATASET VALIDATION FAILED")


if __name__ == "__main__":
    main()