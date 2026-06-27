from datetime import datetime

def upload_document_path(instance,filename):
    today=datetime.now()
    return (
        f"uploads/"
        f"{today.year}/"
        f"{today.month:02d}/"
        f"{filename}"
    )