import re


def extract_diagnostic_information(message: str):

    updates = []

    text = message.lower()


    # =====================================================
    # CPU
    # =====================================================

    cpu_patterns = [

        r"(Ryzen\s+[3579]\s+\d{4,5}[A-Za-z0-9\-]*)",

        r"(Ryzen\s+\d+\s+\d{4,5}[A-Za-z0-9\-]*)",

        r"(Core\s+i[3579]\s*[-]?\s*\d{4,5}[A-Za-z0-9\-]*)",

        r"(i[3579][-]\d{4,5}[A-Za-z0-9\-]*)"
    ]

    for pattern in cpu_patterns:

        match = re.search(
            pattern,
            message,
            re.IGNORECASE
        )

        if match:

            updates.append({
                "category": "hardware",
                "field": "cpu",
                "value": match.group(1)
            })

            break


    # =====================================================
    # GPU
    # =====================================================

    gpu_patterns = [

        r"(NVIDIA\s+GeForce\s+RTX\s+\d{3,4})",

        r"(GeForce\s+RTX\s+\d{3,4})",

        r"(RTX\s+\d{3,4})",

        r"(NVIDIA\s+GeForce\s+GTX\s+\d{3,4})",

        r"(GTX\s+\d{3,4})",

        r"(AMD\s+Radeon\s+RX\s+\d{3,4})",

        r"(Radeon\s+RX\s+\d{3,4})",

        r"(RX\s+\d{3,4})"
    ]

    for pattern in gpu_patterns:

        match = re.search(
            pattern,
            message,
            re.IGNORECASE
        )

        if match:

            updates.append({
                "category": "hardware",
                "field": "gpu",
                "value": match.group(1)
            })

            break


    # =====================================================
    # RAM
    # =====================================================

    ram_patterns = [

        r"(\d+\s*GB\s*DDR[345])",

        r"(\d+\s*GB\s+of\s+DDR[345])",

        r"(\d+\s*GB\s+RAM)",

        r"(\d+\s*GB\s+memory)"
    ]

    for pattern in ram_patterns:

        match = re.search(
            pattern,
            message,
            re.IGNORECASE
        )

        if match:

            updates.append({
                "category": "hardware",
                "field": "ram",
                "value": match.group(1)
            })

            break


    # =====================================================
    # MOTHERBOARD
    # =====================================================

    motherboard_patterns = [

        r"(X870E)",

        r"(X870)",

        r"(B850)",

        r"(B650E)",

        r"(B650)",

        r"(Z890)",

        r"(Z790)",

        r"(Z690)"
    ]

    for pattern in motherboard_patterns:

        match = re.search(
            pattern,
            message,
            re.IGNORECASE
        )

        if match:

            updates.append({
                "category": "hardware",
                "field": "motherboard",
                "value": match.group(1)
            })

            break


    # =====================================================
    # BIOS VERSION
    # =====================================================

    bios_patterns = [

        r"(BIOS\s+(?:version\s+)?[A-Z]?\d+[A-Za-z0-9]*)",

        r"(BIOS\s+F\d+[A-Za-z0-9]*)",

        r"(F\d+[A-Za-z0-9]*)\s+BIOS"
    ]

    for pattern in bios_patterns:

        match = re.search(
            pattern,
            message,
            re.IGNORECASE
        )

        if match:

            updates.append({
                "category": "firmware",
                "field": "bios_version",
                "value": match.group(1)
            })

            break


    # =====================================================
    # NO DISPLAY
    # =====================================================

    no_display_phrases = [

        "no display",

        "no signal",

        "black screen",

        "nothing on the screen",

        "nothing appears on the screen",

        "monitor stays black",

        "screen stays black",

        "display is black",

        "display remains black",

        "monitor has no signal"
    ]

    if any(
        phrase in text
        for phrase in no_display_phrases
    ):

        updates.append({
            "category": "symptoms",
            "field": "display",
            "value": "No display"
        })


    # =====================================================
    # POWER
    # =====================================================

    power_on_phrases = [

        "pc turns on",

        "computer turns on",

        "pc powers on",

        "computer powers on",

        "system powers on",

        "fans spin",

        "fans are spinning",

        "fans start spinning"
    ]

    if any(
        phrase in text
        for phrase in power_on_phrases
    ):

        updates.append({
            "category": "symptoms",
            "field": "power",
            "value": "PC powers on"
        })


    # =====================================================
    # POST
    # =====================================================

    post_failure_phrases = [

        "does not post",

        "doesn't post",

        "not posting",

        "fails post",

        "won't post",

        "cannot post",

        "can't post",

        "does not reach post",

        "doesn't reach post"
    ]

    if any(
        phrase in text
        for phrase in post_failure_phrases
    ):

        updates.append({
            "category": "symptoms",
            "field": "post",
            "value": "POST failure"
        })


    # =====================================================
    # DRAM DEBUG LED
    # =====================================================

    dram_phrases = [

        "dram led",

        "dram light",

        "memory led",

        "memory light",

        "dram debug led",

        "dram debug light"
    ]

    if any(
        phrase in text
        for phrase in dram_phrases
    ):

        updates.append({
            "category": "symptoms",
            "field": "dram_led",
            "value": "DRAM debug LED active"
        })


    # =====================================================
    # CPU DEBUG LED
    # =====================================================

    cpu_led_phrases = [

        "cpu led",

        "cpu light",

        "cpu debug led",

        "cpu debug light"
    ]

    if any(
        phrase in text
        for phrase in cpu_led_phrases
    ):

        updates.append({
            "category": "symptoms",
            "field": "cpu_led",
            "value": "CPU debug LED active"
        })


    # =====================================================
    # VGA DEBUG LED
    # =====================================================

    vga_phrases = [

        "vga led",

        "vga light",

        "vga debug led",

        "vga debug light",

        "gpu debug led",

        "gpu light"
    ]

    if any(
        phrase in text
        for phrase in vga_phrases
    ):

        updates.append({
            "category": "symptoms",
            "field": "vga_led",
            "value": "VGA debug LED active"
        })


    # =====================================================
    # BOOT DEBUG LED
    # =====================================================

    boot_phrases = [

        "boot led",

        "boot light",

        "boot debug led",

        "boot debug light"
    ]

    if any(
        phrase in text
        for phrase in boot_phrases
    ):

        updates.append({
            "category": "symptoms",
            "field": "boot_led",
            "value": "BOOT debug LED active"
        })


    # =====================================================
    # BIOS UPDATE
    # =====================================================

    bios_update_phrases = [

        "bios update",

        "updated the bios",

        "update the bios",

        "updating the bios",

        "flashed the bios",

        "flash the bios",

        "flashing the bios",

        "bios was updated"
    ]

    if any(
        phrase in text
        for phrase in bios_update_phrases
    ):

        updates.append({
            "category": "recent_changes",
            "field": "recent_change",
            "value": "BIOS update"
        })


    # =====================================================
    # RAM RESEATED
    # =====================================================

    if (
        "reseated the ram" in text
        or "reinstalled the ram" in text
        or "removed and reinstalled the ram" in text
    ):

        updates.append({
            "category": "tests_performed",
            "field": "test",
            "value": "RAM reseated"
        })


    # =====================================================
    # SINGLE DIMM TEST
    # =====================================================

    single_dimm_phrases = [

        "one stick of ram",

        "one ram stick",

        "single stick of ram",

        "single dimm",

        "one dimm",

        "one stick"
    ]

    if any(
        phrase in text
        for phrase in single_dimm_phrases
    ):

        updates.append({
            "category": "tests_performed",
            "field": "test",
            "value": "Single DIMM test"
        })


    # =====================================================
    # CMOS
    # =====================================================

    cmos_phrases = [

        "cleared cmos",

        "clear cmos",

        "reset cmos",

        "cmos reset",

        "removed the cmos battery"
    ]

    if any(
        phrase in text
        for phrase in cmos_phrases
    ):

        updates.append({
            "category": "tests_performed",
            "field": "test",
            "value": "CMOS reset"
        })


    return updates