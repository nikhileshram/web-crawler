# Web Crawler API

A high-performance web crawler API built with **FastAPI**, designed to extract structured content (titles, meta descriptions, and text) from URLs.

## Features

- **Fast & Async**: Built on FastAPI for high performance.
- **Smart Extraction**: Extracts clean text, removing boilerplate (scripts, navs, footers).
- **Amazon Optimized**: Special handling for Amazon product titles.
- **Dockerized**: Ready for containerized deployment (e.g., Google Cloud Run).

## Project Structure

```
webcrawler/
├── Dockerfile           # Root Dockerfile for correct build context
├── app/
│   ├── main.py          # FastAPI application entrypoint
│   ├── config.py        # Application configuration
│   ├── routers/         # API Route definitions
│   ├── services/        # Scraper logic (BeautifulSoup)
│   ├── models/          # Pydantic data models
│   └── requirements.txt # Python dependencies
└── .env                 # Environment variables
```

## Getting Started

### Local Development

1. **Clone and Install Dependencies**
   ```bash
   cd webcrawler
   pip install -r app/requirements.txt
   ```

2. **Run the Server**
   ```bash
   python3 -m uvicorn app.main:app --reload --port 8080
   ```
   Access documentation at: http://localhost:8080/docs

### Docker Usage

1. **Build the Image**
   ```bash
   docker build -t webcrawler .
   ```

2. **Run the Container**
   ```bash
   docker run --rm -p 8080:8080 webcrawler
   ```

## API Endpoints

### `POST /crawl`
Crawls a URL and extracts content.

**Request:**
```json
{
  "url": "https://www.example.com/some-article"
}
```

**Response:**
```json
{
  "url": "https://www.example.com/some-article",
  "title": "Page Title",
  "meta_description": "Description of the page...",
  "content": [
    {"tag": "h1", "text": "Header Text"},
    {"tag": "p", "text": "Paragraph content..."}
  ]
}
```

### Sample Curl **

```curl

curl --location 'https://fastapi-app-9142418391.us-central1.run.app/crawl' \
--header 'Content-Type: application/json' \
--data '{
    "url": "http://www.amazon.com/Cuisinart-CPT-122-Compact-2-Slice-Toaster/dp/B009GQ034C/ref=sr_1_1?s=kitchen&ie=UTF8&qid=1431620315&sr=1-1&keywords=toaster"
}'
```

### `GET /health-check`
Returns application status and version.

## Deployment (Google Cloud Run)

This project is configured for Cloud Run deployment.

```bash
# Submit build to Cloud Build
gcloud builds submit --tag gcr.io/bright-edge-485909/fastapi-app

# Deploy to Cloud Run
gcloud run deploy fastapi-app \
    --image gcr.io/bright-edge-485909/fastapi-app \
    --platform managed \
    --region us-central1 \
    --allow-unauthenticated
```
