# Bosnian GPT

The goal is a conversational assistant that understands everyday Bosnian and helps people explore the history, culture and laws of Bosnia and Herzegovina.

**v0.0** records the first end-to-end LoRA practice run on [Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507). The training pipeline works. Both the original and adapted models missed all five prompts in our [initial comparison](results/v0.0/README.md). Treat factual answers as unverified.

## Start in JupyterLab

1. Open [Bosnian-L40S-v2.ipynb](bosnian-starter/Bosnian-L40S-v2.ipynb) inside the `bosnian-starter` folder. Keep the three CSVs beside the notebook.
2. Use a single NVIDIA GPU. The practice run used an L40S, PyTorch 2.7.1+cu128, Transformers 4.57.6, PEFT 0.18.0, Accelerate 1.12.0, bitsandbytes 0.49.1 and Jinja2 3.1.6. Allow at least 12 GB of disk space for the initial model download and outputs.
3. Choose a mode in the first cell. Restart the kernel and run all cells after changing modes. The default check does not download weights.

| Mode | Result |
| --- | --- |
| `check` | Checks the GPU and CSVs and writes `bosnian_data_check.txt`. All 17 starter entries are drafts, so the initial check reports no export. |
| `demo` | Generates answers with the base model. |
| `practice` | Trains on four built-in examples for one optimizer step. Saves an adapter under `bosnian_runs/practice_*/`. Works without approved CSVs. |
| `train` | Starts from the base model and uses eligible CSV examples. Requires at least one training and one development example. |
| `load` | Loads an existing adapter. Set `ADAPTER` to its extracted directory and match the original base model and precision settings. |

Follow the [dataset guide](bosnian-starter/README.md) for review, permissions and the standalone Python exporter. Keep related prompts in one split. The optional final blind comparison uses a separate test set.

## Other files

- [Colab notebook](notebooks/Bosnian-QLoRA.ipynb) runs 4-bit QLoRA with prepared JSONL files.
- [Earlier Jupyter notebooks](notebooks/archive/) preserve previous iterations. Use the v2 notebook above for new runs.
- [Practice metrics](results/v0.0/metrics.json) and [comparison output](results/v0.0/comparison.txt) record the first experiment.

Model weights, adapter binaries, local training runs and generated exports stay outside Git. Clear notebook outputs before committing future runs.
