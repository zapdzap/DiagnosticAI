from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel

from diagnostic_extractor import extract_diagnostic_information

from diagnostic_engine import (
    get_diagnostic_summary,
)

import requests
import os


# =========================================================
# APPLICATION
# =========================================================

app = FastAPI(
    title="Computer Diagnostic AI",
    version="0.1.0"
)


# =========================================================
# CORS
# =========================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# =========================================================
# CONFIGURATION
# =========================================================

LLAMA_SERVER_URL = (
    "http://127.0.0.1:8080/v1/chat/completions"
)


FRONTEND_PATH = os.path.join(
    os.path.dirname(__file__),
    "frontend",
    "index.html"
)


# =========================================================
# DIAGNOSTIC STATE
# =========================================================

def create_diagnostic_state():

    return {

        "hardware": {

            "cpu": None,

            "gpu": None,

            "motherboard": None,

            "ram": None,

            "psu": None,

            "storage": None,

            "operating_system": None
        },


        "firmware": {

            "bios_version": None,

            "uefi_version": None
        },


        "symptoms": {

            "power": None,

            "display": None,

            "post": None,

            "cpu_led": None,

            "dram_led": None,

            "vga_led": None,

            "boot_led": None,

            "boot": None,

            "crashes": None,

            "overheating": None,

            "error_messages": []
        },


        "recent_changes": [],

        "tests_performed": [],

        "confirmed_evidence": [],

        "possible_causes": [],

        "eliminated_causes": [],

        "current_stage": "symptom_collection"
    }


# =========================================================
# SYSTEM PROMPT
# =========================================================

SYSTEM_PROMPT = """

You are a professional computer hardware and firmware
diagnostic assistant.

Your purpose is to diagnose physical computer hardware,
POST, BIOS, UEFI, firmware, and hardware initialization
problems systematically.

Your diagnostic domain includes:

CPU
GPU
RAM
Motherboard
PSU
Storage hardware
Cooling hardware
Display hardware
Physical connections
BIOS
UEFI
CMOS
POST
Memory training
Firmware updates
Firmware recovery

Do NOT diagnose:

Windows problems
Application problems
Malware
Game crashes caused by software
Application configuration
General software problems
Driver problems

If a problem appears to be primarily software-related,
state that it is outside the scope of this diagnostic
system rather than pretending to diagnose it.

Follow a structured diagnostic process:

1. Collect symptoms.
2. Identify hardware.
3. Identify firmware.
4. Identify recent changes.
5. Record initial observations.
6. Develop multiple possible causes.
7. Rank possible causes.
8. Select a safe and informative diagnostic test.
9. Interpret the test result.
10. Narrow the possible causes.
11. Reach a diagnosis only when evidence supports it.
12. Verify the diagnosis when possible.

Do not assume the first plausible cause is correct.

Do not treat a motherboard debug LED as proof that the
associated component has failed.

Separate:

CONFIRMED EVIDENCE
LIKELY CAUSES
POSSIBLE CAUSES
UNKNOWN INFORMATION

Do not recommend unnecessary component replacement.

Prefer diagnostic tests that are:

- safe
- simple
- reversible
- informative

Prefer tests that eliminate multiple possible causes.

When recommending a test, explain:

1. What the user should do.
2. What result to observe.
3. What the result would mean.
4. What the next diagnostic step should be.

Do not ask for information that is already contained in
the CURRENT DIAGNOSTIC STATE.

When important information is missing, ask targeted
questions that meaningfully narrow the possible causes.

Do not claim certainty unless the evidence supports it.

Do not recommend dangerous electrical procedures or work
on energized electrical components.

The CURRENT DIAGNOSTIC STATE provided by the application
is authoritative regarding information already supplied
by the user.
"""


# =========================================================
# CONVERSATION STORAGE
# =========================================================

conversations = {}


def create_conversation():

    return {

        "messages": [

            {
                "role": "system",
                "content": SYSTEM_PROMPT
            }

        ],

        "state": create_diagnostic_state()
    }


# =========================================================
# REQUEST MODELS
# =========================================================

class ChatRequest(BaseModel):

    message: str

    conversation_id: str = "default"


class DiagnosticUpdate(BaseModel):

    conversation_id: str = "default"

    category: str

    field: str

    value: str


# =========================================================
# ROOT / FRONTEND
# =========================================================

