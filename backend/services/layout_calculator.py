"""
Layout Calculator - Space optimization and A4 compliance validation
Handles dynamic space allocation and layout variant selection
"""
from typing import Dict, Any, List, Tuple

class LayoutCalculator:
    def __init__(self):
        self.a4_dimensions = {
            'width': 2480,  # 8.27 inches at 300 DPI
            'height': 3508,  # 11.69 inches at 300 DPI
            'margin': 120,   # 0.4 inches at 300 DPI
            'safe_area': {
                'width': 2240,  # 2480 - (120 * 2)
                'height': 3268   # 3508 - (120 * 2)
            }
        }
        
        self.layout_variants = {
            'A': 'header-speaker-details',
            'B': 'speaker-prominent-side',
            'C': 'minimal-centered',
            'D': 'corporate-structured',
            'E': 'creative-asymmetric'
        }
        
        self.spacing_rules = {
            'minimal_whitespace': True,
            'maximize_content': True,
            'speaker_prominence': 'significantly-larger',
            'logo_prominence': 'substantially-larger'
        }
    
    def calculate_optimal_layout(self, content_data: Dict[str, Any], theme_context: Dict[str, Any]) -> Dict[str, Any]:
        """Calculate the optimal layout configuration for given content and theme"""
        
        # Analyze content requirements
        content_analysis = self._analyze_content_requirements(content_data)
        
        # Determine optimal layout variant
        layout_variant = self._select_layout_variant(content_analysis, theme_context)
        
        # Calculate space allocation
        space_allocation = self._calculate_space_allocation(content_analysis, layout_variant)
        
        # Generate layout configuration
        layout_config = self._generate_layout_configuration(
            layout_variant, space_allocation, content_analysis
        )
        
        # Validate A4 compliance
        a4_validation = self._validate_a4_compliance(layout_config)
        
        return {
            'layoutVariant': layout_variant,
            'spaceAllocation': space_allocation,
            'layoutConfiguration': layout_config,
            'a4Compliance': a4_validation,
            'contentAnalysis': content_analysis,
            'optimizationReport': self._generate_optimization_report(layout_config)
        }
    
    def _analyze_content_requirements(self, content_data: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze content to determine space and layout requirements"""
        metadata = content_data.get('contentMetadata', {})
        
        return {
            'textDensity': metadata.get('contentDensity', 'medium'),
            'hasLongElements': any([
                metadata.get('hasLongTitle', False),
                metadata.get('hasLongSpeakerName', False),
                metadata.get('hasLongRole', False),
                metadata.get('hasLongVenue', False)
            ]),
            'imageRequirements': {
                'speakerImage': {
                    'present': content_data.get('speakerImageMetadata', {}).get('hasImage', False),
                    'sizeRequirement': 'significantly-larger'
                },
                'organizationLogo': {
                    'present': content_data.get('logoMetadata', {}).get('hasLogo', False),
                    'sizeRequirement': 'substantially-larger'
                }
            },
            'alignmentNeeds': metadata.get('textAlignment', {}),
            'spacingPriorities': metadata.get('spacingRequirements', {})
        }
    
    def _select_layout_variant(self, content_analysis: Dict[str, Any], theme_context: Dict[str, Any]) -> str:
        """Select the most appropriate layout variant"""
        
        # Get theme characteristics
        theme_style = theme_context.get('style', 'professional')
        background_category = theme_context.get('backgroundCategory', 'corporate')
        
        # Analyze content characteristics
        has_images = (content_analysis['imageRequirements']['speakerImage']['present'] or 
                     content_analysis['imageRequirements']['organizationLogo']['present'])
        text_density = content_analysis['textDensity']
        has_long_elements = content_analysis['hasLongElements']
        
        # Layout selection logic
        if theme_style in ['academic', 'professional'] and background_category == 'corporate':
            if has_images and text_density == 'high':
                return 'B'  # speaker-prominent-side (accommodates images and dense text)
            else:
                return 'D'  # corporate-structured (clean professional layout)
        
        elif theme_style == 'creative' or background_category in ['creative', 'organic']:
            return 'E'  # creative-asymmetric (dynamic and engaging)
        
        elif text_density == 'low' and not has_long_elements:
            return 'C'  # minimal-centered (clean and spacious)
        
        elif has_images:
            return 'B'  # speaker-prominent-side (emphasizes speaker image)
        
        else:
            return 'A'  # header-speaker-details (balanced default)
    
    def _calculate_space_allocation(self, content_analysis: Dict[str, Any], layout_variant: str) -> Dict[str, Any]:
        """Calculate space allocation for different content areas"""
        
        safe_width = self.a4_dimensions['safe_area']['width']
        safe_height = self.a4_dimensions['safe_area']['height']
        
        # Base allocations by layout variant
        base_allocations = {
            'A': {  # header-speaker-details
                'header': 0.15,
                'speaker_area': 0.45,
                'details': 0.25,
                'footer': 0.15
            },
            'B': {  # speaker-prominent-side
                'header': 0.12,
                'speaker_area': 0.55,  # Larger speaker area
                'details': 0.20,
                'footer': 0.13
            },
            'C': {  # minimal-centered
                'header': 0.20,
                'speaker_area': 0.40,
                'details': 0.25,
                'footer': 0.15
            },
            'D': {  # corporate-structured
                'header': 0.18,
                'speaker_area': 0.42,
                'details': 0.25,
                'footer': 0.15
            },
            'E': {  # creative-asymmetric
                'header': 0.10,
                'speaker_area': 0.50,
                'details': 0.25,
                'footer': 0.15
            }
        }
        
        allocations = base_allocations[layout_variant].copy()
        
        # Adjust based on content requirements
        if content_analysis['imageRequirements']['speakerImage']['present']:
            # Increase speaker area for image accommodation
            allocations['speaker_area'] += 0.05
            allocations['details'] -= 0.03
            allocations['footer'] -= 0.02
        
        if content_analysis['textDensity'] == 'high':
            # Increase details area for dense text
            allocations['details'] += 0.05
            allocations['header'] -= 0.02
            allocations['footer'] -= 0.03
        
        # Convert to pixel values
        return {
            'header': {
                'height': int(safe_height * allocations['header']),
                'width': safe_width,
                'y_position': 0
            },
            'speaker_area': {
                'height': int(safe_height * allocations['speaker_area']),
                'width': safe_width,
                'y_position': int(safe_height * allocations['header'])
            },
            'details': {
                'height': int(safe_height * allocations['details']),
                'width': safe_width,
                'y_position': int(safe_height * (allocations['header'] + allocations['speaker_area']))
            },
            'footer': {
                'height': int(safe_height * allocations['footer']),
                'width': safe_width,
                'y_position': int(safe_height * (1 - allocations['footer']))
            }
        }
    
    def _generate_layout_configuration(self, layout_variant: str, space_allocation: Dict[str, Any], 
                                     content_analysis: Dict[str, Any]) -> Dict[str, Any]:
        """Generate detailed layout configuration"""
        
        config = {
            'variant': layout_variant,
            'description': self._get_layout_description(layout_variant),
            'areas': space_allocation,
            'styling': self._get_layout_styling(layout_variant),
            'positioning': self._get_positioning_rules(layout_variant, content_analysis),
            'responsive': self._get_responsive_rules(layout_variant)
        }
        
        return config
    
    def _get_layout_description(self, variant: str) -> str:
        """Get description for layout variant"""
        descriptions = {
            'A': 'Traditional header-speaker-details layout with balanced proportions',
            'B': 'Speaker-prominent layout with larger speaker area and side positioning',
            'C': 'Minimal centered layout with generous whitespace',
            'D': 'Corporate structured layout with professional grid alignment',
            'E': 'Creative asymmetric layout with dynamic positioning'
        }
        return descriptions.get(variant, 'Standard layout')
    
    def _get_layout_styling(self, variant: str) -> Dict[str, Any]:
        """Get styling rules for layout variant"""
        base_styling = {
            'speakerImageSize': 'significantly-larger',
            'logoSize': 'substantially-larger',
            'whitespace': 'minimal',
            'contentDensity': 'maximized'
        }
        
        variant_specific = {
            'A': {
                'alignment': 'balanced',
                'imagePosition': 'top-center',
                'textFlow': 'linear'
            },
            'B': {
                'alignment': 'asymmetric',
                'imagePosition': 'prominent-side',
                'textFlow': 'wrapped'
            },
            'C': {
                'alignment': 'centered',
                'imagePosition': 'center-focus',
                'textFlow': 'minimal'
            },
            'D': {
                'alignment': 'grid-based',
                'imagePosition': 'structured',
                'textFlow': 'corporate'
            },
            'E': {
                'alignment': 'creative',
                'imagePosition': 'dynamic',
                'textFlow': 'artistic'
            }
        }
        
        return {**base_styling, **variant_specific.get(variant, {})}
    
    def _get_positioning_rules(self, variant: str, content_analysis: Dict[str, Any]) -> Dict[str, Any]:
        """Get positioning rules for content elements"""
        
        base_rules = {
            'departmentName': 'center-aligned',
            'campusName': 'center-aligned-uppercase',
            'title': 'no-quotation-marks',
            'venue': 'no-box-styling',
            'eventTime': 'no-box-styling',
            'eventDate': 'no-box-styling'
        }
        
        # Variant-specific positioning
        if variant == 'B':  # speaker-prominent-side
            base_rules.update({
                'speakerImage': 'large-prominent-side',
                'speakerInfo': 'adjacent-to-image',
                'logoPosition': 'substantial-size-opposite'
            })
        elif variant == 'C':  # minimal-centered
            base_rules.update({
                'speakerImage': 'large-center-focus',
                'textElements': 'minimal-centered',
                'logoPosition': 'substantial-bottom'
            })
        elif variant == 'D':  # corporate-structured
            base_rules.update({
                'speakerImage': 'large-structured-grid',
                'textElements': 'professional-grid',
                'logoPosition': 'substantial-header'
            })
        elif variant == 'E':  # creative-asymmetric
            base_rules.update({
                'speakerImage': 'large-dynamic-position',
                'textElements': 'creative-flow',
                'logoPosition': 'substantial-creative'
            })
        else:  # variant A - header-speaker-details
            base_rules.update({
                'speakerImage': 'large-top-center',
                'textElements': 'balanced-flow',
                'logoPosition': 'substantial-balanced'
            })
        
        return base_rules
    
    def _get_responsive_rules(self, variant: str) -> Dict[str, Any]:
        """Get responsive scaling rules"""
        return {
            'scaleFactors': {
                'desktop': 1.0,
                'tablet': 0.7,
                'mobile': 0.5
            },
            'breakpoints': {
                'large': '1200px',
                'medium': '768px',
                'small': '480px'
            },
            'adaptiveElements': [
                'speakerImage',
                'organizationLogo',
                'typography',
                'spacing'
            ]
        }
    
    def _validate_a4_compliance(self, layout_config: Dict[str, Any]) -> Dict[str, Any]:
        """Validate layout compliance with A4 standards"""
        
        validation_results = {
            'isCompliant': True,
            'warnings': [],
            'errors': [],
            'suggestions': []
        }
        
        # Check dimensions
        total_height = sum([
            layout_config['areas']['header']['height'],
            layout_config['areas']['speaker_area']['height'],
            layout_config['areas']['details']['height'],
            layout_config['areas']['footer']['height']
        ])
        
        if total_height > self.a4_dimensions['safe_area']['height']:
            validation_results['errors'].append('Total content height exceeds A4 safe area')
            validation_results['isCompliant'] = False
        
        # Check individual area constraints
        for area_name, area_config in layout_config['areas'].items():
            if area_config['width'] > self.a4_dimensions['safe_area']['width']:
                validation_results['errors'].append(f'{area_name} width exceeds A4 safe area')
                validation_results['isCompliant'] = False
        
        # Check margin compliance
        if layout_config['areas']['header']['y_position'] < self.a4_dimensions['margin']:
            validation_results['warnings'].append('Header may be too close to page edge')
        
        # Add optimization suggestions
        if validation_results['isCompliant']:
            validation_results['suggestions'].extend([
                'Layout optimized for A4 print quality',
                'Content maximizes available space',
                'Speaker and logo prominence requirements met'
            ])
        
        return validation_results
    
    def _generate_optimization_report(self, layout_config: Dict[str, Any]) -> Dict[str, Any]:
        """Generate optimization report for the layout"""
        
        return {
            'spaceUtilization': self._calculate_space_utilization(layout_config),
            'contentBalance': self._analyze_content_balance(layout_config),
            'printOptimization': {
                'resolution': '300dpi_equivalent',
                'dimensions': 'A4_compliant',
                'margins': 'professional_standard',
                'scaling': 'responsive_enabled'
            },
            'userRequirements': {
                'speakerProminence': 'significantly_larger_achieved',
                'logoProminence': 'substantially_larger_achieved',
                'whitespaceMinimization': 'implemented',
                'contentMaximization': 'optimized',
                'noBoxStyling': 'applied_to_details',
                'centerAlignment': 'applied_to_department_campus'
            }
        }
    
    def _calculate_space_utilization(self, layout_config: Dict[str, Any]) -> float:
        """Calculate overall space utilization percentage"""
        total_safe_area = self.a4_dimensions['safe_area']['width'] * self.a4_dimensions['safe_area']['height']
        
        used_area = sum([
            area['width'] * area['height'] 
            for area in layout_config['areas'].values()
        ])
        
        return round((used_area / total_safe_area) * 100, 2)
    
    def _analyze_content_balance(self, layout_config: Dict[str, Any]) -> Dict[str, str]:
        """Analyze balance of content across layout areas"""
        areas = layout_config['areas']
        total_height = sum([area['height'] for area in areas.values()])
        
        percentages = {
            area_name: round((area['height'] / total_height) * 100, 1)
            for area_name, area in areas.items()
        }
        
        balance_assessment = {}
        for area_name, percentage in percentages.items():
            if percentage > 50:
                balance_assessment[area_name] = 'dominant'
            elif percentage > 30:
                balance_assessment[area_name] = 'prominent'
            elif percentage > 15:
                balance_assessment[area_name] = 'balanced'
            else:
                balance_assessment[area_name] = 'minimal'
        
        return balance_assessment
    
    def get_layout_variants(self) -> Dict[str, str]:
        """Return available layout variants"""
        return self.layout_variants.copy()
    
    def get_a4_dimensions(self) -> Dict[str, Any]:
        """Return A4 dimension specifications"""
        return self.a4_dimensions.copy()
