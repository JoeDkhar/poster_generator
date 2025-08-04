"""
Font Manager - Typography selection and font pairing algorithms
Handles font selection, pairing, and typography optimization
"""
from typing import Dict, Any, List, Tuple

class FontManager:
    def __init__(self):
        self.font_categories = {
            'serif': {
                'fonts': ['Georgia', 'Times New Roman', 'Playfair Display', 'Merriweather', 'Crimson Text'],
                'characteristics': ['traditional', 'readable', 'formal', 'academic'],
                'best_for': ['academic', 'formal', 'traditional', 'literary']
            },
            'sans-serif': {
                'fonts': ['Helvetica', 'Arial', 'Inter', 'Roboto', 'Open Sans', 'Lato', 'Source Sans Pro'],
                'characteristics': ['clean', 'modern', 'versatile', 'professional'],
                'best_for': ['corporate', 'modern', 'digital', 'minimal']
            },
            'display': {
                'fonts': ['Montserrat', 'Oswald', 'Raleway', 'Nunito', 'Poppins'],
                'characteristics': ['bold', 'attention-grabbing', 'decorative', 'impactful'],
                'best_for': ['creative', 'headers', 'branding', 'modern']
            },
            'monospace': {
                'fonts': ['Fira Code', 'Source Code Pro', 'Monaco', 'Consolas'],
                'characteristics': ['technical', 'precise', 'code-like', 'systematic'],
                'best_for': ['technical', 'data', 'coding', 'scientific']
            }
        }
        
        self.pairing_rules = {
            'serif_sans': 'classic_professional',
            'display_sans': 'modern_dynamic',
            'sans_mono': 'technical_clean',
            'serif_display': 'elegant_bold',
            'sans_sans': 'consistent_clean'
        }
        
        self.typography_scales = {
            'minimal': {
                'title': {'size': '2.5rem', 'weight': '600', 'line_height': 1.2},
                'speaker': {'size': '1.8rem', 'weight': '500', 'line_height': 1.3},
                'details': {'size': '1.1rem', 'weight': '400', 'line_height': 1.4},
                'metadata': {'size': '0.9rem', 'weight': '300', 'line_height': 1.3}
            },
            'standard': {
                'title': {'size': '3rem', 'weight': '700', 'line_height': 1.2},
                'speaker': {'size': '2.2rem', 'weight': '600', 'line_height': 1.3},
                'details': {'size': '1.2rem', 'weight': '400', 'line_height': 1.4},
                'metadata': {'size': '1rem', 'weight': '300', 'line_height': 1.3}
            },
            'bold': {
                'title': {'size': '3.5rem', 'weight': '800', 'line_height': 1.1},
                'speaker': {'size': '2.5rem', 'weight': '700', 'line_height': 1.2},
                'details': {'size': '1.3rem', 'weight': '500', 'line_height': 1.4},
                'metadata': {'size': '1.1rem', 'weight': '400', 'line_height': 1.3}
            }
        }
    
    def select_typography_system(self, theme_context: Dict[str, Any], content_analysis: Dict[str, Any]) -> Dict[str, Any]:
        """Select optimal typography system based on theme and content"""
        
        # Analyze theme requirements
        theme_category = theme_context.get('category', 'corporate')
        style_attributes = theme_context.get('style', ['modern'])
        typography_recommendations = theme_context.get('typography', {})
        
        # Select primary and secondary font categories
        font_selection = self._select_font_categories(theme_category, style_attributes)
        
        # Choose specific fonts
        font_pair = self._select_font_pair(font_selection, typography_recommendations)
        
        # Determine typography scale
        scale_type = self._determine_scale_type(style_attributes, content_analysis)
        typography_scale = self._get_typography_scale(scale_type)
        
        # Generate font sizes for different elements
        element_sizing = self._calculate_element_sizing(typography_scale, content_analysis)
        
        # Create typography rules
        typography_rules = self._create_typography_rules(font_pair, element_sizing)
        
        # Generate responsive scaling
        responsive_scaling = self._generate_responsive_scaling(element_sizing)
        
        return {
            'fontSelection': font_selection,
            'fontPair': font_pair,
            'scaleType': scale_type,
            'typographyScale': typography_scale,
            'elementSizing': element_sizing,
            'typographyRules': typography_rules,
            'responsiveScaling': responsive_scaling,
            'implementation': self._generate_implementation_guide(font_pair, typography_rules)
        }
    
    def _select_font_categories(self, category: str, styles: List[str]) -> Dict[str, str]:
        """Select primary and secondary font categories"""
        
        # Category-based primary font selection
        category_preferences = {
            'academic': 'serif',
            'corporate': 'sans-serif',
            'creative': 'display',
            'technical': 'sans-serif',
            'medical': 'sans-serif',
            'scientific': 'sans-serif',
            'cultural': 'serif',
            'minimal': 'sans-serif'
        }
        
        primary_category = category_preferences.get(category, 'sans-serif')
        
        # Style modifications
        if 'bold' in styles or 'dynamic' in styles:
            if primary_category == 'serif':
                primary_category = 'display'
            elif primary_category == 'sans-serif':
                primary_category = 'display'
        elif 'elegant' in styles:
            if primary_category == 'sans-serif':
                primary_category = 'serif'
        elif 'modern' in styles:
            primary_category = 'sans-serif'
        
        # Select secondary font category
        secondary_category = self._select_secondary_category(primary_category, styles)
        
        return {
            'primary': primary_category,
            'secondary': secondary_category,
            'pairing_type': f"{primary_category}_{secondary_category}",
            'reasoning': f"Selected {primary_category} for {category} theme with {', '.join(styles)} styling"
        }
    
    def _select_secondary_category(self, primary: str, styles: List[str]) -> str:
        """Select secondary font category to pair with primary"""
        
        # Pairing logic
        if primary == 'serif':
            return 'sans-serif'  # Classic pairing
        elif primary == 'sans-serif':
            if 'technical' in styles:
                return 'monospace'
            else:
                return 'sans-serif'  # Consistent pairing
        elif primary == 'display':
            return 'sans-serif'  # Balance bold with clean
        elif primary == 'monospace':
            return 'sans-serif'
        else:
            return 'sans-serif'  # Safe default
    
    def _select_font_pair(self, font_selection: Dict[str, str], recommendations: Dict[str, Any]) -> Dict[str, Any]:
        """Select specific font pair from categories"""
        
        primary_category = font_selection['primary']
        secondary_category = font_selection['secondary']
        
        # Get font lists
        primary_fonts = self.font_categories[primary_category]['fonts']
        secondary_fonts = self.font_categories[secondary_category]['fonts']
        
        # Select best fonts based on recommendations
        primary_font = self._select_best_font(primary_fonts, primary_category, recommendations)
        secondary_font = self._select_best_font(secondary_fonts, secondary_category, recommendations)
        
        # Ensure good pairing
        font_pair = self._validate_font_pairing(primary_font, secondary_font, font_selection)
        
        return {
            'primary': {
                'name': font_pair['primary'],
                'category': primary_category,
                'usage': ['title', 'headers', 'speaker_name'],
                'fallback': self._get_font_fallback(primary_category)
            },
            'secondary': {
                'name': font_pair['secondary'],
                'category': secondary_category,
                'usage': ['body', 'details', 'metadata'],
                'fallback': self._get_font_fallback(secondary_category)
            },
            'pairing_quality': font_pair['quality'],
            'pairing_reason': font_pair['reason']
        }
    
    def _select_best_font(self, font_list: List[str], category: str, recommendations: Dict[str, Any]) -> str:
        """Select the best font from a category list"""
        
        # Priority fonts for different scenarios
        priority_fonts = {
            'serif': {
                'academic': 'Georgia',
                'formal': 'Times New Roman',
                'modern': 'Playfair Display',
                'elegant': 'Crimson Text'
            },
            'sans-serif': {
                'corporate': 'Inter',
                'modern': 'Roboto',
                'minimal': 'Helvetica',
                'professional': 'Open Sans'
            },
            'display': {
                'bold': 'Montserrat',
                'modern': 'Poppins',
                'creative': 'Raleway',
                'dynamic': 'Oswald'
            },
            'monospace': {
                'technical': 'Fira Code',
                'clean': 'Source Code Pro'
            }
        }
        
        category_priorities = priority_fonts.get(category, {})
        
        # Check for style-specific preferences
        style = recommendations.get('style', 'professional')
        if style in category_priorities:
            return category_priorities[style]
        
        # Return first font as default
        return font_list[0] if font_list else 'Arial'
    
    def _validate_font_pairing(self, primary: str, secondary: str, selection: Dict[str, str]) -> Dict[str, Any]:
        """Validate and optimize font pairing"""
        
        pairing_type = selection['pairing_type']
        
        # Quality assessment
        quality_scores = {
            'serif_sans-serif': 9,  # Classic, highly readable
            'display_sans-serif': 8,  # Modern, attention-grabbing
            'sans-serif_sans-serif': 7,  # Clean, consistent
            'sans-serif_monospace': 6,  # Technical, specific use
            'serif_display': 5  # Can be challenging
        }
        
        quality = quality_scores.get(pairing_type, 7)
        
        # Pairing reasons
        pairing_reasons = {
            'serif_sans-serif': 'Classic pairing providing contrast and hierarchy',
            'display_sans-serif': 'Modern pairing balancing impact with readability',
            'sans-serif_sans-serif': 'Consistent pairing ensuring clean uniformity',
            'sans-serif_monospace': 'Technical pairing for systematic presentation',
            'serif_display': 'Bold pairing for dramatic effect'
        }
        
        reason = pairing_reasons.get(pairing_type, 'Balanced font pairing')
        
        return {
            'primary': primary,
            'secondary': secondary,
            'quality': quality,
            'reason': reason
        }
    
    def _get_font_fallback(self, category: str) -> List[str]:
        """Get fallback fonts for category"""
        fallbacks = {
            'serif': ['Georgia', 'Times New Roman', 'serif'],
            'sans-serif': ['Arial', 'Helvetica', 'sans-serif'],
            'display': ['Arial Black', 'Helvetica', 'sans-serif'],
            'monospace': ['Courier New', 'Courier', 'monospace']
        }
        return fallbacks.get(category, ['Arial', 'sans-serif'])
    
    def _determine_scale_type(self, styles: List[str], content_analysis: Dict[str, Any]) -> str:
        """Determine typography scale type"""
        
        # Check for style preferences
        if 'bold' in styles or 'dynamic' in styles:
            return 'bold'
        elif 'subtle' in styles or 'minimal' in styles:
            return 'minimal'
        else:
            return 'standard'
    
    def _get_typography_scale(self, scale_type: str) -> Dict[str, Any]:
        """Get typography scale configuration"""
        return self.typography_scales.get(scale_type, self.typography_scales['standard']).copy()
    
    def _calculate_element_sizing(self, scale: Dict[str, Any], content_analysis: Dict[str, Any]) -> Dict[str, Any]:
        """Calculate sizing for specific poster elements"""
        
        # Base sizing from scale
        element_sizing = {
            'title': scale['title'].copy(),
            'speakerName': scale['speaker'].copy(),
            'speakerRole': scale['details'].copy(),
            'departmentName': scale['details'].copy(),
            'campusName': scale['details'].copy(),
            'venue': scale['metadata'].copy(),
            'eventTime': scale['metadata'].copy(),
            'eventDate': scale['metadata'].copy(),
            'schoolName': scale['details'].copy()
        }
        
        # Adjust for content-specific requirements
        metadata = content_analysis.get('contentMetadata', {})
        
        # Adjust for long content
        if metadata.get('hasLongTitle', False):
            element_sizing['title']['size'] = self._reduce_size(element_sizing['title']['size'], 0.85)
        
        if metadata.get('hasLongSpeakerName', False):
            element_sizing['speakerName']['size'] = self._reduce_size(element_sizing['speakerName']['size'], 0.9)
        
        # Special sizing for alignment requirements
        element_sizing['departmentName']['text_align'] = 'center'
        element_sizing['campusName']['text_align'] = 'center'
        element_sizing['campusName']['text_transform'] = 'uppercase'
        
        # Remove box styling for specific elements
        for element in ['venue', 'eventTime', 'eventDate']:
            element_sizing[element]['box_styling'] = 'none'
            element_sizing[element]['border'] = 'none'
            element_sizing[element]['background'] = 'transparent'
        
        return element_sizing
    
    def _reduce_size(self, size_str: str, factor: float) -> str:
        """Reduce font size by factor"""
        try:
            # Extract numeric value
            if 'rem' in size_str:
                value = float(size_str.replace('rem', ''))
                return f"{value * factor}rem"
            elif 'px' in size_str:
                value = float(size_str.replace('px', ''))
                return f"{value * factor}px"
            else:
                return size_str
        except:
            return size_str
    
    def _create_typography_rules(self, font_pair: Dict[str, Any], element_sizing: Dict[str, Any]) -> Dict[str, Any]:
        """Create comprehensive typography rules"""
        
        return {
            'fontFaces': {
                'primary': font_pair['primary']['name'],
                'secondary': font_pair['secondary']['name'],
                'primaryFallback': ', '.join(font_pair['primary']['fallback']),
                'secondaryFallback': ', '.join(font_pair['secondary']['fallback'])
            },
            'elementRules': {
                element: {
                    'font_family': font_pair['primary']['name'] if element in ['title', 'speakerName'] 
                                  else font_pair['secondary']['name'],
                    **sizing
                }
                for element, sizing in element_sizing.items()
            },
            'hierarchyRules': {
                'title': {'importance': 1, 'contrast': 'high'},
                'speakerName': {'importance': 2, 'contrast': 'high'},
                'speakerRole': {'importance': 3, 'contrast': 'medium'},
                'departmentName': {'importance': 4, 'contrast': 'medium'},
                'details': {'importance': 5, 'contrast': 'low'}
            },
            'spacingRules': {
                'line_height_multiplier': 1.2,
                'paragraph_spacing': '1em',
                'section_spacing': '1.5em',
                'title_spacing': '0.5em'
            }
        }
    
    def _generate_responsive_scaling(self, element_sizing: Dict[str, Any]) -> Dict[str, Any]:
        """Generate responsive scaling rules"""
        
        return {
            'breakpoints': {
                'desktop': {
                    'min_width': '1200px',
                    'scale_factor': 1.0
                },
                'tablet': {
                    'max_width': '1199px',
                    'min_width': '768px',
                    'scale_factor': 0.8
                },
                'mobile': {
                    'max_width': '767px',
                    'scale_factor': 0.6
                }
            },
            'scalingRules': {
                element: {
                    'desktop': sizing,
                    'tablet': self._scale_sizing(sizing, 0.8),
                    'mobile': self._scale_sizing(sizing, 0.6)
                }
                for element, sizing in element_sizing.items()
            },
            'adaptiveElements': [
                'title',
                'speakerName',
                'speakerRole',
                'departmentName'
            ]
        }
    
    def _scale_sizing(self, sizing: Dict[str, Any], factor: float) -> Dict[str, Any]:
        """Scale sizing values by factor"""
        scaled = sizing.copy()
        if 'size' in scaled:
            scaled['size'] = self._reduce_size(scaled['size'], factor)
        return scaled
    
    def _generate_implementation_guide(self, font_pair: Dict[str, Any], typography_rules: Dict[str, Any]) -> Dict[str, Any]:
        """Generate implementation guide for typography"""
        
        return {
            'cssVariables': {
                '--font-primary': f"'{font_pair['primary']['name']}', {', '.join(font_pair['primary']['fallback'])}",
                '--font-secondary': f"'{font_pair['secondary']['name']}', {', '.join(font_pair['secondary']['fallback'])}",
                '--title-size': typography_rules['elementRules']['title']['size'],
                '--speaker-size': typography_rules['elementRules']['speakerName']['size'],
                '--details-size': typography_rules['elementRules']['venue']['size']
            },
            'fontLoading': {
                'preload': [
                    font_pair['primary']['name'],
                    font_pair['secondary']['name']
                ],
                'fallbackStrategy': 'system_fonts_first',
                'displayStrategy': 'swap'
            },
            'optimizationTips': [
                'Use font-display: swap for faster loading',
                'Preload primary fonts for better performance',
                'Implement responsive typography for different screen sizes',
                'Ensure sufficient contrast for accessibility'
            ],
            'accessibilityGuidelines': {
                'minimum_contrast': '4.5:1',
                'font_size_minimum': '16px',
                'line_height_minimum': '1.4',
                'readable_width': '45-75_characters'
            }
        }
    
    def get_font_categories(self) -> Dict[str, Any]:
        """Return available font categories"""
        return self.font_categories.copy()
    
    def get_typography_scales(self) -> Dict[str, Any]:
        """Return available typography scales"""
        return self.typography_scales.copy()
    
    def get_pairing_rules(self) -> Dict[str, str]:
        """Return font pairing rules"""
        return self.pairing_rules.copy()
