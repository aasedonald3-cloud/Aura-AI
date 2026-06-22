from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Configure CORS for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "Aura AI Financial Platform"}


@app.get("/api")
async def root():
    """Root API endpoint"""
    return {
        "message": "Welcome to Aura AI Financial Platform API",
        "version": "1.0.0",
        "features": [
            "Automated algorithmic fee calculations",
            "Airwallex API integrations",
            "International transfers"
        ]
    }
