# FastAPI Practice Guide

This guide is designed to help you practice FastAPI from beginner to advanced levels. Each section includes checkboxes for tracking your progress and code snippets as hints.

## Section 1: Introduction to FastAPI

*   [ ] Understand what FastAPI is and its benefits.
*   [ ] Set up your Python environment and install FastAPI and Uvicorn.
*   [ ] Create your first basic FastAPI application.

### Code Snippet: Basic FastAPI App

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}
```

## Section 2: Path Operations and Parameters

*   [ ] Learn about different HTTP methods (GET, POST, PUT, DELETE).
*   [ ] Define path parameters and query parameters.
*   [ ] Use type hints for automatic data validation.

### Code Snippet: Path and Query Parameters

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}
```

## Section 3: Request Body and Pydantic Models

*   [ ] Understand how to receive request bodies.
*   [ ] Use Pydantic models for data validation and serialization.
*   [ ] Create models for POST and PUT requests.

### Code Snippet: Pydantic Model

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    name: str
    price: float
    is_offer: bool | None = None

@app.post("/items/")
def create_item(item: Item):
    return item
```

## Section 4: Advanced Concepts

*   [ ] Dependency Injection
*   [ ] Error Handling and Status Codes
*   [ ] Authentication and Authorization (e.g., OAuth2)
*   [ ] Background Tasks
*   [ ] Testing FastAPI applications

### Code Snippet: Dependency Injection Example

```python
from fastapi import Depends, FastAPI

app = FastAPI()

async def common_parameters(q: str | None = None, skip: int = 0, limit: int = 100):
    return {"q": q, "skip": skip, "limit": limit}

@app.get("/items/")
async def read_items(commons: dict = Depends(common_parameters)):
    return commons

@app.get("/users/")
async def read_users(commons: dict = Depends(common_parameters)):
    return commons
```

## How to Use This Guide:

1.  **Read the Objective:** Understand the goal of each section.
2.  **Attempt the Problem:** Try to implement the functionality described without looking at the hint first.
3.  **Check the Hint:** If you get stuck, refer to the code snippet for guidance.
4.  **Run the Code:** Execute the code snippets using Uvicorn (`uvicorn main:app --reload`) and test them using tools like `curl` or Postman.
5.  **Mark as Complete:** Check the box next to the objective once you feel comfortable with it.

Happy coding!
