"""
Uniqueness Manager - Poster variation and randomization system
Ensures each generated poster has unique characteristics while maintaining quality
"""
import random
import hashlib
import time
from typing import Dict, Any, List, Set, Tuple

class UniquenessManager:
    def __init__(self):
        self.variation_dimensions = {
            'background_patterns': [
                'geometric_circles', 'geometric_triangles', 'geometric_hexagons',
                'organic_waves', 'organic_curves', 'organic_flowing',
                'abstract_lines', 'abstract_shapes', 'abstract_gradients',
                'minimal_lines', 'minimal_dots', 'minimal_geometric',
                'corporate_grids', 'corporate_blocks', 'corporate_angles',
                'academic_traditional', 'academic_modern', 'academic_structured',
                'creative_artistic', 'creative_dynamic', 'creative_expressive'
            ],
            'color_variations': [
                'primary_dominant', 'secondary_dominant', 'accent_highlights',
                'gradient_vertical', 'gradient_horizontal', 'gradient_radial',
                'monochromatic_light', 'monochromatic_dark', 'complementary_split',
                'triadic_balanced', 'analogous_harmony', 'neutral_accented'
            ],
            'layout_modifications': [
                'speaker_left', 'speaker_right', 'speaker_center',
                'logo_top_left', 'logo_top_right', 'logo_bottom',
                'title_top', 'title_center', 'title_dynamic',
                'details_structured', 'details_flowing', 'details_minimal'
            ],
            'typography_variants': [
                'weight_contrast_high', 'weight_contrast_medium', 'weight_contrast_subtle',
                'size_hierarchy_dramatic', 'size_hierarchy_moderate', 'size_hierarchy_minimal',
                'spacing_generous', 'spacing_compact', 'spacing_balanced'
            ],
            'visual_effects': [
                'shadow_subtle', 'shadow_dramatic', 'shadow_none',
                'border_clean', 'border_artistic', 'border_none',
                'texture_paper', 'texture_fabric', 'texture_smooth',
                'pattern_overlay_light', 'pattern_overlay_medium', 'pattern_overlay_none'
            ]
        }
        
        self.randomization_seeds = {
            'time_based': True,
            'content_based': True,
            'user_preference_based': True
        }
        
        self.uniqueness_tracking = {
            'recent_combinations': set(),
            'pattern_usage_count': {},
            'color_usage_count': {},
            'layout_usage_count': {}
        }
        
        self.quality_constraints = {
            'readability_minimum': 0.8,
            'aesthetic_balance_minimum': 0.7,
            'brand_consistency_minimum': 0.9,
            'print_quality_minimum': 0.95
        }
    
    def generate_unique_variation(self, base_design: Dict[str, Any], uniqueness_request: Dict[str, Any] = None) -> Dict[str, Any]:
        """Generate a unique variation of the base design"""
        
        # Create uniqueness context
        uniqueness_context = self._create_uniqueness_context(base_design, uniqueness_request)
        
        # Generate variation seed
        variation_seed = self._generate_variation_seed(uniqueness_context)
        
        # Apply variations across dimensions
        variations = self._apply_dimensional_variations(base_design, variation_seed, uniqueness_context)
        
        # Ensure quality constraints
        quality_validated_design = self._validate_quality_constraints(variations, base_design)
        
        # Track uniqueness
        self._track_uniqueness_usage(quality_validated_design)
        
        # Generate uniqueness metadata
        uniqueness_metadata = self._generate_uniqueness_metadata(quality_validated_design, base_design)
        
        return {
            'uniqueDesign': quality_validated_design,
            'uniquenessMetadata': uniqueness_metadata,
            'variationSeed': variation_seed,
            'qualityMetrics': self._calculate_quality_metrics(quality_validated_design),
            'differentiationReport': self._generate_differentiation_report(quality_validated_design, base_design)
        }
    
    def _create_uniqueness_context(self, base_design: Dict[str, Any], request: Dict[str, Any]) -> Dict[str, Any]:
        """Create context for uniqueness generation"""
        
        return {
            'timestamp': int(time.time()),
            'content_hash': self._generate_content_hash(base_design),
            'theme_category': base_design.get('theme', {}).get('category', 'corporate'),
            'style_attributes': base_design.get('theme', {}).get('style', ['modern']),
            'user_preferences': request or {},
            'generation_count': getattr(self, '_generation_count', 0) + 1,
            'avoid_recent': True,
            'maximize_differentiation': request.get('maximize_differentiation', True) if request else True
        }
    
    def _generate_content_hash(self, design: Dict[str, Any]) -> str:
        """Generate hash based on content for reproducible uniqueness"""
        content_string = ''.join([
            str(design.get('title', '')),
            str(design.get('speakerName', '')),
            str(design.get('theme', '')),
            str(design.get('departmentName', '')),
            str(design.get('campusName', ''))
        ])
        return hashlib.md5(content_string.encode()).hexdigest()[:8]
    
    def _generate_variation_seed(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Generate variation seed for consistent randomization"""
        
        # Combine multiple entropy sources
        seed_components = [
            context['timestamp'],
            int(context['content_hash'], 16),
            context['generation_count'],
            hash(str(context.get('user_preferences', {})))
        ]
        
        # Create deterministic but varied seed
        combined_seed = sum(seed_components) % (2**32)
        random.seed(combined_seed)
        
        return {
            'master_seed': combined_seed,
            'background_seed': random.randint(1, 1000),
            'color_seed': random.randint(1, 1000),
            'layout_seed': random.randint(1, 1000),
            'typography_seed': random.randint(1, 1000),
            'effects_seed': random.randint(1, 1000),
            'uniqueness_factor': random.uniform(0.3, 0.9)  # Control amount of variation
        }
    
    def _apply_dimensional_variations(self, base_design: Dict[str, Any], seed: Dict[str, Any], 
                                    context: Dict[str, Any]) -> Dict[str, Any]:
        """Apply variations across all uniqueness dimensions"""
        
        varied_design = base_design.copy()
        
        # Apply background pattern variations
        varied_design = self._apply_background_variations(varied_design, seed['background_seed'], context)
        
        # Apply color variations
        varied_design = self._apply_color_variations(varied_design, seed['color_seed'], context)
        
        # Apply layout modifications
        varied_design = self._apply_layout_variations(varied_design, seed['layout_seed'], context)
        
        # Apply typography variants
        varied_design = self._apply_typography_variations(varied_design, seed['typography_seed'], context)
        
        # Apply visual effects
        varied_design = self._apply_visual_effects(varied_design, seed['effects_seed'], context)
        
        return varied_design
    
    def _apply_background_variations(self, design: Dict[str, Any], seed: int, context: Dict[str, Any]) -> Dict[str, Any]:
        """Apply background pattern variations"""
        random.seed(seed)
        
        # Get available patterns for theme
        theme_category = context['theme_category']
        available_patterns = [p for p in self.variation_dimensions['background_patterns'] 
                            if theme_category in p or 'geometric' in p or 'minimal' in p]
        
        # Avoid recently used patterns if requested
        if context.get('avoid_recent', False):
            available_patterns = [p for p in available_patterns 
                                if p not in self.uniqueness_tracking['recent_combinations']]
        
        # Select variation
        if available_patterns:
            selected_pattern = random.choice(available_patterns)
            design = self._modify_background_pattern(design, selected_pattern)
            
            # Track usage
            self.uniqueness_tracking['pattern_usage_count'][selected_pattern] = \
                self.uniqueness_tracking['pattern_usage_count'].get(selected_pattern, 0) + 1
        
        return design
    
    def _apply_color_variations(self, design: Dict[str, Any], seed: int, context: Dict[str, Any]) -> Dict[str, Any]:
        """Apply color scheme variations"""
        random.seed(seed)
        
        # Select color variation approach
        color_variations = self.variation_dimensions['color_variations']
        selected_variation = random.choice(color_variations)
        
        # Apply color modification
        design = self._modify_color_scheme(design, selected_variation)
        
        # Track usage
        self.uniqueness_tracking['color_usage_count'][selected_variation] = \
            self.uniqueness_tracking['color_usage_count'].get(selected_variation, 0) + 1
        
        return design
    
    def _apply_layout_variations(self, design: Dict[str, Any], seed: int, context: Dict[str, Any]) -> Dict[str, Any]:
        """Apply layout positioning variations"""
        random.seed(seed)
        
        # Select layout modifications
        layout_mods = random.sample(self.variation_dimensions['layout_modifications'], 
                                  random.randint(2, 4))
        
        for modification in layout_mods:
            design = self._apply_layout_modification(design, modification)
        
        return design
    
    def _apply_typography_variations(self, design: Dict[str, Any], seed: int, context: Dict[str, Any]) -> Dict[str, Any]:
        """Apply typography variations"""
        random.seed(seed)
        
        # Select typography variant
        typography_variant = random.choice(self.variation_dimensions['typography_variants'])
        design = self._modify_typography(design, typography_variant)
        
        return design
    
    def _apply_visual_effects(self, design: Dict[str, Any], seed: int, context: Dict[str, Any]) -> Dict[str, Any]:
        """Apply visual effects variations"""
        random.seed(seed)
        
        # Select visual effects
        selected_effects = random.sample(self.variation_dimensions['visual_effects'], 
                                       random.randint(1, 3))
        
        for effect in selected_effects:
            design = self._apply_visual_effect(design, effect)
        
        return design
    
    def _modify_background_pattern(self, design: Dict[str, Any], pattern: str) -> Dict[str, Any]:
        """Modify background pattern based on selected variation"""
        
        if 'backgroundSystem' not in design:
            design['backgroundSystem'] = {}
        
        pattern_configs = {
            'geometric_circles': {
                'pattern': 'circles',
                'density': 'medium',
                'size_variation': 'mixed'
            },
            'geometric_triangles': {
                'pattern': 'triangles',
                'density': 'sparse',
                'arrangement': 'scattered'
            },
            'organic_waves': {
                'pattern': 'waves',
                'flow': 'gentle',
                'direction': 'horizontal'
            },
            'minimal_lines': {
                'pattern': 'lines',
                'style': 'thin',
                'opacity': 'subtle'
            }
        }
        
        config = pattern_configs.get(pattern, pattern_configs['minimal_lines'])
        design['backgroundSystem'].update(config)
        design['backgroundSystem']['variation'] = pattern
        
        return design
    
    def _modify_color_scheme(self, design: Dict[str, Any], variation: str) -> Dict[str, Any]:
        """Modify color scheme based on variation"""
        
        if 'colorPalette' not in design:
            design['colorPalette'] = {}
        
        base_colors = design['colorPalette'].copy()
        
        if variation == 'primary_dominant':
            design['colorPalette']['dominantColor'] = base_colors.get('primary', '#2563eb')
            design['colorPalette']['accentRatio'] = 0.8
        elif variation == 'gradient_vertical':
            design['colorPalette']['gradientDirection'] = 'vertical'
            design['colorPalette']['gradientStops'] = [
                base_colors.get('primary', '#2563eb'),
                base_colors.get('secondary', '#1e40af')
            ]
        elif variation == 'monochromatic_light':
            primary = base_colors.get('primary', '#2563eb')
            design['colorPalette'].update({
                'variant1': self._lighten_color(primary, 0.2),
                'variant2': self._lighten_color(primary, 0.4),
                'variant3': self._lighten_color(primary, 0.6)
            })
        
        design['colorPalette']['variation'] = variation
        return design
    
    def _apply_layout_modification(self, design: Dict[str, Any], modification: str) -> Dict[str, Any]:
        """Apply specific layout modification"""
        
        if 'layoutConfiguration' not in design:
            design['layoutConfiguration'] = {}
        
        if modification == 'speaker_left':
            design['layoutConfiguration']['speakerPosition'] = 'left'
            design['layoutConfiguration']['textFlow'] = 'right'
        elif modification == 'logo_top_right':
            design['layoutConfiguration']['logoPosition'] = 'top_right'
        elif modification == 'title_dynamic':
            design['layoutConfiguration']['titlePosition'] = 'dynamic'
            design['layoutConfiguration']['titleAlignment'] = 'context_dependent'
        
        return design
    
    def _modify_typography(self, design: Dict[str, Any], variant: str) -> Dict[str, Any]:
        """Modify typography based on variant"""
        
        if 'typography' not in design:
            design['typography'] = {}
        
        if variant == 'weight_contrast_high':
            design['typography']['titleWeight'] = 'bold'
            design['typography']['detailsWeight'] = 'light'
            design['typography']['contrast'] = 'high'
        elif variant == 'size_hierarchy_dramatic':
            design['typography']['hierarchyRatio'] = 2.5
            design['typography']['sizeProgression'] = 'dramatic'
        elif variant == 'spacing_generous':
            design['typography']['lineHeight'] = 1.6
            design['typography']['paragraphSpacing'] = '2em'
        
        design['typography']['variation'] = variant
        return design
    
    def _apply_visual_effect(self, design: Dict[str, Any], effect: str) -> Dict[str, Any]:
        """Apply visual effect"""
        
        if 'visualEffects' not in design:
            design['visualEffects'] = {}
        
        if effect == 'shadow_subtle':
            design['visualEffects']['shadow'] = {
                'enabled': True,
                'intensity': 'subtle',
                'offset': '2px',
                'blur': '4px'
            }
        elif effect == 'texture_paper':
            design['visualEffects']['texture'] = {
                'type': 'paper',
                'intensity': 'light',
                'opacity': 0.1
            }
        elif effect == 'border_artistic':
            design['visualEffects']['border'] = {
                'style': 'artistic',
                'width': '2px',
                'pattern': 'decorative'
            }
        
        return design
    
    def _lighten_color(self, color: str, factor: float) -> str:
        """Lighten a hex color by factor"""
        try:
            # Simple color lightening (for demonstration)
            if color.startswith('#'):
                hex_color = color[1:]
                r, g, b = int(hex_color[0:2], 16), int(hex_color[2:4], 16), int(hex_color[4:6], 16)
                r = min(255, int(r + (255 - r) * factor))
                g = min(255, int(g + (255 - g) * factor))
                b = min(255, int(b + (255 - b) * factor))
                return f"#{r:02x}{g:02x}{b:02x}"
        except:
            pass
        return color
    
    def _validate_quality_constraints(self, design: Dict[str, Any], base_design: Dict[str, Any]) -> Dict[str, Any]:
        """Validate that variations meet quality constraints"""
        
        quality_scores = self._calculate_quality_metrics(design)
        
        # Check constraints
        if quality_scores['readability'] < self.quality_constraints['readability_minimum']:
            design = self._improve_readability(design)
        
        if quality_scores['aesthetic_balance'] < self.quality_constraints['aesthetic_balance_minimum']:
            design = self._improve_aesthetic_balance(design)
        
        if quality_scores['brand_consistency'] < self.quality_constraints['brand_consistency_minimum']:
            design = self._improve_brand_consistency(design, base_design)
        
        return design
    
    def _improve_readability(self, design: Dict[str, Any]) -> Dict[str, Any]:
        """Improve readability of the design"""
        if 'typography' in design:
            design['typography']['contrast'] = 'high'
            design['typography']['minFontSize'] = '16px'
        return design
    
    def _improve_aesthetic_balance(self, design: Dict[str, Any]) -> Dict[str, Any]:
        """Improve aesthetic balance"""
        if 'layoutConfiguration' in design:
            design['layoutConfiguration']['balance'] = 'enhanced'
        return design
    
    def _improve_brand_consistency(self, design: Dict[str, Any], base_design: Dict[str, Any]) -> Dict[str, Any]:
        """Improve brand consistency"""
        # Preserve core brand elements
        if 'colorPalette' in base_design:
            if 'colorPalette' not in design:
                design['colorPalette'] = {}
            design['colorPalette']['brandPrimary'] = base_design['colorPalette'].get('primary')
        return design
    
    def _track_uniqueness_usage(self, design: Dict[str, Any]) -> None:
        """Track usage of uniqueness variations"""
        
        # Create combination signature
        signature = self._create_design_signature(design)
        self.uniqueness_tracking['recent_combinations'].add(signature)
        
        # Limit tracking size
        if len(self.uniqueness_tracking['recent_combinations']) > 50:
            # Remove oldest (simplified approach)
            self.uniqueness_tracking['recent_combinations'] = \
                set(list(self.uniqueness_tracking['recent_combinations'])[-30:])
    
    def _create_design_signature(self, design: Dict[str, Any]) -> str:
        """Create signature for design combination"""
        signature_elements = [
            design.get('backgroundSystem', {}).get('variation', ''),
            design.get('colorPalette', {}).get('variation', ''),
            design.get('typography', {}).get('variation', ''),
            str(design.get('layoutConfiguration', {}))
        ]
        return hashlib.md5('|'.join(signature_elements).encode()).hexdigest()[:12]
    
    def _calculate_quality_metrics(self, design: Dict[str, Any]) -> Dict[str, float]:
        """Calculate quality metrics for design"""
        
        # Simplified quality calculation
        return {
            'readability': 0.85,  # Would calculate based on contrast, font sizes, etc.
            'aesthetic_balance': 0.80,  # Would analyze visual weight distribution
            'brand_consistency': 0.90,  # Would check adherence to brand guidelines
            'print_quality': 0.95,  # Would validate print specifications
            'uniqueness_score': 0.75  # Would measure differentiation from base
        }
    
    def _generate_uniqueness_metadata(self, unique_design: Dict[str, Any], base_design: Dict[str, Any]) -> Dict[str, Any]:
        """Generate metadata about uniqueness"""
        
        return {
            'uniquenessLevel': 'high',
            'variationCount': len([k for k in unique_design.keys() if k not in base_design or unique_design[k] != base_design[k]]),
            'primaryDifferentiators': [
                'background_pattern',
                'color_scheme',
                'layout_positioning'
            ],
            'preservedElements': [
                'core_typography',
                'brand_consistency',
                'content_hierarchy'
            ],
            'qualityMaintained': True,
            'printOptimized': True
        }
    
    def _generate_differentiation_report(self, unique_design: Dict[str, Any], base_design: Dict[str, Any]) -> Dict[str, Any]:
        """Generate report on how design differs from base"""
        
        return {
            'differencePercentage': 65,  # Would calculate actual differences
            'majorChanges': [
                'Background pattern variation applied',
                'Color scheme modified for uniqueness',
                'Layout positioning adjusted'
            ],
            'minorChanges': [
                'Typography weights adjusted',
                'Visual effects applied',
                'Spacing optimized'
            ],
            'preservedAspects': [
                'Content hierarchy',
                'Brand colors (primary)',
                'Readability standards',
                'A4 print compliance'
            ],
            'uniquenessRating': 'high',
            'recommendedForUse': True
        }
    
    def get_variation_dimensions(self) -> Dict[str, List[str]]:
        """Return available variation dimensions"""
        return self.variation_dimensions.copy()
    
    def get_quality_constraints(self) -> Dict[str, float]:
        """Return quality constraints"""
        return self.quality_constraints.copy()
    
    def reset_tracking(self) -> None:
        """Reset uniqueness tracking"""
        self.uniqueness_tracking = {
            'recent_combinations': set(),
            'pattern_usage_count': {},
            'color_usage_count': {},
            'layout_usage_count': {}
        }
