"""
Customer Service Chatbot Logic
Contains the main chatbot class and intent detection logic
"""

import json
import random
from utils.nlp_utils import preprocess_text, tokenize
import config


class CustomerServiceChatbot:
    """
    Main chatbot class that handles intent detection and response generation
    """
    
    def __init__(self, intents_file='intents.json'):
        """
        Initialize the chatbot with intents from JSON file
        
        Args:
            intents_file (str): Path to intents JSON file
        """
        self.intents = self._load_intents(intents_file)
        self.fallback_responses = self.intents.get('fallback_responses', [
            "I'm not sure I understand. Could you rephrase that?"
        ])
        self.conversation_count = 0
        self.last_intent = None
        
    def _load_intents(self, filename):
        """
        Load intents from JSON file
        
        Args:
            filename (str): Path to JSON file
            
        Returns:
            dict: Intents data
        """
        try:
            with open(filename, 'r', encoding='utf-8') as file:
                return json.load(file)
        except FileNotFoundError:
            print(f"Error: {filename} not found!")
            return {"intents": [], "fallback_responses": []}
        except json.JSONDecodeError:
            print(f"Error: Invalid JSON in {filename}")
            return {"intents": [], "fallback_responses": []}
    
    def detect_intent(self, user_input):
        """
        Detect user intent from preprocessed input using keyword matching
        
        Args:
            user_input (str): Preprocessed user input
            
        Returns:
            dict or None: Matched intent object or None
        """
        # Preprocess input
        processed_input = preprocess_text(user_input)
        
        # Tokenize for better matching
        user_tokens = set(tokenize(processed_input))
        
        best_match = None
        highest_score = 0
        
        # Check each intent
        for intent in self.intents.get('intents', []):
            score = 0
            
            # Check if any pattern matches
            for pattern in intent.get('patterns', []):
                pattern_tokens = set(tokenize(preprocess_text(pattern)))
                
                # Calculate word overlap
                if pattern in processed_input:
                    # Exact phrase match (highest priority)
                    score = max(score, 100)
                else:
                    # Token overlap match
                    overlap = len(user_tokens.intersection(pattern_tokens))
                    if overlap > 0:
                        # Calculate similarity score
                        similarity = overlap / max(len(user_tokens), len(pattern_tokens))
                        score = max(score, similarity * 100)
            
            # Update best match if this intent has higher score
            if score > highest_score:
                highest_score = score
                best_match = intent
        
        # Return match only if confidence threshold is met
        if highest_score >= config.CONFIDENCE_THRESHOLD * 100:
            return best_match
        
        return None
    
    def get_response(self, intent):
        """
        Get appropriate response for detected intent
        
        Args:
            intent (dict or None): Detected intent
            
        Returns:
            str: Response message
        """
        if intent:
            responses = intent.get('responses', [])
            if responses:
                return random.choice(responses)
        
        # Fallback response
        return random.choice(self.fallback_responses)
    
    def chat(self, user_input):
        """
        Main chat function - processes input and generates response
        
        Args:
            user_input (str): User's message
            
        Returns:
            tuple: (response, intent_tag)
        """
        self.conversation_count += 1
        
        # Detect intent
        intent = self.detect_intent(user_input)
        
        # Store last intent for context
        if intent:
            self.last_intent = intent.get('tag')
        
        # Get response
        response = self.get_response(intent)
        
        return response, self.last_intent
    
    def get_statistics(self):
        """
        Get chatbot statistics
        
        Returns:
            dict: Statistics about the conversation
        """
        return {
            'total_messages': self.conversation_count,
            'last_intent': self.last_intent,
            'total_intents': len(self.intents.get('intents', []))
        }
