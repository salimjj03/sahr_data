#!/usr/bin/env python3
"""

"""

from modules.base import Base, DB_base
from sqlalchemy import Column, String, Text, Integer
import json


class Api(Base, DB_base):
    """

    """

    __tablename__ = "apis"
    name = Column(String(200), unique=True, nullable=False)
    api_id = Column(Integer, unique=True, nullable=False)
