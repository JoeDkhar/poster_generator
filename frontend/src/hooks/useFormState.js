import { useState, useCallback, useEffect } from 'react';
import { validateForm, isFormValid, sanitizeFormData } from '../utils/validation';

/**
 * Custom hook for managing form state, validation, and submission
 */
export function useFormState(initialValues, onSubmit, options = {}) {
  const {
    validateOnChange = true,
    validateOnBlur = true,
    sanitizeOnSubmit = true,
    resetOnSubmit = false
  } = options;

  const [values, setValues] = useState(initialValues);
  const [errors, setErrors] = useState({});
  const [touched, setTouched] = useState({});
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [submitError, setSubmitError] = useState('');
  const [submitCount, setSubmitCount] = useState(0);

  // Real-time validation when enabled
  useEffect(() => {
    if (validateOnChange) {
      const newErrors = validateForm(values, touched);
      setErrors(newErrors);
    }
  }, [values, touched, validateOnChange]);

  const handleChange = useCallback((e) => {
    const { name, value, type, files } = e.target;
    
    if (type === 'file') {
      const file = files[0] || null;
      setValues(prev => ({ ...prev, [name]: file }));
    } else {
      setValues(prev => ({ ...prev, [name]: value }));
    }
    
    // Mark field as touched if validating on change
    if (validateOnChange) {
      setTouched(prev => ({ ...prev, [name]: true }));
    }
    
    // Clear submit error when user starts typing
    if (submitError) {
      setSubmitError('');
    }
  }, [validateOnChange, submitError]);

  const handleBlur = useCallback((e) => {
    const { name } = e.target;
    
    setTouched(prev => ({ ...prev, [name]: true }));
    
    // Validate field on blur if enabled
    if (validateOnBlur) {
      const newErrors = validateForm(values, { ...touched, [name]: true });
      setErrors(newErrors);
    }
  }, [values, touched, validateOnBlur]);

  const handleSubmit = useCallback(async (e) => {
    e.preventDefault();
    
    // Mark all fields as touched
    const allTouched = Object.keys(initialValues).reduce((acc, key) => {
      acc[key] = true;
      return acc;
    }, {});
    setTouched(allTouched);

    // Validate entire form
    const formErrors = validateForm(values, allTouched);
    setErrors(formErrors);

    // Check if there are validation errors
    if (Object.keys(formErrors).some(key => formErrors[key])) {
      setSubmitError('Please fix the errors below before submitting.');
      return;
    }

    setIsSubmitting(true);
    setSubmitError('');
    setSubmitCount(prev => prev + 1);

    try {
      const dataToSubmit = sanitizeOnSubmit ? sanitizeFormData(values) : values;
      await onSubmit(dataToSubmit);
      
      if (resetOnSubmit) {
        setValues(initialValues);
        setErrors({});
        setTouched({});
      }
    } catch (error) {
      setSubmitError(error.message || 'An error occurred while submitting the form.');
      console.error('Form submission error:', error);
    } finally {
      setIsSubmitting(false);
    }
  }, [values, touched, initialValues, onSubmit, sanitizeOnSubmit, resetOnSubmit]);

  const reset = useCallback(() => {
    setValues(initialValues);
    setErrors({});
    setTouched({});
    setSubmitError('');
    setIsSubmitting(false);
  }, [initialValues]);

  const setFieldValue = useCallback((name, value) => {
    setValues(prev => ({ ...prev, [name]: value }));
    setTouched(prev => ({ ...prev, [name]: true }));
  }, []);

  const setFieldError = useCallback((name, error) => {
    setErrors(prev => ({ ...prev, [name]: error }));
  }, []);

  const clearFieldError = useCallback((name) => {
    setErrors(prev => {
      const newErrors = { ...prev };
      delete newErrors[name];
      return newErrors;
    });
  }, []);

  const getFieldProps = useCallback((name) => ({
    name,
    value: values[name] || '',
    onChange: handleChange,
    onBlur: handleBlur,
    disabled: isSubmitting
  }), [values, handleChange, handleBlur, isSubmitting]);

  const getFieldState = useCallback((name) => ({
    error: errors[name],
    touched: touched[name],
    hasError: Boolean(errors[name]),
    isValid: touched[name] && !errors[name]
  }), [errors, touched]);

  return {
    // Form state
    values,
    errors,
    touched,
    isSubmitting,
    submitError,
    submitCount,
    
    // Form validation state
    isValid: isFormValid(values, errors),
    hasErrors: Object.keys(errors).length > 0,
    isDirty: Object.keys(touched).length > 0,
    
    // Event handlers
    handleChange,
    handleBlur,
    handleSubmit,
    
    // Utility functions
    reset,
    setFieldValue,
    setFieldError,
    clearFieldError,
    getFieldProps,
    getFieldState,
    
    // Manual control
    setValues,
    setErrors,
    setTouched,
    setSubmitError
  };
}

/**
 * Hook for managing image file uploads with preview
 */
export function useImageUpload(onImageChange, validationOptions = {}) {
  const [preview, setPreview] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleImageChange = useCallback(async (e) => {
    const file = e.target.files[0];
    
    if (!file) {
      setPreview(null);
      setError('');
      onImageChange(null);
      return;
    }

    setLoading(true);
    setError('');

    try {
      // Validate file size and type
      const maxSize = validationOptions.maxSize || 5 * 1024 * 1024; // 5MB
      if (file.size > maxSize) {
        throw new Error('File size too large. Maximum 5MB allowed.');
      }

      const allowedTypes = validationOptions.allowedTypes || ['image/jpeg', 'image/png', 'image/gif'];
      if (!allowedTypes.includes(file.type)) {
        throw new Error('Invalid file type. Only JPEG, PNG, and GIF are allowed.');
      }

      // Create preview
      const previewUrl = URL.createObjectURL(file);
      setPreview(previewUrl);

      // Convert to base64 for form submission
      const reader = new FileReader();
      reader.onloadend = () => {
        onImageChange(reader.result);
        setLoading(false);
      };
      reader.onerror = () => {
        setError('Failed to read file');
        setLoading(false);
      };
      reader.readAsDataURL(file);

    } catch (err) {
      setError(err.message);
      setPreview(null);
      onImageChange(null);
      setLoading(false);
    }
  }, [onImageChange, validationOptions]);

  const clearImage = useCallback(() => {
    if (preview) {
      URL.revokeObjectURL(preview);
    }
    setPreview(null);
    setError('');
    onImageChange(null);
  }, [preview, onImageChange]);

  // Cleanup preview URL on unmount
  useEffect(() => {
    return () => {
      if (preview) {
        URL.revokeObjectURL(preview);
      }
    };
  }, [preview]);

  return {
    preview,
    loading,
    error,
    handleImageChange,
    clearImage
  };
}

export default useFormState;
