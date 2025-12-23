# Resume Keyword Matching System

## 📄 Project Overview
An intelligent document processing system that extracts and matches keywords from resumes (PDF/DOCX) to help HR professionals quickly identify candidate qualifications.

## ✨ Features
- **Multi-format Support**: Process both PDF and DOCX files
- **Keyword Extraction**: Intelligent keyword matching algorithm
- **Batch Processing**: Handle multiple resumes simultaneously
- **Web Interface**: User-friendly Flask application
- **Case-insensitive Matching**: Flexible keyword detection
- **Upload Management**: Organized file storage system

## 🛠️ Technology Stack
- **Backend**: Python, Flask
- **Document Processing**: PyPDF2, docx2txt
- **Web Framework**: Flask with Werkzeug
- **File Handling**: Secure filename processing

## 🚀 Installation

### Prerequisites
```bash
Python 3.7+
pip
```

### Setup
```bash
# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py
```

Access at: `http://localhost:5000`

## 📁 Project Structure
```
├── app.py              # Flask application
├── practice.py         # File processing logic
├── pr1.py             # Keyword matching functions
├── read.py            # PDF/DOCX readers
├── templates/
│   ├── upload_folder.html  # Upload interface
│   └── file_contents.html  # Results display
└── uploads/           # Temporary file storage
```

## 💡 How It Works

### 1. Upload Resumes
- Drag and drop or select resume files
- Supports PDF and DOCX formats
- Multiple file upload support

### 2. Enter Keywords
- Comma-separated keyword list
- Automatic case variation matching
- Flexible search criteria

### 3. View Results
- Matched keywords per resume
- Match count statistics
- Organized results display

## 🎯 Usage Example

### Web Interface
1. Navigate to homepage
2. Click "Choose Files" and select resumes
3. Enter keywords: `python, machine learning, data science`
4. Click "Upload and Analyze"
5. View matched keywords for each resume

### Keywords Format
```
python, ml, data analysis, flask, sql
```

## 🔧 Configuration

### Allowed File Types
```python
ALLOWED_EXTENSIONS = {'pdf', 'docx'}
```

### Upload Folder
```python
UPLOAD_FOLDER = 'uploads'
```

## 📊 Output Format
```
Resume Name: john_doe_resume.pdf
Matched Keywords: ['Python', 'Machine Learning', 'Flask', 'SQL']
Match Count: 4
```

## 🛡️ Security Features
- Secure filename handling
- File type validation
- Temporary storage with auto-cleanup
- No permanent file storage

## 🔄 Workflow
1. User uploads resume files
2. System clears previous uploads
3. Files are securely stored
4. Text extraction (PDF/DOCX)
5. Keyword matching algorithm
6. Results displayed to user

## 📈 Use Cases
- **HR Screening**: Quick candidate filtering
- **Recruitment**: Skill-based sorting
- **Talent Acquisition**: Match job requirements
- **Resume Parsing**: Extract qualifications

## 🎨 Customization
- Modify keyword matching algorithm in `pr1.py`
- Customize file readers in `read.py`
- Update UI templates in `templates/`

## 🐛 Troubleshooting

### Common Issues
1. **File not reading**: Check file format (PDF/DOCX)
2. **No matches**: Verify keyword spelling
3. **Upload fails**: Check file size and format

## 🔐 Privacy & Data
- Files are temporarily stored during processing
- Automatic cleanup after each session
- No data persistence
- Secure file handling

## 🚀 Future Enhancements
- [ ] Add advanced NLP for better keyword extraction
- [ ] Support for more file formats
- [ ] Ranking system for resume matching
- [ ] Export results to CSV/Excel
- [ ] Machine learning-based skill extraction

## 👨‍💻 Development
This project demonstrates:
- Document processing techniques
- Web application development
- File handling and security
- Text extraction and matching

## 📝 License
MIT License

---
**Note**: Ensure proper file permissions for the uploads directory.