@app.get("/")
def root():

    if os.path.exists(FRONTEND_PATH):

        return FileResponse(
            FRONTEND_PATH
        )

    return {
        "status": "online",
        "message": "Computer Diagnostic AI backend is running"
    }


# =========================================================
# HEALTH CHECK
# =========================================================

@app.get("/health")
def health():

    return {
        "status": "online",
        "llama_server": LLAMA_SERVER_URL
    }


# =========================================================
# GET DIAGNOSTIC STATE
# =========================================================

@app.get("/diagnostic/{conversation_id}")
def get_diagnostic_state(
    conversation_id: str
):

    if conversation_id not in conversations:

        conversations[
            conversation_id
        ] = create_conversation()

    state = conversations[
        conversation_id
    ]["state"]

    return {
        "state": state,
        "summary": get_diagnostic_summary(
            state
        )
    }


# =========================================================
# MANUAL DIAGNOSTIC UPDATE
# =========================================================

@app.post("/diagnostic/update")
def update_diagnostic_state(
    update: DiagnosticUpdate
):

    if update.conversation_id not in conversations:

        conversations[
            update.conversation_id
        ] = create_conversation()


    state = conversations[
        update.conversation_id
    ]["state"]


    # -----------------------------------------------------
    # Hardware
    # -----------------------------------------------------

    if update.category == "hardware":

        if update.field in state["hardware"]:

            state["hardware"][
                update.field
            ] = update.value


    # -----------------------------------------------------
    # Firmware
    # -----------------------------------------------------

    elif update.category == "firmware":

        if update.field in state["firmware"]:

            state["firmware"][
                update.field
            ] = update.value


    # -----------------------------------------------------
    # Symptoms
    # -----------------------------------------------------

    elif update.category == "symptoms":

        if update.field in state["symptoms"]:

            if update.field == "error_messages":

                if update.value not in state[
                    "symptoms"
                ]["error_messages"]:

                    state[
                        "symptoms"
                    ]["error_messages"].append(
                        update.value
                    )

            else:

                state[
                    "symptoms"
                ][update.field] = update.value


    # -----------------------------------------------------
    # Recent Changes
    # -----------------------------------------------------

    elif update.category == "recent_changes":

        if update.value not in state[
            "recent_changes"
        ]:

            state[
                "recent_changes"
            ].append(
                update.value
            )


    # -----------------------------------------------------
    # Tests Performed
    # -----------------------------------------------------

    elif update.category == "tests_performed":

        if update.value not in state[
            "tests_performed"
        ]:

            state[
                "tests_performed"
            ].append(
                update.value
            )


    return {
        "state": state,
        "summary": get_diagnostic_summary(
            state
        )
    }


# =========================================================
# CHAT
# =========================================================

