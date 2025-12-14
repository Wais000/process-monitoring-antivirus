import hashlib

def sha256_file(path, chunk_size=8192):
    """
    Compute SHA256 hash of a file
    """
    h = hashlib.sha256()
    try:
        with open(path, "rb") as f:
            for chunk in iter(lambda: f.read(chunk_size), b""):
                h.update(chunk)
    except Exception:
        return None
    return h.hexdigest()
