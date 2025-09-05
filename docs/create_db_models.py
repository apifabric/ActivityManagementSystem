# using resolved_model self.resolved_model FIXME
# created from response, to create create_db_models.sqlite, with test data
#    that is used to create project
# should run without error in manager 
#    if not, check for decimal, indent, or import issues

import decimal
import logging
import sqlalchemy
from sqlalchemy.sql import func 
from decimal import Decimal
from logic_bank.logic_bank import Rule
from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey, Date, DateTime, Numeric, Boolean, Text, DECIMAL
from sqlalchemy.types import *
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm import relationship
from sqlalchemy.orm import Mapped
from datetime import date   
from datetime import datetime
from typing import List


logging.getLogger('sqlalchemy.engine.Engine').disabled = True  # remove for additional logging

Base = declarative_base()  # from system/genai/create_db_models_inserts/create_db_models_prefix.py


from sqlalchemy.dialects.sqlite import *

class ActivityType(Base):
    """description: Describes different types of activities."""
    __tablename__ = 'activity_type'
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=True)

class ActivityLog(Base):
    """description: Logs the activities performed."""
    __tablename__ = 'activity_log'
    id = Column(Integer, primary_key=True, autoincrement=True)
    activity_type_id = Column(Integer, ForeignKey('activity_type.id',
        ondelete='CASCADE'), nullable=True)
    timestamp = Column(DateTime, nullable=True)
    details = Column(String, nullable=True)


# end of model classes


try:
    
    
    # ALS/GenAI: Create an SQLite database
    import os
    mgr_db_loc = True
    if mgr_db_loc:
        print(f'creating in manager: sqlite:///system/genai/temp/create_db_models.sqlite')
        engine = create_engine('sqlite:///system/genai/temp/create_db_models.sqlite')
    else:
        current_file_path = os.path.dirname(__file__)
        print(f'creating at current_file_path: {current_file_path}')
        engine = create_engine(f'sqlite:///{current_file_path}/create_db_models.sqlite')
    Base.metadata.create_all(engine)
    
    
    Session = sessionmaker(bind=engine)
    session = Session()
    
    # ALS/GenAI: Prepare for sample data
    
    
    session.commit()
    activity_type1 = ActivityType(id=1, name="Login")
    activity_type2 = ActivityType(id=2, name="Logout")
    activity_type3 = ActivityType(id=3, name="File Upload")
    activity_type4 = ActivityType(id=4, name="File Download")
    activity_log1 = ActivityLog(id=1, activity_type_id=1, timestamp=datetime(2023, 1, 1, 12, 0), details="User logged in")
    activity_log2 = ActivityLog(id=2, activity_type_id=2, timestamp=datetime(2023, 1, 2, 8, 30), details="User logged out")
    activity_log3 = ActivityLog(id=3, activity_type_id=3, timestamp=datetime(2023, 1, 3, 14, 15), details="File uploaded: report.pdf")
    activity_log4 = ActivityLog(id=4, activity_type_id=4, timestamp=datetime(2023, 1, 4, 9, 45), details="File downloaded: data.csv")
    
    
    
    session.add_all([activity_type1, activity_type2, activity_type3, activity_type4, activity_log1, activity_log2, activity_log3, activity_log4])
    session.commit()
    # end of test data
    
    
except Exception as exc:
    print(f'Test Data Error: {exc}')
