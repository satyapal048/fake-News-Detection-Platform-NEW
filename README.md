# TruthXtract

TruthXtract is a comprehensive fake news detection platform that uses a multi-layered AI verification pipeline to combat misinformation. It provides users with credibility scores, contextual analysis, and evidence-based fact-checking for news articles.

---

## 🏗️ Project Architecture & Frameworks

This project utilizes a modern, decoupled architecture consisting of a lightweight Node.js proxy server and a robust Python/Flask machine learning backend.

### 1. Frontend & Proxy Layer
- **Framework**: Node.js & Express (`app.js`)
- **UI**: Vanilla HTML5, CSS3, and JavaScript (`public/` directory).
- **Libraries used**:
  - `express`: The core web framework used to serve static files (HTML/JS/CSS) and handle API routing. It acts as an intermediary (proxy) to prevent exposing the Python backend directly to the client.
  - `cors`: Handles Cross-Origin Resource Sharing, allowing the frontend to communicate with the proxy securely.
  - `node-fetch`: Used within the Node.js server to forward client HTTP requests to the local Python Flask backend seamlessly.

### 2. Backend & Machine Learning Layer
- **Framework**: Python 3.8+ & Flask (`server/app.py`)
- **Libraries used**:
  - `Flask` & `flask-cors`: Provides the RESTful API endpoints (`/predict`, `/api/news-gallery`) that process the core logic of the application.
  - `transformers` & `torch` (PyTorch): Used for loading and performing inferences with the HuggingFace zero-shot classification model (`MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli`). This model analyzes text patterns associated with deceptive content.
  - `google-genai` (Gemini API): Integrates Google's advanced Large Language Model (LLM) to perform deep contextual reasoning, extract evidence, and provide a nuanced credibility summary of the news text.
  - `newsapi-python`: Connects to the NewsAPI service to fetch real-time news articles from a diverse array of sources (Mainstream, Business, Regional, etc.) for the News Gallery dashboard.
  - `requests`: Used to make external HTTP calls to fact-checking APIs (like the Google Fact Check Tools API) to cross-reference claims against known debunks.
  - `numpy`: Used for numerical operations, specifically averaging probability tensors returned by the DeBERTa model inference.
  - `concurrent.futures`: Enables parallel processing of intensive tasks (ML inference, API calls) to ensure responses are delivered in under a few seconds.

---

## 🔄 End-to-End Workflow Pipeline

The TruthXtract application follows a streamlined and highly parallelized data flow:

### 1. User Interaction (Client-Side)
- The user accesses the web interface served by the Node.js Express server.
- The user can either request the latest news via the **News Gallery** or submit a custom block of text/article URL for **Verification**.

### 2. The Node.js Proxy Server
- The frontend JavaScript sends an API request (e.g., to `/api/verify` or `/api/news-gallery`) to the Express server running on port 3000.
- The Express server receives the payload, configures a timeout mechanism (to handle potentially lengthy ML operations), and forwards the request to the Flask backend running on port 5000.

### 3. Verification Processing (Python Backend)
When the Flask server receives a news verification request (`/predict`):
1. **Caching & Fast Path**: It first checks an in-memory cache to see if this exact text has been analyzed recently. It also performs a basic fact-check against a hardcoded dictionary. If a match is found, it returns the result immediately.
2. **Parallel AI Analysis**: It spawns multiple concurrent threads to process the text simultaneously across three distinct engines:
   - **Gemini AI Analysis**: Sends the content to Google Gemini to interpret context, generate an executive summary, and highlight potential biases or evidence.
   - **Local ML Model Inference**: Tokenizes the text and processes it through the local `DeBERTa` transformer model to calculate a mathematical probability of the content being deceptive based on its linguistic patterns.
   - **Fact-Checking APIs**: Queries the Google Fact Check API to see if the claims mentioned in the text have already been reviewed and rated by professional fact-checkers.
3. **Score Aggregation**: Once all threads complete, the system combines their outputs using a weighted algorithm (heavily favoring Gemini and Fact-Check results, while incorporating source credibility modifiers) to yield a final Trust Score.
4. **Response**: A detailed JSON payload containing the final verdict (Real, Fake, or Unclear), confidence percentage, Gemini's insights, and fact-check matches is sent back to the Node.js server.

### 4. News Gallery Processing (Python Backend)
When the Express server requests the news gallery (`/api/news-gallery`):
1. **Cache Check**: Flask checks a secondary in-memory cache for recent news.
2. **Background Refresh**: If the cache is empty or stale (older than 1 hour), Flask returns existing or mock data while simultaneously kicking off a background task to fetch the latest articles from multiple sources via `newsapi`.
3. **Priority Sorting**: Fetched articles are scored based on keywords (e.g., "breaking", "urgent") and sorted by both date and priority score before being served.

### 5. Final Delivery
- The Node.js proxy receives the aggregated data or news feed from Flask and relays it to the frontend via HTTP response.
- The frontend JavaScript parses the JSON and dynamically updates the UI, rendering the Trust Meter, evidence cards, and the News Gallery grid.

---

## 🚀 How to Run the Project

1. **Install Dependencies in Both Directories**:
   - In the root folder, run `npm install` for the Node modules.
   - In the root folder, run `pip install -r requirements.txt` for the Python backend.
2. **Environment Setup**:
   - Set up API keys in the environment for `NEWS_API_KEY`, `GOOGLE_FACT_CHECK_API_KEY`, and `GEMINI_API_KEY`.
3. **Start the Servers**:
   - Start the backend: `python server/app.py` (Runs on port 5000)
   - Start the proxy: `node app.js` (Runs on port 3000)
4. **Access the Application**: Open `http://localhost:3000` in your web browser.


---


