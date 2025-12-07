## This project is a mini-application built using Django and Django REST Framework.
### It integrates NewsAPI to fetch news from two different endpoints, caches the responses, and exposes clean REST API endpoints with filtering options.
Features
- Integrates with NewsAPI (https://newsapi.org/v2)
Uses two external API endpoints:
Top Headlines — /v2/top-headlines?country=us
Technology News — /v2/everything?q=technology
- Provides Local API Endpoints
Endpoint	Description	Filters
GET /api/headlines/	List top headlines	?q=<keyword>
GET /api/headlines/<index>/	Get a single headline	—
GET /api/tech/	List technology articles	?q=<keyword>
GET /api/tech/<index>/	Get a single tech article	—
- Filtering Support
Both list endpoints allow searching article titles using:
?q=keyword
Example:
/api/headlines/?q=apple
/api/tech/?q=ai
- Caching
Fetched NewsAPI responses are cached using:
Django LocMemCache (in-memory)
Optional DB-backed cache (CachedData model)
Cache TTL = 10 minutes.
- Error Handling
The app handles:
Network failures
Timeouts
Invalid/malformed JSON
Missing API key
NewsAPI downtime
Falls back to cached data when available

Setup Instructions
1. Clone the repository
git clone <your-repo-url>
cd globaltrend_project

2. Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

3. Install dependencies
pip install -r requirements.txt

4. Add .env file
Create .env:
SECRET_KEY=your_django_secret_key
DEBUG=True
NEWS_API_KEY=env.NEWS_API_KEY

5. Apply migrations
python manage.py migrate

6. Run the server
python manage.py runserver
🧪 Example Requests
Headlines
GET http://127.0.0.1:8000/api/headlines/
GET http://127.0.0.1:8000/api/headlines/?q=apple
GET http://127.0.0.1:8000/api/headlines/0/
Tech Articles:
GET http://127.0.0.1:8000/api/tech/
GET http://127.0.0.1:8000/api/tech/?q=ai
GET http://127.0.0.1:8000/api/tech/1/

