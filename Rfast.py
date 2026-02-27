from fastapi import FastAPI,status
app=FastAPI()
@app.get("/")
def LPU():
    return("hello lpuu")
@app.get("/about")
def about():
    return("lpu is a better uni")
@app.get("/",tags=['main'],status_code=status.HTTP_404_NOT_FOUND )
def indexview ():
    return{
        "msg":"hello india"
    }
@app.post('/',tags=['main'],status_code=status.HTTP_404_NOT_FOUND)
def indexPostView(data:str):
    return {
        "msg":data
    }

@app.get("post/{id}")
def indexView(id:int):
    return {
        "id":id
    }