# AI Meeting Assistant

AI Meeting Assistant is a full-stack MVP project designed to process meeting content, generate a concise summary, extract action items, and produce professional meeting minutes from uploaded text or transcript data.

## Project Overview

This application demonstrates a practical AI workflow for meeting automation. The current MVP focuses on the core experience:

- Upload or provide meeting text content
- Process the content through a backend pipeline
- Generate a meeting summary
- Extract action items with ownership and priority
- Produce meeting minutes in a structured format

## Features

### Current MVP Features
- Upload-based meeting processing
- Automatic summary generation
- Action item extraction
- Meeting minutes generation
- Health-check API endpoint
- React-based frontend interface
- Backend API built with FastAPI

### Planned Enhancements
- Audio and video file upload support
- Real speech-to-text transcription
- Speaker diarization
- PDF and DOCX export
- Email and calendar integrations
- RAG-based Q&A over meeting transcripts
- Multi-language support

## Tech Stack

### Frontend
- React
- Vite
- JavaScript/JSX

### Backend
- FastAPI
- Python
- Uvicorn

### Testing
- Pytest

## Project Structure

```text
AI-Meeting-Assistant/
├── backend/
│   ├── app/
│   │   ├── agents/
│   │   │   └── meeting_pipeline.py
│   │   ├── api/
│   │   ├── transcription/
│   │   ├── diarization/
│   │   ├── summarization/
│   │   ├── action_items/
│   │   ├── reports/
│   │   └── main.py
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   └── vite.config.js
├── tests/
│   └── test_pipeline.py
├── uploads/
├── generated_reports/
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd AI-Meeting-Assistant
```

### 2. Set up the backend

```bash
cd backend
pip install -r requirements.txt
```

### 3. Set up the frontend

```bash
cd ../frontend
npm install
```

## Running the Application

### Start the backend

From the backend folder:

```bash
uvicorn app.main:app --reload --port 8000
```

The backend will be available at:

- http://127.0.0.1:8000/health
- http://127.0.0.1:8000/docs

### Start the frontend

From the frontend folder:

```bash
npm run dev
```

The frontend will be available at:

- http://localhost:3000/

## How the MVP Works

1. The user uploads or enters meeting content.
2. The backend receives the content through the FastAPI endpoint.
3. The meeting pipeline generates:
   - a summary
   - action items
   - meeting minutes
4. The frontend displays the results to the user.

## Example Output

### Summary
```text
Meeting summary: Sprint Planning covered key delivery milestones and follow-up work.
```

### Action Items
```text
- Backend Team: Deploy backend — High — Monday
- UI Team: Finish dashboard — High — Friday
```

### Meeting Minutes
```text
Meeting Minutes
Title: Sprint Planning
Agenda: Delivery planning
Summary: Meeting summary: Sprint Planning covered key delivery milestones and follow-up work.
Action Items:
- Backend Team: Deploy backend by Monday
- UI Team: Finish dashboard by Friday
```

## API Endpoints

### Health Check
```http
GET /health
```

Response:
```json
{
  "status": "ok"
}
```

### Process Meeting Content
```http
POST /process
```

This endpoint accepts uploaded meeting content and returns the generated summary, action items, and minutes.

## Testing

Run the backend tests with:

```bash
pytest -q tests/test_pipeline.py
```

## Development Notes

The current implementation is intentionally lightweight and modular so it can be expanded into a production-ready system. Future versions can integrate:

- Whisper for transcription
- pyannote.audio for speaker diarization
- GPT/Gemini for richer summarization
- MongoDB for persistence
- AWS S3 or Cloudinary for storage
- PDF/DOCX export generation

## Future Roadmap

### Phase 1: MVP
- Basic upload experience
- Summary + action items
- Meeting minutes output

### Phase 2: AI Enhancements
- Speech-to-text transcription
- Speaker identification
- Advanced summarization

### Phase 3: Production Features
- Export to PDF/DOCX
- Dashboard and analytics
- Email/calendar integration
- Secure authentication
- Cloud storage

## Contributing

Contributions are welcome. You can improve the UI, expand the backend pipeline, add new AI modules, or improve the test coverage.

## License

This project is intended for educational and portfolio demonstration purposes.

