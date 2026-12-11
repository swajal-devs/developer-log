Today I learned how to set up and use FastAPI in Visual Studio Code, and built a simple To-Do API.
1. Development Setup
I learned how to:
- Install Python and pip.
- Create a virtual environment.
- Activate the virtual environment in VS Code.
- Install FastAPI with its standard dependencies.
pip install "fastapi[standard]"
2. FastAPI Concepts
Routing
Routing connects an HTTP request to the Python function that handles it. I learned how to create API endpoints using FastAPI.
Dynamic Path Parameters
I learned how to pass values through a URL path, such as an item ID, and use those values inside an endpoint.

Example:
@app.get("/todos/{todo_id}")
def get_todo(todo_id: int):
    return {"todo_id": todo_id}
3. CRUD Operations
I learned the basic CRUD operations used to manage data through an API:
Operation	HTTP method	Purpose
Create	POST	Add a new To-Do
Read	GET	Retrieve To-Do data
Update	PUT	Update an existing To-Do
Delete	DELETE	Remove a To-Do


4. My Project: To-Do API
I created a simple To-Do project using FastAPI.

In my project:
- TODO stores the To-Do data in JSON format.
- TODO_VALIDATE stores the structure used to validate incoming data.
5. Running and Testing the API
I ran the application from the VS Code terminal using:
fastapi dev main.py
I also learned how to test my API endpoints with Postman, including POST, PUT, and DELETE requests.
What I Practiced Today
- Setting up a Python development environment.
- Working with virtual environments and package installation.
- Creating FastAPI routes.
- Using dynamic path parameters.
- Understanding CRUD operations.
- Building a small API project.