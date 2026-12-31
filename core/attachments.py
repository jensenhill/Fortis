import os
from pathlib import Path

from core import vectorstore
from core.config import Settings

UPLOAD_DIRECTORY = upload_dir = Path(Settings.upload_dir).resolve()


def get_latest_uploaded_file(engagement_id: str) -> Path | None:
    """
    Retrieves the latest file attachment under the current engagement, returning the filepath.
    If a file has not been uploaded for the engagement, None is returned.
    """

    result = vectorstore.get_latest_uploaded_file_metadata(engagement_id)

    if not result["metadatas"]:
        return None

    files = {}

    for metadata in result["metadatas"]:
        disk_filename = metadata.get("disk_filename")
        uploaded_at = metadata.get("uploaded_at")

        if not disk_filename or not uploaded_at:
            continue

        files[disk_filename] = uploaded_at

    if not files:
        return None

    latest_filename = max(files, key=files.get)
    filepath = Path(UPLOAD_DIRECTORY / latest_filename).resolve()

    if not os.path.isfile(filepath):
        raise FileNotFoundError(
            f"The uploaded file {latest_filename} does not exist at {filepath}."
        )

    return filepath
