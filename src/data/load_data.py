import os
import tempfile
from urllib.parse import urlparse

from langchain_community.document_loaders import (
    CSVLoader,
    PyPDFLoader,
    TextLoader
)

from google.cloud import storage


# =========================
# 🔹 FILE TYPE LOADER
# =========================

def _load_file(file_path):
    if file_path.endswith(".csv"):
        return CSVLoader(file_path=file_path).load()
    elif file_path.endswith(".pdf"):
        return PyPDFLoader(file_path).load()
    elif file_path.endswith(".txt"):
        return TextLoader(file_path).load()
    else:
        print(f"Skipping unsupported file: {file_path}")
        return []


# =========================
# 🔹 LOCAL LOADER
# =========================

def _load_local(folder_path):
    documents = []

    for file in os.listdir(folder_path):
        full_path = os.path.join(folder_path, file)

        if os.path.isfile(full_path):
            documents.extend(_load_file(full_path))

    return documents


# =========================
# 🔹 GCS LOADER
# =========================

def _load_gcs(gcs_path):
    documents = []

    parsed = urlparse(gcs_path)
    bucket_name = parsed.netloc
    prefix = parsed.path.lstrip("/")

    client = storage.Client()
    bucket = client.bucket(bucket_name)

    blobs = bucket.list_blobs(prefix=prefix)

    for blob in blobs:
        if blob.name.endswith("/"):
            continue

        with tempfile.NamedTemporaryFile(delete=False) as tmp:
            blob.download_to_filename(tmp.name)
            documents.extend(_load_file(tmp.name))

    return documents



def load_documents(data_folder):
    """
    Universal loader for local + GCS + multiple formats
    """

    if data_folder.startswith("gs://"):
        return _load_gcs(data_folder)
    else:
        return _load_local(data_folder)