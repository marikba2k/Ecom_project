from fastapi import FastAPI
from controller.test_controller import router as test_router
from controller.order_controller import router as order_router


app = FastAPI()
app.include_router(test_router)
app.include_router(order_router)