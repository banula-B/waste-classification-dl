
from huggingface_hub import snapshot_download

dataset_path = snapshot_download(
    repo_id="mnemoraorg/256x256-litter-sort-annotated-wastes",
    repo_type="dataset",
    local_dir="dataset/raw"
)

print("Dataset downloaded successfully!")
print("Location:", dataset_path)
