/**
 * Form validation utilities
 */

/**
 * Validation rules for different field types
 */
export const validationRules = {
  required: (value, fieldName) => {
    if (!value || value.toString().trim() === '') {
      return `${fieldName.replace(/([A-Z])/g, ' $1').toLowerCase()} is required`;
    }
    return '';
  },

  minLength: (value, min, fieldName) => {
    if (value && value.length < min) {
      return `${fieldName.replace(/([A-Z])/g, ' $1').toLowerCase()} must be at least ${min} characters`;
    }
    return '';
  },

  maxLength: (value, max, fieldName) => {
    if (value && value.length > max) {
      return `${fieldName.replace(/([A-Z])/g, ' $1').toLowerCase()} must be no more than ${max} characters`;
    }
    return '';
  },

  pattern: (value, pattern, message) => {
    if (value && !pattern.test(value)) {
      return message || 'Invalid format';
    }
    return '';
  },

  email: (value, fieldName) => {
    const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (value && !emailPattern.test(value)) {
      return `${fieldName.replace(/([A-Z])/g, ' $1').toLowerCase()} must be a valid email address`;
    }
    return '';
  },

  url: (value, fieldName) => {
    try {
      if (value) {
        new URL(value);
      }
      return '';
    } catch {
      return `${fieldName.replace(/([A-Z])/g, ' $1').toLowerCase()} must be a valid URL`;
    }
  },

  futureDate: (value, fieldName) => {
    if (value) {
      const eventDate = new Date(value);
      const today = new Date();
      today.setHours(0, 0, 0, 0);
      
      if (eventDate < today) {
        return `${fieldName.replace(/([A-Z])/g, ' $1').toLowerCase()} cannot be in the past`;
      }
    }
    return '';
  },

  phoneNumber: (value, fieldName) => {
    const phonePattern = /^[\+]?[1-9][\d]{0,15}$/;
    if (value && !phonePattern.test(value.replace(/[\s\-\(\)]/g, ''))) {
      return `${fieldName.replace(/([A-Z])/g, ' $1').toLowerCase()} must be a valid phone number`;
    }
    return '';
  }
};

/**
 * Image validation rules
 */
export const imageValidation = {
  maxSize: 5 * 1024 * 1024, // 5MB
  allowedTypes: ['image/jpeg', 'image/jpg', 'image/png', 'image/gif', 'image/webp'],
  minDimensions: { width: 100, height: 100 },
  maxDimensions: { width: 4000, height: 4000 },

  validateImage: (file) => {
    const errors = [];

    if (!file) return errors;

    // Check file size
    if (file.size > imageValidation.maxSize) {
      errors.push('Image size must be less than 5MB');
    }

    // Check file type
    if (!imageValidation.allowedTypes.includes(file.type)) {
      errors.push('Only JPEG, PNG, GIF, and WebP images are allowed');
    }

    return errors;
  },

  validateImageDimensions: (file) => {
    return new Promise((resolve) => {
      if (!file || !file.type.startsWith('image/')) {
        resolve([]);
        return;
      }

      const img = new Image();
      const url = URL.createObjectURL(file);

      img.onload = () => {
        const errors = [];
        
        if (img.width < imageValidation.minDimensions.width || 
            img.height < imageValidation.minDimensions.height) {
          errors.push(`Image must be at least ${imageValidation.minDimensions.width}x${imageValidation.minDimensions.height} pixels`);
        }

        if (img.width > imageValidation.maxDimensions.width || 
            img.height > imageValidation.maxDimensions.height) {
          errors.push(`Image must be no larger than ${imageValidation.maxDimensions.width}x${imageValidation.maxDimensions.height} pixels`);
        }

        URL.revokeObjectURL(url);
        resolve(errors);
      };

      img.onerror = () => {
        URL.revokeObjectURL(url);
        resolve(['Invalid image file']);
      };

      img.src = url;
    });
  }
};

/**
 * Field configuration for the poster form
 */
