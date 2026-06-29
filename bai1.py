from fastapi import FastAPI
app = FastAPI()
students = ["An","Binh","Cuong"]
@app.get("/students") 
def get_students(): 
    return students
# đoạn code đề bài cho có 3 vấn đề chính:
# endpoint chưa đúng chuẩn RESTful vì sử dụng /getStudents thay vì /students
# Respoint trả về là chuỗi thông qua phép nối chuỗi và str(students), khiến dữ liệu không còn ở dạng JSON có cấu trúc
# Không tận dụng khả năng tự động chuyển đổi dữ liệu sang JSON của FastAPI. Cách tốt nhất là trả về trực tiếp danh sách hoặc đối tượng Python để FastAPI tự sinh JSON chuẩn.