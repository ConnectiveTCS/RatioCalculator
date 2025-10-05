"""
Enhanced utilities for the Ratio Calculator application
Provides additional mathematical functions and helpers
"""

import math
from fractions import Fraction
from typing import Tuple, Dict, List, Optional

class AdvancedRatioCalculator:
    """Advanced ratio calculations and analysis"""
    
    @staticmethod
    def find_closest_ratio(decimal_ratio: float, common_ratios: Dict[str, Tuple[float, float]]) -> Tuple[str, float]:
        """Find the closest common ratio to a given decimal ratio"""
        closest_ratio = None
        min_difference = float('inf')
        
        for ratio_name, (width, height) in common_ratios.items():
            ratio_decimal = width / height if height != 0 else 0
            difference = abs(decimal_ratio - ratio_decimal)
            
            if difference < min_difference:
                min_difference = difference
                closest_ratio = ratio_name
        
        return closest_ratio, min_difference
    
    @staticmethod
    def calculate_diagonal(width: float, height: float) -> float:
        """Calculate diagonal length using Pythagorean theorem"""
        return math.sqrt(width**2 + height**2)
    
    @staticmethod
    def calculate_area(width: float, height: float) -> float:
        """Calculate area (width × height)"""
        return width * height
    
    @staticmethod
    def calculate_perimeter(width: float, height: float) -> float:
        """Calculate perimeter (2 × (width + height))"""
        return 2 * (width + height)
    
    @staticmethod
    def get_fraction_ratio(width: float, height: float, max_denominator: int = 1000) -> str:
        """Get ratio as a proper fraction"""
        try:
            fraction = Fraction(width / height).limit_denominator(max_denominator)
            return f"{fraction.numerator}:{fraction.denominator}"
        except (ValueError, ZeroDivisionError):
            return f"{width}:{height}"
    
    @staticmethod
    def calculate_scaling_factors(
        original_width: float, 
        original_height: float, 
        target_width: Optional[float] = None, 
        target_height: Optional[float] = None
    ) -> Dict[str, float]:
        """
        Calculate scaling factors to fit dimensions
        - If both target dimensions provided: calculate both width and height scales
        - If only width provided: calculate uniform scale based on width
        - If only height provided: calculate uniform scale based on height
        """
        factors = {}
        
        if target_width and original_width > 0:
            factors['width_scale'] = target_width / original_width
            
        if target_height and original_height > 0:
            factors['height_scale'] = target_height / original_height
            
        if target_width and not target_height and original_width > 0:
            scale = target_width / original_width
            factors['uniform_scale'] = scale
            factors['calculated_height'] = original_height * scale
            
        elif target_height and not target_width and original_height > 0:
            scale = target_height / original_height
            factors['uniform_scale'] = scale
            factors['calculated_width'] = original_width * scale
            
        return factors

