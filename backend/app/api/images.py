from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from sqlalchemy.orm import Session
import shutil, os
from datetime import datetime
import uuid

from app.database import get_db
from app import models, schemas

router = APIRouter(prefix="/images", tags=["Images"])

# Make sure uploads folder exists
UPLOAD_DIR = os.path.join(os.getcwd(), "Uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/", response_model=schemas.ImageResponse)
async def upload_image(
    plot_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File must be an image")
    
    # Generate unique filename
    file_ext = os.path.splitext(file.filename)[1]
    filename = f"{uuid.uuid4().hex}{file_ext}"
    file_path = os.path.join(UPLOAD_DIR, filename)

    try:
        # Save file
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Save record in DB
        image = models.Image(
            plot_id=plot_id,
            file_path=file_path
        )
        db.add(image)
        db.commit()
        db.refresh(image)

        return image

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
