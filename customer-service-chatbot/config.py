"""
Configuration file for Customer Service Chatbot
Contains all configurable settings and constants
"""

# Chatbot Settings
CHATBOT_NAME = "CustomerCare Bot"
COMPANY_NAME = "TechStore Inc."
VERSION = "1.0.0"

# Business Information
BUSINESS_HOURS = {
    "weekdays": "Monday to Friday: 9:00 AM - 6:00 PM",
    "saturday": "Saturday: 10:00 AM - 4:00 PM",
    "sunday": "Closed"
}

CONTACT_INFO = {
    "email": "support@techstore.com",
    "phone": "+1-800-123-4567",
    "address": "123 Business Street, Tech City, TC 12345",
    "website": "www.techstore.com"
}

# NLP Settings
USE_NLTK = False  # Set to True to enable NLTK features
CONFIDENCE_THRESHOLD = 0.6

# UI Settings
SEPARATOR = "=" * 70
ENABLE_COLORS = False  # Set to True for colored terminal output

# Exit Commands
EXIT_COMMANDS = ['exit', 'quit', 'bye', 'goodbye']
