import json
import random
from pathlib import Path


# =========================================================
# CONFIGURATION
# =========================================================

TRAINING_CASES = 10000
EVALUATION_CASES = 1000

RANDOM_SEED = 444

OUTPUT_DIR = Path(
    "training_data/raw"
)

TRAINING_FILE = (
    OUTPUT_DIR / "diagnostic_training.jsonl"
)

EVALUATION_FILE = (
    Path("training_data/evaluation")
    / "diagnostic_evaluation.jsonl"
)


random.seed(RANDOM_SEED)


# =========================================================
# HARDWARE DATABASE
# =========================================================

CPUS = [

    "Ryzen 5 7600",

    "Ryzen 7 7700",

    "Ryzen 7 7800X3D",

    "Ryzen 7 9800X3D",

    "Ryzen 9 7900X",

    "Ryzen 9 7950X",

    "Ryzen 9 9950X",

    "Core i5-13600K",

    "Core i5-14600K",

    "Core i7-13700K",

    "Core i7-14700K",

    "Core i9-13900K",

    "Core i9-14900K"
]


GPUS = [

    "RTX 4060",

    "RTX 4070",

    "RTX 4070 Super",

    "RTX 4080",

    "RTX 4080 Super",

    "RTX 5080",

    "RTX 5090",

    "RX 7600",

    "RX 7800 XT",

    "RX 7900 XT",

    "RX 7900 XTX"
]


MOTHERBOARDS = [

    "B650",

    "B650E",

    "X670E",

    "X870",

    "X870E",

    "Z690",

    "Z790",

    "Z890"
]


RAM_CONFIGURATIONS = [

    "16GB DDR5",

    "32GB DDR5",

    "64GB DDR5",

    "32GB DDR4",

    "64GB DDR4"
]


PSUS = [

    "650W",

    "750W",

    "850W",

    "1000W",

    "1200W"
]


BIOS_VERSIONS = [

    "F10",

    "F11",

    "F12",

    "F20",

    "F21",

    "F22",

    "F30",

    "F31"
]


# =========================================================
# DIAGNOSTIC CATEGORIES
# =========================================================

CATEGORIES = [

    "no_display",

    "dram_post_failure",

    "cpu_post_failure",

    "vga_post_failure",

    "boot_failure",

    "random_shutdown",

    "random_restart",

    "memory_instability",

    "bios_update_failure",

    "bios_recovery",

    "gpu_initialization",

    "cpu_initialization",

    "storage_initialization",

    "overheating",

    "power_failure",

    "intermittent_post",

    "failed_memory_training"
]


# =========================================================
# TEST DATABASE
# =========================================================

TESTS = {

    "memory_single_dimm": {

        "action":
            "Power the system down completely and test one DIMM at a time in the motherboard's recommended single-DIMM slot.",

        "positive":
            "The system POSTs with one DIMM but not with the other DIMM.",

        "negative":
            "Neither DIMM allows the system to POST.",

        "interpretation_positive":
            "This increases suspicion of a DIMM or DIMM-specific problem, although the result does not by itself prove that the DIMM is defective.",

        "interpretation_negative":
            "The problem is less likely to be caused by only one DIMM. Memory seating, memory training, the motherboard, CPU memory controller, firmware state, or another initialization problem remain possible."
    },


    "reseat_memory": {

        "action":
            "Power the system down completely, disconnect power, and reseat the memory modules carefully.",

        "positive":
            "The system begins POSTing normally after reseating.",

        "negative":
            "The same POST failure remains.",

        "interpretation_positive":
            "The original problem may have been caused by an incomplete connection or seating issue.",

        "interpretation_negative":
            "A simple seating issue becomes less likely, so additional diagnostic testing is warranted."
    },


    "clear_cmos": {

        "action":
            "With the system fully powered down and disconnected from power, clear the CMOS according to the motherboard manufacturer's procedure.",

        "positive":
            "The system successfully completes POST afterward.",

        "negative":
            "The same POST failure remains.",

        "interpretation_positive":
            "The previous firmware configuration or stored training state may have contributed to the failure.",

        "interpretation_negative":
            "A problematic stored firmware configuration becomes less likely, although firmware and hardware initialization issues remain possible."
    },


    "integrated_graphics": {

        "action":
            "If the processor and motherboard support integrated graphics, remove the discrete GPU and test display output using the motherboard video output.",

        "positive":
            "The system produces display output without the discrete GPU.",

        "negative":
            "There is still no display output.",

        "interpretation_positive":
            "The discrete GPU, its power connection, its slot connection, or GPU initialization becomes more suspicious.",

        "interpretation_negative":
            "The discrete GPU is not proven to be the cause. Other POST, firmware, CPU, motherboard, memory, or display-path issues remain possible."
    },


    "gpu_reseat": {

        "action":
            "Power the system down completely and reseat the graphics card and its required power connections.",

        "positive":
            "Display output returns after reseating.",

        "negative":
            "The no-display condition remains.",

        "interpretation_positive":
            "A connection or seating problem becomes more likely.",

        "interpretation_negative":
            "A simple GPU seating issue becomes less likely."
    },


    "bios_recovery": {

        "action":
            "Use the motherboard manufacturer's documented BIOS recovery or Q-Flash procedure with the correct BIOS file for the exact motherboard revision.",

        "positive":
            "The motherboard successfully completes recovery and the system resumes normal POST.",

        "negative":
            "Recovery does not complete successfully or the original POST problem remains.",

        "interpretation_positive":
            "The firmware state was likely involved in the original failure.",

        "interpretation_negative":
            "A firmware recovery alone did not resolve the problem. Hardware initialization issues remain possible."
    }
}


