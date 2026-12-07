from pathlib import Path
import pandas as pd
import logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)

data_dir = Path("data")
raw_data_dir = data_dir / "raw"

def clean_and_transform(df):

    # Loại bỏ các dòng trống trong file
    df = df.dropna(how="all")

    # Lọa bỏ các dòng có giá trị cùng tên cột
    df = df[~df.eq(df.columns).all(axis=1)].reset_index(drop=True)

    # Chuyển đổi các cột sang đúng định dạng
    df["Order Date"] = pd.to_datetime(
        df["Order Date"], format="%m/%d/%y %H:%M"
    ).dt.strftime("%Y-%m-%dT%H:%M:%SZ")
    df["Quantity Ordered"] = pd.to_numeric(df["Quantity Ordered"],errors="coerce")
    df["Price Each"] = pd.to_numeric(df["Price Each"],errors="coerce")

    # Gộp các dòng order_id trùng lặp lại với nhau
    df = df.groupby("Order ID", as_index= False).agg(
        Product =("Product", ", ".join),
        Quantity_Ordered =  ("Quantity Ordered", "sum"),
        Price_Each = ("Price Each", "sum"),
        Order_Date = ("Order Date", "first"),
        Purchase_Address = ("Purchase Address", "first")
    ).rename(columns = {"Order ID":"Order_id"})
   
    # Tạo thêm các cột mới
    df["Total_amount"] = df["Quantity_Ordered"] * df["Price_Each"]

    return df
    
def run_pipeline():
    logging.info("Bắt đầu quá trình clean & transform...")
    clean_data = []

    # Đọc các file và thực hiện quá trình làm sạch
    for file in raw_data_dir.glob("*.csv"):
        try:
            logging.info(f"Đang đọc file: {file.name}")
            df = pd.read_csv(file)
            
            logging.info(f"Đang làm sạch và chuyển đổi dữ liệu file: {file.name}")
            clean_df = clean_and_transform(df)
            clean_data.append(clean_df)

        except pd.errors.EmptyDataError:
            logging.warning(f"File {file.name} bị rỗng, bỏ qua.")
        except Exception as e:
            logging.exception(f"Lỗi không xác định khi xử lý file {file.name}: {e}")

    # Gộp toàn bộ dữ liệu lại thành một dataframe duy nhất
    final_df = pd.concat(clean_data, ignore_index=True)

    # Lưu file kết quả làm sạch vào thư mục data/processed
    output_path = data_dir / "processed" / "cleaned_sales_combined.csv"
    final_df.to_csv(output_path, index=False)
    logging.info("Ghi dữ liệu thành công")


run_pipeline()
