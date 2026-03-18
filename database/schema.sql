from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime

# =======================
# AUTH
# =======================

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


# =======================
# USER
# =======================

class UserBase(BaseModel):
    name: str
    email: EmailStr
    role: str = "viewer"

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


# =======================
# PROJECT
# =======================

class ProjectBase(BaseModel):
    name: str
    description: Optional[str] = None

class ProjectCreate(ProjectBase):
    pass

class ProjectResponse(ProjectBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


# =======================
# PLOT
# =======================

class PlotBase(BaseModel):
    plot_name: str
    area_acres: Optional[float] = None
    crop_type: Optional[str] = None

class PlotCreate(PlotBase):
    project_id: int

class PlotResponse(PlotBase):
    id: int
    project_id: int
    created_at: datetime

    class Config:
        from_attributes = True


# =======================
# IMAGE
# =======================

class ImageCreate(BaseModel):
    plot_id: int

class ImageResponse(BaseModel):
    id: int
    plot_id: int
    file_path: str
    uploaded_at: datetime

    class Config:
        from_attributes = True


# =======================
# ANALYSIS RESULT (YOLO)
# =======================

class AnalysisResultCreate(BaseModel):
    image_id: int
    tree_count: int
    biomass_per_tree: float
    confidence_score: Optional[float] = None

class AnalysisResultResponse(BaseModel):
    id: int
    image_id: int
    tree_count: int
    biomass_per_tree: float
    total_biomass: float
    co2_estimated: float
    confidence_score: Optional[float]
    analyzed_at: datetime

    class Config:
        from_attributes = True


# =======================
# REPORT
# =======================

class ReportCreate(BaseModel):
    project_id: int

class ReportResponse(BaseModel):
    id: int
    project_id: int
    report_path: str
    generated_at: datetime

    class Config:
        from_attributes = True
