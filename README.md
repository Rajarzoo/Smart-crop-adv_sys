# Smart Crop Advisory System

**Problem Statement ID:** SIH25010  
**Theme:** Agriculture and Rural Development  
**Category:** Software

## 🌾 Project Overview

The Smart Crop Advisory System is an intelligent agricultural platform designed to empower small and marginal farmers with data-driven insights for crop management. This system leverages machine learning, weather data, and soil analysis to provide personalized crop recommendations, optimize farming practices, and improve agricultural productivity.

## 🎯 Objectives

- Provide intelligent crop recommendations based on soil, weather, and geographical conditions
- Offer real-time weather monitoring and forecasting for agricultural planning
- Enable soil health analysis and fertilizer recommendations
- Support farmers with seasonal crop calendars and yield predictions
- Create a user-friendly interface accessible to farmers with varying technical literacy

## 🚀 Key Features

### 1. **Crop Recommendation Engine**
- ML-powered crop suggestions based on:
  - Soil type and pH levels
  - Weather patterns and rainfall data
  - Geographic location and climate
  - Historical crop performance
- Seasonal crop calendar with optimal planting times
- Yield prediction models for better planning

### 2. **Weather Intelligence**
- Real-time weather data integration
- 7-day weather forecasting
- Weather-based farming advisories
- Climate pattern analysis for long-term planning

### 3. **Soil Analysis Module**
- Comprehensive soil health assessment
- Nutrient level analysis (NPK + micronutrients)
- pH monitoring and recommendations
- Fertilizer suggestion system with cost estimates

### 4. **Farmer Dashboard**
- Intuitive web interface
- Mobile-responsive design
- Multilingual support for local languages
- Offline functionality for rural areas

### 5. **Market Intelligence** (Future Enhancement)
- Crop price forecasting
- Market demand analysis
- Supply chain optimization suggestions

## 🛠️ Technical Stack

### Backend
- **Framework:** Flask (Python)
- **Database:** PostgreSQL with SQLAlchemy ORM
- **Authentication:** JWT-based authentication
- **API:** RESTful API architecture

### Machine Learning
- **Libraries:** scikit-learn, pandas, numpy
- **Models:** Crop recommendation, yield prediction
- **Data Processing:** Weather and soil data analysis

### Frontend (Future Implementation)
- **Framework:** React.js or Vue.js
- **Styling:** Bootstrap/Tailwind CSS
- **State Management:** Redux/Vuex

### External APIs
- Weather data (OpenWeatherMap)
- Soil database integration
- Government agricultural APIs

## 📋 Prerequisites

- Python 3.8 or higher
- PostgreSQL (optional - SQLite for development)
- Git

## ⚡ Quick Start

### 1. Clone the Repository
```bash
git clone <repository-url>
cd DIV
```

### 2. Set up Virtual Environment
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Environment Configuration
```bash
cp .env.example .env
# Edit .env file with your configuration
```

### 5. Run the Application
```bash
python app.py
```

The application will be available at `http://localhost:5000`

## 📚 API Endpoints

### Authentication
- `POST /api/auth/register` - Register new farmer
- `POST /api/auth/login` - Farmer login
- `GET /api/auth/profile` - Get user profile

### Crop Management
- `POST /api/crop/recommend` - Get crop recommendations
- `GET /api/crop/calendar` - Seasonal crop calendar
- `POST /api/crop/yield-prediction` - Predict crop yield

### Weather Services
- `GET /api/weather/current` - Current weather data
- `GET /api/weather/forecast` - Weather forecast
- `GET /api/weather/advisory` - Weather-based advisories

### Soil Analysis
- `POST /api/soil/analyze` - Soil health analysis
- `POST /api/soil/fertilizer-recommendation` - Fertilizer suggestions
- `GET /api/soil/health-monitor` - Soil health monitoring

## 🧪 Testing

Run the test suite:
```bash
pytest
pytest --cov=app tests/  # With coverage
```

## 📁 Project Structure

```
DIV/
├── app/
│   ├── __init__.py
│   └── routes/
│       ├── __init__.py
│       ├── auth.py          # Authentication routes
│       ├── crop.py          # Crop management routes
│       ├── weather.py       # Weather service routes
│       └── soil.py          # Soil analysis routes
├── models/                  # ML models (to be added)
├── tests/                   # Test files (to be added)
├── static/                  # Static files (to be added)
├── templates/               # HTML templates (to be added)
├── app.py                   # Main application file
├── requirements.txt         # Python dependencies
├── .env.example            # Environment variables template
├── .github/
│   └── copilot-instructions.md
└── README.md
```

## 🔧 Configuration

### Environment Variables
Create a `.env` file based on `.env.example`:

```env
SECRET_KEY=your-secret-key-here
JWT_SECRET_KEY=your-jwt-secret-key-here
DATABASE_URL=postgresql://username:password@localhost/crop_advisory_db
OPENWEATHER_API_KEY=your-openweather-api-key
```

### Database Setup
```bash
# For PostgreSQL
createdb crop_advisory_db

# For development with SQLite (default)
# No additional setup required
```

## 🚀 Deployment

### Using Docker (Recommended)
```bash
docker build -t crop-advisory-system .
docker run -p 5000:5000 crop-advisory-system
```

### Manual Deployment
1. Set up production database
2. Configure environment variables
3. Install dependencies
4. Run with production WSGI server (e.g., Gunicorn)

```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Development Guidelines
- Follow PEP 8 for Python code style
- Write unit tests for new features
- Update documentation for API changes
- Ensure mobile responsiveness for UI components

## 📊 Future Enhancements

### Phase 1 (Current)
- ✅ Basic API structure
- ✅ Authentication system
- ✅ Crop recommendation framework
- ✅ Weather integration setup
- ✅ Soil analysis foundation

### Phase 2 (Planned)
- [ ] Machine learning model integration
- [ ] Frontend web application
- [ ] Real weather API integration
- [ ] Database models and migrations
- [ ] Comprehensive testing suite

### Phase 3 (Future)
- [ ] Mobile application (Android/iOS)
- [ ] Multilingual interface
- [ ] Advanced ML models
- [ ] IoT sensor integration
- [ ] Market price integration
- [ ] Government scheme recommendations

## 🛡️ Security

- JWT-based authentication
- Input validation and sanitization
- CORS configuration for API security
- Environment variable protection
- SQL injection prevention through ORM

## 🌐 Supported Regions

Currently optimized for:
- Indian agricultural conditions
- Tropical and subtropical climates
- Small and marginal farm holdings

## 📞 Support & Contact

For technical support or questions:
- Create an issue in this repository
- Contact the development team
- Refer to the API documentation

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Smart India Hackathon 2025
- Agricultural research institutions
- Open-source community
- Weather data providers
- Farming communities for valuable feedback

---

**Built with ❤️ for farmers, by developers who care about sustainable agriculture**