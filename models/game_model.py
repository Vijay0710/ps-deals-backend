from sqlalchemy import Column, String, Integer
from database import Base

class Game(Base):
    __tablename__ = "all_games"

    id = Column(String, primary_key=True)
    name = Column(String)
    base_price = Column(String, nullable=True)
    discounted_price = Column(String, nullable=True)
    discount = Column(String, nullable=True)
    image_url = Column(String, nullable=True)