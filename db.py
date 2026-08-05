from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base,sessionmaker




DATABASE_URL= "mysql+pymysql://3Fx2iuXnoWDBKrM.root:yFrUnCKD6ca1WujJ@gateway01.ap-southeast-1.prod.aws.tidbcloud.com:4000/test?ssl_ca=<CA_PATH>&ssl_verify_cert=true&ssl_verify_identity=true"

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    connect_args={
        "ssl": {
            "ssl":True
        }
    }
)

SessionLocal=sessionmaker(bind=engine) ## this is a factory, which give me a databse when it's required ,
Base=declarative_base()