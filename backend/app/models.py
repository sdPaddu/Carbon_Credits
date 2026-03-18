from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

# =======================
# USER
# =======================
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(20), default="viewer")
    created_at = Column(DateTime, default=datetime.utcnow)

# =======================
# PROJECT
# =======================
class Project(Base):
    __tablename__ = "projects"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(150), nullable=False)
    description = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    plots = relationship("Plot", back_populates="project", cascade="all, delete")

# =======================
# PLOT
# =======================
class Plot(Base):
    __tablename__ = "plots"
    id = Column(Integer, primary_key=True, index=True,autoincrement=True)
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False)
    plot_name = Column(String(100), nullable=False)
    area_acres = Column(Float, nullable=True)
    crop_type = Column(String(50), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    project = relationship("Project", back_populates="plots")
    images = relationship("Image", back_populates="plot", cascade="all, delete")

# =======================
# IMAGE
# =======================
class Image(Base):
    __tablename__ = "images"
    id = Column(Integer, primary_key=True, index=True)
    plot_id = Column(Integer, ForeignKey("plots.id"), nullable=False)
    file_path = Column(String(255), nullable=False)
    uploaded_at = Column(DateTime, default=datetime.utcnow)

    plot = relationship("Plot", back_populates="images")
    analysis_result = relationship(
        "AnalysisResult", back_populates="image", uselist=False, cascade="all, delete"
    )

# =======================
# ANALYSIS RESULT (YOLO)
# =======================
class AnalysisResult(Base):
    __tablename__ = "analysis_results"
    id = Column(Integer, primary_key=True, index=True)
    image_id = Column(Integer, ForeignKey("images.id"), nullable=False)

    tree_count = Column(Integer, nullable=False)
    biomass_per_tree = Column(Float, nullable=False)
    total_biomass = Column(Float, nullable=False)
    co2_estimated = Column(Float, nullable=False)
    confidence_score = Column(Float, nullable=True)
    analyzed_at = Column(DateTime, default=datetime.utcnow)

    image = relationship("Image", back_populates="analysis_result")

# =======================
# REPORT
# =======================
class Report(Base):
    __tablename__ = "reports"
    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False)
    report_path = Column(String(255), nullable=False)
    generated_at = Column(DateTime, default=datetime.utcnow)
