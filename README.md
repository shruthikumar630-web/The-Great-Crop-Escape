# 🌾 Agri Insights - Smart Farming System

A comprehensive full-stack web application designed to empower farmers with AI-driven agricultural insights, real-time weather data, market price information, and expert advice.

## 🚀 Features

### For Farmers
- **📊 Farm Dashboard** - Track and manage crops with detailed analytics
- **🌿 Crop Variety Information** - Get crop recommendations based on soil type and season
- **🌦️ Real-time Weather** - Check weather forecasts and get crop suggestions
- **💰 Market Prices** - Check current crop prices in your local markets
- **🤖 AI Assistant** - Ask questions about farming, crops, and get expert advice
- **📈 Weekly Tracking** - Update crop growth and calculate production costs
- **💬 Community Posts** - View updates and advice from agriculture advisers

### For Agriculture Advisers
- **📢 Share Updates** - Post news, advice, and farming tips
- **👥 Reach Farmers** - Direct communication with farming community
- **📊 View Farm Data** - See farming trends and practices

## 🛠️ Tech Stack

### Frontend
- **HTML5** - Semantic markup
- **CSS3** - Responsive design with animations
- **JavaScript** - Interactive features
- **Chart.js** - Data visualization

### Backend
- **Python 3.9+** - Server-side logic
- **Flask** - Web framework
- **SQLAlchemy** - ORM for database management
- **SQLite/MySQL** - Database

### APIs Integrated
- **OpenWeatherMap** - Real-time weather data
- **Government Market Data** - Agricultural market prices

## 📋 Prerequisites

- Python 3.9+
- pip (Python package manager)
- Modern web browser
- Internet connection (for weather and price data)

## 📦 Installation

### 1. Clone Repository
```bash
git clone https://github.com/yourusername/agri-insights.git
cd agri-insights
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Application
```bash
python app.py
```

The application will start at `http://localhost:5000`

## 📁 Project Structure

```
agri-insights/
├── app.py                    # Main Flask application
├── config.py                 # Configuration settings
├── requirements.txt          # Python dependencies
├── agri_insights.db         # SQLite database (auto-created)
│
├── templates/               # HTML templates
│   ├── index.html          # Landing page
│   ├── register.html       # User registration
│   ├── login.html          # User login
│   ├── home.html           # Dashboard home
│   ├── dashboard.html      # Crop management
│   ├── crop_variety.html   # Crop information
│   ├── weather.html        # Weather dashboard
│   ├── market_price.html   # Market prices
│   └── chat_bot.html       # AI assistant
│
├── static/                  # Static files
│   ├── css/
│   │   └── style.css       # Global styles
│   └── js/
│       └── script.js       # Utility scripts
│
└── README.md               # Project documentation
```

## 🔐 User Roles

### Farmer
- Register and login
- Manage crops in dashboard
- Track weekly updates and costs
- View crop variety recommendations
- Check weather and market prices
- Chat with AI assistant
- View adviser posts

### Agriculture Adviser
- Register with adviser credentials
- All farmer features +
- Post updates and advice
- Reach farming community
- Delete own posts

## 🌐 Key Pages

### 1. **Home (Landing)**
- Features showcase
- Government schemes information
- Call-to-action buttons

### 2. **Dashboard**
- Add and manage multiple crops
- Track weekly updates
- Calculate total production costs
- View crop recommendations

### 3. **Crop Variety**
- Filter by soil type and season
- View detailed crop information
- Get farming recommendations

### 4. **Weather**
- Real-time weather data
- 7-day rain forecast
- AI crop recommendations
- Temperature, humidity, wind speed charts

### 5. **Market Price**
- Search crop prices by location
- Current market rates
- Price trends

### 6. **AI Chat Bot**
- Answer farming questions
- Provide crop advice
- Common FAQ section
- 24/7 availability

## 🗄️ Database Models

### User
- Email (unique)
- Password (hashed)
- Role (farmer/adviser)
- Location
- Contact info
- Adviser-specific fields

### Crop
- Crop variety
- Soil type
- Duration
- Land area
- Water facility
- Expected yield
- Total cost tracking

### Weekly Update
- Plant height
- Leaf color
- Fertilizer cost
- Labor cost
- Pest cost
- Seed cost (week 1 only)

### Post
- Author
- Content
- Category
- Timestamp

### Crop Database
- Crop details
- Variety info
- Soil requirements
- Season information
- Yield data

### Market Price
- Crop name
- Location
- Price per kg
- Last updated

## 🌍 Language Support

- **English** 🇬🇧
- **Tamil** 🇮🇳

Change language using the buttons in header on any page.

## 🔄 API Endpoints

### Authentication
- `POST /register` - User registration
- `POST /login` - User login
- `GET /logout` - User logout

### Crops
- `POST /api/add-crop` - Add new crop
- `DELETE /api/delete-crop/<id>` - Delete crop
- `POST /api/add-weekly-update` - Add weekly update
- `GET /api/crop-data` - Get crop database

### Posts
- `POST /api/create-post` - Create post (adviser only)
- `DELETE /api/delete-post/<id>` - Delete post
- `GET /api/get-posts` - Get all posts

### External Data
- `GET /api/market-prices` - Get market prices
- `GET /api/chat` - AI chat

## 🎨 Customization

### Change Colors
Edit `:root` variables in `static/css/style.css`:
```css
:root {
    --primary-color: #1e5128;
    --secondary-color: #4caf50;
    /* ... */
}
```

### Add More Crops
Update `sample_crops` list in `app.py` `init_db()` function.

### Modify Languages
Edit `translations` object in HTML files.

## ⚠️ Important Notes

1. **API Keys**: Add your own OpenWeatherMap API key
2. **Database**: First run creates SQLite database
3. **Security**: Update SECRET_KEY for production
4. **CORS**: Configure if deploying separately