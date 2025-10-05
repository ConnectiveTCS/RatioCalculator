from flask import Flask, render_template, request, jsonify
import math
from decimal import Decimal, getcontext

# Set precision for decimal calculations
getcontext().prec = 10

app = Flask(__name__)

class MeasurementConverter:
    """Handle conversions between different measurement units"""
    
    # Conversion factors to pixels (base unit)
    CONVERSIONS = {
        'px': 1.0,          # Pixels (base unit)
        'cm': 37.7953,      # Centimeters to pixels (96 DPI)
        'mm': 3.77953,      # Millimeters to pixels
        'm': 37795.3,       # Meters to pixels
        'in': 96.0,         # Inches to pixels
        'pt': 1.33333,      # Points to pixels (72 pt = 1 inch)
        'pc': 16.0,         # Picas to pixels (6 pc = 1 inch)
        'em': 16.0,         # Em units (assuming 16px base)
        'rem': 16.0,        # Rem units (assuming 16px base)
        'vw': 1.0,          # Viewport width (relative)
        'vh': 1.0,          # Viewport height (relative)
        'ft': 1152.0,       # Feet to pixels (12 inches)
        'yd': 3456.0,       # Yards to pixels (36 inches)
    }
    
    @classmethod
    def convert(cls, value, from_unit, to_unit):
        """Convert value from one unit to another"""
        if from_unit not in cls.CONVERSIONS or to_unit not in cls.CONVERSIONS:
            return None
        
        # Convert to pixels first, then to target unit
        pixels = value * cls.CONVERSIONS[from_unit]
        result = pixels / cls.CONVERSIONS[to_unit]
        return round(result, 6)
    
    @classmethod
    def get_available_units(cls):
        """Get list of available measurement units"""
        return list(cls.CONVERSIONS.keys())

class RatioCalculator:
    """Handle ratio calculations and scaling operations"""
    
    @staticmethod
    def calculate_ratio(width, height):
        """Calculate the ratio of width to height"""
        if height == 0:
            return None, None
        
        # Calculate decimal ratio
        decimal_ratio = width / height
        
        # Calculate simplified ratio using GCD
        gcd = math.gcd(int(width * 1000), int(height * 1000))
        if gcd > 0:
            simplified_width = int(width * 1000) // gcd
            simplified_height = int(height * 1000) // gcd
            simplified_ratio = f"{simplified_width}:{simplified_height}"
        else:
            simplified_ratio = f"{width}:{height}"
        
        return decimal_ratio, simplified_ratio
    
    @staticmethod
    def scale_dimensions(width, height, scale_factor):
        """Scale dimensions by a given factor"""
        return width * scale_factor, height * scale_factor
    
    @staticmethod
    def get_common_ratios():
        """Get list of common aspect ratios"""
        return {
            "1:1": (1, 1),
            "4:3": (4, 3),
            "16:9": (16, 9),
            "16:10": (16, 10),
            "3:2": (3, 2),
            "5:4": (5, 4),
            "21:9": (21, 9),
            "2:1": (2, 1),
            "1.618:1": (1.618, 1),  # Golden ratio
        }

@app.route('/')
def index():
    """Render the main application page"""
    available_units = MeasurementConverter.get_available_units()
    common_ratios = RatioCalculator.get_common_ratios()
    return render_template('index.html', 
                         available_units=available_units,
                         common_ratios=common_ratios)

@app.route('/calculate', methods=['POST'])
def calculate():
    """Handle ratio calculation requests"""
    try:
        data = request.get_json()
        
        width = float(data.get('width', 0))
        height = float(data.get('height', 0))
        unit = data.get('unit', 'px')
        scale_factor = float(data.get('scale_factor', 1))
        
        if width <= 0 or height <= 0:
            return jsonify({'error': 'Width and height must be positive numbers'})
        
        # Calculate original ratio
        decimal_ratio, simplified_ratio = RatioCalculator.calculate_ratio(width, height)
        
        if decimal_ratio is None:
            return jsonify({'error': 'Invalid dimensions'})
        
        # Scale dimensions if needed
        scaled_width, scaled_height = RatioCalculator.scale_dimensions(width, height, scale_factor)
        
        # Convert to all available units
        conversions = {}
        available_units = MeasurementConverter.get_available_units()
        
        for target_unit in available_units:
            converted_width = MeasurementConverter.convert(scaled_width, unit, target_unit)
            converted_height = MeasurementConverter.convert(scaled_height, unit, target_unit)
            
            if converted_width is not None and converted_height is not None:
                conversions[target_unit] = {
                    'width': converted_width,
                    'height': converted_height
                }
        
        result = {
            'original': {
                'width': width,
                'height': height,
                'unit': unit
            },
            'scaled': {
                'width': scaled_width,
                'height': scaled_height,
                'unit': unit,
                'scale_factor': scale_factor
            },
            'ratio': {
                'decimal': round(decimal_ratio, 6),
                'simplified': simplified_ratio,
                'percentage': round((width / height) * 100, 2) if height != 0 else 0
            },
            'conversions': conversions
        }
        
        return jsonify(result)
        
    except (ValueError, TypeError) as e:
        return jsonify({'error': f'Invalid input: {str(e)}'})
    except Exception as e:
        return jsonify({'error': f'Calculation error: {str(e)}'})

@app.route('/preset-ratio', methods=['POST'])
def preset_ratio():
    """Handle preset ratio selection"""
    try:
        data = request.get_json()
        ratio_key = data.get('ratio')
        reference_dimension = float(data.get('reference_dimension', 100))
        reference_type = data.get('reference_type', 'width')  # 'width' or 'height'
        unit = data.get('unit', 'px')
        
        common_ratios = RatioCalculator.get_common_ratios()
        
        if ratio_key not in common_ratios:
            return jsonify({'error': 'Invalid ratio selection'})
        
        ratio_width, ratio_height = common_ratios[ratio_key]
        
        # Calculate dimensions based on reference
        if reference_type == 'width':
            width = reference_dimension
            height = reference_dimension * (ratio_height / ratio_width)
        else:  # reference_type == 'height'
            height = reference_dimension
            width = reference_dimension * (ratio_width / ratio_height)
        
        result = {
            'width': round(width, 6),
            'height': round(height, 6),
            'unit': unit,
            'ratio': ratio_key
        }
        
        return jsonify(result)
        
    except (ValueError, TypeError) as e:
        return jsonify({'error': f'Invalid input: {str(e)}'})
    except Exception as e:
        return jsonify({'error': f'Calculation error: {str(e)}'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)