import requests
import random
import tweepy
import os
from dotenv import load_dotenv  # Import dotenv to load environment variables

# --- Load Environment Variables ---
# This looks for a .env file in the current directory and loads the variables
load_dotenv()

# --- Retrieve API Keys ---
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Twitter Keys
TWITTER_API_KEY = os.getenv("TWITTER_API_KEY")
TWITTER_API_KEY_SECRET = os.getenv("TWITTER_API_KEY_SECRET")
TWITTER_ACCESS_TOKEN = os.getenv("TWITTER_ACCESS_TOKEN")
TWITTER_ACCESS_TOKEN_SECRET = os.getenv("TWITTER_ACCESS_TOKEN_SECRET")

# Validate that keys are loaded (Optional but recommended)
if not all([WEATHER_API_KEY, GROQ_API_KEY, TWITTER_API_KEY, TWITTER_API_KEY_SECRET, TWITTER_ACCESS_TOKEN, TWITTER_ACCESS_TOKEN_SECRET]):
    raise ValueError("Error: One or more API keys are missing. Please check your .env file.")

CITIES = ["Chennai", "Delhi", "Bengaluru", "Mumbai", "Kolkata", "Hyderabad"]

def get_detailed_weather(city):
    """Fetch detailed weather + air quality data for a city"""
    url = f"http://api.weatherapi.com/v1/current.json?key={WEATHER_API_KEY}&q={city},India&aqi=yes"
    response = requests.get(url)
    
    if response.status_code != 200:
        print(f"❌ Error fetching weather data: {response.text}")
        return None

    data = response.json()

    weather = {
        'city': data['location']['name'],
        'region': data['location']['region'],
        'country': data['location']['country'],
        'local_time': data['location']['localtime'],
        'temp_c': data['current']['temp_c'],
        'feels_like_c': data['current']['feelslike_c'],
        'condition': data['current']['condition']['text'],
        'wind_kph': data['current']['wind_kph'],
        'humidity': data['current']['humidity'],
        'uv': data['current']['uv'],
        'aqi_us': data['current']['air_quality']['us-epa-index'],
        'pm2_5': data['current']['air_quality']['pm2_5'],
        'pm10': data['current']['air_quality']['pm10']
    }
    return weather

