from fastapi import FastAPI, HTTPException, APIRouter, Request
from fastapi.middleware import Middleware
from .database import get_collection

app = FastAPI()


@app.get("/")
async def entry_point():
    return {"message": "hello world"}


@app.post("/auth")
async def auth(req: Request):
    try:
        body = await req.json()
        username = body.get("name")
        password = body.get("password")
        if not username or not password:
            raise HTTPException(404, "Invalid username or password")
        user_collection = get_collection("users")
        body = {"username": username, "password": password}
        if user_collection is None:
            raise HTTPException(401, "Unknown error, please try again later")
        res = len([x for x in user_collection.find(body)]) > 1
        print(body, res)
        return {"result": res}
    except Exception as ex:
        print(ex)
        raise HTTPException(404, "Invalid request, try again")


@app.post("/add/expense")
async def create_expense(req: Request):
    try:
        body = await req.json()
        if not body["name"] or not body["amount"]:
            raise HTTPException(403, "Invalid name or amount of the expense")
        expense_collection = get_collection("expenses")
        if expense_collection is None:
            raise HTTPException(401, "Unknown error, please try again later")
        expense_collection.insert_one(body)
        return {"result": True}
    except Exception as ex:
        print(ex)
        raise HTTPException(404, "Invalid request, try again")


@app.post("/delete/expense")
async def remove_expense(req: Request):
    try:
        body = await req.json()
        if not body["name"] or not body["amount"]:
            raise HTTPException(403, "Invalid name or amount of the expense")
        expense_collection = get_collection("expenses")
        if expense_collection is None:
            raise HTTPException(401, "Unknown error, please try again later")
        expense_collection.delete(body)
        return {"result": True}
    except Exception as ex:
        print(ex)
        raise HTTPException(404, "Invalid request, try again")


@app.post("/update/expense")
async def modify_expense(req: Request):
    try:
        body = await req.json()
        if not body["name"] or not body["amount"]:
            raise HTTPException(403, "Invalid name or amount of the expense")
        expense_collection = get_collection("expenses")
        if expense_collection is None:
            raise HTTPException(401, "Unknown error, please try again later")
        expense_collection.update(body)
        return {"result": True}
    except Exception as ex:
        print(ex)
        raise HTTPException(404, "Invalid request, try again")
