# Redi School Demo: Static and Templating

A FastAPI application demonstrating static file serving with Jinja2 templating.

## Architecture

The application is built as a single FastAPI app with integrated static file serving and templating.

- **`main.py`**: Main application entry point containing all routes and configurations
- **`templates/`**: Jinja2 templates for dynamic content
- **`static/`**: Static files (CSS, images, etc.)
- **`requirements.txt`**: Python dependencies

## Project Structure

```
redi-school-demo-static-and-templating/
├── main.py               # Main FastAPI application (entry point)
├── templates/            # Jinja2 templates
│   ├── base.html        # Base template with layout
│   ├── index.html       # Home page template
│   └── about.html       # About page template
├── static/              # Static files (CSS, images, etc.)
│   └── style.css        # Stylesheet
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the application:
   ```bash
   uvicorn main:app --reload
   ```

3. Open your browser and visit:
   - `http://127.0.0.1:8000/` - Home page with templated content
   - `http://127.0.0.1:8000/about` - About page
   - `http://127.0.0.1:8000/api/` - API endpoint
   - `http://127.0.0.1:8000/static/style.css` - Static CSS file

## Templating Features

- **Template Inheritance**: `index.html` and `about.html` extend `base.html`
- **Dynamic Data**: Templates receive context data from FastAPI routes
- **Loops and Conditionals**: Jinja2 syntax for dynamic content
- **Static Assets**: CSS and other files served alongside templates
   ```

3. Open your browser and visit:
   - `http://127.0.0.1:8000/` for the index.html file (served directly)
   - `http://127.0.0.1:8000/api/` for the API endpoint

## Adding More Static Files

Place any static files (HTML, CSS, JS, images, etc.) in the `static/` directory. They will be accessible directly from the root URL (e.g., `static/style.css` at `/style.css`).