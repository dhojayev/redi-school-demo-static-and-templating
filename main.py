from fastapi import FastAPI
from fastapi import Request 
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

# Create FastAPI application
app = FastAPI(
    title="FastAPI static resources & templating",
    description="A FastAPI application demonstrating static file serving and dynamic content serving using Jinja2 templating",
    version="1.0.0"
)

# Mount the static directory to serve static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Setup API routes
@app.get("/api/")
async def read_root():
    """Return API information."""
    return {"message": "Welcome to the FastAPI static templating API."}

# Setup Jinja2 templates
templates = Jinja2Templates(directory="templates")

@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse(request,"index.html", {
        "title": "FastAPI Static Templating",
        "greeting": "Welcome to FastAPI with Jinja2 Templates!",
        "description": "This page demonstrates dynamic templating with static file serving.",
        "features": [
            "Static file serving (CSS, images, JS)",
            "Dynamic HTML templating with Jinja2",
            "Template inheritance",
            "REST API endpoints"
        ],
        "items": [
            {"name": "Template Engine", "description": "Jinja2 for dynamic content", "price": 0},
            {"name": "Static Files", "description": "CSS and asset serving", "price": 0},
            {"name": "FastAPI", "description": "Modern Python web framework", "price": 0}
        ]
    })

@app.get("/about")
async def about(request: Request):
    """Render the about page."""
    return templates.TemplateResponse(request, "about.html")