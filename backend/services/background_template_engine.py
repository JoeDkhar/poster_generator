"""
Background Template Engine - Dynamic background selection and generation
Handles multiple background templates, patterns, and compositions
"""
import random
from typing import Dict, Any, List, Tuple

class BackgroundTemplateEngine:
    def __init__(self):
        self.background_categories = {
            'geometric': {
                'patterns': ['diagonal-grid', 'hexagon-mesh', 'triangle-network', 'line-intersections'],
                'compositions': ['full-coverage', 'corner-emphasis', 'center-radial', 'diagonal-flow'],
                'intensity_levels': ['subtle', 'moderate', 'bold']
            },
            'organic': {
                'patterns': ['flowing-curves', 'natural-waves', 'leaf-patterns', 'cloud-formations'],
                'compositions': ['radial-burst', 'flowing-streams', 'organic-clusters', 'nature-scatter'],
                'intensity_levels': ['gentle', 'moderate', 'vibrant']
            },
            'abstract': {
                'patterns': ['color-blocks', 'gradient-mesh', 'particle-systems', 'fractal-elements'],
                'compositions': ['asymmetric-balance', 'dynamic-tension', 'color-explosion', 'abstract-flow'],
                'intensity_levels': ['minimal', 'expressive', 'bold']
            },
            'minimal': {
                'patterns': ['clean-lines', 'subtle-gradients', 'simple-shapes', 'negative-space'],
                'compositions': ['edge-accents', 'corner-details', 'linear-emphasis', 'breathing-room'],
                'intensity_levels': ['ultra-subtle', 'refined', 'clean']
            },
            'corporate': {
                'patterns': ['professional-grid', 'business-lines', 'structured-elements', 'corporate-blocks'],
                'compositions': ['header-footer', 'side-panels', 'grid-system', 'professional-layout'],
                'intensity_levels': ['conservative', 'moderate', 'authoritative']
            },
            'academic': {
                'patterns': ['scholarly-grid', 'institutional-lines', 'academic-borders', 'formal-elements'],
                'compositions': ['traditional-layout', 'formal-structure', 'academic-frame', 'institutional-design'],
                'intensity_levels': ['traditional', 'formal', 'distinguished']
            },
            'creative': {
                'patterns': ['artistic-splash', 'creative-burst', 'expressive-strokes', 'artistic-flow'],
                'compositions': ['dynamic-chaos', 'creative-freedom', 'artistic-expression', 'innovative-layout'],
                'intensity_levels': ['playful', 'expressive', 'explosive']
            }
        }
        
        # Layout templates with different positioning strategies
        self.layout_templates = {
            'template-A': {
                'name': 'Centered Prominence',
                'description': 'Classic centered layout with maximum visual impact',
                'content_positioning': {
                    'header': 'top-center',
                    'speaker': 'center-prominent',
                    'details': 'bottom-integrated'
                },
                'space_utilization': 'maximum',
                'background_compatibility': ['geometric', 'minimal', 'corporate']
            },
            'template-B': {
                'name': 'Left-Weighted Modern',
                'description': 'Contemporary left-aligned layout with dynamic flow',
                'content_positioning': {
                    'header': 'top-left',
                    'speaker': 'left-featured',
                    'details': 'right-floating'
                },
                'space_utilization': 'optimized',
                'background_compatibility': ['abstract', 'creative', 'organic']
            },
            'template-C': {
                'name': 'Right-Featured Creative',
                'description': 'Creative right-weighted layout with artistic flow',
                'content_positioning': {
                    'header': 'top-center',
                    'speaker': 'right-prominent',
                    'details': 'left-integrated'
                },
                'space_utilization': 'balanced',
                'background_compatibility': ['creative', 'abstract', 'organic']
            },
            'template-D': {
                'name': 'Diagonal Flow Dynamic',
                'description': 'Dynamic diagonal layout maximizing visual interest',
                'content_positioning': {
                    'header': 'top-right',
                    'speaker': 'diagonal-flow',
                    'details': 'integrated-flow'
                },
                'space_utilization': 'maximum',
                'background_compatibility': ['geometric', 'abstract', 'creative']
            },
            'template-E': {
                'name': 'Full Canvas Utilization',
                'description': 'Maximum space usage with strategic positioning',
                'content_positioning': {
                    'header': 'top-distributed',
                    'speaker': 'canvas-spanning',
                    'details': 'anchored-corners'
                },
                'space_utilization': 'maximum',
                'background_compatibility': ['all']
            }
        }
    
    def generate_background_system(self, theme_analysis: Dict[str, Any], unique_seed: int) -> Dict[str, Any]:
        """Generate complete background system based on theme analysis"""
        random.seed(unique_seed)
        
        # Determine background category from theme
        category = self._determine_background_category(theme_analysis)
        category_config = self.background_categories[category]
        
        # Select patterns and composition
        selected_patterns = random.sample(category_config['patterns'], k=min(3, len(category_config['patterns'])))
        composition = random.choice(category_config['compositions'])
        intensity = self._select_intensity(theme_analysis, category_config['intensity_levels'])
        
        # Generate layer configuration
        layers = self._generate_background_layers(selected_patterns, intensity, category)
        
        return {
            'category': category,
            'patterns': selected_patterns,
            'layers': layers,
            'composition': composition,
            'intensity': intensity,
            'unique_id': f"{category}-{unique_seed % 10000}",
            'generation_params': {
                'seed': unique_seed,
                'theme_influence': theme_analysis.get('primary_theme', 'general'),
                'style_preference': theme_analysis.get('style', 'modern')
            }
        }
    
    def generate_color_palette(self, theme_analysis: Dict[str, Any], background_config: Dict[str, Any]) -> Dict[str, Any]:
        """Generate theme-appropriate color palette"""
        category = background_config['category']
        intensity = background_config['intensity']
        
        # Base color schemes by category
        color_schemes = {
            'geometric': {
                'primary': '#1e3a8a', 'secondary': '#6b7280', 'accent': '#3b82f6',
                'background': '#f8fafc', 'text': '#1e293b', 'complementary': '#8b5cf6',
                'highlight': '#ffffff', 'neutral': '#e5e7eb'
            },
            'organic': {
                'primary': '#065f46', 'secondary': '#6b7280', 'accent': '#10b981',
                'background': '#f0fdf4', 'text': '#1e293b', 'complementary': '#f59e0b',
                'highlight': '#ffffff', 'neutral': '#d1fae5'
            },
            'abstract': {
                'primary': '#7c2d92', 'secondary': '#6b7280', 'accent': '#a855f7',
                'background': '#faf5ff', 'text': '#1e293b', 'complementary': '#f97316',
                'highlight': '#ffffff', 'neutral': '#e9d5ff'
            },
            'minimal': {
                'primary': '#374151', 'secondary': '#9ca3af', 'accent': '#6b7280',
                'background': '#ffffff', 'text': '#1f2937', 'complementary': '#4b5563',
                'highlight': '#f9fafb', 'neutral': '#f3f4f6'
            },
            'corporate': {
                'primary': '#1e40af', 'secondary': '#64748b', 'accent': '#2563eb',
                'background': '#f8fafc', 'text': '#0f172a', 'complementary': '#dc2626',
                'highlight': '#ffffff', 'neutral': '#e2e8f0'
            },
            'academic': {
                'primary': '#7c2d12', 'secondary': '#78716c', 'accent': '#ea580c',
                'background': '#fefdf8', 'text': '#1c1917', 'complementary': '#0369a1',
                'highlight': '#ffffff', 'neutral': '#f5f5f4'
            },
            'creative': {
                'primary': '#be185d', 'secondary': '#6b7280', 'accent': '#ec4899',
                'background': '#fdf2f8', 'text': '#1e293b', 'complementary': '#0891b2',
                'highlight': '#ffffff', 'neutral': '#fce7f3'
            }
        }
        
        base_palette = color_schemes.get(category, color_schemes['geometric'])
        
        # Adjust intensity
        if intensity in ['bold', 'explosive', 'vibrant']:
            # Increase saturation for bold themes
            return self._enhance_color_saturation(base_palette)
        elif intensity in ['subtle', 'ultra-subtle', 'gentle']:
            # Reduce saturation for subtle themes
            return self._reduce_color_saturation(base_palette)
        
        return base_palette
    
    def _determine_background_category(self, theme_analysis: Dict[str, Any]) -> str:
        """Determine appropriate background category from theme analysis"""
        theme = theme_analysis.get('primary_theme', '').lower()
        style = theme_analysis.get('style', '').lower()
        
        # Theme-to-category mapping
        if any(word in theme for word in ['tech', 'technology', 'digital', 'innovation']):
            return 'geometric'
        elif any(word in theme for word in ['environment', 'nature', 'sustainability', 'green']):
            return 'organic'
        elif any(word in theme for word in ['creative', 'art', 'design', 'artistic']):
            return 'creative'
        elif any(word in theme for word in ['business', 'corporate', 'professional', 'industry']):
            return 'corporate'
        elif any(word in theme for word in ['academic', 'education', 'university', 'research']):
            return 'academic'
        elif any(word in theme for word in ['minimal', 'clean', 'simple']):
            return 'minimal'
        else:
            # Default to abstract for general themes
            return 'abstract'
    
    def _select_intensity(self, theme_analysis: Dict[str, Any], available_intensities: List[str]) -> str:
        """Select appropriate intensity level"""
        mood = theme_analysis.get('mood', 'moderate').lower()
        
        if mood in ['energetic', 'dynamic', 'bold']:
            return available_intensities[-1]  # Highest intensity
        elif mood in ['calm', 'peaceful', 'subtle']:
            return available_intensities[0]   # Lowest intensity
        else:
            return available_intensities[len(available_intensities)//2]  # Middle intensity
    
    def _generate_background_layers(self, patterns: List[str], intensity: str, category: str) -> List[Dict[str, Any]]:
        """Generate layered background configuration"""
        layers = []
        
        # Primary layer
        primary_opacity = {'subtle': 0.06, 'moderate': 0.10, 'bold': 0.15}.get(intensity, 0.10)
        layers.append({
            'type': 'primary',
            'pattern': patterns[0] if patterns else 'default-pattern',
            'opacity': primary_opacity,
            'blend_mode': 'normal',
            'z_index': 1
        })
        
        # Secondary layer
        if len(patterns) > 1:
            secondary_opacity = {'subtle': 0.03, 'moderate': 0.06, 'bold': 0.10}.get(intensity, 0.06)
            layers.append({
                'type': 'secondary',
                'pattern': patterns[1],
                'opacity': secondary_opacity,
                'blend_mode': 'multiply',
                'z_index': 2
            })
        
        # Accent layer for high intensity
        if intensity in ['bold', 'explosive', 'vibrant'] and len(patterns) > 2:
            layers.append({
                'type': 'accent',
                'pattern': patterns[2],
                'opacity': 0.04,
                'blend_mode': 'overlay',
                'z_index': 3
            })
        
        return layers
    
    def _enhance_color_saturation(self, palette: Dict[str, str]) -> Dict[str, str]:
        """Enhance color saturation for bold themes"""
        # This would implement color manipulation logic
        # For now, return enhanced versions
        enhanced = palette.copy()
        # Implementation would adjust HSL values
        return enhanced
    
    def _reduce_color_saturation(self, palette: Dict[str, str]) -> Dict[str, str]:
        """Reduce color saturation for subtle themes"""
        # This would implement color manipulation logic
        # For now, return muted versions
        muted = palette.copy()
        # Implementation would adjust HSL values
        return muted
    
    def get_default_background(self) -> Dict[str, Any]:
        """Return default background configuration"""
        return {
            'category': 'geometric',
            'patterns': ['clean-lines', 'subtle-gradients'],
            'layers': [
                {'type': 'primary', 'pattern': 'clean-lines', 'opacity': 0.08, 'blend_mode': 'normal', 'z_index': 1}
            ],
            'composition': 'full-coverage',
            'intensity': 'moderate',
            'unique_id': 'default-bg'
        }
    
    def get_default_colors(self) -> Dict[str, str]:
        """Return default color palette"""
        return {
            'primary': '#1e3a8a',
            'secondary': '#6b7280',
            'accent': '#3b82f6',
            'background': '#f8fafc',
            'text': '#1e293b',
            'complementary': '#8b5cf6',
            'highlight': '#ffffff',
            'neutral': '#e5e7eb'
        }
