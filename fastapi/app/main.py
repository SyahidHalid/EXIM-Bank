from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello Syahid"}

@app.get("/customers")
def get_customers():

    customers = [
        {"id": 1, "name": "Maybank"},
        {"id": 2, "name": "CIMB"},
        {"id": 3, "name": "Public Bank"}
    ]

    return customers

@app.get("/portfolio")
def get_portfolio():
    return {
            "total_accounts": 1500,
            "total_exposure": 50000000,
            "impaired_accounts": 25
            }

# get_customers()

#  cd "D:\00. Git Repository\EXIM-Bank\fastapi"  
# uvicorn app.main:app --reload
# http://127.0.0.1:8000/docs
# http://127.0.0.1:8000/customers


# uvicorn main:app --host 0.0.0.0 --port 8000
# http://10.32.1.51:8000/customers

# from web opens  http://192.168.1.100:8000/customers
# from python as per below

# import requests
# url = "http://192.168.1.100:8000/customers"
# response = requests.get(url, timeout=10)
# print(response.json())