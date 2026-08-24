import os
import torch

from datasets import load_dataset

from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM,
    BitsAndBytesConfig,
)

from peft import (
    LoraConfig,
    PeftModel,
    prepare_model_for_kbit_training,
)

from trl import (
    SFTTrainer,
    SFTConfig,
)


# =========================================================
# CONFIGURATION
# =========================================================

BASE_MODEL = "models/base/Qwen3-14B"

TRAIN_DATA = (
    "training_data/processed/train_fast.jsonl"
)

CHECKPOINT = (
    "models/trained/computer-diagnostic-qwen3/checkpoint-500"
)

OUTPUT_DIR = (
    "models/trained/computer-diagnostic-qwen3-full"
)

MAX_SEQUENCE_LENGTH = 1024


# =========================================================
# GPU INFORMATION
# =========================================================

print()
print("=" * 60)
print("GPU INFORMATION")
print("=" * 60)

print(
    "CUDA available:",
    torch.cuda.is_available()
)

if torch.cuda.is_available():

    print(
        "GPU:",
        torch.cuda.get_device_name(0)
    )

    print(
        "VRAM:",
        round(
            torch.cuda.get_device_properties(0).total_memory
            / 1024**3,
            2
        ),
        "GB"
    )


# =========================================================
# DATASET
# =========================================================

print()
print("=" * 60)
print("LOADING DATASET")
print("=" * 60)

dataset = load_dataset(
    "json",
    data_files=TRAIN_DATA,
    split="train"
)

print(
    "Training examples:",
    len(dataset)
)


# =========================================================
# TOKENIZER
# =========================================================

print()
print("Loading tokenizer...")

tokenizer = AutoTokenizer.from_pretrained(
    BASE_MODEL,
    trust_remote_code=True
)

if tokenizer.pad_token is None:
    tokenizer.pad_token = tokenizer.eos_token


# =========================================================
# QUANTIZATION
# =========================================================

print()
print("Configuring 4-bit QLoRA...")


bnb_config = BitsAndBytesConfig(

    load_in_4bit=True,

    bnb_4bit_quant_type="nf4",

    bnb_4bit_compute_dtype=torch.bfloat16,

    bnb_4bit_use_double_quant=True
)


# =========================================================
# BASE MODEL
# =========================================================

print()
print("=" * 60)
print("LOADING BASE MODEL")
print("=" * 60)

model = AutoModelForCausalLM.from_pretrained(

    BASE_MODEL,

    quantization_config=bnb_config,

    device_map="auto",

    dtype=torch.bfloat16,

    trust_remote_code=True
)

model.config.use_cache = False


# =========================================================
# PREPARE FOR QLORA
# =========================================================

print()
print("Preparing model for QLoRA...")

model = prepare_model_for_kbit_training(
    model
)


# =========================================================
# LOAD EXISTING ADAPTER
# =========================================================

print()
print("=" * 60)
print("LOADING CHECKPOINT")
print("=" * 60)

print(
    "Checkpoint:",
    CHECKPOINT
)


model = PeftModel.from_pretrained(

    model,

    CHECKPOINT,

    is_trainable=True
)


print(
    "Existing LoRA adapter loaded."
)


# =========================================================
# TRAINING CONFIGURATION
# =========================================================

print()
print("Configuring training...")


training_args = SFTConfig(

    output_dir=OUTPUT_DIR,

    num_train_epochs=1,

    per_device_train_batch_size=1,

    gradient_accumulation_steps=4,

    learning_rate=1e-4,

    logging_steps=10,

    save_steps=250,

    save_total_limit=3,

    bf16=True,

    fp16=False,

    gradient_checkpointing=True,

    optim="paged_adamw_8bit",

    lr_scheduler_type="cosine",

    weight_decay=0.01,

    report_to="none",

    remove_unused_columns=False,

    dataloader_num_workers=0,

    gradient_checkpointing_kwargs={
        "use_reentrant": False
    },

    max_length=MAX_SEQUENCE_LENGTH
)


# =========================================================
# TRAINER
# =========================================================

print()
print("Creating trainer...")


trainer = SFTTrainer(

    model=model,

    args=training_args,

    train_dataset=dataset,

    processing_class=tokenizer
)


# =========================================================
# TRAIN
# =========================================================

print()
print("=" * 60)
print("RESUMING TRAINING FROM CHECKPOINT")
print("=" * 60)
print()


trainer.train()


# =========================================================
# SAVE
# =========================================================

print()
print("=" * 60)
print("SAVING FINAL ADAPTER")
print("=" * 60)


trainer.save_model(
    OUTPUT_DIR
)

tokenizer.save_pretrained(
    OUTPUT_DIR
)


print()
print("=" * 60)
print("TRAINING COMPLETE")
print("=" * 60)

print(
    "Final adapter:",
    OUTPUT_DIR
)