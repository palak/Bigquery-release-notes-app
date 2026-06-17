from flask import Flask, render_template, jsonify
import requests
import xml.etree.ElementTree as ET

app = Flask(__name__)

RELEASE_NOTES_URL = "https://docs.cloud.google.com/feeds/bigquery-release-notes.xml"

# Namespace mapping for ATOM feeds
NS = {'atom': 'http://www.w3.org/2005/Atom'}


def fetch_release_notes():
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (compatible; MyApp/1.0)"
        }
        response = requests.get(RELEASE_NOTES_URL, headers=headers, timeout=10)
        # Debug prints
        print(f"Fetched release notes, HTTP status: {response.status_code}")
        print(f"Raw XML (first 200 chars): {response.text[:200]!r}")
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching release notes: {e}")
        return []

    # Parse XML
    root = ET.fromstring(response.content)

    notes = []
    # Try ATOM entries first, using namespace
    entries = root.findall('.//atom:entry', NS)
    # Fallback to RSS <item> if no ATOM entries
    if not entries:
        entries = root.findall('.//item')

    for entry in entries:
        # Title
        title_el = entry.find('atom:title', NS)
        if title_el is None:
            title_el = entry.find('title')
        title = title_el.text if title_el is not None else ''

        # Link – may be an attribute href or element text
        link_el = entry.find('atom:link', NS)
        if link_el is None:
            link_el = entry.find('link')
        if link_el is not None:
            link = link_el.attrib.get('href') or link_el.text or ''
        else:
            link = ''

        # Updated / pubDate
        updated_el = entry.find('atom:updated', NS)
        if updated_el is None:
            updated_el = entry.find('updated')
        if updated_el is None:
            updated_el = entry.find('pubDate')
        updated = updated_el.text if updated_el is not None else ''

        # Content / description
        content_el = entry.find('atom:content', NS)
        if content_el is None:
            content_el = entry.find('content')
        if content_el is None:
            content_el = entry.find('description')
        content = content_el.text if content_el is not None else ''

        notes.append({
            'title': title,
            'link': link,
            'updated': updated,
            'content': content
        })

    # Sort newest first
    notes.sort(key=lambda n: n['updated'], reverse=True)
    return notes


@app.route('/')
def index():
    notes = fetch_release_notes()
    return render_template('index.html', notes=notes)

# JSON endpoint for refreshing notes via AJAX
@app.route('/api/notes')
def api_notes():
    notes = fetch_release_notes()
    return jsonify(notes)

if __name__ == '__main__':
    # Run on localhost port 5000
    app.run(debug=True)
