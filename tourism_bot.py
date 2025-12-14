from mistralai.client import MistralClient
from mistralai.models.chat_completion import ChatMessage

# Mistral AI API Key
MISTRAL_API_KEY = "rrFW5n9lGGRcmmdvpDZyLfDdfME5y5CT"

# Initialize Mistral client
client = MistralClient(api_key=MISTRAL_API_KEY)

def get_tourism_info(country):
    """Get tourism information about a country using Mistral AI"""
    
    prompt = f"""You are a knowledgeable tourism expert. Provide comprehensive and engaging tourism information about {country}. 

Please include the following details:
1. Top Tourist Attractions (at least 5 major attractions)
2. Local Cuisine and Must-Try Dishes
3. Cultural Highlights and Traditions
4. Best Time to Visit and Weather
5. Currency and Approximate Budget
6. Language(s) Spoken
7. Travel Tips and Important Information
8. Accommodation Recommendations

Make the response informative, friendly, and engaging."""

    try:
        # Call Mistral AI API
        response = client.chat(
            model="mistral-large-latest",
            messages=[
                ChatMessage(role="user", content=prompt)
            ]
        )
        
        return response.choices[0].message.content
    
    except Exception as e:
        return f"Sorry, I encountered an error: {str(e)}"

def main():
    """Main function to run the Tourism Bot"""
    print("=" * 60)
    print("🌍 TOURISM BOT - Powered by Mistral AI ✈️")
    print("=" * 60)
    print("Welcome! I can provide detailed tourism information about any country.")
    print("Type 'exit' or 'quit' to stop the bot.\n")
    
    while True:
        # Ask user for country name
        country = input("Enter a country name (or 'exit' to quit): ").strip()
        
        # Check if user wants to exit
        if country.lower() in ['exit', 'quit', 'q']:
            print("\nThank you for using Tourism Bot! Safe travels! 🌟")
            break
        
        # Check if input is empty
        if not country:
            print("Please enter a valid country name.\n")
            continue
        
        print(f"\n🔍 Gathering tourism information about {country}...\n")
        
        # Get tourism information
        info = get_tourism_info(country)
        
        # Display the information
        print("-" * 60)
        print(info)
        print("-" * 60)
        print()

if __name__ == "__main__":
    main()