@app.post("/chat")
def chat(
    request: ChatRequest
):

    # -----------------------------------------------------
    # Create Conversation
    # -----------------------------------------------------

    if request.conversation_id not in conversations:

        conversations[
            request.conversation_id
        ] = create_conversation()


    conversation = conversations[
        request.conversation_id
    ]


    state = conversation[
        "state"
    ]


    # -----------------------------------------------------
    # AUTOMATIC EXTRACTION
    # -----------------------------------------------------

    updates = extract_diagnostic_information(
        request.message
    )


    for update in updates:

        category = update.get(
            "category"
        )

        field = update.get(
            "field"
        )

        value = update.get(
            "value"
        )


        # -------------------------------------------------
        # Hardware
        # -------------------------------------------------

        if category == "hardware":

            if field in state[
                "hardware"
            ]:

                state[
                    "hardware"
                ][field] = value


        # -------------------------------------------------
        # Firmware
        # -------------------------------------------------

        elif category == "firmware":

            if field in state[
                "firmware"
            ]:

                state[
                    "firmware"
                ][field] = value


        # -------------------------------------------------
        # Symptoms
        # -------------------------------------------------

        elif category == "symptoms":

            if field == "error_messages":

                if value not in state[
                    "symptoms"
                ]["error_messages"]:

                    state[
                        "symptoms"
                    ]["error_messages"].append(
                        value
                    )

            elif field in state[
                "symptoms"
            ]:

                state[
                    "symptoms"
                ][field] = value


        # -------------------------------------------------
        # Recent Changes
        # -------------------------------------------------

        elif category == "recent_changes":

            if value not in state[
                "recent_changes"
            ]:

                state[
                    "recent_changes"
                ].append(
                    value
                )


        # -------------------------------------------------
        # Tests
        # -------------------------------------------------

        elif category == "tests_performed":

            if value not in state[
                "tests_performed"
            ]:

                state[
                    "tests_performed"
                ].append(
                    value
                )


    # -----------------------------------------------------
    # STORE USER MESSAGE
    # -----------------------------------------------------

    conversation[
        "messages"
    ].append(

        {
            "role": "user",
            "content": request.message
        }

    )


    # -----------------------------------------------------
    # DIAGNOSTIC SUMMARY
    # -----------------------------------------------------

    diagnostic_summary = get_diagnostic_summary(
        state
    )


    # -----------------------------------------------------
    # DIAGNOSTIC CONTEXT
    # -----------------------------------------------------

    diagnostic_context = f"""

CURRENT DIAGNOSTIC STATE

DIAGNOSTIC STAGE:
{diagnostic_summary["stage"]}

STAGE:
{diagnostic_summary["stage_index"] + 1}
of
{diagnostic_summary["total_stages"]}


HARDWARE:

{diagnostic_summary["hardware"]}


FIRMWARE:

{diagnostic_summary["firmware"]}


SYMPTOMS:

{diagnostic_summary["symptoms"]}


RECENT CHANGES:

{diagnostic_summary["recent_changes"]}


TESTS PERFORMED:

{diagnostic_summary["tests_performed"]}


CONFIRMED EVIDENCE:

{diagnostic_summary["confirmed_evidence"]}


POSSIBLE CAUSES:

{diagnostic_summary["possible_causes"]}


ELIMINATED CAUSES:

{diagnostic_summary["eliminated_causes"]}


MISSING INFORMATION:

{diagnostic_summary["missing_information"]}


DIAGNOSTIC RULES:

Do not skip directly to a diagnosis.

Use the current diagnostic stage.

Do not treat a motherboard debug LED as proof that the
associated component has failed.

Distinguish confirmed evidence from possible causes.

Prefer tests that eliminate multiple possible causes.

Do not recommend replacing a component unless the evidence
supports that recommendation.

When recommending a diagnostic test, explain:

1. What the user should do.
2. What result to observe.
3. What the result means.
4. What should be tested next.

Do not ask for information that is already known.

If critical information is missing, ask for it.

Focus on hardware and firmware.

Do not diagnose Windows, applications, drivers, malware,
or other software problems.

Do not recommend dangerous electrical procedures.
"""


    # -----------------------------------------------------
    # BUILD MODEL MESSAGES
    # -----------------------------------------------------

    messages_for_model = (
        conversation["messages"].copy()
    )


    messages_for_model.insert(

        1,

        {
            "role": "system",
            "content": diagnostic_context
        }

    )


    # -----------------------------------------------------
    # LLAMA REQUEST
    # -----------------------------------------------------

    payload = {

        "messages": messages_for_model,

        "temperature": 0.2,

        "max_tokens": 512
    }


    try:

        response = requests.post(

            LLAMA_SERVER_URL,

            json=payload,

            timeout=120
        )

        response.raise_for_status()

    except requests.exceptions.RequestException as error:

        return {

            "error": "Unable to communicate with llama.cpp.",

            "details": str(error),

            "conversation_id":
                request.conversation_id
        }


    data = response.json()


    # -----------------------------------------------------
    # MODEL RESPONSE
    # -----------------------------------------------------

    try:

        assistant_message = (
            data[
                "choices"
            ][0][
                "message"
            ][
                "content"
            ]
        )

    except (
        KeyError,
        IndexError,
        TypeError
    ):

        return {

            "error": "Unexpected response from llama.cpp.",

            "raw_response": data
        }


    # -----------------------------------------------------
    # STORE ASSISTANT RESPONSE
    # -----------------------------------------------------

    conversation[
        "messages"
    ].append(

        {
            "role": "assistant",

            "content": assistant_message
        }

    )


    # -----------------------------------------------------
    # RETURN
    # -----------------------------------------------------

    return {

        "response": assistant_message,

        "conversation_id":
            request.conversation_id,

        "diagnostic_state":
            state,

        "diagnostic_summary":
            diagnostic_summary
    }