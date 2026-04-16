import http.server
import socketserver
import json
import urllib.request
import urllib.error
import xml.etree.ElementTree as ET
from urllib.parse import urlparse
from datetime import datetime
import email.utils
import os

PORT = 8000

FEEDS = [
    {'name': 'The Hacker News', 'url': 'https://feeds.feedburner.com/TheHackersNews'},
    {'name': 'BleepingComputer', 'url': 'https://www.bleepingcomputer.com/feed/'},
    {'name': 'Krebs on Security', 'url': 'https://krebsonsecurity.com/feed/'}
]

def fetch_feed(feed_info):
    try:
        req = urllib.request.Request(
            feed_info['url'],
            headers={'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)'}
        )
        with urllib.request.urlopen(req, timeout=10) as response:
            xml_data = response.read()
            # Wrap string with a generic catch incase there's parsing issues
            try:
                root = ET.fromstring(xml_data)
            except ET.ParseError:
                return []
                
            items = []
            for item in root.findall('.//item'):
                title = item.findtext('title') or 'No Title'
                link = item.findtext('link') or '#'
                pub_date = item.findtext('pubDate') or ''
                description = item.findtext('description') or ''
                
                # Try to parse date for sorting
                parsed_date = 0
                if pub_date:
                    try:
                        parsed_tuple = email.utils.parsedate_tz(pub_date)
                        if parsed_tuple:
                            parsed_date = email.utils.mktime_tz(parsed_tuple)
                    except Exception:
                        pass

                items.append({
                    'title': title,
                    'link': link,
                    'pubDate': pub_date,
                    'timestamp': parsed_date,
                    'source': feed_info['name'],
                    'contentSnippet': description[:150] + '...' if description else ''
                })
            return items
    except Exception as e:
        print(f"Error fetching {feed_info['name']}: {e}")
        return []

class BackendHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        parsed_path = urlparse(self.path)
        if parsed_path.path == '/api/news':
            news = []
            for feed in FEEDS:
                news.extend(fetch_feed(feed))
            
            # Sort newest first
            news.sort(key=lambda x: x['timestamp'], reverse=True)
                
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps({'success': True, 'data': news}).encode('utf-8'))
        else:
            # Map root and static files to public dir
            if self.path == '/':
                self.path = '/public/index.html'
            elif not self.path.startswith('/public/'):
                self.path = '/public' + self.path
            
            # Set the root directory for serving to current working dir
            return super().do_GET()

# Execute server
if __name__ == '__main__':
    with socketserver.ThreadingTCPServer(("", PORT), BackendHandler) as httpd:
        print(f"Server aggressively listening on port {PORT}. Press Ctrl+C to stop.")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass
        httpd.server_close()