# =========================================================
# SCENARIO GENERATORS
# =========================================================

def hardware_profile():

    return {

        "cpu":
            random.choice(CPUS),

        "gpu":
            random.choice(GPUS),

        "motherboard":
            random.choice(MOTHERBOARDS),

        "ram":
            random.choice(RAM_CONFIGURATIONS),

        "psu":
            random.choice(PSUS),

        "bios":
            random.choice(BIOS_VERSIONS)
    }


def no_display_case():

    hw = hardware_profile()

    scenarios = [

        {
            "cause":
                "memory initialization",

            "tests": [
                "memory_single_dimm",
                "reseat_memory"
            ],

            "symptom":
                "The PC powers on, fans spin, but the monitor reports no signal. The motherboard DRAM debug LED remains illuminated."
        },

        {
            "cause":
                "GPU initialization",

            "tests": [
                "gpu_reseat",
                "integrated_graphics"
            ],

            "symptom":
                "The PC powers on but there is no display output. The motherboard reaches VGA debugging and the discrete GPU is installed."
        },

        {
            "cause":
                "firmware initialization",

            "tests": [
                "clear_cmos",
                "bios_recovery"
            ],

            "symptom":
                "The PC powers on but produces no display after a recent BIOS update."
        },

        {
            "cause":
                "memory training",

            "tests": [
                "clear_cmos",
                "memory_single_dimm"
            ],

            "symptom":
                "The system powers on but does not produce display output after a memory configuration change."
        }
    ]

    scenario = random.choice(
        scenarios
    )

    return build_case(
        hw,
        "no_display",
        scenario
    )


def dram_case():

    hw = hardware_profile()

    scenario = {

        "cause":
            random.choice([
                "memory seating",
                "memory initialization",
                "memory training",
                "DIMM compatibility",
                "CPU memory-controller initialization"
            ]),

        "tests": [
            "reseat_memory",
            "memory_single_dimm",
            "clear_cmos"
        ],

        "symptom":
            "The system powers on but does not complete POST. The motherboard DRAM debug LED remains solid."
    }

    return build_case(
        hw,
        "dram_post_failure",
        scenario
    )


def bios_case():

    hw = hardware_profile()

    scenario = {

        "cause":
            "firmware state",

        "tests": [
            "clear_cmos",
            "bios_recovery"
        ],

        "symptom":
            "The system stopped completing POST immediately after a BIOS update."
    }

    return build_case(
        hw,
        "bios_update_failure",
        scenario
    )


def gpu_case():

    hw = hardware_profile()

    scenario = {

        "cause":
            "GPU initialization",

        "tests": [
            "gpu_reseat",
            "integrated_graphics"
        ],

        "symptom":
            "The PC powers on but there is no display and the motherboard reports a VGA initialization problem."
    }

    return build_case(
        hw,
        "gpu_initialization",
        scenario
    )


