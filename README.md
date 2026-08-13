# MCP Employee Bot

An intelligent AI-powered employee management assistant that allows natural language interaction to manage daily employee work updates via chat or file upload.

## 🚀 Features

- **Natural Language Processing**: Ask questions in plain English to manage employee data
- **Multiple Operations**: Add, update, delete, view, and list employee work updates
- **Date Intelligence**: Understands natural dates like "today", "yesterday", "last Friday", "May 5th"
- **Bulk Operations**: Upload Excel files with multiple employee updates at once
- **Multi-Employee Support**: Manage multiple employees with separate worksheets
- **Chat Interface**: Modern React-based chat UI with file upload support
- **Real-time Processing**: Instant AI-powered intent extraction and validation

## 📁 Project Structure

```
mcp_bot/
├── backend/
│   ├── agents/
│   │   ├── coordinator.py      # AI intent extraction using Groq
│   │   ├── entity_extractor.py # Entity extraction logic
│   │   └── validator.py        # Request validation and execution
│   ├── mcp_tools/
│   │   └── excel_tools.py      # Excel file operations
│   ├── utils/
│   │   ├── date_parser.py      # Natural date parsing
│   │   └── file_parser.py      # File content extraction
│   ├── data/
│   │   └── daily_updates.xlsx  # Employee data storage
│   ├── uploads/                # File upload directory
│   ├── main.py                 # FastAPI application
│   ├── requirements.txt        # Python dependencies
│   └── .env                    # Environment variables
├── mcp-frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── ChatWindow.js   # Chat message display
│   │   │   ├── InputBox.js     # User input and file upload
│   │   │   ├── Message.js      # Individual message component
│   │   │   └── Sidebar.js      # Chat history sidebar
│   │   ├── services/
│   │   │   └── api.js          # Backend API communication
│   │   ├── App.js              # Main application component
│   │   └── index.js            # React entry point
│   └── package.json            # Node dependencies
└── README.md
```

## 🛠️ Technology Stack

### Backend
- **FastAPI**: High-performance Python web framework
- **Groq AI**: LLM for natural language understanding (llama-3.1-8b-instant)
- **pandas**: Excel data manipulation
- **openpyxl**: Excel file reading/writing
- **python-dotenv**: Environment variable management
- **certifi**: SSL certificate handling

### Frontend
- **React 19.2.5**: UI framework
- **React Scripts**: Build tooling
- **Fetch API**: HTTP requests to backend

## 📋 Prerequisites

- Python 3.8+
- Node.js 16+
- npm or yarn
- Groq API key (get from [Groq Console](https://console.groq.com))

## ⚙️ Installation

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
.\venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux
```

3. Install dependencies:
```bash
pip install fastapi uvicorn groq pandas openpyxl python-dotenv certifi
```

4. Create a `.env` file in the `backend/` directory:
```env
GROQ_API_KEY=your_groq_api_key_here
```

5. Start the backend server:
```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd mcp-frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm start
```

The app will open at `http://localhost:3000`

## 🎯 Usage

### Chat Commands

**Add Work Updates:**
```
mahesh worked on frontend yesterday
john completed API integration today
```

**Update Existing Entry:**
```
update mahesh may 5th work with machine learning
replace john's last entry with backend optimization
```

**View Work Updates:**
```
show mahesh's last work
show john may 5th
list all entries for mahesh
show all entries
```

**Delete Work Updates:**
```
delete mahesh may 5th entry
remove john's last entry
delete all entries for mahesh
clear all data
```

**Count Employees:**
```
how many employees
total employees
count employees
```

### File Upload

Upload Excel files with the following format:

| Employee Name | Date | Text | Action |
|---------------|------|------|--------|
| mahesh | 2024-05-05 | Frontend work | add_update |
| john | 2024-05-06 | API integration | update_entry |

Supported actions: `add_update`, `update_entry`, `delete_entry`

## 🔌 API Endpoints

### `GET /`
Health check endpoint
- **Response**: `{ "message": "MCP Employee Bot Running ✅" }`

### `POST /chat`
Process natural language queries
- **Request Body**: `{ "question": "your question here" }`
- **Response**: `{ "response": "result text" }`

### `POST /upload`
Upload and process Excel files
- **Request**: multipart/form-data with file
- **Response**: `{ "response": "result text" }`

## 🧠 How It Works

1. **User Input**: User types a question or uploads a file
2. **Intent Extraction**: Groq AI (coordinator.py) parses the input and extracts:
   - Intent (add_update, update_entry, delete_entry, get_entry, list_entries, bulk_operations)
   - Employee name
   - Date (natural language)
   - Work description
3. **Date Normalization**: Natural dates converted to standard format
4. **Validation**: validator.py checks the request and determines the operation
5. **Execution**: excel_tools.py performs the Excel operation
6. **Response**: Result returned to the frontend and displayed

## 🗂️ Data Storage

Data is stored in `backend/data/daily_updates.xlsx`:
- Each employee has a separate worksheet
- Columns: `Date`, `Update`
- Automatically creates sheets for new employees

## 🤖 AI Model

The system uses **Groq's llama-3.1-8b-instant** model for:
- Natural language understanding
- Intent classification
- Entity extraction (employee names, dates, actions)
- Context-aware operation detection

## 🔒 CORS Configuration

The backend allows all origins by default. For production, update CORS settings in `main.py`:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Restrict to your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

## 🐛 Troubleshooting

**Backend won't start:**
- Ensure virtual environment is activated
- Check that all dependencies are installed
- Verify `.env` file exists with valid `GROQ_API_KEY`

**Frontend can't connect to backend:**
- Verify backend is running on `http://localhost:8000`
- Check CORS configuration
- Inspect browser console for errors

**AI responses are incorrect:**
- Check Groq API key is valid
- Ensure internet connection for API calls
- Review the prompt in `coordinator.py`

**Excel file errors:**
- Ensure `data/` directory exists
- Check file permissions
- Verify openpyxl is installed

## 📝 License

This project is for internal use. All rights reserved.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## 📧 Support

For issues and questions, please create an issue in the repository.

---

Built with ❤️ using FastAPI, React, and Groq AI
