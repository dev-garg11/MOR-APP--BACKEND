import os
import razorpay
from fastapi import APIRouter, HTTPException
from dotenv import load_dotenv

load_dotenv()

router = APIRouter(
    prefix="/payments",
    tags=["Payments"]
)

client = razorpay.Client(
    auth=(
        os.getenv("RAZORPAY_KEY_ID"),
        os.getenv("RAZORPAY_KEY_SECRET")
    )
)


@router.post("/create-order")
def create_order(amount: int):
    try:
        order_data = {
            "amount": amount,
            "currency": "INR",
            "receipt": "receipt_001"
        }

        order = client.order.create(data=order_data)

        return {
            "message": "Razorpay order created successfully",
            "order_id": order["id"],
            "amount": order["amount"],
            "currency": order["currency"],
            "key_id": os.getenv("RAZORPAY_KEY_ID")
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )