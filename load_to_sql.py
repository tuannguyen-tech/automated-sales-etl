import pandas as pd
from sqlalchemy import create_engine
import os 
from dotenv import load_dotenv
import logging
from pathlib import Path
from sqlalchemy.exc import SQLAlchemyError
#1 Nạp toàn bộ biến từ file .env vào môi trường
load_dotenv()

#2 Lấy giá trị các biến
user = os.getenv("DB_USER")
password = os.getenv("DB_PASSWORD")
host  = os.getenv("DB_HOST")
port = os.getenv("DB_PORT")
db_name = os.getenv("DB_NAME")

engine = create_engine(f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{db_name}")

file_path = Path("data/processed/cleaned_sales_combined.csv")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)

processed_file = "data/processed/cleaned_sales_combined.csv"

def load_data_to_postgres():
    logging.info("Bắt đầu tiến trình nạp dữ liệu vào postgresql")

    try:
        df = pd.read_csv(file_path)
        df.columns = df.columns.str.lower()
        df.to_sql(
            name="sales_data",
            con  = engine,
            if_exists="append",
            index=False,
            chunksize=1000,
        )
        logging.info("Nạp dữ liệu thành công")
    except FileNotFoundError:
        logging.error(f"Không tìm thấy file: {file_path.name}")
    except SQLAlchemyError as e:
        logging.error(f"Lỗi khi nạp dữ liệu: {e}")


if __name__ == '__main__':
    load_data_to_postgres()
