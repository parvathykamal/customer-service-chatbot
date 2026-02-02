"""
Customer Service Chatbot - Main Execution File
Run this file to start the chatbot in VS Code terminal
"""

import sys
from chatbot import CustomerServiceChatbot
import config


def print_header():
    """Display chatbot welcome header"""
    print(config.SEPARATOR)
    print(f"🤖 {config.CHATBOT_NAME.upper()} v{config.VERSION}")
    print(f"Welcome to {config.COMPANY_NAME} Customer Service")
    print(config.SEPARATOR)
    print("\nI can help you with:")
    print("  • Business hours and contact information")
    print("  • Product and service inquiries")
    print("  • Order tracking and delivery status")
    print("  • Returns, refunds, and exchanges")
    print("  • Payment methods and shipping options")
    print("  • General customer support")
    print(f"\nType 'exit', 'quit', or 'goodbye' to end the conversation.")
    print(config.SEPARATOR)
    print()


def print_footer(stats):
    """Display chatbot session summary"""
    print("\n" + config.SEPARATOR)
    print("📊 CHAT SESSION SUMMARY")
    print(config.SEPARATOR)
    print(f"Total messages exchanged: {stats['total_messages']}")
    print(f"Thank you for using {config.CHATBOT_NAME}!")
    print(f"For further assistance, contact us at {config.CONTACT_INFO['email']}")
    print(config.SEPARATOR)


def main():
    """
    Main function to run the chatbot
    """
    try:
        # Display welcome message
        print_header()
        
        # Initialize chatbot
        print("🔧 Initializing chatbot...")
        bot = CustomerServiceChatbot()
        print("✅ Chatbot ready!\n")
        
        # Main conversation loop
        while True:
            try:
                # Get user input
                user_input = input("You: ").strip()
                
                # Handle empty input
                if not user_input:
                    print("Bot: Please type something to continue.\n")
                    continue
                
                # Check for exit commands
                if user_input.lower() in config.EXIT_COMMANDS:
                    response, _ = bot.chat(user_input)
                    print(f"Bot: {response}\n")
                    break
                
                # Get chatbot response
                response, intent = bot.chat(user_input)
                
                # Display response with intent (for debugging - optional)
                if intent:
                    print(f"Bot: {response}")
                    # Uncomment below to see detected intent
                    # print(f"[Intent detected: {intent}]")
                else:
                    print(f"Bot: {response}")
                
                print()  # Empty line for readability
                
            except KeyboardInterrupt:
                print("\n\nBot: Goodbye! Thank you for using our service.")
                break
            except Exception as e:
                print(f"\nBot: Sorry, I encountered an error: {str(e)}")
                print("Please try again.\n")
        
        # Display session statistics
        stats = bot.get_statistics()
        print_footer(stats)
        
    except Exception as e:
        print(f"\n❌ Fatal Error: {str(e)}")
        print("Please check your configuration and try again.")
        sys.exit(1)


if __name__ == "__main__":
    main()
