# 🤖 Customer Service Chatbot

A rule-based customer service chatbot built with Python that uses NLP techniques to handle common customer queries.

## 📋 Project Description

This chatbot simulates a basic customer support system for TechStore Inc., responding to frequently asked questions using keyword-based intent detection and rule-based logic.

## ✨ Features

- **Intent Detection**: Recognizes 12+ different customer intents
- **NLP Processing**: Text preprocessing, tokenization, and stopword removal
- **Multiple Responses**: Varied responses for natural conversation flow
- **Fallback Handling**: Graceful handling of unknown queries
- **Modular Design**: Clean separation of concerns across multiple files
- **JSON Configuration**: Easy-to-edit intents and responses
- **Statistics Tracking**: Session summary and conversation metrics

## 🛠️ Technologies Used

- Python 3.7+
- Regular Expressions (re module)
- JSON for data storage
- NLTK (optional, for advanced NLP)

## 📁 Project Structure

```
customer-service-chatbot/
├── main.py              # Main execution file
├── chatbot.py          # Chatbot logic
├── intents.json        # Intent patterns and responses
├── config.py           # Configuration settings
├── requirements.txt    # Dependencies
├── README.md           # Documentation
└── utils/
    ├── __init__.py
    └── nlp_utils.py    # NLP utilities
```

## 🚀 Installation & Setup

### Step 1: Install Python
Ensure Python 3.7 or higher is installed:
```bash
python --version
```

### Step 2: Extract Project Files
Extract the downloaded ZIP file to your desired location.

### Step 3: Open in VS Code
```bash
# Navigate to project directory
cd customer-service-chatbot

# Open in VS Code
code .
```

### Step 4: Create Virtual Environment (Optional but Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 5: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 6: Run the Chatbot
```bash
python main.py
```

## 💻 Usage

1. Open VS Code in the project directory
2. Open terminal in VS Code (Terminal → New Terminal)
3. Run: `python main.py`
4. Start chatting with the bot
5. Type 'exit', 'quit', or 'goodbye' to end

### Sample Conversation
```
You: Hello
Bot: Hi there! I'm here to assist you. What can I do for you?

You: What are your business hours?
Bot: We are open:
• Monday to Friday: 9:00 AM - 6:00 PM
• Saturday: 10:00 AM - 4:00 PM
• Sunday: Closed

You: How can I track my order?
Bot: To track your order:
1. Visit www.techstore.com/track
2. Enter your order number (format: ORD-XXXXX)
...

You: Thanks
Bot: You're very welcome! Is there anything else I can help you with today?

You: bye
Bot: Goodbye! Thank you for contacting TechStore. Have a great day!
```

## 🎯 Supported Intents

1. **Greeting** - Hello, hi, good morning
2. **Business Hours** - Store timings and schedule
3. **Contact Information** - Phone, email, address
4. **Products** - Product catalog and services
5. **Order Status** - Order tracking and delivery
6. **Return & Refund** - Return policy and refunds
7. **Payment** - Payment methods accepted
8. **Shipping** - Delivery options and costs
9. **Complaints** - Issue reporting and support
10. **Thanks** - Gratitude responses
11. **Goodbye** - Conversation ending
12. **Help** - Bot capabilities overview

## 🔧 Configuration

Edit `config.py` to customize:
- Company information
- Business hours
- Contact details
- NLP settings
- Enable/disable NLTK features

## 📊 NLP Techniques Used

1. **Text Preprocessing**
   - Lowercase conversion
   - Punctuation removal
   - Special character filtering
   - Whitespace normalization

2. **Tokenization**
   - Word-level tokenization
   - Split-based or NLTK-based

3. **Stopword Removal** (Optional)
   - Removes common words (the, is, at, etc.)
   - Improves intent matching accuracy

4. **Intent Detection**
   - Keyword matching
   - Token overlap calculation
   - Confidence scoring

## 🎓 Academic Information

**Course**: Natural Language Processing / AI Project  
**Topic**: Chatbot Development with Rule-Based NLP  
**Difficulty**: Beginner-Intermediate  
**Time Required**: 4-6 hours

### Learning Outcomes
- Understanding chatbot architecture
- NLP preprocessing techniques
- Intent recognition systems
- Python file organization
- JSON data handling

## 🐛 Troubleshooting

**Issue**: NLTK data not found
```bash
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"
```

**Issue**: Module not found
```bash
pip install -r requirements.txt
```

**Issue**: JSON decode error
- Check `intents.json` for syntax errors
- Validate JSON at jsonlint.com

## 📝 Future Enhancements

- [ ] Machine learning-based intent classification
- [ ] Sentiment analysis
- [ ] Multi-language support
- [ ] Database integration for dynamic responses
- [ ] Web interface using Flask
- [ ] Conversation context management
- [ ] Spell correction
- [ ] Voice interface

## 👨‍💻 Author

Student Project - Customer Service Chatbot  
Version 1.0.0

## 📄 License

This project is created for educational purposes.

---

## 📧 Support

For questions or issues, please contact:
- Email: support@techstore.com
- Documentation: See README.md
- Code Comments: Check individual files
