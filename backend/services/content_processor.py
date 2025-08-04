"""
Content Processor - Text and image processing logic
Handles text formatting, quotation removal, alignment processing
"""
import re
from typing import Dict, Any

class ContentProcessor:
    def __init__(self):
        self.text_processing_rules = {
            'remove_quotes': True,
            'center_align_fields': ['departmentName', 'campusName'],
            'remove_box_styling': ['venue', 'eventTime', 'eventDate'],
            'title_case_fields': ['title', 'speakerName'],
            'uppercase_fields': ['campusName']
        }
    
    def process_input_data(self, form_data: Dict[str, Any]) -> Dict[str, Any]:
        """Process and clean all input data"""
        processed_data = form_data.copy()
        
        # Clean and format text fields
        processed_data = self._process_text_fields(processed_data)
        
        # Process image data
        processed_data = self._process_image_data(processed_data)
        
        # Validate required fields
        processed_data = self._validate_required_fields(processed_data)
        
        # Add content metadata
        processed_data['contentMetadata'] = self._generate_content_metadata(processed_data)
        
        return processed_data
    
    def _process_text_fields(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Process and clean text fields according to rules"""
        processed = data.copy()
        
        # Remove quotation marks from title
        if 'title' in processed and processed['title']:
            processed['title'] = self._remove_quotation_marks(processed['title'])
            processed['title'] = self._apply_title_case(processed['title'])
        
        # Process department name for center alignment
        if 'departmentName' in processed and processed['departmentName']:
            processed['departmentName'] = self._clean_text(processed['departmentName'])
            processed['departmentName'] = self._apply_title_case(processed['departmentName'])
        
        # Process campus name for center alignment and uppercase
        if 'campusName' in processed and processed['campusName']:
            processed['campusName'] = self._clean_text(processed['campusName'])
            processed['campusName'] = processed['campusName'].upper()
        
        # Process speaker name
        if 'speakerName' in processed and processed['speakerName']:
            processed['speakerName'] = self._clean_text(processed['speakerName'])
            processed['speakerName'] = self._apply_title_case(processed['speakerName'])
        
        # Process speaker role
        if 'speakerRole' in processed and processed['speakerRole']:
            processed['speakerRole'] = self._clean_text(processed['speakerRole'])
        
        # Process venue (remove box styling flags)
        if 'venue' in processed and processed['venue']:
            processed['venue'] = self._clean_text(processed['venue'])
            processed['venue'] = self._apply_title_case(processed['venue'])
        
        # Process school name
        if 'schoolName' in processed and processed['schoolName']:
            processed['schoolName'] = self._clean_text(processed['schoolName'])
            processed['schoolName'] = self._apply_title_case(processed['schoolName'])
        
        # Process theme
        if 'theme' in processed and processed['theme']:
            processed['theme'] = self._clean_text(processed['theme'])
        
        return processed
    
    def _process_image_data(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Process image data and calculate scaling requirements"""
        processed = data.copy()
        
        # Add speaker image metadata
        if 'speakerImage' in processed and processed['speakerImage']:
            processed['speakerImageMetadata'] = {
                'hasImage': True,
                'scalingRequirement': 'extra-large',  # Significantly larger as per requirements
                'positioning': 'prominent',
                'borderStyling': 'circular'
            }
        else:
            processed['speakerImageMetadata'] = {
                'hasImage': False,
                'useePlaceholder': True,
                'scalingRequirement': 'extra-large',
                'positioning': 'prominent'
            }
        
        # Add organization logo metadata
        if 'organizationLogo' in processed and processed['organizationLogo']:
            processed['logoMetadata'] = {
                'hasLogo': True,
                'scalingRequirement': 'substantial',  # Substantially larger as per requirements
                'positioning': 'dynamic',
                'integrationStyle': 'prominent'
            }
        else:
            processed['logoMetadata'] = {
                'hasLogo': False,
                'useDefault': True,
                'scalingRequirement': 'substantial',
                'positioning': 'dynamic'
            }
        
        return processed
    
    def _validate_required_fields(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Validate and provide defaults for required fields"""
        required_fields = {
            'theme': 'Modern Professional Conference',
            'title': 'Conference Title',
            'departmentName': 'Computer Science',
            'campusName': 'BANGALORE CENTRAL',
            'venue': 'Main Auditorium',
            'eventTime': '10:00 AM',
            'eventDate': '2024-12-01',
            'schoolName': 'School of Science',
            'speakerName': 'Dr. Speaker Name',
            'speakerRole': 'Distinguished Professor'
        }
        
        validated = data.copy()
        for field, default_value in required_fields.items():
            if field not in validated or not validated[field] or validated[field].strip() == '':
                validated[field] = default_value
        
        return validated
    
    def _generate_content_metadata(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Generate metadata about the content for layout calculations"""
        return {
            'hasLongTitle': len(data.get('title', '')) > 30,
            'hasLongSpeakerName': len(data.get('speakerName', '')) > 20,
            'hasLongRole': len(data.get('speakerRole', '')) > 30,
            'hasLongVenue': len(data.get('venue', '')) > 25,
            'contentDensity': self._calculate_content_density(data),
            'textAlignment': {
                'department': 'center',
                'campus': 'center',
                'title': 'dynamic',
                'speaker': 'context-dependent',
                'details': 'no-boxes'
            },
            'spacingRequirements': {
                'speakerProfile': 'significantly-larger',
                'logo': 'substantially-larger',
                'whitespace': 'minimize',
                'contentDensity': 'maximize'
            }
        }
    
    def _remove_quotation_marks(self, text: str) -> str:
        """Remove quotation marks from text"""
        if not text:
            return text
        
        # Remove various types of quotation marks
        quote_chars = ['"', "'", '"', '"', ''', ''']
        cleaned = text
        for quote in quote_chars:
            cleaned = cleaned.strip(quote)
        
        return cleaned.strip()
    
    def _clean_text(self, text: str) -> str:
        """General text cleaning"""
        if not text:
            return text
        
        # Remove extra whitespace
        cleaned = re.sub(r'\s+', ' ', text.strip())
        
        # Remove any remaining unwanted characters
        cleaned = re.sub(r'[^\w\s\-.,&()]', '', cleaned)
        
        return cleaned
    
    def _apply_title_case(self, text: str) -> str:
        """Apply proper title case formatting"""
        if not text:
            return text
        
        # Words that should not be capitalized in titles (unless first/last word)
        small_words = {'a', 'an', 'and', 'as', 'at', 'but', 'by', 'for', 'if', 'in', 
                      'of', 'on', 'or', 'the', 'to', 'up', 'via', 'with'}
        
        words = text.split()
        title_cased = []
        
        for i, word in enumerate(words):
            if i == 0 or i == len(words) - 1 or word.lower() not in small_words:
                title_cased.append(word.capitalize())
            else:
                title_cased.append(word.lower())
        
        return ' '.join(title_cased)
    
    def _calculate_content_density(self, data: Dict[str, Any]) -> str:
        """Calculate the overall content density"""
        total_chars = sum([
            len(str(data.get('title', ''))),
            len(str(data.get('speakerName', ''))),
            len(str(data.get('speakerRole', ''))),
            len(str(data.get('venue', ''))),
            len(str(data.get('departmentName', ''))),
            len(str(data.get('schoolName', '')))
        ])
        
        if total_chars > 200:
            return 'high'
        elif total_chars > 120:
            return 'medium'
        else:
            return 'low'
    
    def get_alignment_rules(self) -> Dict[str, str]:
        """Return text alignment rules"""
        return {
            'departmentName': 'center',
            'campusName': 'center',
            'title': 'dynamic-based-on-layout',
            'speakerName': 'context-dependent',
            'speakerRole': 'context-dependent',
            'venue': 'no-box-styling',
            'eventTime': 'no-box-styling',
            'eventDate': 'no-box-styling',
            'schoolName': 'prominent-display'
        }
    
    def get_sizing_requirements(self) -> Dict[str, str]:
        """Return content sizing requirements"""
        return {
            'speakerProfile': 'significantly-larger',
            'organizationLogo': 'substantially-larger',
            'title': 'prominent-without-quotes',
            'details': 'clean-without-boxes',
            'whitespace': 'minimized',
            'contentUtilization': 'maximized'
        }
