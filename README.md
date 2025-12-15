# 🌦️ GaiaNet Climate Update - Multi-Service Weather Application

A comprehensive React Native and Python-based weather application that provides AI-generated weather blogs, climate podcasts, tsunami detection, real-time weather data, and automated Twitter posts.

![License](https://img.shields.io/badge/license-0BSD-blue.svg)
![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![React Native](https://img.shields.io/badge/react--native-0.81.4-blue.svg)
![Expo](https://img.shields.io/badge/expo-~54.0-blue.svg)

## 📋 Table of Contents

- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Running the Application](#-running-the-application)
- [API Endpoints](#-api-endpoints)
- [Project Structure](#-project-structure)
- [Troubleshooting](#-troubleshooting)
- [Contributing](#-contributing)
- [License](#-license)

## ✨ Features

### 📝 Weather Blog Generator
- AI-powered weather blog creation using CrewAI
- Multi-agent system with specialized roles (Weather Analyst, Air Quality Specialist, Content Writer)
- AI-generated weather images using Stability AI
- PDF export functionality
- Historical weather trend analysis

### 🎙️ Climate Podcast
- AI-generated podcast scripts using LLaMA 3.3 (via Groq)
- Text-to-speech conversion using Google TTS (gTTS)
- In-app audio playback with play/pause/stop controls
- Natural, conversational weather reports

### 🌊 Tsunami Detection
- Real-time earthquake monitoring from USGS
- Indian Ocean tsunami risk assessment
- Magnitude and depth-based risk calculation
- Customizable time range monitoring (1-24 hours)

### 🌡️ Weather Data
- Current weather conditions
- Air quality index (AQI) monitoring
- 30-day historical weather data
- Temperature, humidity, wind speed, UV index

### 🐦 Twitter Integration
- Automated weather tweet generation
- AI-powered story-like weather posts
- Image attachment support
- Direct posting to Twitter

## 🛠️ Tech Stack

### Frontend
- **React Native** - Mobile app framework
- **Expo** - Development platform
- **expo-av** - Audio playback

### Backend
- **Python 3.8+** - Backend language
- **Flask** - Web framework
- **CrewAI** - Multi-agent AI framework
- **Groq API** - LLaMA 3.3 for text generation
- **gTTS** - Google Text-to-Speech
- **Tweepy** - Twitter API integration
- **Stability AI** - Image generation
- **WeatherAPI** - Weather data provider

## 📦 Prerequisites

Before you begin, ensure you have the following installed:

- **Node.js** (v16 or higher)
- **Python** (3.8 or higher)
- **npm** or **yarn**
- **Expo CLI** (installed globally)
- **Git**

### Required API Keys

You'll need to obtain the following API keys:

1. **WeatherAPI** - [Get API Key](https://www.weatherapi.com/)
2. **Groq API** - [Get API Key](https://console.groq.com/)
3. **OpenAI API** - [Get API Key](https://platform.openai.com/)
4. **Twitter API** - [Get API Keys](https://developer.twitter.com/)
   - API Key
   - API Key Secret
   - Access Token
   - Access Token Secret

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/gaianet-climate-update.git
cd gaianet-climate-update
```

### 2. Install Frontend Dependencies

```bash
npm install
```

### 3. Install Backend Dependencies

```bash
cd Python_part
python -m venv .venv
# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

## ⚙️ Configuration

### 1. Update Network Configuration

Edit `App.js` and update the `BASE_URL` with your local IP address:

```javascript
// Line 20 in App.js
const BASE_URL = "http://YOUR_LOCAL_IP:5000";
```

To find your local IP:
- **Windows**: Run `ipconfig` and look for IPv4 Address
- **macOS/Linux**: Run `ifconfig` or `ip addr`

### 2. Configure Environment Variables

Navigate to `Python_part` directory and edit the `.env` file:

```env
# Weather API
WEATHER_API_KEY=your_weatherapi_key_here

# Groq API
GROQ_API_KEY=your_groq_api_key_here

# OpenAI API
OPENAI_API_KEY=your_openai_api_key_here

# Twitter API
TWITTER_API_KEY=your_twitter_api_key_here
TWITTER_API_KEY_SECRET=your_twitter_api_key_secret_here
TWITTER_ACCESS_TOKEN=your_twitter_access_token_here
TWITTER_ACCESS_TOKEN_SECRET=your_twitter_access_token_secret_here
```

## 🏃 Running the Application

### 1. Start the Backend Server

Open a terminal and navigate to the `Python_part` directory:

```bash
cd Python_part
# Activate virtual environment
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # macOS/Linux

python unified_backend.py
```

The backend will start on `http://localhost:5000`

### 2. Start the Frontend App

Open a **new terminal** in the project root directory:

```bash
npm start
```

This will start the Expo development server.

### 3. Run on Your Device

**Option 1: Expo Go App (Recommended)**
1. Install **Expo Go** on your mobile device
   - [iOS App Store](https://apps.apple.com/app/expo-go/id982107779)
   - [Google Play Store](https://play.google.com/store/apps/details?id=host.exp.exponent)
2. Scan the QR code displayed in the terminal

**Option 2: Emulator/Simulator**
- Press `a` for Android emulator
- Press `i` for iOS simulator (macOS only)

**Option 3: Web Browser**
- Press `w` to open in web browser

## 🌐 API Endpoints

The backend provides the following REST API endpoints:

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/weather_blog` | GET | Generate AI weather blog with image and PDF |
| `/api/podcast` | GET | Generate podcast script only |
| `/api/podcast/audio` | GET | Generate podcast with audio file |
| `/api/tsunami` | GET | Fetch tsunami risk data (param: `hours`) |
| `/api/weather` | GET | Get current weather and historical data |
| `/api/twitter` | GET | Generate and post weather tweet |
| `/api/cities` | GET | List available cities |
| `/static/<filename>` | GET | Serve static files (images, PDFs, audio) |

### Example Requests

```bash
# Get weather blog for a specific city
curl "http://localhost:5000/api/weather_blog?city=Mumbai"

# Check tsunami activity for last 6 hours
curl "http://localhost:5000/api/tsunami?hours=6"

# Generate podcast with audio
curl "http://localhost:5000/api/podcast/audio?city=Delhi"
```

## 📁 Project Structure

```
gaianet-climate-update/
├── App.js                  # Main React Native application
├── package.json            # Frontend dependencies
├── app.json               # Expo configuration
├── index.js               # Entry point
├── assets/                # Images and static assets
├── Python_part/           # Backend directory
│   ├── unified_backend.py # Main Flask server
│   ├── blog_gen2.py       # Blog generation with CrewAI
│   ├── podcast.py         # Podcast generation
│   ├── tsunami_detector.py # Tsunami detection logic
│   ├── twitter.py         # Twitter integration
│   ├── requirements.txt   # Python dependencies
│   └── .env              # Environment variables
└── README.md             # This file
```

## 🐛 Troubleshooting

### Backend Issues

**Problem**: `ModuleNotFoundError`
```bash
# Solution: Ensure virtual environment is activated and dependencies installed
.venv\Scripts\activate
pip install -r requirements.txt
```

**Problem**: API key errors
```bash
# Solution: Verify .env file has correct API keys
# Make sure there are no quotes around the keys
```

**Problem**: Audio generation fails
```bash
# Solution: gTTS requires internet connection
# Check your internet connectivity
```

### Frontend Issues

**Problem**: "Network request failed"
```bash
# Solution: Update BASE_URL in App.js with your correct local IP
# Ensure backend is running on port 5000
```

**Problem**: Expo app won't connect
```bash
# Solution: Ensure your phone and computer are on the same WiFi network
# Try restarting the Expo dev server with 'r' in terminal
```

**Problem**: Audio not playing
```bash
# Solution: Make sure expo-av is installed
npm install expo-av
```

## 🎨 Features in Detail

### Weather Blog
- Uses CrewAI's multi-agent system
- Agents: Weather Analyst, Air Quality Specialist, Content Writer
- Generates engaging, informative blog posts
- Creates contextual images using AI
- Exports to PDF format

### Climate Podcast
- LLaMA 3.3 generates natural, varied scripts
- Google TTS converts text to speech
- In-app audio player with full controls
- Read-along feature with script display

### Tsunami Detection
- Monitors USGS earthquake data
- Calculates tsunami risk for Indian Ocean
- Considers magnitude, depth, and location
- Real-time alerts for high-risk events

### Twitter Integration
- Generates story-like weather updates
- Includes weather images
- Automatic posting to Twitter
- 280-character limit compliance

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the 0BSD License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **WeatherAPI** for weather data
- **Groq** for LLaMA API access
- **CrewAI** for multi-agent framework
- **Expo** for React Native development platform
- **gTTS** for text-to-speech conversion

## 📧 Contact

For questions or support, please open an issue on GitHub.

---

**Made with ❤️ for climate awareness**