def memory_training_case():

    hw = hardware_profile()

    scenario = {

        "cause":
            "memory training",

        "tests": [
            "clear_cmos",
            "memory_single_dimm"
        ],

        "symptom":
            "The PC repeatedly powers on and off during startup after a RAM configuration change."
    }

    return build_case(
        hw,
        "failed_memory_training",
        scenario
    )


def build_case(
    hw,
    category,
    scenario
):

    test_name = random.choice(
        scenario["tests"]
    )

    test = TESTS[
        test_name
    ]

    result_positive = random.choice(
        [True, False]
    )


    if result_positive:

        result = test["positive"]

        interpretation = (
            test["interpretation_positive"]
        )

    else:

        result = test["negative"]

        interpretation = (
            test["interpretation_negative"]
        )


    user_message = (
        f"My PC has a {hw['cpu']}, "
        f"{hw['gpu']}, {hw['motherboard']} "
        f"motherboard, {hw['ram']} of RAM, "
        f"and a {hw['psu']} PSU. "
        f"My BIOS is currently {hw['bios']}. "
        f"{scenario['symptom']}"
    )


    response = (

        "## Diagnostic Assessment\n\n"

        "### Confirmed Information\n"

        f"- CPU: {hw['cpu']}\n"
        f"- GPU: {hw['gpu']}\n"
        f"- Motherboard platform: {hw['motherboard']}\n"
        f"- RAM: {hw['ram']}\n"
        f"- PSU capacity: {hw['psu']}\n"
        f"- BIOS version reported: {hw['bios']}\n"
        f"- Symptom: {scenario['symptom']}\n\n"

        "### Possible Causes\n\n"

        f"The current evidence is consistent with "
        f"{scenario['cause']}, but this should not "
        f"be treated as confirmed without testing.\n\n"

        "Other hardware or firmware causes should remain "
        "possible until diagnostic testing eliminates them.\n\n"

        "### Recommended Test\n\n"

        f"{test['action']}\n\n"

        "### Test Result\n\n"

        f"{result}\n\n"

        "### Interpretation\n\n"

        f"{interpretation}\n\n"

        "### Next Diagnostic Step\n\n"

        "Use the result of this test to narrow the "
        "possible causes rather than immediately replacing "
        "a component.\n\n"

        "The available evidence does not justify "
        "claiming component failure unless additional "
        "testing confirms it."
    )


    return {

        "category": category,

        "hardware": hw,

        "diagnostic_cause": scenario["cause"],

        "test": test_name,

        "test_result": result,

        "messages": [

            {
                "role": "user",

                "content": user_message
            },

            {
                "role": "assistant",

                "content": response
            }
        ]
    }


# =========================================================
# CASE GENERATION
# =========================================================

GENERATORS = [

    no_display_case,

    dram_case,

    bios_case,

    gpu_case,

    memory_training_case
]


def generate_case():

    generator = random.choice(
        GENERATORS
    )

    return generator()


# =========================================================
# WRITE DATASET
# =========================================================

def write_dataset(
    path,
    count
):

    path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        path,
        "w",
        encoding="utf-8"
    ) as file:

        for index in range(count):

            case = generate_case()

            case["case_id"] = (
                f"diagnostic_{index:06d}"
            )

            file.write(
                json.dumps(
                    case,
                    ensure_ascii=False
                )
                + "\n"
            )


# =========================================================
# MAIN
# =========================================================

def main():

    print(
        f"Generating {TRAINING_CASES} "
        "training cases..."
    )

    write_dataset(
        TRAINING_FILE,
        TRAINING_CASES
    )


    print(
        f"Generating {EVALUATION_CASES} "
        "evaluation cases..."
    )

    write_dataset(
        EVALUATION_FILE,
        EVALUATION_CASES
    )


    print()
    print("Dataset generation complete.")
    print()
    print(
        f"Training dataset: "
        f"{TRAINING_FILE}"
    )

    print(
        f"Evaluation dataset: "
        f"{EVALUATION_FILE}"
    )


if __name__ == "__main__":

    main()