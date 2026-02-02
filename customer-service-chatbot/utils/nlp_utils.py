"""
NLP Utility Functions
Provides text preprocessing and natural language processing capabilities
"""

import re
import config

# Optional NLTK imports
if config.USE_NLTK:
    try:
        import nltk
        from nltk.corpus import stopwords
        from nltk.tokenize import word_tokenize
        
        # Download required NLTK data (run once)
        try:
            nltk.data.find('tokenizers/punkt')
        except LookupError:
            nltk.download('punkt', quiet=True)
        
        try:
            nltk.data.find('corpora/stopwords')
        except LookupError:
            nltk.download('stopwords', quiet=True)
            
        STOP_WORDS = set(stopwords.words('english'))
    except ImportError:
        print("Warning: NLTK not installed. Install with: pip install nltk")
        config.USE_NLTK = False


def preprocess_text(text):
    """
    Preprocess user input text
    
    Steps:
    1. Convert to lowercase
    2. Remove special characters and punctuation
    3. Remove extra whitespace
    
    Args:
        text (str): Raw user input
        
    Returns:
        str: Cleaned and preprocessed text
    """
    if not text:
        return ""
    
    # Convert to lowercase
    text = text.lower()
    
    # Remove URLs
    text = re.sub(r'http\S+|www.\S+', '', text)
    
    # Remove email addresses
    text = re.sub(r'\S+@\S+', '', text)
    
    # Remove special characters and punctuation (keep spaces)
    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
    
    # Remove extra whitespace
    text = ' '.join(text.split())
    
    return text


def tokenize(text):
    """
    Tokenize text into individual words
    
    Args:
        text (str): Input text
        
    Returns:
        list: List of tokens (words)
    """
    if config.USE_NLTK:
        return word_tokenize(text)
    else:
        # Simple split-based tokenization
        return text.split()


def remove_stopwords(tokens):
    """
    Remove common stopwords from token list
    
    Args:
        tokens (list): List of word tokens
        
    Returns:
        list: Filtered tokens without stopwords
    """
    if config.USE_NLTK:
        return [word for word in tokens if word.lower() not in STOP_WORDS]
    else:
        # Basic stopwords list (if NLTK not available)
        basic_stopwords = {
            'i', 'me', 'my', 'myself', 'we', 'our', 'ours', 'ourselves',
            'you', 'your', 'yours', 'yourself', 'yourselves', 'he', 'him',
            'his', 'himself', 'she', 'her', 'hers', 'herself', 'it', 'its',
            'itself', 'they', 'them', 'their', 'theirs', 'themselves',
            'what', 'which', 'who', 'whom', 'this', 'that', 'these', 'those',
            'am', 'is', 'are', 'was', 'were', 'be', 'been', 'being',
            'have', 'has', 'had', 'having', 'do', 'does', 'did', 'doing',
            'a', 'an', 'the', 'and', 'but', 'if', 'or', 'because', 'as',
            'until', 'while', 'of', 'at', 'by', 'for', 'with', 'about',
            'against', 'between', 'into', 'through', 'during', 'before',
            'after', 'above', 'below', 'to', 'from', 'up', 'down', 'in',
            'out', 'on', 'off', 'over', 'under', 'again', 'further',
            'then', 'once'
        }
        return [word for word in tokens if word.lower() not in basic_stopwords]


def calculate_similarity(text1, text2):
    """
    Calculate simple word overlap similarity between two texts
    
    Args:
        text1 (str): First text
        text2 (str): Second text
        
    Returns:
        float: Similarity score (0-1)
    """
    words1 = set(tokenize(preprocess_text(text1)))
    words2 = set(tokenize(preprocess_text(text2)))
    
    if not words1 or not words2:
        return 0.0
    
    intersection = words1.intersection(words2)
    union = words1.union(words2)
    
    return len(intersection) / len(union)
