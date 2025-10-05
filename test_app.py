"""
Simple tests for the Ratio Calculator application
Run with: python test_app.py
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import MeasurementConverter, RatioCalculator
from utils import AdvancedRatioCalculator, GeometryCalculator, validate_dimensions

def test_measurement_converter():
    """Test measurement conversion functionality"""
    print("Testing MeasurementConverter...")
    
    # Test pixel to centimeter conversion
    result = MeasurementConverter.convert(96, 'px', 'cm')
    expected = 96 / 37.7953  # Should be approximately 2.54 cm (1 inch)
    assert abs(result - expected) < 0.01, f"Expected ~2.54, got {result}"
    print("✓ Pixel to CM conversion works")
    
    # Test centimeter to pixel conversion
    result = MeasurementConverter.convert(2.54, 'cm', 'px')
    expected = 2.54 * 37.7953  # Should be approximately 96 pixels
    assert abs(result - 96) < 1, f"Expected ~96, got {result}"
    print("✓ CM to pixel conversion works")
    
    # Test same unit conversion
    result = MeasurementConverter.convert(100, 'px', 'px')
    assert result == 100, f"Expected 100, got {result}"
    print("✓ Same unit conversion works")
    
    print("MeasurementConverter tests passed!\n")

def test_ratio_calculator():
    """Test ratio calculation functionality"""
    print("Testing RatioCalculator...")
    
    # Test 16:9 ratio
    decimal_ratio, simplified_ratio = RatioCalculator.calculate_ratio(1920, 1080)
    expected_decimal = 1920 / 1080
    assert abs(decimal_ratio - expected_decimal) < 0.001, f"Expected {expected_decimal}, got {decimal_ratio}"
    print("✓ Decimal ratio calculation works")
    
    # Test scaling
    scaled_width, scaled_height = RatioCalculator.scale_dimensions(100, 50, 2.0)
    assert scaled_width == 200 and scaled_height == 100, f"Expected (200, 100), got ({scaled_width}, {scaled_height})"
    print("✓ Dimension scaling works")
    
    # Test common ratios
    common_ratios = RatioCalculator.get_common_ratios()
    assert "16:9" in common_ratios, "16:9 ratio not found in common ratios"
    assert common_ratios["16:9"] == (16, 9), f"Expected (16, 9), got {common_ratios['16:9']}"
    print("✓ Common ratios work")
    
    print("RatioCalculator tests passed!\n")

def test_advanced_calculator():
    """Test advanced calculator functionality"""
    print("Testing AdvancedRatioCalculator...")
    
    # Test diagonal calculation
    diagonal = AdvancedRatioCalculator.calculate_diagonal(3, 4)
    expected = 5.0  # 3-4-5 triangle
    assert abs(diagonal - expected) < 0.001, f"Expected 5.0, got {diagonal}"
    print("✓ Diagonal calculation works")
    
    # Test area calculation
    area = AdvancedRatioCalculator.calculate_area(10, 20)
    assert area == 200, f"Expected 200, got {area}"
    print("✓ Area calculation works")
    
    # Test perimeter calculation
    perimeter = AdvancedRatioCalculator.calculate_perimeter(10, 20)
    assert perimeter == 60, f"Expected 60, got {perimeter}"  # 2 * (10 + 20)
    print("✓ Perimeter calculation works")
    
    print("AdvancedRatioCalculator tests passed!\n")

def test_geometry_calculator():
    """Test geometry calculator functionality"""
    print("Testing GeometryCalculator...")
    
    # Test fit to container (contain)
    result = GeometryCalculator.fit_to_container(200, 100, 100, 100, 'contain')
    assert result['scale'] == 0.5, f"Expected scale 0.5, got {result['scale']}"
    assert result['fitted_width'] == 100, f"Expected fitted_width 100, got {result['fitted_width']}"
    print("✓ Fit to container (contain) works")
    
    print("GeometryCalculator tests passed!\n")

def test_validation():
    """Test input validation"""
    print("Testing validation...")
    
    # Test valid dimensions
    valid, message = validate_dimensions(100, 50)
    assert valid, f"Valid dimensions rejected: {message}"
    print("✓ Valid dimensions accepted")
    
    # Test invalid dimensions
    valid, message = validate_dimensions(-100, 50)
    assert not valid, "Negative dimensions should be rejected"
    print("✓ Negative dimensions rejected")
    
    valid, message = validate_dimensions(0, 50)
    assert not valid, "Zero dimensions should be rejected"
    print("✓ Zero dimensions rejected")
    
    print("Validation tests passed!\n")

def run_all_tests():
    """Run all tests"""
    print("=" * 50)
    print("Running Ratio Calculator Tests")
    print("=" * 50)
    print()
    
    try:
        test_measurement_converter()
        test_ratio_calculator()
        test_advanced_calculator()
        test_geometry_calculator()
        test_validation()
        
        print("=" * 50)
        print("🎉 ALL TESTS PASSED! 🎉")
        print("The Ratio Calculator is working correctly.")
        print("=" * 50)
        
    except AssertionError as e:
        print(f"❌ TEST FAILED: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ UNEXPECTED ERROR: {e}")
        sys.exit(1)

if __name__ == "__main__":
    run_all_tests()