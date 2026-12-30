⚡ PowerWiseAI – Intelligent Energy Monitoring & Prediction

PowerWiseAI is an AI-assisted electricity monitoring and energy prediction platform designed to help users understand electricity consumption, identify potential wastage and make smarter energy decisions.

🌟 Project Overview

Electricity wastage and unpredictable consumption can increase electricity bills. PowerWiseAI aims to address this problem through an interactive dashboard, simulated appliance monitoring and machine-learning-based energy prediction.

🚀 Key Features

- Energy Prediction: Predicts the next day's energy consumption using Linear Regression.
- Smart Dashboard: Displays energy usage and estimated electricity costs.
- Appliance Monitoring: Simulates the electricity consumption of common household appliances.
- Power Spike Alerts: Demonstrates alerts for unusual increases in power usage.
- AI Energy Advisor: Provides energy-saving suggestions.
- User Authentication: Registration and login with password hashing and JWT authentication.
- Responsive Interface: Supports mobile and desktop screens.
- Light and Dark Modes: Offers two display themes.

🛠️ Technologies Used

Frontend

- HTML
- CSS
- JavaScript

Backend

- Python
- Flask
- Flask-CORS
- Flask-SQLAlchemy
- Flask-Bcrypt
- Flask-JWT-Extended
- Gunicorn

Database

- PostgreSQL

Machine Learning

- Linear Regression

Deployment

- Render
- GitHub

🧠 How It Works

1. The dashboard displays simulated household electricity consumption.
2. Users can switch appliance states to explore changes in consumption.
3. The backend processes historical sample energy data.
4. A Linear Regression model estimates the next day's energy consumption.
5. The dashboard presents predictions and energy-saving suggestions.

🔗 Backend API

Backend URL: https://powerwise-ai-backend-847g.onrender.com/

Prediction Endpoint:
"GET /predict"

The prediction endpoint returns:

- Project name
- Prediction model
- Predicted energy consumption in kWh
- Number of training samples

Authentication Endpoints:

- "POST /register"
- "POST /login"
- "GET /me" (requires a valid JWT)

🔐 Security

- Passwords are hashed using Bcrypt.
- JWT authentication protects the user profile endpoint.
- Database credentials and JWT secrets are configured through environment variables.
- HTTPS is used for deployed connections.

🔮 Future Improvements

- Integration with smart electricity meters.
- Real-time energy monitoring using ESP32 and suitable sensors.
- Improved prediction using larger real-world datasets.
- Advanced appliance-level energy analytics.
- More personalized energy-saving recommendations.

📌 Current Project Status

PowerWiseAI currently demonstrates energy monitoring and prediction using simulated appliance and energy data.

Physical electricity meter integration and real-time hardware monitoring are planned future developments.

---

PowerWiseAI – Making Energy Smarter, One Prediction at a Time.
