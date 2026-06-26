from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()

class Book(BaseModel):
    id:int
    title:str
    quantity:int

books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20}
]


@app.get("/get-book-list")

def get_book_list():
    get_list = []
    for i in books:
        get_list.append(
            {"id": i["id"],
            "title": i["title"]}
        )
    return {
        "messege":"Danh sách sách",
        "data":get_list
    }
@app.get("/get-full-details")
def get_full_details():
    full_details = []
    for i in books:
        full_details.append(i)
    
    return{
        "messege": "Chi tiết sách",
        "data": full_details
    }

@app.post("/add-book")

def add_book(book:Book):
    new_id = book.id
    new_title = book.title
    new_quantity = book.quantity
    books.append({
        "id": new_id,
        "title": new_title,
        "quantity": new_quantity
    })
    return {
        "message": "Thêm sách thành công!",
    }

@app.put("/update-book")

def update_book(book:Book):
    while True:
        found = False
        new_id = book.id
        if new_id == "":
            return {
                "messege": "Thông tin không hợp lệ"
            }
        else:
            for i in books:
                if i["id"]==new_id:
                    found = True
                    new_title = book.title
                    i["title"] = new_title
                    while True:
                        try:
                            new_quantity = book.quantity
                        except ValueError:
                            return "Số lượng cần là số nguyên dương"
                        else:
                            if new_quantity<=0:
                                return "Số lượng cần là số nguyên dương"
                            else:
                                i["quantity"] = new_quantity
                                break
            if not found:
                return "Id sách không tồn tại"
            else:
                return {
        "message": "Thêm sách thành công!",}
                break

@app.delete("/remove-book")

def remove_book(book:Book):
   while True:
        found = False
        new_id = book.id
        if new_id == "":
            return {
                "messege": "Thông tin không hợp lệ"
            }
        else:
            for i in books:
                if i["id"]==new_id:
                    found = True
                    books.pop(books.index(i))
            if not found:
                return "Id sách không tồn tại"
            else:
                return {
        "message": "Xóa sách thành công!",}
                break


@app.get("/book-static")

def book_static():
    static_list = []
    for i in books:
        if i["quantity"]<=5:
            static_list.append(
                {
                    "id":i["id"],
                    "title":i["title"],
                    "quantity": i["quantity"],
                    "status": "Sắp hết hàng"
                }
            )
        elif i["quantity"]==0:
            static_list.append(
                {
                    "id":i["id"],
                    "title":i["title"],
                    "quantity": i["quantity"],
                    "status": "Đã hết hàng"
                }
            )
        else:
            static_list.append(
                {
                    "id":i["id"],
                    "title":i["title"],
                    "quantity": i["quantity"],
                    "status": "Còn hàng"
                }
            )
    return{
        "messege": "Thống kê sách",
        "data":static_list
    }

