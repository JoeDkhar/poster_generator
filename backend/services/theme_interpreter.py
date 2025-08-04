"""
Theme Interpreter - Theme analysis and visual style mapping
Converts user themes into comprehensive visual design specifications
"""
import re
from typing import Dict, Any, List, Tuple

class ThemeInterpreter:
    def __init__(self):
        self.theme_categories = {
            'academic': ['education', 'university', 'college', 'research', 'scholarly', 'academic'],
            'corporate': ['business', 'professional', 'corporate', 'enterprise', 'commercial'],
            'creative': ['creative', 'artistic', 'design', 'innovative', 'modern', 'contemporary'],
            'technical': ['technology', 'tech', 'engineering', 'software', 'digital', 'innovation'],
            'medical': ['medical', 'healthcare', 'health', 'clinical', 'hospital', 'wellness'],
            'scientific': ['science', 'research', 'laboratory', 'scientific', 'analysis'],
            'cultural': ['cultural', 'arts', 'humanities', 'literature', 'philosophy'],
            'minimal': ['minimal', 'clean', 'simple', 'elegant', 'minimalist']
        }
        
        self.style_attributes = {
            'formal': ['formal', 'traditional', 'classic', 'conservative', 'standard'],
            'modern': ['modern', 'contemporary', 'current', 'fresh', 'updated'],
            'dynamic': ['dynamic', 'energetic', 'vibrant', 'active', 'engaging'],
            'elegant': ['elegant', 'sophisticated', 'refined', 'premium', 'luxury'],
            'bold': ['bold', 'strong', 'impactful', 'striking', 'powerful'],
            'subtle': ['subtle', 'gentle', 'soft', 'understated', 'delicate']
        }
        
        self.color_associations = {
            'blue': ['trust', 'professional', 'corporate', 'academic', 'technology'],
            'green': ['growth', 'health', 'nature', 'wellness', 'sustainability'],
            'red': ['energy', 'passion', 'urgency', 'important', 'bold'],
            'purple': ['creativity', 'innovation', 'luxury', 'wisdom', 'academic'],
            'orange': ['energy', 'creativity', 'friendly', 'approachable', 'warm'],
            'gray': ['professional', 'neutral', 'sophisticated', 'modern', 'minimal'],
            'teal': ['balance', 'clarity', 'communication', 'professional', 'fresh'],
            'gold': ['premium', 'excellence', 'achievement', 'prestigious', 'formal']
        }
    
    def interpret_theme(self, theme_input: str, context_data: Dict[str, Any] = None) -> Dict[str, Any]:
        """Interpret user theme input and generate comprehensive visual specifications"""
        
        # Clean and analyze theme input
        cleaned_theme = self._clean_theme_input(theme_input)
        theme_analysis = self._analyze_theme_components(cleaned_theme)
        
        # Determine theme category and style
        theme_category = self._determine_theme_category(theme_analysis)
        style_attributes = self._determine_style_attributes(theme_analysis)
        
        # Generate color palette suggestions
        color_palette = self._generate_color_suggestions(theme_analysis, theme_category)
        
        # Map to background categories
        background_mapping = self._map_to_background_categories(theme_category, style_attributes)
        
        # Generate typography recommendations
        typography = self._generate_typography_recommendations(theme_category, style_attributes)
        
        # Create visual hierarchy rules
        visual_hierarchy = self._create_visual_hierarchy(theme_category, style_attributes)
        
        # Generate layout preferences
        layout_preferences = self._generate_layout_preferences(theme_category, style_attributes)
        
        return {
            'originalTheme': theme_input,
            'cleanedTheme': cleaned_theme,
            'themeAnalysis': theme_analysis,
            'category': theme_category,
            'style': style_attributes,
            'colorPalette': color_palette,
            'backgroundMapping': background_mapping,
            'typography': typography,
            'visualHierarchy': visual_hierarchy,
            'layoutPreferences': layout_preferences,
            'designSpecs': self._generate_design_specifications(
                theme_category, style_attributes, color_palette
            )
        }
    
    def _clean_theme_input(self, theme: str) -> str:
        """Clean and normalize theme input"""
        if not theme:
            return "Modern Professional Conference"
        
        # Remove quotes and extra whitespace
        cleaned = re.sub(r'["\']', '', theme)
        cleaned = re.sub(r'\s+', ' ', cleaned.strip())
        
        # Convert to lowercase for analysis
        return cleaned.lower()
    
    def _analyze_theme_components(self, theme: str) -> Dict[str, Any]:
        """Analyze theme components and extract keywords"""
        words = theme.split()
        
        # Extract key components
        found_categories = []
        found_styles = []
        found_colors = []
        
        for word in words:
            # Check theme categories
            for category, keywords in self.theme_categories.items():
                if word in keywords:
                    found_categories.append(category)
            
            # Check style attributes
            for style, keywords in self.style_attributes.items():
                if word in keywords:
                    found_styles.append(style)
            
            # Check color mentions
            for color, associations in self.color_associations.items():
                if word == color or word in associations:
                    found_colors.append(color)
        
        return {
            'words': words,
            'categories': list(set(found_categories)),
            'styles': list(set(found_styles)),
            'colors': list(set(found_colors)),
            'wordCount': len(words),
            'complexity': 'high' if len(words) > 4 else 'medium' if len(words) > 2 else 'simple'
        }
    
    def _determine_theme_category(self, analysis: Dict[str, Any]) -> str:
        """Determine the primary theme category"""
        categories = analysis['categories']
        
        if not categories:
            # Default categorization based on common words
            words = analysis['words']
            if any(word in ['conference', 'seminar', 'symposium'] for word in words):
                return 'academic'
            elif any(word in ['business', 'meeting', 'corporate'] for word in words):
                return 'corporate'
            elif any(word in ['creative', 'design', 'art'] for word in words):
                return 'creative'
            else:
                return 'professional'
        
        # Return most specific category or most frequent
        category_priority = ['academic', 'technical', 'medical', 'scientific', 'creative', 'corporate', 'cultural', 'minimal']
        
        for priority_cat in category_priority:
            if priority_cat in categories:
                return priority_cat
        
        return categories[0]
    
    def _determine_style_attributes(self, analysis: Dict[str, Any]) -> List[str]:
        """Determine style attributes from theme analysis"""
        styles = analysis['styles']
        
        if not styles:
            # Infer styles from other components
            if 'academic' in analysis['categories']:
                return ['formal', 'elegant']
            elif 'creative' in analysis['categories']:
                return ['modern', 'dynamic']
            elif 'corporate' in analysis['categories']:
                return ['formal', 'modern']
            elif 'minimal' in analysis['categories']:
                return ['subtle', 'elegant']
            else:
                return ['modern', 'formal']
        
        return styles
    
    def _generate_color_suggestions(self, analysis: Dict[str, Any], category: str) -> Dict[str, Any]:
        """Generate color palette suggestions based on theme analysis"""
        
        # Primary color selection
        primary_color = self._select_primary_color(analysis, category)
        
        # Generate complementary colors
        color_scheme = self._generate_color_scheme(primary_color, category)
        
        return {
            'primary': color_scheme['primary'],
            'secondary': color_scheme['secondary'],
            'accent': color_scheme['accent'],
            'neutral': color_scheme['neutral'],
            'background': color_scheme['background'],
            'text': color_scheme['text'],
            'scheme': color_scheme['scheme_type'],
            'reasoning': color_scheme['reasoning']
        }
    
    def _select_primary_color(self, analysis: Dict[str, Any], category: str) -> str:
        """Select primary color based on analysis and category"""
        
        # Use explicitly mentioned colors first
        if analysis['colors']:
            return analysis['colors'][0]
        
        # Category-based color selection
        category_colors = {
            'academic': 'blue',
            'corporate': 'blue',
            'creative': 'purple',
            'technical': 'teal',
            'medical': 'green',
            'scientific': 'teal',
            'cultural': 'purple',
            'minimal': 'gray'
        }
        
        return category_colors.get(category, 'blue')
    
    def _generate_color_scheme(self, primary_color: str, category: str) -> Dict[str, Any]:
        """Generate complete color scheme based on primary color"""
        
        color_schemes = {
            'blue': {
                'primary': '#2563eb',
                'secondary': '#1e40af',
                'accent': '#3b82f6',
                'neutral': '#64748b',
                'background': '#f8fafc',
                'text': '#1e293b',
                'scheme_type': 'professional',
                'reasoning': 'Blue conveys trust, professionalism, and reliability'
            },
            'green': {
                'primary': '#059669',
                'secondary': '#047857',
                'accent': '#10b981',
                'neutral': '#6b7280',
                'background': '#f0fdf4',
                'text': '#1f2937',
                'scheme_type': 'natural',
                'reasoning': 'Green represents growth, health, and harmony'
            },
            'purple': {
                'primary': '#7c3aed',
                'secondary': '#6d28d9',
                'accent': '#8b5cf6',
                'neutral': '#6b7280',
                'background': '#faf5ff',
                'text': '#1f2937',
                'scheme_type': 'creative',
                'reasoning': 'Purple suggests creativity, innovation, and wisdom'
            },
            'teal': {
                'primary': '#0891b2',
                'secondary': '#0e7490',
                'accent': '#06b6d4',
                'neutral': '#64748b',
                'background': '#f0fdfa',
                'text': '#1e293b',
                'scheme_type': 'balanced',
                'reasoning': 'Teal balances professionalism with freshness'
            },
            'gray': {
                'primary': '#475569',
                'secondary': '#334155',
                'accent': '#64748b',
                'neutral': '#94a3b8',
                'background': '#f8fafc',
                'text': '#1e293b',
                'scheme_type': 'minimal',
                'reasoning': 'Gray provides sophisticated minimalism'
            },
            'red': {
                'primary': '#dc2626',
                'secondary': '#b91c1c',
                'accent': '#ef4444',
                'neutral': '#6b7280',
                'background': '#fef2f2',
                'text': '#1f2937',
                'scheme_type': 'dynamic',
                'reasoning': 'Red conveys energy and importance'
            },
            'orange': {
                'primary': '#ea580c',
                'secondary': '#c2410c',
                'accent': '#f97316',
                'neutral': '#6b7280',
                'background': '#fff7ed',
                'text': '#1f2937',
                'scheme_type': 'energetic',
                'reasoning': 'Orange is friendly and approachable'
            },
            'gold': {
                'primary': '#d97706',
                'secondary': '#b45309',
                'accent': '#f59e0b',
                'neutral': '#6b7280',
                'background': '#fffbeb',
                'text': '#1f2937',
                'scheme_type': 'premium',
                'reasoning': 'Gold represents excellence and achievement'
            }
        }
        
        return color_schemes.get(primary_color, color_schemes['blue'])
    
    def _map_to_background_categories(self, category: str, styles: List[str]) -> Dict[str, Any]:
        """Map theme to background categories and templates"""
        
        # Category to background mapping
        category_mapping = {
            'academic': ['geometric', 'minimal', 'corporate'],
            'corporate': ['corporate', 'geometric', 'minimal'],
            'creative': ['creative', 'organic', 'abstract'],
            'technical': ['geometric', 'abstract', 'minimal'],
            'medical': ['organic', 'minimal', 'geometric'],
            'scientific': ['geometric', 'abstract', 'minimal'],
            'cultural': ['organic', 'creative', 'abstract'],
            'minimal': ['minimal', 'geometric', 'organic']
        }
        
        # Style influence on background selection
        style_influence = {
            'formal': 'prefer_minimal_geometric',
            'modern': 'prefer_geometric_abstract',
            'dynamic': 'prefer_creative_organic',
            'elegant': 'prefer_minimal_organic',
            'bold': 'prefer_abstract_geometric',
            'subtle': 'prefer_minimal_organic'
        }
        
        primary_backgrounds = category_mapping.get(category, ['geometric', 'minimal'])
        
        # Apply style influence
        if styles:
            for style in styles:
                influence = style_influence.get(style, '')
                if 'minimal' in influence and 'minimal' not in primary_backgrounds[:2]:
                    primary_backgrounds.insert(0, 'minimal')
                elif 'creative' in influence and 'creative' not in primary_backgrounds[:2]:
                    primary_backgrounds.insert(0, 'creative')
        
        return {
            'primaryCategory': primary_backgrounds[0],
            'secondaryOptions': primary_backgrounds[1:3],
            'allOptions': primary_backgrounds,
            'reasoning': f'Selected {primary_backgrounds[0]} based on {category} theme with {", ".join(styles)} styling'
        }
    
    def _generate_typography_recommendations(self, category: str, styles: List[str]) -> Dict[str, Any]:
        """Generate typography recommendations"""
        
        # Base typography by category
        typography_base = {
            'academic': {
                'primary_font': 'serif',
                'secondary_font': 'sans-serif',
                'weight': 'medium',
                'style': 'traditional'
            },
            'corporate': {
                'primary_font': 'sans-serif',
                'secondary_font': 'sans-serif',
                'weight': 'medium',
                'style': 'professional'
            },
            'creative': {
                'primary_font': 'display',
                'secondary_font': 'sans-serif',
                'weight': 'varied',
                'style': 'expressive'
            },
            'technical': {
                'primary_font': 'sans-serif',
                'secondary_font': 'monospace',
                'weight': 'medium',
                'style': 'clean'
            },
            'minimal': {
                'primary_font': 'sans-serif',
                'secondary_font': 'sans-serif',
                'weight': 'light',
                'style': 'refined'
            }
        }
        
        base = typography_base.get(category, typography_base['corporate'])
        
        # Style modifications
        if 'bold' in styles:
            base['weight'] = 'bold'
        elif 'subtle' in styles:
            base['weight'] = 'light'
        
        if 'elegant' in styles:
            base['style'] = 'sophisticated'
        elif 'dynamic' in styles:
            base['style'] = 'energetic'
        
        return {
            **base,
            'hierarchy': {
                'title': {'size': 'large', 'weight': 'bold'},
                'speaker': {'size': 'medium-large', 'weight': 'medium'},
                'details': {'size': 'medium', 'weight': 'regular'},
                'metadata': {'size': 'small', 'weight': 'light'}
            },
            'spacing': {
                'line_height': 1.4,
                'letter_spacing': 'normal',
                'word_spacing': 'normal'
            }
        }
    
    def _create_visual_hierarchy(self, category: str, styles: List[str]) -> Dict[str, Any]:
        """Create visual hierarchy rules"""
        
        return {
            'importance_order': [
                'speaker_name',
                'speaker_image',
                'title',
                'organization_logo',
                'event_details',
                'department_info',
                'venue_time'
            ],
            'sizing_rules': {
                'speaker_image': 'significantly-larger',
                'organization_logo': 'substantially-larger',
                'title': 'prominent-no-quotes',
                'speaker_name': 'large-clear',
                'details': 'clean-no-boxes'
            },
            'positioning_rules': {
                'department': 'center-aligned',
                'campus': 'center-aligned-uppercase',
                'details': 'box-free-styling'
            },
            'contrast_levels': {
                'high': ['speaker_image', 'title'],
                'medium': ['speaker_name', 'logo'],
                'low': ['details', 'metadata']
            }
        }
    
    def _generate_layout_preferences(self, category: str, styles: List[str]) -> Dict[str, Any]:
        """Generate layout preferences based on theme"""
        
        layout_preferences = {
            'academic': {
                'preferred_layouts': ['D', 'A', 'C'],  # corporate-structured, header-speaker-details, minimal-centered
                'alignment': 'formal',
                'spacing': 'generous'
            },
            'corporate': {
                'preferred_layouts': ['D', 'B', 'A'],  # corporate-structured, speaker-prominent-side, header-speaker-details
                'alignment': 'professional',
                'spacing': 'structured'
            },
            'creative': {
                'preferred_layouts': ['E', 'B', 'C'],  # creative-asymmetric, speaker-prominent-side, minimal-centered
                'alignment': 'dynamic',
                'spacing': 'artistic'
            },
            'minimal': {
                'preferred_layouts': ['C', 'A', 'D'],  # minimal-centered, header-speaker-details, corporate-structured
                'alignment': 'centered',
                'spacing': 'clean'
            }
        }
        
        preferences = layout_preferences.get(category, layout_preferences['corporate'])
        
        # Style modifications
        if 'bold' in styles:
            preferences['spacing'] = 'compact'
        elif 'elegant' in styles:
            preferences['spacing'] = 'refined'
        
        return preferences
    
    def _generate_design_specifications(self, category: str, styles: List[str], color_palette: Dict[str, Any]) -> Dict[str, Any]:
        """Generate comprehensive design specifications"""
        
        return {
            'theme_category': category,
            'style_attributes': styles,
            'color_implementation': {
                'primary_usage': 'headers_accents',
                'secondary_usage': 'borders_highlights',
                'background_usage': 'subtle_patterns',
                'text_usage': 'high_contrast'
            },
            'layout_requirements': {
                'speaker_prominence': 'significantly_larger',
                'logo_prominence': 'substantially_larger',
                'whitespace_management': 'minimized',
                'content_density': 'maximized'
            },
            'styling_rules': {
                'remove_quotation_marks': True,
                'center_align_department': True,
                'center_align_campus': True,
                'uppercase_campus': True,
                'remove_detail_boxes': True
            },
            'print_optimization': {
                'target_resolution': '300dpi',
                'page_format': 'A4',
                'color_space': 'RGB_print_ready',
                'margin_compliance': 'professional'
            }
        }
    
    def get_theme_categories(self) -> Dict[str, List[str]]:
        """Return available theme categories and keywords"""
        return self.theme_categories.copy()
    
    def get_style_attributes(self) -> Dict[str, List[str]]:
        """Return available style attributes and keywords"""
        return self.style_attributes.copy()
    
    def get_color_associations(self) -> Dict[str, List[str]]:
        """Return color associations"""
        return self.color_associations.copy()
