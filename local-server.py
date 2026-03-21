#!/usr/bin/env python3
"""
Local development server with URL rewriting support
Mimics Apache .htaccess rewrite rules for local testing
"""
import http.server
import socketserver
import os
import urllib.parse
from pathlib import Path

class RewritingHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    """HTTP Request Handler that rewrites URLs like Apache .htaccess"""
    
    # URL rewrite mappings (clean URL -> actual file)
    REWRITE_MAP = {
        '/': 'index.html',
        '/about': 'about.html',
        '/blog': 'blog.html',
        '/contact': 'contact.html',
        '/faq': 'faq.html',
        '/book-appointment': 'book-appointment.html',
        '/wealth-management': 'wealth-management.html',
        '/locations': 'locations.html',
        '/privacy-policy': 'privacy-policy.html',
        '/life-insurance': 'life_insurance.html',
    }
    
    def do_GET(self):
        # Parse the URL
        parsed_path = urllib.parse.urlparse(self.path)
        path = parsed_path.path
        query = parsed_path.query
        
        # Check if it's a direct file request (has extension and file exists)
        if '.' in os.path.basename(path) and path != '/':
            file_path = path.lstrip('/')
            if os.path.exists(file_path):
                # Serve file directly
                return super().do_GET()
        
        # Check rewrite map first
        if path in self.REWRITE_MAP:
            self.path = '/' + self.REWRITE_MAP[path]
            if query:
                self.path += '?' + query
            return super().do_GET()
        
        # Handle root path
        if path == '/' or path == '':
            self.path = '/index.html'
            if query:
                self.path += '?' + query
            return super().do_GET()
        
        # Try adding .html extension for other pages
        if not path.endswith('/'):
            html_path = path + '.html'
            file_path = html_path.lstrip('/')
            if os.path.exists(file_path):
                self.path = html_path
                if query:
                    self.path += '?' + query
                return super().do_GET()
        
        # Default behavior (will show 404 if file doesn't exist)
        return super().do_GET()
    
    def end_headers(self):
        # Add CORS headers for local development
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

def run_server(port=8000):
    """Run the local development server"""
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    handler = RewritingHTTPRequestHandler
    
    with socketserver.TCPServer(("", port), handler) as httpd:
        print(f"\n{'='*60}")
        print(f"Local Development Server Running")
        print(f"{'='*60}")
        print(f"Server: http://localhost:{port}")
        print(f"Press Ctrl+C to stop the server")
        print(f"{'='*60}\n")
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n\nServer stopped.")

if __name__ == "__main__":
    import sys
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    run_server(port)
