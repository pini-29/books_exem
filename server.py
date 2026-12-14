from fastapi import FastAPI,HTTPException,Request
from pydantic import BaseModel,Field
import dal as d

class Book(BaseModel):
    title: str = Field(min_length=1,max_length=50)
    author: str = Field(min_length=1,max_length=50)
    price: float = Field(ge=0)
    stock: float = Field(ge=0)
    category: str = Field(min_length=1,max_length=50)



app=FastAPI()
d.add_books()

@app.middleware("http")
async def all_req(request: Request,next_call):
    responce = await next_call(request)
    print (f"Method: {request.method}, Path: {request.url.path}.")
    return responce


@app.get("/books")
def show_books(category: str = None):
    
    if category is None:
        sql_query = "SELECT * FROM books"
        result = d.show_booksi(sql_query)
        return {"success": True, "data": result}
    elif category is not None:

        sql_query = f"SELECT * FROM books WHERE category = '{category}' "
        result = d.show_booksi(sql_query)
        return {"success": True, "data": result}
        
    
@app.get("/chekbook/{book_id}")
def a(book_id):
    return d.chek_book(book_id)  

      


@app.get("/books/{book_id}")
def show_book(book_id):
    result = d.show_booki(book_id)
    if bool(result) == False:
        return {"success": False,"message": "Book not found"}
    return  {"success": True, "data": result} 

@app.post("/books",status_code=201)
def add_book(book: Book):
    new_book = book.model_dump()
    if new_book["price"] < 0:
        raise HTTPException(status_code=400,detail="Price must be pozitiv")
    if new_book["stock"] < 0:
        raise HTTPException(status_code=400,detail="Stock must be pozitiv")
    result = d.add_booki(new_book)
    return {"success": True, "data": result}

@app.put("/books/{book_id}")
def update_book(u_book:Book,book_id):
    new_book = u_book.model_dump()
    result = d.update_booki(new_book,book_id)
    chek = d.chek_book(book_id)
    if bool(chek) == False:
        raise HTTPException(status_code=404,detail="Book not found")
    return {"success": True, "data": chek}

@app.delete("/books/{book_id}")
def deleat_book(book_id):
    num = book_id
    chak = d.chek_book(book_id)
    if bool(chak) == False:
        raise HTTPException(status_code=404,detail="Book not found")
    elif bool(chak) == True:
        d.delete_booki(book_id)
        return {"success": True,"data": {"deleted_id": num}}

@app.get("/books/{book_id}/sale-price")
def get_discount(precent: int,book_id):
    if 0>precent>100:
        raise HTTPException(status_code=404,detail= {"success": False,"message": "discount_percent must be between 0 and 100"})
    new_book = d.chek_book(book_id)
    
    if bool(new_book) == False:
        raise HTTPException(status_code=404,detail="Book not found")

    sale_price = round(new_book["price"] * (100 - precent) / 100, 2)
    return {"success": True,"data": {"book_id": new_book["id"],"original_price": new_book["price"],"discount_percent": precent,"sale_price": sale_price}}

@app.get("/stats/inventory-value")
def inventory():
    all_books = d.show_booksi("SELECT * FROM books")
    prices = list(map(lambda b: b["price"],all_books))
    stocks = list(map(lambda b: b["stock"],all_books))
    inventory_value = round((sum(prices) * sum(stocks)), 2)
    return {"success": True,"data": {"books_count": len(all_books),"inventory_value": inventory_value}}





    