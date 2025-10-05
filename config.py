# Configuration file for the Ratio Calculator application

class Config:
    """Application configuration"""
    
    # Flask settings
    SECRET_KEY = 'your-secret-key-here-change-in-production'
    DEBUG = True
    HOST = '0.0.0.0'
    PORT = 5000
    
    # Application settings
    APP_NAME = 'Professional Ratio Calculator'
    VERSION = '1.0.0'
    
    # Calculation precision
    DECIMAL_PRECISION = 10
    DISPLAY_PRECISION = 6
    
    # Default values
    DEFAULT_UNIT = 'px'
    DEFAULT_SCALE_FACTOR = 1.0
    DEFAULT_REFERENCE_DIMENSION = 100
    
    # Supported measurement units with descriptions
    MEASUREMENT_UNITS = {
        'px': {'name': 'Pixels', 'category': 'Digital'},
        'cm': {'name': 'Centimeters', 'category': 'Metric'},
        'mm': {'name': 'Millimeters', 'category': 'Metric'},
        'm': {'name': 'Meters', 'category': 'Metric'},
        'in': {'name': 'Inches', 'category': 'Imperial'},
        'ft': {'name': 'Feet', 'category': 'Imperial'},
        'yd': {'name': 'Yards', 'category': 'Imperial'},
        'pt': {'name': 'Points', 'category': 'Typography'},
        'pc': {'name': 'Picas', 'category': 'Typography'},
        'em': {'name': 'Em units', 'category': 'CSS Relative'},
        'rem': {'name': 'Rem units', 'category': 'CSS Relative'},
        'vw': {'name': 'Viewport Width', 'category': 'CSS Viewport'},
        'vh': {'name': 'Viewport Height', 'category': 'CSS Viewport'},
    }
    
    # Common aspect ratios with descriptions
    ASPECT_RATIOS = {
        '1:1': {'description': 'Square format', 'category': 'Square'},
        '4:3': {'description': 'Traditional TV/monitor', 'category': 'Standard'},
        '16:9': {'description': 'Widescreen format', 'category': 'Widescreen'},
        '16:10': {'description': 'Computer monitor', 'category': 'Computer'},
        '3:2': {'description': 'Classic photography', 'category': 'Photography'},
        '5:4': {'description': 'Traditional computer', 'category': 'Computer'},
        '21:9': {'description': 'Ultra-wide format', 'category': 'Ultra-wide'},
        '2:1': {'description': 'Panoramic format', 'category': 'Panoramic'},
        '1.618:1': {'description': 'Golden ratio', 'category': 'Mathematical'},
    }