# Professional Ratio Calculator

A comprehensive web-based ratio calculator with measurement conversions and scaling capabilities. Built with Flask and modern web technologies.

## Features

### 🔢 Ratio Calculations
- Calculate decimal ratios with high precision
- Generate simplified ratios (e.g., 16:9, 4:3)
- Display percentage ratios
- Support for scaling dimensions

### 📏 Measurement Units Support
- **Pixels (px)** - Digital display unit
- **Centimeters (cm)** - Metric length unit
- **Millimeters (mm)** - Metric length unit
- **Meters (m)** - Metric length unit
- **Inches (in)** - Imperial length unit
- **Points (pt)** - Typography unit
- **Picas (pc)** - Typography unit
- **Em units (em)** - Relative CSS unit
- **Rem units (rem)** - Relative CSS unit
- **Viewport units (vw, vh)** - CSS viewport units
- **Feet (ft)** - Imperial length unit
- **Yards (yd)** - Imperial length unit

### 🎯 Preset Ratios
- **1:1** - Square format
- **4:3** - Traditional TV/monitor format
- **16:9** - Widescreen format
- **16:10** - Computer monitor format
- **3:2** - Classic photography format
- **5:4** - Traditional computer monitor
- **21:9** - Ultra-wide format
- **2:1** - Panoramic format
- **1.618:1** - Golden ratio

### ⚙️ Advanced Features
- Real-time unit conversions to all supported measurements
- Scaling factor support for proportional resizing
- Responsive web design for mobile and desktop
- Professional user interface with modern styling
- Error handling and input validation
- Loading animations and user feedback

## Installation

1. **Clone or download the project**
2. **Install Python dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```powershell
   python app.py
   ```

4. **Open your web browser and navigate to:**
   ```
   http://localhost:5000
   ```

## Usage

### Basic Ratio Calculation
1. Enter width and height values
2. Select your measurement unit
3. Optionally set a scale factor
4. Click "Calculate Ratio"

### Using Preset Ratios
1. Select a common ratio from the preset buttons
2. Enter a reference dimension (width or height)
3. Choose whether the reference is for width or height
4. Click "Apply Selected Ratio"
5. The dimensions will be automatically calculated and ratio computed

### Understanding Results
- **Original Dimensions**: Your input values
- **Scaled Dimensions**: Dimensions multiplied by scale factor
- **Ratio Analysis**: 
  - Decimal ratio (width ÷ height)
  - Simplified ratio (reduced to lowest terms)
  - Percentage ratio
- **Unit Conversions**: Your dimensions converted to all supported units

## API Endpoints

### POST /calculate
Calculate ratio and conversions for given dimensions.

**Request Body:**
```json
{
    "width": 1920,
    "height": 1080,
    "unit": "px",
    "scale_factor": 1.0
}
```

**Response:**
```json
{
    "original": {"width": 1920, "height": 1080, "unit": "px"},
    "scaled": {"width": 1920, "height": 1080, "unit": "px", "scale_factor": 1.0},
    "ratio": {"decimal": 1.777778, "simplified": "16:9", "percentage": 177.78},
    "conversions": {"cm": {"width": 50.8, "height": 28.58}, ...}
}
```

### POST /preset-ratio
Apply a preset ratio with reference dimension.

**Request Body:**
```json
{
    "ratio": "16:9",
    "reference_dimension": 100,
    "reference_type": "width",
    "unit": "px"
}
```

## Technical Details

### Architecture
- **Backend**: Flask web framework with Python
- **Frontend**: Modern HTML5, CSS3, and JavaScript
- **Styling**: Custom CSS with gradient designs and animations
- **Icons**: Font Awesome for professional iconography

### Conversion Accuracy
- All conversions use industry-standard conversion factors
- High precision decimal calculations using Python's Decimal module
- 96 DPI assumed for pixel-to-physical unit conversions

### Browser Compatibility
- Modern browsers (Chrome, Firefox, Safari, Edge)
- Responsive design for mobile devices
- Progressive enhancement approach

## Development

### Project Structure
```
RatioCalculator/
├── app.py                 # Main Flask application
├── templates/
│   └── index.html        # Main web interface
├── requirements.txt      # Python dependencies
└── README.md            # Project documentation
```

### Key Classes
- **MeasurementConverter**: Handles unit conversions
- **RatioCalculator**: Performs ratio calculations and scaling

### Adding New Units
To add a new measurement unit:
1. Add the conversion factor to `MeasurementConverter.CONVERSIONS`
2. Update the unit description in the HTML template
3. Test the conversions for accuracy

## Examples

### Common Use Cases
1. **Web Design**: Calculate responsive dimensions for different screen sizes
2. **Print Design**: Convert between digital and print measurements
3. **Photography**: Determine crop ratios and print sizes
4. **Architecture**: Scale blueprint dimensions
5. **Engineering**: Convert between metric and imperial units

### Sample Calculations
- **1920×1080 pixels** = 16:9 ratio = 177.78%
- **100cm width with 4:3 ratio** = 75cm height
- **Golden ratio with 500px width** = 309px height

## License

This project is open source and available under the MIT License.

## Support

For issues, questions, or contributions, please refer to the project documentation or contact the development team.

---

*Built with ❤️ using Flask and modern web technologies*