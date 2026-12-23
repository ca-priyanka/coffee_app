from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import logging

app = FastAPI()

# Configure logging format and minimum severity level
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger("coffee_app")


# Point to the templates folder
templates = Jinja2Templates(directory="templates")

# User Story 1: Customer views the coffee selection page
@app.get("/", response_class=HTMLResponse)
async def select_coffee(request: Request):
    return templates.TemplateResponse(request=request, name="index.html")

# User Story 2: Customer submits order and sees confirmation
@app.post("/submit-order")
async def submit_order(
    request: Request,
    drink: str = Form(...),
    size: str = Form(...),
    milk: str = Form(...),
    sweetness: str = Form(...)
):
    logger.info(f" order received for : {drink}")

    # write code here to insert this data in databse.. 
    return {"message" : "Order Submitted successfully!"}
    
    



# @app.get("/status")
# async def get_order_status():
#     return {"message": "Coffee order in progress"}