def generate_story_tweet_with_groq(weather_data):
    """Generate a descriptive, story-like weather tweet using Groq API"""
    url = "https://api.groq.com/openai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    prompt = f"""
    Write a descriptive, story-like weather update for {weather_data['city']}, India.

    Your task is to create a single, evocative paragraph of about 6 to 7 lines (max 280 characters for Twitter). Don't just list the facts; weave them into a narrative that paints a picture of the city's atmosphere.

    - Start by setting the scene based on the weather condition: '{weather_data['condition']}'.
    - Naturally mention the temperature ({weather_data['temp_c']}°C) and the "feels like" temperature ({weather_data['feels_like_c']}°C) as part of the story.
    - Subtly comment on the air quality (AQI is {weather_data['aqi_us']}) and what it means for being outdoors.
    - The tone should be personal and immersive, as if a local is describing their experience.
    - Conclude the paragraph with 3-4 fitting hashtags.

    CURRENT WEATHER DATA:
    - City: {weather_data['city']}
    - Temperature: {weather_data['temp_c']}°C
    - Feels Like: {weather_data['feels_like_c']}°C
    - Condition: {weather_data['condition']}
    - Air Quality Index (US EPA): {weather_data['aqi_us']}
    """

    payload = {
        "model": "llama-3.3-70b-versatile",
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.8,
        "max_tokens": 300 
    }

    response = requests.post(url, headers=headers, json=payload)
    
    if response.status_code != 200:
        print(f"❌ Error generating text with Groq: {response.text}")
        return "Weather update unavailable."

    result = response.json()
    return result['choices'][0]['message']['content']

def generate_image(prompt):
    """Generate an AI image from Pollinations API and return the filename"""
    # URL encode the prompt to ensure special characters don't break the URL
    safe_prompt = requests.utils.quote(prompt)
    url = f"https://image.pollinations.ai/prompt/{safe_prompt}"
    
    response = requests.get(url)
    filename = "weather_image.png"
    
    if response.status_code == 200:
        with open(filename, "wb") as f:
            f.write(response.content)
        return filename
    else:
        print("❌ Error fetching image from Pollinations.")
        return None

def main():
    # --- Twitter API Authentication ---
    try:
        # Authenticate to Twitter using OAuth 1.0a (User Context)
        client = tweepy.Client(
            consumer_key=TWITTER_API_KEY,
            consumer_secret=TWITTER_API_KEY_SECRET,
            access_token=TWITTER_ACCESS_TOKEN,
            access_token_secret=TWITTER_ACCESS_TOKEN_SECRET
        )

        # For media upload, you also need an API v1.1 compatible object
        auth_v1 = tweepy.OAuth1UserHandler(
            TWITTER_API_KEY, TWITTER_API_KEY_SECRET,
            TWITTER_ACCESS_TOKEN, TWITTER_ACCESS_TOKEN_SECRET
        )
        api_v1 = tweepy.API(auth_v1)

        print("✅ Twitter authentication successful!")

    except tweepy.errors.TweepyException as e:
        print(f"❌ Error during Twitter authentication: {e}")
        return 
    except Exception as e:
        print(f"❌ An unexpected error occurred during Twitter authentication: {e}")
        return

    # --- Weather Data & Story Generation ---
    city = random.choice(CITIES)
    print(f"\n📍 Selected City: {city}")

    print("🔄 Fetching current weather data...")
    current = get_detailed_weather(city)

    if not current:
        return

    print(f"\n📊 Weather Data for {city}:")
    print(f"🌡 Temp: {current['temp_c']}°C (Feels like {current['feels_like_c']}°C)")
    print(f"💨 Wind: {current['wind_kph']} km/h")
    print(f"💧 Humidity: {current['humidity']}%")
    print(f"☀ UV Index: {current['uv']}")
    print(f"🏭 AQI (US EPA): {current['aqi_us']} | PM2.5: {current['pm2_5']} | PM10: {current['pm10']}")

    print("\n✍ Generating story-like tweet with Groq AI...")
    story_tweet_text = generate_story_tweet_with_groq(current)

    print("\n" + "=" * 70)
    print("📝 GENERATED WEATHER STORY TWEET")
    print("=" * 70)
    print(story_tweet_text)
    print("=" * 70)

    # --- Image Generation ---
    print(f"\n🎨 Generating AI image...")
    image_prompt = f"{current['condition']} weather in {city}, India, realistic photo"
    image_path = generate_image(image_prompt)
    
    if image_path:
        print(f"🖼 Image saved as: {image_path}")

        # --- Post to Twitter ---
        print("\n🚀 Attempting to post to Twitter with image...")
        try:
            # 1. Upload the image to Twitter
            media = api_v1.media_upload(image_path)
            media_id = media.media_id
            print(f"🖼 Image uploaded to Twitter. Media ID: {media_id}")

            # Ensure the tweet text is within Twitter's 280 character limit
            if len(story_tweet_text) > 280:
                print("⚠️ Warning: Tweet text exceeds 280 characters. Truncating for Twitter.")
                story_tweet_text = story_tweet_text[:277] + "..."

            # 2. Post the tweet with the uploaded media
            response = client.create_tweet(text=story_tweet_text, media_ids=[media_id])

            print(f"\n✅ Tweet posted successfully!")
            print(f"Tweet ID: {response.data['id']}")
            
            # Note: client.get_me() uses an extra API call. Removed to save rate limits, 
            # but you can add it back if you need the username dynamically.
            print(f"View your tweet on your profile!")

            # Optional: Clean up the generated image file
            # os.remove(image_path)

        except tweepy.errors.TweepyException as e:
            print(f"❌ Error during Twitter posting: {e}")
        except Exception as e:
            print(f"❌ An unexpected error occurred during Twitter posting: {e}")
    else:
        print("❌ Image generation failed. Skipping Twitter post.")

# Run the system
if __name__ == "__main__":
    main()