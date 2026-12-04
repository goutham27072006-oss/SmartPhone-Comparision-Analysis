
from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, String, Float

Base = declarative_base()


class Smartphone(Base):
    __tablename__ = "smartphones"

    id = Column(Integer, primary_key=True, autoincrement=True)

    brand = Column(String(100), nullable=False, index=True)
    model = Column(String(150), nullable=False, index=True)

    release_year = Column(Integer)
    price_inr = Column(Integer)

    display_size_inch = Column(Float)
    display_type = Column(String(100))
    resolution = Column(String(50))
    refresh_rate_hz = Column(Integer)

    processor = Column(String(150))
    ram_gb = Column(Integer)
    storage_gb = Column(Integer)

    rear_camera = Column(String(150))
    front_camera = Column(String(100))

    battery_mah = Column(Integer)
    charging_w = Column(Integer)

    operating_system = Column(String(150))
    network = Column(String(50))
    weight_g = Column(Integer)
