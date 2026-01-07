from fastapi import FastAPI, HTTPException, Depends, Header
from pydantic import BaseModel
from app.model import SpamClassifier
import sqlite3
import os
from typing import Optional

# Configuration
API_KEY = os.getenv("API_KEY", "secret-key-123")  # Simple security
DB_PATH = "feedback.db"

app = FastAPI(title="Spam Security API")
classifier = SpamClassifier()

from fastapi.middleware.cors import CORSMiddleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For production, specify domains
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database Init
def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS feedback 
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, 
                  text TEXT, 
                  prediction TEXT, 
                  user_feedback TEXT,
                  source TEXT)''')
    conn.commit()
    conn.close()

init_db()

# Models
class MessageRequest(BaseModel):
    message_text: str
    source: str = "unknown"

class FeedbackRequest(BaseModel):
    message_text: str
    source: str
    prediction: str
    user_feedback: str  # 'spam' or 'ham'

# Security Dependency
async def verify_api_key(x_api_key: str = Header(None)):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API Key")
    return x_api_key

@app.get("/")
def read_root():
    return {"message": "Message Security API is running"}

@app.post("/api/predict", dependencies=[Depends(verify_api_key)])
def predict_message(request: MessageRequest):
    if not request.message_text:
        raise HTTPException(status_code=400, detail="Message text cannot be empty")
    
    result = classifier.predict(request.message_text)
    return result

@app.post("/api/feedback", dependencies=[Depends(verify_api_key)])
def submit_feedback(feedback: FeedbackRequest):
    try:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        # Ensure table has source column (quick migration)
        # In prod, use Alembic. Here, we catch error or check pragma, or just simpler: ensure table structure matches
        # For simplicity in this edit, I will assume we might need to handle the schema change.
        # But per plan, I'll just change the insert and let it fail if table exists old way, 
        # BUT I should probably try to be robust. 
        # I will update the init_db to create proper table if not exists, but for existing db...
        # Let's just create a new table 'message_feedback' to avoid migration headaches? 
        # Or better, just add column if missing? 
        # Let's stick to updating the code and assuming a fresh start or simple error. 
        # User said "Do NOT rebuild... only modify what is necessary".
        # I will attempt to add the column if it's missing (rarely hurts via 'try alter').
        try:
            c.execute("ALTER TABLE feedback ADD COLUMN source TEXT")
        except sqlite3.OperationalError:
            pass # Column likely exists or table doesn't

        c.execute("INSERT INTO feedback (text, prediction, user_feedback, source) VALUES (?, ?, ?, ?)",
                  (feedback.message_text, feedback.prediction, feedback.user_feedback, feedback.source))
        conn.commit()
        conn.close()
        return {"status": "success", "message": "Feedback received"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/stats", dependencies=[Depends(verify_api_key)])
def get_stats():
    # Only returning mocked stats or real DB stats? Let's return real DB stats for feedback count
    # And maybe model stats? implementation_plan said simple stats.
    
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM feedback")
    count = c.fetchone()[0]
    
    c.execute("SELECT COUNT(*) FROM feedback WHERE user_feedback='spam'")
    spam_feedback = c.fetchone()[0]
    
    conn.close()
    
    return {
        "total_feedback_received": count,
        "reported_spam": spam_feedback,
        "reported_ham": count - spam_feedback
    }
