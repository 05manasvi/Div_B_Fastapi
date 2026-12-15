from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def test():
    return {
        "message": "server is running"
    }

@app.get("/health")
def test():
    return {
        "message": "server is healthy"
    }

@app.get("/greet")
def test():
    return {
        "message": "server is running with post method"
    }



@app.put("/greet")
def test():
    return {
        "message": "server is running with post method"
    }


@app.post("/greet")
def test(a:int,b:int):
    return {
        "result": a+b
    }