export const formFieldConfigs = {
  theme: {
    rules: ['required', { rule: 'minLength', params: [5] }, { rule: 'maxLength', params: [200] }],
    type: 'textarea',
    placeholder: 'e.g., Modern technology conference with blue and white color scheme, minimalist design'
  },
  
  title: {
    rules: ['required', { rule: 'minLength', params: [3] }, { rule: 'maxLength', params: [100] }],
    type: 'text',
    placeholder: 'e.g., International Conference on Data Science'
  },
  
  departmentName: {
    rules: ['required', { rule: 'minLength', params: [2] }, { rule: 'maxLength', params: [50] }],
    type: 'text',
    placeholder: 'e.g., Computer Science'
  },
  
  campusName: {
    rules: ['required', { rule: 'minLength', params: [2] }, { rule: 'maxLength', params: [50] }],
    type: 'text',
    placeholder: 'e.g., BANGALORE CENTRAL'
  },
  
  venue: {
    rules: ['required', { rule: 'minLength', params: [3] }, { rule: 'maxLength', params: [100] }],
    type: 'text',
    placeholder: 'e.g., Main Auditorium, Building A'
  },
  
  eventTime: {
    rules: ['required'],
    type: 'time'
  },
  
  eventDate: {
    rules: ['required', 'futureDate'],
    type: 'date'
  },
  
  schoolName: {
    rules: ['required', { rule: 'minLength', params: [3] }, { rule: 'maxLength', params: [100] }],
    type: 'text',
    placeholder: 'e.g., School of Science'
  },
  
  speakerName: {
    rules: ['required', { rule: 'minLength', params: [2] }, { rule: 'maxLength', params: [50] }, 
            { rule: 'pattern', params: [/^[a-zA-Z\s.'-]+$/, 'Only letters, spaces, dots, apostrophes, and hyphens allowed'] }],
    type: 'text',
    placeholder: 'e.g., Dr. Jane Smith'
  },
  
  speakerRole: {
    rules: ['required', { rule: 'minLength', params: [3] }, { rule: 'maxLength', params: [100] }],
    type: 'text',
    placeholder: 'e.g., Chief Data Scientist, Google'
  },
  
  speakerImage: {
    rules: [],
    type: 'file',
    accept: 'image/*'
  },
  
  organizationLogo: {
    rules: [],
    type: 'file',
    accept: 'image/*'
  }
};

/**
 * Validate a single field based on its configuration
 */
export function validateField(fieldName, value, config = formFieldConfigs[fieldName]) {
  if (!config) return '';

  for (const rule of config.rules) {
    let error = '';
    
    if (typeof rule === 'string') {
      // Simple rule name
      error = validationRules[rule]?.(value, fieldName);
    } else if (typeof rule === 'object' && rule.rule) {
      // Rule with parameters
      const { rule: ruleName, params = [] } = rule;
      error = validationRules[ruleName]?.(value, ...params, fieldName);
    }
    
    if (error) return error;
  }
  
  return '';
}

/**
 * Validate an entire form object
 */
export function validateForm(formData, touchedFields = {}, configs = formFieldConfigs) {
  const errors = {};
  
  Object.keys(configs).forEach(fieldName => {
    if (touchedFields[fieldName] || formData[fieldName]) {
      const error = validateField(fieldName, formData[fieldName], configs[fieldName]);
      if (error) {
        errors[fieldName] = error;
      }
    }
  });
  
  return errors;
}

/**
 * Check if form is valid (all required fields filled and no errors)
 */
export function isFormValid(formData, errors = {}, configs = formFieldConfigs) {
  // Check for any existing errors
  if (Object.keys(errors).some(key => errors[key])) {
    return false;
  }
  
  // Check if all required fields are filled
  const requiredFields = Object.keys(configs).filter(fieldName => {
    const config = configs[fieldName];
    return config.rules.includes('required');
  });
  
  return requiredFields.every(fieldName => {
    const value = formData[fieldName];
    return value && value.toString().trim() !== '';
  });
}

/**
 * Format field name for display
 */
export function formatFieldName(fieldName) {
  return fieldName
    .replace(/([A-Z])/g, ' $1')
    .replace(/^./, str => str.toUpperCase())
    .trim();
}

/**
 * Get field type for HTML input
 */
export function getFieldType(fieldName, configs = formFieldConfigs) {
  return configs[fieldName]?.type || 'text';
}

/**
 * Get field placeholder
 */
export function getFieldPlaceholder(fieldName, configs = formFieldConfigs) {
  return configs[fieldName]?.placeholder || '';
}

/**
 * Sanitize form data before submission
 */
export function sanitizeFormData(formData) {
  const sanitized = {};
  
  Object.keys(formData).forEach(key => {
    const value = formData[key];
    
    if (typeof value === 'string') {
      // Trim whitespace and normalize
      sanitized[key] = value.trim();
    } else {
      // Keep non-string values as-is (files, etc.)
      sanitized[key] = value;
    }
  });
  
  return sanitized;
}

export default {
  validationRules,
  imageValidation,
  formFieldConfigs,
  validateField,
  validateForm,
  isFormValid,
  formatFieldName,
  getFieldType,
  getFieldPlaceholder,
  sanitizeFormData
};
