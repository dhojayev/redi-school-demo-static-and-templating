# FastAPI Static Templating

A FastAPI application demonstrating static file serving with Jinja2 templating.

## Architecture

The application is organized into separate modules for better maintainability:

- **`static.py`**: Main application entry point that combines all modules
- **`static_files.py`**: Handles static file serving (CSS, images, JS)
- **`template_routes.py`**: Manages Jinja2 template rendering routes
- **`api_routes.py`**: Contains REST API endpoints

Each module has a `setup_*` function that configures its respective functionality on the FastAPI app instance.

## Project Structure

```
static-templating/
├── static.py              # Main FastAPI application (entry point)
├── static_files.py        # Static file serving configuration
├── template_routes.py     # Jinja2 template rendering routes
├── api_routes.py          # REST API endpoints
├── templates/             # Jinja2 templates
│   ├── base.html         # Base template with layout
│   ├── index.html        # Home page template
│   └── about.html        # About page template
├── static/               # Static files (CSS, images, etc.)
│   └── style.css         # Stylesheet
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the application:
   ```bash
   uvicorn static:app --reload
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
   - `http://127.0.0.1:8000/static/index.html` for the static HTML file via static mount
   - `http://127.0.0.1:8000/api/` for the API endpoint

## Adding More Static Files

Place any static files (HTML, CSS, JS, images, etc.) in the `static/` directory. They will be accessible directly from the root URL (e.g., `static/style.css` at `/style.css`).