"""
Poster Generation Service - Main orchestration service
Handles the complete poster generation workflow
"""
import json
import random
from typing import Dict, Any, List
from .background_template_engine import BackgroundTemplateEngine
from .content_processor import ContentProcessor
from .layout_calculator import LayoutCalculator
from .theme_interpreter import ThemeInterpreter
from .font_manager import FontManager
from .uniqueness_manager import UniquenessManager

class PosterGenerationService:
    def __init__(self):
        self.background_engine = BackgroundTemplateEngine()
        self.content_processor = ContentProcessor()
        self.layout_calculator = LayoutCalculator()
        self.theme_interpreter = ThemeInterpreter()
        self.font_manager = FontManager()
        self.uniqueness_manager = UniquenessManager()
    
    def generate_poster_design(self, form_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Main poster generation pipeline
        """
        try:
            # Phase 1: Process and validate input data
            processed_data = self.content_processor.process_input_data(form_data)
            
            # Phase 2: Interpret theme and determine visual style
            theme_analysis = self.theme_interpreter.analyze_theme(
                processed_data['theme'], 
                processed_data['title']
            )
            
            # Phase 3: Generate unique seed for randomization
            unique_seed = self.uniqueness_manager.generate_unique_seed(processed_data)
            random.seed(unique_seed)
            
            # Phase 4: Select background template and generate layout
            background_config = self.background_engine.generate_background_system(
                theme_analysis, unique_seed
            )
            
            # Phase 5: Calculate optimal layout positioning
            layout_config = self.layout_calculator.calculate_optimal_layout(
                background_config, processed_data, theme_analysis
            )
            
            # Phase 6: Select and configure typography
            typography_config = self.font_manager.select_typography_system(
                theme_analysis, layout_config
            )
            
            # Phase 7: Generate color palette
            color_palette = self.background_engine.generate_color_palette(
                theme_analysis, background_config
            )
            
            # Phase 8: Calculate sizing and positioning
            visual_elements = self.layout_calculator.calculate_visual_elements(
                layout_config, processed_data
            )
            
            # Phase 9: Assemble final design configuration
            design_elements = {
                "backgroundSystem": background_config,
                "layoutTemplate": layout_config,
                "colorPalette": color_palette,
                "typography": typography_config,
                "visualElements": visual_elements,
                "uniqueFeatures": {
                    "backgroundId": f"bg-{unique_seed}",
                    "layoutSeed": unique_seed,
                    "themeIntensity": theme_analysis.get('intensity', 'medium'),
                    "visualMotifs": theme_analysis.get('visual_motifs', []),
                    "generation_timestamp": self.uniqueness_manager.get_timestamp()
                },
                "themeAnalysis": theme_analysis
            }
            
            # Phase 10: Validate A4 compliance
            validated_design = self.layout_calculator.validate_a4_compliance(design_elements)
            
            return {
                **processed_data,
                "designElements": validated_design
            }
            
        except Exception as e:
            # Fallback to default design if generation fails
            return self._generate_fallback_design(form_data)
    
    def _generate_fallback_design(self, form_data: Dict[str, Any]) -> Dict[str, Any]:
        """Generate a safe fallback design if main generation fails"""
        processed_data = self.content_processor.process_input_data(form_data)
        
        fallback_design = {
            "backgroundSystem": self.background_engine.get_default_background(),
            "layoutTemplate": self.layout_calculator.get_default_layout(),
            "colorPalette": self.background_engine.get_default_colors(),
            "typography": self.font_manager.get_default_typography(),
            "visualElements": self.layout_calculator.get_default_visual_elements(),
            "uniqueFeatures": {
                "backgroundId": "bg-fallback",
                "layoutSeed": 1000,
                "themeIntensity": "medium",
                "visualMotifs": ["modern-accent"],
                "generation_timestamp": self.uniqueness_manager.get_timestamp()
            }
        }
        
        return {
            **processed_data,
            "designElements": fallback_design
        }
