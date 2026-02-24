from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

URL_DATABASE = 'mysql+pymysql://root:IhVbkPvRTjfmpbqMfzuVXxXZuyOjfBXj@yamabiko.proxy.rlwy.net:10318/ehospital'
#mysql+pymysql://root:IhVbkPvRTjfmpbqMfzuVXxXZuyOjfBXj@yamabiko.proxy.rlwy.net:10318/ehospital

#mysql+pymysql://admin:ehospital_project1@ehospital.cbwe4syagu2z.us-east-2.rds.amazonaws.com:3306/ehospital
engine = create_engine(URL_DATABASE)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)