from fastapi import FastAPI, HTTPException, APIRouter, Request
from fastapi.middleware import Middleware
from .database import USERS_COLLECTION, EXPENSES_COLLECTION
from bson import ObjectId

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
        body = {"username": username, "password": password}
        if USERS_COLLECTION is None:
            raise HTTPException(401, "Unknown error, please try again later")
        res = len([x for x in USERS_COLLECTION.find(body)]) >= 1
        print(body, res)
        return {"result": res}
    except Exception as ex:
        print(ex)
        raise HTTPException(404, "Invalid request, try again")


@app.post("/add/expense")
async def create_expense(req: Request):
    try:
        body = await req.json()
        amount = float(body.get("amount"))
        description = body.get("description")
        user_id = body.get("user_id")
        if not amount or not description or not user_id:
            raise HTTPException(403, "Invalid body to add the expense")
        if EXPENSES_COLLECTION is None:
            raise HTTPException(401, "Unknown error, please try again later")
        EXPENSES_COLLECTION.insert_one(body)
        return {"result": True}
    except ValueError as ex:
        print(ex)
        raise HTTPException(404, "Invalid value to create expense, try again")
    except Exception as ex:
        print(ex)
        raise HTTPException(404, "Invalid request, try again")


@app.post("/delete/expense")
async def remove_expense(req: Request):
    try:
        body = await req.json()
        id = body.get("id")
        if not id:
            raise HTTPException(403, "Invalid name or amount of the expense")
        if EXPENSES_COLLECTION is None:
            raise HTTPException(401, "Unknown error, please try again later")
        EXPENSES_COLLECTION.delete_one({"_id": ObjectId(id)})
        return {"result": True}
    except Exception as ex:
        print(ex)
        raise HTTPException(404, "Invalid request, try again")


@app.post("/update/expense")
async def modify_expense(req: Request):
    try:
        body = await req.json()
        id = body.get("id")
        amount = float(body.get("amount"))
        description = body.get("description")
        if not id or not amount or not description:
            raise HTTPException(403, "Invalid name or amount of the expense")
        if EXPENSES_COLLECTION is None:
            raise HTTPException(401, "Unknown error, please try again later")

        EXPENSES_COLLECTION.update_one(
            {"_id": ObjectId(id)},
            {"$set": {"amount": amount, "description": description}},
        )
        return {"result": True}
    except ValueError as ex:
        print(ex)
        raise HTTPException(404, "Invalid error while trying to update, try again")
    except Exception as ex:
        print(ex)
        raise HTTPException(404, "Invalid request, try again")
