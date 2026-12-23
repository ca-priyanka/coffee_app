
### Using the FastAPI CLI:

#### Run the following command in the same directory as your main.py file:
- Development mode (enables auto-reload when you edit code):bash
        fastapi dev main.py

- Production mode (disables auto-reload for better performance):bash
        fastapi run main.py

### Using Uvicorn Directly
If you installed fastapi and uvicorn separately, or want manual control over ASGI server settings:
bash
        uvicorn main:app --reload

- main. Refers to your main.py file.
- app. Refers to the app = FastAPI() object inside that file.
- --reload. Restarts the server automatically whenever you save changes (omit this in production).

### Test Your Server
Once the terminal shows the server is running, open your browser to:
- http://127.0.0.1:8000. View your API's JSON output.
- http://127.0.0.1:8000/docs. Explore and test endpoints using the automatic interactive Swagger UI.
