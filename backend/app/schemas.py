from pydantic import BaseModel
from datetime import datetime

class ImageResponse(BaseModel):
    id: int
    plot_id: int
    file_path: str
    uploaded_at: datetime

    class Config:
        orm_mode = True  # allows returning SQLAlchemy models directly
        
# =========================
# Plot schemas (NEW)
# =========================

class PlotBase(BaseModel):
    plot_name: str
    project_id: int
    area_acres: float | None = None
    crop_type: str | None = None


class PlotCreate(PlotBase):
    pass   # plot_id entered by user

class Plot(PlotBase):
    id: int

    class Config:
        orm_mode = True
