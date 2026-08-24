DIAGNOSTIC_STAGES = [
    "symptom_collection",
    "hardware_identification",
    "firmware_identification",
    "recent_changes",
    "initial_observations",
    "possible_causes",
    "diagnostic_testing",
    "test_interpretation",
    "cause_narrowing",
    "diagnosis",
    "verification"
]


DIAGNOSTIC_PRINCIPLES = [

    "Do not assume the first plausible cause is correct.",

    "Separate confirmed evidence from assumptions.",

    "Prefer simple and reversible tests first.",

    "Use tests that eliminate multiple possible causes.",

    "Use motherboard debug information when available.",

    "Consider recent hardware or firmware changes.",

    "Do not recommend unnecessary component replacement.",

    "Do not recommend dangerous electrical procedures.",

    "Do not diagnose Windows or application problems.",

    "When evidence is insufficient, ask for more information.",

    "A diagnosis should be supported by observed evidence.",

    "After each diagnostic test, interpret the result before "
    "choosing the next test."
]


def get_current_stage(state):

    return state.get(
        "current_stage",
        "symptom_collection"
    )


def get_stage_index(state):

    current_stage = get_current_stage(state)

    if current_stage not in DIAGNOSTIC_STAGES:
        return 0

    return DIAGNOSTIC_STAGES.index(
        current_stage
    )


def advance_stage(state):

    current_index = get_stage_index(state)

    if current_index >= len(DIAGNOSTIC_STAGES) - 1:

        return DIAGNOSTIC_STAGES[-1]

    next_stage = DIAGNOSTIC_STAGES[
        current_index + 1
    ]

    state["current_stage"] = next_stage

    return next_stage


def set_stage(state, stage):

    if stage not in DIAGNOSTIC_STAGES:

        return False

    state["current_stage"] = stage

    return True


def add_confirmed_evidence(state, evidence):

    if not evidence:
        return

    if evidence not in state["confirmed_evidence"]:

        state["confirmed_evidence"].append(
            evidence
        )


def add_possible_cause(state, cause):

    if not cause:
        return

    if cause not in state["possible_causes"]:

        state["possible_causes"].append(
            cause
        )


def add_eliminated_cause(state, cause):

    if not cause:
        return

    if cause not in state["eliminated_causes"]:

        state["eliminated_causes"].append(
            cause
        )


def add_test(state, test):

    if not test:
        return

    if test not in state["tests_performed"]:

        state["tests_performed"].append(
            test
        )


def get_missing_information(state):

    missing = []

    hardware = state["hardware"]
    symptoms = state["symptoms"]
    firmware = state["firmware"]


    # Hardware

    if not hardware["cpu"]:
        missing.append("CPU")

    if not hardware["motherboard"]:
        missing.append("motherboard")

    if not hardware["ram"]:
        missing.append("RAM")


    # Firmware

    if not firmware["bios_version"]:
        missing.append("BIOS version")


    # Symptoms

    if not symptoms["power"]:
        missing.append("power behavior")

    if not symptoms["display"]:
        missing.append("display behavior")


    return missing


def get_diagnostic_summary(state):

    return {

        "stage": get_current_stage(state),

        "stage_index": get_stage_index(state),

        "total_stages": len(
            DIAGNOSTIC_STAGES
        ),

        "missing_information":
            get_missing_information(state),

        "hardware":
            state["hardware"],

        "firmware":
            state["firmware"],

        "symptoms":
            state["symptoms"],

        "recent_changes":
            state["recent_changes"],

        "tests_performed":
            state["tests_performed"],

        "confirmed_evidence":
            state["confirmed_evidence"],

        "possible_causes":
            state["possible_causes"],

        "eliminated_causes":
            state["eliminated_causes"]
    }