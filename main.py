from fastapi import FastAPI
from database import engine, Base
from routes import product, transactions
from dotenv import load_dotenv

load_dotenv()


app = FastAPI()

# create tables
Base.metadata.create_all(bind=engine)

app.include_router(product.router)
app.include_router(transactions.router)


@app.get("/")
def root():
    return {"message": "Inventory API is running"}
