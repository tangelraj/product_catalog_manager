class Config:
    SECRET_KEY = "dev-secret-key-change-me"  # change in production
    # MySQL connection: mysql+pymysql://username:password@host:port/dbname
    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:987654321@127.0.0.1:3306/product_catalog"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
