-- Sample crops data
INSERT INTO crop_database (crop_name, variety, soil_type, season, duration_days, water_requirement, fertilizer, pesticide, avg_yield, temperature_range, humidity_range) VALUES
('Paddy', 'IR-64', 'Clay', 'Kharif', 120, '1200mm', 'NPK 120-60-60', 'Neem Oil', '4 ton/ha', '25-30°C', '70-80%'),
('Paddy', 'ADT-43', 'Clay', 'Kharif', 120, '1200mm', 'NPK 120-60-60', 'Carbaryl', '4.5 ton/ha', '25-30°C', '70-80%'),
('Maize', 'Hybrid', 'Loamy', 'Kharif', 90, '500-600mm', 'NPK 120-60-40', 'Cypermethrin', '3.5 ton/ha', '20-25°C', '60-70%'),
('Groundnut', 'TMV-2', 'Sandy', 'Summer', 120, '300-400mm', 'DAP 40kg/ha', 'Endosulfan', '2 ton/ha', '25-30°C', '50-60%'),
('Sugarcane', 'Co-86032', 'Black Soil', 'Winter', 365, '1500mm', 'NPK 100-80-80', 'Monocrotophos', '50 ton/ha', '20-28°C', '60-75%'),
('Tomato', 'Hybrid', 'Loamy', 'Winter', 90, '400-500mm', 'NPK 60-60-60', 'Thiamethoxam', '20 ton/ha', '20-25°C', '60-70%'),
('Cotton', 'Hybrid', 'Black Soil', 'Kharif', 210, '600-700mm', 'NPK 80-40-40', 'Profenophos', '15 bales/ha', '20-35°C', '50-70%'),
('Coconut', 'Local', 'Sandy', 'All Year', 730, '1500-2250mm', 'Organic compost', 'Neem Oil', '50 nuts/tree/year', '22-32°C', '60-80%');

-- Sample market prices
INSERT INTO market_prices (crop_name, location, price_per_kg) VALUES
('Paddy', 'Chennai', 50),
('Paddy', 'Coimbatore', 52),
('Paddy', 'Madurai', 51),
('Maize', 'Chennai', 30),
('Maize', 'Coimbatore', 32),
('Groundnut', 'Chennai', 80),
('Groundnut', 'Coimbatore', 85),
('Sugarcane', 'Coimbatore', 45),
('Tomato', 'Chennai', 20),
('Tomato', 'Coimbatore', 22),
('Cotton', 'Chennai', 120),
('Coconut', 'Chennai', 15);