# Đường ống ETL tự động cho dữ liệu bán hàng CSV

## Tổng quan dự án

Dự án minh họa quy trình ETL để hợp nhất các báo cáo bán hàng CSV theo tháng, làm sạch và chuyển đổi dữ liệu bằng Pandas, sau đó nạp kết quả vào PostgreSQL.


## Kiến trúc ETL

`Các file CSV theo tháng (data/raw/)` -> `Chuyển đổi (Pandas)` -> `cleaned_sales_combined.csv` -> `Nạp dữ liệu (SQLAlchemy / PostgreSQL)`

1. **Extract (Trích xuất):** Đọc các file CSV bán hàng theo tháng từ máy tính.
2. **Transform (Chuyển đổi):** Loại bỏ dòng trống hoàn toàn và dòng tiêu đề lặp; chuyển đổi cột ngày, số lượng và đơn giá; nhóm dữ liệu theo mã đơn hàng, ghép tên sản phẩm và tạo cột `Total_amount`.
3. **Load (Nạp dữ liệu):** Ghi nối dữ liệu đã xử lý vào bảng PostgreSQL `sales_data` theo từng lô 1.000 dòng.



## Công cụ và thư viện

- **Ngôn ngữ:** Python
- **Xử lý dữ liệu:** Pandas
- **Cơ sở dữ liệu:** PostgreSQL
- **Kết nối cơ sở dữ liệu:** SQLAlchemy, `psycopg2-binary`
- **Cấu hình môi trường:** `python-dotenv`

Phiên bản thư viện được ghim trong [`requirements.txt`](requirements.txt).

## Cấu trúc dự án

```text
.
├── data/
│   ├── raw/                         # Các file CSV nguồn theo tháng
│   └── processed/                  # File cleaned_sales_combined.csv sau xử lý
├── .env.example                    # Mẫu cấu hình PostgreSQL
├── .gitignore
├── README.md
├── requirements.txt
├── schema_sales.sql                # Tạo bảng sales_data trong PostgreSQL
├── etl_process.py                  # Làm sạch, chuyển đổi và hợp nhất CSV
└── load_to_sql.py                  # Nạp CSV đã xử lý theo lô
```
## Bắt đầu sử dụng

### 1. Cài đặt thư viện

Sau khi cài Python, mở terminal tại thư mục dự án và cài các thư viện cần thiết:

```bash
python -m pip install -r requirements.txt
```

### 2. Cấu hình PostgreSQL

Tạo cơ sở dữ liệu PostgreSQL (ví dụ dùng tên `sales_db`). Sau đó thực thi file `schema_sales.sql` trong PostgreSQL để tạo bảng `sales_data`.

Sao chép `.env.example` thành `.env`:

```powershell
Copy-Item .env.example .env
```

Điền `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT` và `DB_NAME` trong `.env`. Không đưa file `.env` hoặc thông tin đăng nhập lên GitHub.

### 3. Chuẩn bị và chạy pipeline

Tạo thư mục `data` cùng các thư mục con `raw` và `processed` từ thư mục gốc dự án:

```powershell
New-Item -ItemType Directory -Force -Path data\raw, data\processed
```

Tải hai file dữ liệu mẫu vào `data/raw/`:

- [Sales_April_2019.csv](https://raw.githubusercontent.com/chrisokoth/Sales_Data/master/Sales_April_2019.csv)
- [Sales_May_2019.csv](https://raw.githubusercontent.com/chrisokoth/Sales_Data/master/Sales_May_2019.csv)

Sau đó chạy pipeline:

```bash
python etl_process.py
python load_to_sql.py
```
File sau xử lý được lưu tại `data/processed/cleaned_sales_combined.csv`.