class GeometryCalculator:
    """Geometric calculations for rectangles and other shapes"""
    
    @staticmethod
    def fit_to_container(
        content_width: float, 
        content_height: float, 
        container_width: float, 
        container_height: float,
        fit_type: str = 'contain'
    ) -> Dict[str, float]:
        """
        Calculate how to fit content into a container
        fit_type: 'contain' (fit entirely inside) or 'cover' (fill container)
        """
        content_ratio = content_width / content_height if content_height > 0 else 1
        container_ratio = container_width / container_height if container_height > 0 else 1
        
        if fit_type == 'contain':
            if content_ratio > container_ratio:
                # Content is wider, fit to width
                scale = container_width / content_width
            else:
                # Content is taller, fit to height
                scale = container_height / content_height
        else:  # cover
            if content_ratio > container_ratio:
                # Content is wider, fit to height
                scale = container_height / content_height
            else:
                # Content is taller, fit to width
                scale = container_width / content_width
        
        return {
            'scale': scale,
            'fitted_width': content_width * scale,
            'fitted_height': content_height * scale,
            'x_offset': (container_width - content_width * scale) / 2,
            'y_offset': (container_height - content_height * scale) / 2
        }
    
    @staticmethod
    def calculate_crop_dimensions(
        original_width: float,
        original_height: float,
        target_ratio: float,
        crop_from: str = 'center'
    ) -> Dict[str, float]:
        """
        Calculate crop dimensions to achieve target ratio
        crop_from: 'center', 'top', 'bottom', 'left', 'right'
        """
        original_ratio = original_width / original_height if original_height > 0 else 1
        
        if abs(original_ratio - target_ratio) < 0.001:
            return {
                'crop_width': original_width,
                'crop_height': original_height,
                'x_offset': 0,
                'y_offset': 0,
                'scale': 1.0
            }
        
        if original_ratio > target_ratio:
            # Original is wider, crop width
            crop_height = original_height
            crop_width = crop_height * target_ratio
            y_offset = 0
            
            if crop_from == 'center':
                x_offset = (original_width - crop_width) / 2
            elif crop_from == 'left':
                x_offset = 0
            else:  # right
                x_offset = original_width - crop_width
        else:
            # Original is taller, crop height
            crop_width = original_width
            crop_height = crop_width / target_ratio
            x_offset = 0
            
            if crop_from == 'center':
                y_offset = (original_height - crop_height) / 2
            elif crop_from == 'top':
                y_offset = 0
            else:  # bottom
                y_offset = original_height - crop_height
        
        return {
            'crop_width': crop_width,
            'crop_height': crop_height,
            'x_offset': x_offset,
            'y_offset': y_offset,
            'scale': 1.0
        }

class PrintCalculator:
    """Calculations specific to print dimensions and DPI"""
    
    DPI_PRESETS = {
        'screen': 72,
        'print_draft': 150,
        'print_standard': 300,
        'print_high': 600,
        'professional': 1200
    }
    
    @staticmethod
    def pixels_to_print_size(pixels: float, dpi: int) -> float:
        """Convert pixels to inches at given DPI"""
        return pixels / dpi if dpi > 0 else 0
    
    @staticmethod
    def print_size_to_pixels(inches: float, dpi: int) -> float:
        """Convert inches to pixels at given DPI"""
        return inches * dpi
    
    @staticmethod
    def calculate_print_dimensions(
        pixel_width: float,
        pixel_height: float,
        dpi: int
    ) -> Dict[str, float]:
        """Calculate print dimensions at given DPI"""
        width_inches = pixel_width / dpi if dpi > 0 else 0
        height_inches = pixel_height / dpi if dpi > 0 else 0
        
        return {
            'width_inches': width_inches,
            'height_inches': height_inches,
            'width_cm': width_inches * 2.54,
            'height_cm': height_inches * 2.54,
            'width_mm': width_inches * 25.4,
            'height_mm': height_inches * 25.4,
            'dpi': dpi
        }
    
    @staticmethod
    def recommend_dpi(print_width_inches: float, print_height_inches: float, quality: str = 'standard') -> int:
        """Recommend DPI based on print size and quality requirements"""
        area_sq_inches = print_width_inches * print_height_inches
        
        quality_multipliers = {
            'draft': 0.5,
            'standard': 1.0,
            'high': 1.5,
            'professional': 2.0
        }
        
        base_dpi = 300  # Standard print DPI
        
        if area_sq_inches > 100:  # Large prints
            base_dpi = 150
        elif area_sq_inches < 10:  # Small prints
            base_dpi = 600
            
        return int(base_dpi * quality_multipliers.get(quality, 1.0))

def format_number(number: float, precision: int = 2) -> str:
    """Format number with specified precision, removing trailing zeros"""
    formatted = f"{number:.{precision}f}"
    if '.' in formatted:
        formatted = formatted.rstrip('0').rstrip('.')
    return formatted

def validate_dimensions(width: float, height: float) -> Tuple[bool, str]:
    """Validate that dimensions are positive numbers"""
    try:
        if not isinstance(width, (int, float)) or not isinstance(height, (int, float)):
            return False, "Dimensions must be numbers"
        
        if width <= 0 or height <= 0:
            return False, "Dimensions must be positive"
        
        if width > 1e10 or height > 1e10:
            return False, "Dimensions are too large"
        
        return True, ""
    
    except (TypeError, ValueError):
        return False, "Invalid dimension values"