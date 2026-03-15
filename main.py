from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import and mount routers
from routers.upload import router as upload_router
from routers.questions import router as questions_router

app = FastAPI()

# Allow CORS from the frontend (Vite default at http://localhost:5173)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173","https://pdf-chatbot-frontend-kappa.vercel.app"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(upload_router)
app.include_router(questions_router)


@app.get("/")
def root():
    return {"status": "ok"}