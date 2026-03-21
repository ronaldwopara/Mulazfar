# Local Development Server

## Quick Start

To test your website locally with URL rewriting (so `/blog` works instead of `/blog.html`):

### Option 1: Python Server (Recommended)
```bash
python3 local-server.py
```

Then open: http://localhost:8000

### Option 2: Python Simple Server (No Rewriting)
```bash
python3 -m http.server 8000
```
Note: This won't handle URL rewriting - you'll need to use `.html` extensions.

### Option 3: PHP Server (if PHP is installed)
```bash
php -S localhost:8000
```
Note: PHP server doesn't support .htaccess rewriting either.

## Stopping the Server

Press `Ctrl+C` in the terminal where the server is running.

## Important Notes

- The `.htaccess` file only works on Apache web servers (like Hostinger)
- For local testing, use the `local-server.py` script provided
- When deployed to Hostinger, the `.htaccess` file will handle URL rewriting automatically
- All navbar links will work correctly once deployed
