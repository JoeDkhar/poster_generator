/**
 * API utilities for poster generation
 */

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000/api';

/**
 * Custom error class for API errors
 */
export class APIError extends Error {
  constructor(message, status, data) {
    super(message);
    this.name = 'APIError';
    this.status = status;
    this.data = data;
  }
}

/**
 * Makes an API request with proper error handling
 */
async function apiRequest(endpoint, options = {}) {
  const url = `${API_BASE_URL}${endpoint}`;
  
  const config = {
    headers: {
      'Content-Type': 'application/json',
      'Accept': 'application/json',
      ...options.headers,
    },
    ...options,
  };

  try {
    const response = await fetch(url, config);
    
    // Handle non-JSON responses
    const contentType = response.headers.get('content-type');
    if (!contentType || !contentType.includes('application/json')) {
      throw new APIError(
        'Server returned invalid response format',
        response.status,
        { contentType }
      );
    }

    const data = await response.json();

    if (!response.ok) {
      throw new APIError(
        data.error || data.message || `HTTP ${response.status}: ${response.statusText}`,
        response.status,
        data
      );
    }

    return data;
  } catch (error) {
    if (error instanceof APIError) {
      throw error;
    }

    // Network errors, timeout, etc.
    if (error.name === 'TypeError' && error.message.includes('fetch')) {
      throw new APIError(
        'Network error. Please check your internet connection and try again.',
        0,
        { originalError: error.message }
      );
    }

    // JSON parsing errors
    if (error instanceof SyntaxError) {
      throw new APIError(
        'Server returned invalid data format',
        0,
        { originalError: error.message }
      );
    }

    // Other unexpected errors
    throw new APIError(
      error.message || 'An unexpected error occurred',
      0,
      { originalError: error.message }
    );
  }
}

/**
 * Validates form data before submission
 */
function validateFormData(formData) {
  const errors = [];

  // Required fields validation
  const requiredFields = [
    'theme', 'title', 'departmentName', 'campusName', 
    'venue', 'eventTime', 'eventDate', 'schoolName', 
    'speakerName', 'speakerRole'
  ];

  requiredFields.forEach(field => {
    if (!formData[field] || formData[field].trim() === '') {
      errors.push(`${field.replace(/([A-Z])/g, ' $1').toLowerCase()} is required`);
    }
  });

  // Date validation
  if (formData.eventDate) {
    const eventDate = new Date(formData.eventDate);
    const today = new Date();
    today.setHours(0, 0, 0, 0);
    
    if (eventDate < today) {
      errors.push('Event date cannot be in the past');
    }
  }

  // Image validation (if present)
  if (formData.speakerImage && typeof formData.speakerImage === 'string') {
    if (!formData.speakerImage.startsWith('data:image/')) {
      errors.push('Speaker image must be a valid image file');
    }
  }

  if (formData.organizationLogo && typeof formData.organizationLogo === 'string') {
    if (!formData.organizationLogo.startsWith('data:image/')) {
      errors.push('Organization logo must be a valid image file');
    }
  }

  return errors;
}

/**
 * Generates a poster using the API
 */
export async function generatePoster(formData) {
  // Validate form data
  const validationErrors = validateFormData(formData);
  if (validationErrors.length > 0) {
    throw new APIError(
      `Validation failed: ${validationErrors.join(', ')}`,
      400,
      { validationErrors }
    );
  }

  // Add metadata to form data
  const enhancedFormData = {
    ...formData,
    timestamp: new Date().toISOString(),
    version: '1.0',
    clientInfo: {
      userAgent: navigator.userAgent,
      platform: navigator.platform,
      language: navigator.language,
    }
  };

  try {
    const result = await apiRequest('/generate-poster', {
      method: 'POST',
      body: JSON.stringify(enhancedFormData),
    });

    return result;
  } catch (error) {
    // Add context to API errors
    if (error instanceof APIError) {
      console.error('Poster generation failed:', {
        message: error.message,
        status: error.status,
        data: error.data,
        formData: { ...formData, speakerImage: formData.speakerImage ? '[IMAGE_DATA]' : null }
      });
    }
    throw error;
  }
}

/**
 * Health check for the API
 */
export async function checkAPIHealth() {
  try {
    const result = await apiRequest('/health');
    return result;
  } catch (error) {
    console.warn('API health check failed:', error.message);
    return { status: 'unavailable', error: error.message };
  }
}

/**
 * Get API status and version
 */
export async function getAPIStatus() {
  try {
    const result = await apiRequest('/status');
    return result;
  } catch (error) {
    return { 
      status: 'error', 
      message: error.message,
      available: false 
    };
  }
}

export default {
  generatePoster,
  checkAPIHealth,
  getAPIStatus,
  APIError
};
