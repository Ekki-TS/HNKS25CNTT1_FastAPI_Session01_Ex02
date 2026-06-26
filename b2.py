from fastapi import FastAPI

app = FastAPI()
students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"}
]
@app.get("/students")
def get_students():
    return students

"""
Endpoint hiện tại trong source code là gì?
=> Dòng 9: @app.get("/students")
Vì sao khi gọi GET /students lại bị lỗi 404 Not Found?
=> Lỗi 404 là do thg endpoint trỏ sai (/student) khi trình duyệt gọi GET /students, FastAPI không tìm thấy route phù hợp.
Vì sao tên endpoint /student chưa phù hợp với yêu cầu lấy danh sách sinh viên?
=> Theo chuẩn thiết kế RESTful API, đặt tên bằng danh từ số nhiều
Vì sao dòng return students[0] chưa đúng với yêu cầu nghiệp vụ?
=> Nó chỉ trả về phần tử đầu tiên trong mảng,  trong khi yêu cầu là lấy ra toàn bộ sinh viên thì bỏ [0] là ok.
API đúng theo yêu cầu khách hàng nên có đường dẫn là gì?
=> /students 
"""


