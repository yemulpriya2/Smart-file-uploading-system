Smart File Uploading System

A production-oriented Django backend application that securely processes uploaded documents by validating files, extracting metadata, detecting duplicate uploads using SHA-256 hashing, organizing storage dynamically, and maintaining processing logs. The project follows clean architecture principles by separating business logic into service and utility layers, making it scalable and maintainable.

---

Business Problem

Organizations such as HR companies, financial institutions, legal firms, and SaaS platforms receive thousands of files every day, including resumes, invoices, contracts, reports, and supporting documents.

Managing these uploads manually creates several challenges:

- Duplicate file uploads
- Invalid or unsupported file formats
- Large file storage management
- Poor organization of uploaded documents
- Missing processing history
- Lack of audit logs
- Difficult debugging and maintenance

This project automates the document upload and processing workflow while following production-ready backend development practices.

---

 Solution

The Smart File Uploading System provides an automated backend workflow that:

- Accepts document uploads
- Validates file size and file type
- Generates SHA-256 hashes for duplicate detection
- Extracts metadata such as file size, extension, and MIME type
- Stores files using structured upload paths
- Tracks document processing status
- Maintains application logs
- Provides analytics for uploaded documents
- Supports future integration with cloud storage and background processing

---

 Features

File Upload

- Secure document upload
- Organized storage structure
- Dynamic upload paths

Validation

- File size validation
- File extension validation
- MIME type detection

Duplicate Detection

- SHA-256 hashing
- Duplicate prevention
- Unique file identification

Metadata Extraction

- File size
- Extension
- MIME type
- Upload timestamp

Analytics Dashboard

- Total uploaded documents
- Processed documents
- Pending documents
- Duplicate documents
- Storage usage statistics
- File type distribution

Logging

- Upload logs
- Duplicate detection logs
- Exception logging

Admin Panel

- Advanced filtering
- Search functionality
- Read-only metadata fields
- Custom list display

Production Architecture

- Service Layer Pattern
- Utility Modules
- Custom Managers
- Validators
- Signals
- Logging Configuration
- Management Commands

---

Tech Stack

- Python
- Django
- SQLite (can be replaced with PostgreSQL)
- Pillow
- Python Dotenv
- Django ORM

---

Installation

Clone the repository

git clone 

Navigate into the project

cd smart-file-uploading-system

Create a virtual environment

python -m venv venv

Activate the virtual environment

venv\Scripts\activate

pip install -r requirements.txt

python manage.py makemigrations

python manage.py migrate

python manage.py runserver


