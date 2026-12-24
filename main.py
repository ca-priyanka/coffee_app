from fastapi import FastAPI, Form, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import logging
import mysql.connector
from mysql.connector import Error

app = FastAPI()

# Configure logging format 
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger("coffee_app")

# Point to the templates folder
templates = Jinja2Templates(directory="templates")

PRICES = {
    "Latte": 4.50,
    "Cappuccino": 4.25,
    "Americano": 3.75,
    "Espresso": 3.00,
}

# Helper function to connect to MySQL
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="coffee_user",
        password="coffee_pass",
        database="coffee_shop"
    )

# User Story 1: Customer views the coffee selection page
@app.get("/", response_class=HTMLResponse)
async def select_coffee(request: Request):
    return templates.TemplateResponse(request=request, name="index.html")

# User Story 2: Customer submits order and sees confirmation
@app.post("/submit-order", response_class=HTMLResponse)
async def submit_order(
    request: Request,
    drink: str = Form(...),
    size: str = Form(...),
    milk: str = Form(...),
    sweetness: str = Form(...)
):
    logger.info(f" order received for : {drink} for {PRICES[drink]}")

    conn = None
    cursor = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        query = """
            INSERT INTO orders (drink, size, milk, sweetness, status, customer_name, quantity, price)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
"""
        values = (drink, size, milk, sweetness, "PLACED", "Timmi", 1, PRICES[drink])

        cursor.execute(query, values)
        conn.commit()  # Saves the data permanently to disk
        new_order_id = cursor.lastrowid  # Fetches the auto-incremented ID
        logger.info(f"Order #{new_order_id} saved to MySQL with status PLACED")

        return templates.TemplateResponse(
            request=request,
            name="confirmation.html",
            context={
                "drink": drink,
                "size": size,
                "milk": milk,
                "sweetness": sweetness,
                "order_id": new_order_id,
                "price": PRICES[drink]
            },
        )
    except Error as e:
        logger.error(f"Database error: {e}")
        raise HTTPException(status_code=500, detail="Failed to save order to database")

    finally:
        if cursor:
            cursor.close()
        if conn and conn.is_connected():
            conn.close()


# @app.get("/status")
# async def get_order_status():
#     return {"message": "Coffee order in progress"}
