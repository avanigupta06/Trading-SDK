# 📘 Trading SDK – Bajaj Broking (Simulation)

## 📌 Project Overview

This project is a simplified trading backend and wrapper SDK that simulates core functionalities of an online stock broking platform such as **Bajaj Broking**.

The system is built using **FastAPI** and supports:

- Viewing tradable financial instruments  
- Placing **BUY / SELL** orders  
- Checking order status  
- Viewing executed trades  
- Fetching portfolio holdings  

All data is stored using **in-memory storage** for simplicity.

---

## 🛠️ Tech Stack

- **Language:** Python 3  
- **Framework:** FastAPI  
- **API Format:** REST (JSON)  
- **Storage:** In-memory (Python data structures)   
- **Documentation:** Swagger (auto-generated)  

---

## 📂 Project Structure

```text
trading-sdk/
│
├── app/
│ ├── main.py
│ ├── models/
│ ├── routes/
│ ├── services/
│ ├── storage/
│ └── utils/
│
├── sdk/
│ └── trading_sdk.py
│
├── requirements.txt
└── README.md

```

---

## Setup & Run Instructions

### 1️⃣ Clone the Repository

```bash
git clone <your-github-repo-link>
cd trading-sdk
```

### 2️⃣ Create Virtual Environment (Recommended)
```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate    # macOS/Linux
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Run the Server
```bash
uvicorn app.main:app --reload
```


The server will start at:

http://localhost:8000

---

## API Documentation (Swagger)

FastAPI provides built-in Swagger UI.

Open in browser:

http://localhost:8000/docs

## API Endpoints
### 1️⃣ Get Instruments
```bash
GET /api/v1/instruments
```

### 2️⃣ Place Buy / Sell Order
```bash
POST /api/v1/orders
```


Request Body
```bash
{
  "symbol": "RELIANCE",
  "side": "BUY",
  "orderType": "MARKET",
  "quantity": 5
}
```

### 3️⃣ Check Order Status
```bash
GET /api/v1/orders/{orderId}
```

### 4️⃣ View Executed Trades
```bash
GET /api/v1/trades
```

### 5️⃣ Fetch Portfolio Holdings
```bash
GET /api/v1/portfolio
```

---
## Assumptions

- Authentication is mocked (single hardcoded user)
- Orders are executed immediately (simulation)
- No real stock exchange integration
- Data is stored in memory and resets on server restart

---

## Trading Concepts Used

- Order lifecycle (**NEW → EXECUTED**)
- Market and Limit orders
- Trade creation on execution
- Portfolio update after each trade

---

## Future Improvements

- Persistent database (SQLite / PostgreSQL)
- Multi-user authentication
- Order cancellation
- Real-time price simulation
- Unit tests and CI pipeline
- Docker support

---