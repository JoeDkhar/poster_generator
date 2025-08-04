import React, { useState, useEffect } from "react";
import LoadingSpinner from "./LoadingSpinner";
import ErrorMessage from "./ErrorMessage";
import { generatePoster, APIError } from "../utils/api";
import "../styles/form.css";

const initialFormState = {
  theme: "",
  title: "",
  departmentName: "",
  campusName: "",
  venue: "",
  eventTime: "",
  eventDate: "",
  schoolName: "",
  speakerName: "",
  speakerRole: "",
  speakerImage: null,
  organizationLogo: null,
};

const validationRules = {
  theme: {
    required: true,
    minLength: 5,
    maxLength: 200,
    message: "Theme description must be between 5-200 characters"
  },
  title: {
    required: true,
    minLength: 3,
    maxLength: 100,
    message: "Title must be between 3-100 characters"
  },
  departmentName: {
    required: true,
    minLength: 2,
    maxLength: 50,
    message: "Department name must be between 2-50 characters"
  },
  campusName: {
    required: true,
    minLength: 2,
    maxLength: 50,
    message: "Campus name must be between 2-50 characters"
  },
  venue: {
    required: true,
    minLength: 3,
    maxLength: 100,
    message: "Venue must be between 3-100 characters"
  },
  eventTime: {
    required: true,
    message: "Event time is required"
  },
  eventDate: {
    required: true,
    message: "Event date is required"
  },
  schoolName: {
    required: true,
    minLength: 3,
    maxLength: 100,
    message: "School name must be between 3-100 characters"
  },
  speakerName: {
    required: true,
    minLength: 2,
    maxLength: 50,
    pattern: /^[a-zA-Z\s.'-]+$/,
    message: "Speaker name must contain only letters, spaces, dots, apostrophes, and hyphens"
  },
  speakerRole: {
    required: true,
    minLength: 3,
    maxLength: 100,
    message: "Speaker role must be between 3-100 characters"
  }
};

const imageValidationRules = {
  maxSize: 5 * 1024 * 1024, // 5MB
  allowedTypes: ['image/jpeg', 'image/jpg', 'image/png', 'image/gif'],
  minDimensions: { width: 200, height: 200 },
  maxDimensions: { width: 4000, height: 4000 }
};

export default function PosterCreationForm({ onGenerate, loading: externalLoading }) {
  const [formData, setFormData] = useState(initialFormState);
  const [errors, setErrors] = useState({});
  const [touched, setTouched] = useState({});
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [submitError, setSubmitError] = useState("");
  const [imagePreviewUrls, setImagePreviewUrls] = useState({
    speakerImage: null,
    organizationLogo: null
  });

  const loading = externalLoading || isSubmitting;

  // Real-time validation
  useEffect(() => {
    const newErrors = validateForm(formData, touched);
    setErrors(newErrors);
  }, [formData, touched]);

  const validateField = (name, value) => {
    const rule = validationRules[name];
    if (!rule) return "";

    if (rule.required && (!value || value.toString().trim() === "")) {
      return `${name.replace(/([A-Z])/g, ' $1').toLowerCase()} is required`;
    }

    if (value && rule.minLength && value.length < rule.minLength) {
      return rule.message || `Minimum ${rule.minLength} characters required`;
    }

    if (value && rule.maxLength && value.length > rule.maxLength) {
      return rule.message || `Maximum ${rule.maxLength} characters allowed`;
    }

    if (value && rule.pattern && !rule.pattern.test(value)) {
      return rule.message || "Invalid format";
    }

    // Date validation
    if (name === 'eventDate' && value) {
      const eventDate = new Date(value);
      const today = new Date();
      today.setHours(0, 0, 0, 0);
      
      if (eventDate < today) {
        return "Event date cannot be in the past";
      }
    }

    return "";
  };

  const validateForm = (data, touchedFields) => {
    const newErrors = {};
    
    Object.keys(validationRules).forEach(field => {
      if (touchedFields[field] || data[field]) {
        const error = validateField(field, data[field]);
        if (error) {
          newErrors[field] = error;
        }
      }
    });

    return newErrors;
  };

  const validateImage = (file, type) => {
    if (!file) return "";

    // Check file size
    if (file.size > imageValidationRules.maxSize) {
      return "Image size must be less than 5MB";
    }

    // Check file type
    if (!imageValidationRules.allowedTypes.includes(file.type)) {
      return "Only JPEG, PNG, and GIF images are allowed";
    }

    return "";
  };

  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({ ...prev, [name]: value }));
    
    // Mark field as touched
    setTouched(prev => ({ ...prev, [name]: true }));
    
    // Clear submit error when user starts typing
    if (submitError) {
      setSubmitError("");
    }
  };

  const handleBlur = (e) => {
    const { name } = e.target;
    setTouched(prev => ({ ...prev, [name]: true }));
  };

  const handleImageChange = async (e, imageType) => {
    const file = e.target.files[0];
    
    if (!file) {
      setFormData(prev => ({ ...prev, [imageType]: null }));
      setImagePreviewUrls(prev => ({ ...prev, [imageType]: null }));
      return;
    }

    // Validate image
    const imageError = validateImage(file, imageType);
    if (imageError) {
      setErrors(prev => ({ ...prev, [imageType]: imageError }));
      return;
    }

    // Clear any previous image errors
    setErrors(prev => ({ ...prev, [imageType]: "" }));

    // Create preview URL
    const previewUrl = URL.createObjectURL(file);
    setImagePreviewUrls(prev => ({ ...prev, [imageType]: previewUrl }));

    // Convert to base64 for form submission
    const reader = new FileReader();
    reader.onloadend = () => {
      setFormData(prev => ({ ...prev, [imageType]: reader.result }));
    };
    reader.readAsDataURL(file);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    // Mark all fields as touched to show validation errors
    const allTouched = Object.keys(validationRules).reduce((acc, key) => {
      acc[key] = true;
      return acc;
    }, {});
    setTouched(allTouched);

    // Validate entire form
    const formErrors = validateForm(formData, allTouched);
    setErrors(formErrors);

    // Check if there are any errors
    if (Object.keys(formErrors).some(key => formErrors[key])) {
      setSubmitError("Please fix the errors below before submitting.");
      return;
    }

    setIsSubmitting(true);
    setSubmitError("");

    try {
      // Use the enhanced API utility
      const result = await generatePoster(formData);
      await onGenerate(result);
    } catch (error) {
      if (error instanceof APIError) {
        // Handle API-specific errors
        if (error.status === 400) {
          setSubmitError("Please check your input data and try again.");
        } else if (error.status === 500) {
          setSubmitError("Server error. Please try again in a few moments.");
        } else if (error.status === 0) {
          setSubmitError("Network error. Please check your connection and try again.");
        } else {
          setSubmitError(error.message);
        }
      } else {
        setSubmitError("An unexpected error occurred. Please try again.");
      }
      console.error("Form submission error:", error);
    } finally {
      setIsSubmitting(false);
    }
  };

  const handleReset = () => {
    setFormData(initialFormState);
    setErrors({});
    setTouched({});
    setSubmitError("");
    setImagePreviewUrls({ speakerImage: null, organizationLogo: null });
    
    // Clear file inputs
    const fileInputs = document.querySelectorAll('input[type="file"]');
    fileInputs.forEach(input => input.value = '');
  };

  const getFieldClassName = (fieldName) => {
    let className = "form-input";
    if (errors[fieldName]) className += " error";
    if (touched[fieldName] && !errors[fieldName]) className += " valid";
    return className;
  };

  const isFormValid = () => {
    const requiredFields = Object.keys(validationRules);
    return requiredFields.every(field => {
      return formData[field] && !errors[field];
    });
  };

  return (
    <div className="poster-creation-form-container">
      <form className="poster-creation-form" onSubmit={handleSubmit} noValidate>
        <div className="form-header">
          <h2>Create Your Conference Poster</h2>
          <p className="form-description">
            Fill in the details below to generate a professional conference poster.
            Fields marked with * are required.
          </p>
        </div>

        {submitError && <ErrorMessage message={submitError} />}

        {/* Theme Section */}
        <div className="form-section">
          <h3 className="section-title">Design Theme</h3>
          
          <div className="form-group">
            <label htmlFor="theme" className="form-label">
              Poster Theme Description*
              <span className="field-hint">Describe the style, mood, or visual theme for your poster</span>
            </label>
            <textarea
              id="theme"
              name="theme"
              value={formData.theme}
              onChange={handleInputChange}
              onBlur={handleBlur}
              disabled={loading}
              className={getFieldClassName('theme')}
              placeholder="e.g., Modern technology conference with blue and white color scheme, minimalist design with geometric patterns"
              rows="3"
              maxLength="200"
            />
            <div className="field-info">
              <span className="char-count">{formData.theme.length}/200</span>
            </div>
            {errors.theme && <span className="field-error">{errors.theme}</span>}
          </div>
        </div>

        {/* Event Information Section */}
        <div className="form-section">
          <h3 className="section-title">Event Information</h3>
          
          <div className="form-group">
            <label htmlFor="title" className="form-label">Event Title*</label>
            <input
              id="title"
              name="title"
              type="text"
              value={formData.title}
              onChange={handleInputChange}
              onBlur={handleBlur}
              disabled={loading}
              className={getFieldClassName('title')}
              placeholder="e.g., International Conference on Data Science"
              maxLength="100"
            />
            {errors.title && <span className="field-error">{errors.title}</span>}
          </div>

          <div className="form-row">
            <div className="form-group">
              <label htmlFor="eventDate" className="form-label">Event Date*</label>
              <input
                id="eventDate"
                name="eventDate"
                type="date"
                value={formData.eventDate}
                onChange={handleInputChange}
                onBlur={handleBlur}
                disabled={loading}
                className={getFieldClassName('eventDate')}
                min={new Date().toISOString().split('T')[0]}
              />
              {errors.eventDate && <span className="field-error">{errors.eventDate}</span>}
            </div>

            <div className="form-group">
              <label htmlFor="eventTime" className="form-label">Event Time*</label>
              <input
                id="eventTime"
                name="eventTime"
                type="time"
                value={formData.eventTime}
                onChange={handleInputChange}
                onBlur={handleBlur}
                disabled={loading}
                className={getFieldClassName('eventTime')}
              />
              {errors.eventTime && <span className="field-error">{errors.eventTime}</span>}
            </div>
          </div>

          <div className="form-group">
            <label htmlFor="venue" className="form-label">Venue Location*</label>
            <input
              id="venue"
              name="venue"
              type="text"
              value={formData.venue}
              onChange={handleInputChange}
              onBlur={handleBlur}
              disabled={loading}
              className={getFieldClassName('venue')}
              placeholder="e.g., Main Auditorium, Building A"
              maxLength="100"
            />
            {errors.venue && <span className="field-error">{errors.venue}</span>}
          </div>
        </div>

        {/* Organization Information Section */}
        <div className="form-section">
          <h3 className="section-title">Organization Information</h3>
          
          <div className="form-row">
            <div className="form-group">
              <label htmlFor="departmentName" className="form-label">Department Name*</label>
              <input
                id="departmentName"
                name="departmentName"
                type="text"
                value={formData.departmentName}
                onChange={handleInputChange}
                onBlur={handleBlur}
                disabled={loading}
                className={getFieldClassName('departmentName')}
                placeholder="e.g., Computer Science"
                maxLength="50"
              />
              {errors.departmentName && <span className="field-error">{errors.departmentName}</span>}
            </div>

            <div className="form-group">
              <label htmlFor="campusName" className="form-label">Campus Name*</label>
              <input
                id="campusName"
                name="campusName"
                type="text"
                value={formData.campusName}
                onChange={handleInputChange}
                onBlur={handleBlur}
                disabled={loading}
                className={getFieldClassName('campusName')}
                placeholder="e.g., BANGALORE CENTRAL"
                maxLength="50"
              />
              {errors.campusName && <span className="field-error">{errors.campusName}</span>}
            </div>
          </div>

          <div className="form-group">
            <label htmlFor="schoolName" className="form-label">School Name*</label>
            <input
              id="schoolName"
              name="schoolName"
              type="text"
              value={formData.schoolName}
              onChange={handleInputChange}
              onBlur={handleBlur}
              disabled={loading}
              className={getFieldClassName('schoolName')}
              placeholder="e.g., School of Science"
              maxLength="100"
            />
            {errors.schoolName && <span className="field-error">{errors.schoolName}</span>}
          </div>

          <div className="form-group">
            <label htmlFor="organizationLogo" className="form-label">
              Organization Logo
              <span className="field-hint">Upload your organization's logo (optional)</span>
            </label>
            <div className="file-input-wrapper">
              <input
                id="organizationLogo"
                type="file"
                accept="image/*"
                onChange={(e) => handleImageChange(e, 'organizationLogo')}
                disabled={loading}
                className="file-input"
              />
              <label htmlFor="organizationLogo" className="file-input-label">
                {imagePreviewUrls.organizationLogo ? 'Change Logo' : 'Choose Logo'}
              </label>
            </div>
            {imagePreviewUrls.organizationLogo && (
              <div className="image-preview-container">
                <img
                  src={imagePreviewUrls.organizationLogo}
                  alt="Organization logo preview"
                  className="image-preview logo-preview"
                />
                <button
                  type="button"
                  onClick={() => {
                    setFormData(prev => ({ ...prev, organizationLogo: null }));
                    setImagePreviewUrls(prev => ({ ...prev, organizationLogo: null }));
                    document.getElementById('organizationLogo').value = '';
                  }}
                  className="remove-image-btn"
                  disabled={loading}
                >
                  Remove
                </button>
              </div>
            )}
            {errors.organizationLogo && <span className="field-error">{errors.organizationLogo}</span>}
          </div>
        </div>

        {/* Speaker Information Section */}
        <div className="form-section">
          <h3 className="section-title">Speaker Information</h3>
          
          <div className="form-row">
            <div className="form-group">
              <label htmlFor="speakerName" className="form-label">Speaker Name*</label>
              <input
                id="speakerName"
                name="speakerName"
                type="text"
                value={formData.speakerName}
                onChange={handleInputChange}
                onBlur={handleBlur}
                disabled={loading}
                className={getFieldClassName('speakerName')}
                placeholder="e.g., Dr. Jane Smith"
                maxLength="50"
              />
              {errors.speakerName && <span className="field-error">{errors.speakerName}</span>}
            </div>

            <div className="form-group">
              <label htmlFor="speakerRole" className="form-label">Speaker Role*</label>
              <input
                id="speakerRole"
                name="speakerRole"
                type="text"
                value={formData.speakerRole}
                onChange={handleInputChange}
                onBlur={handleBlur}
                disabled={loading}
                className={getFieldClassName('speakerRole')}
                placeholder="e.g., Chief Data Scientist, Google"
                maxLength="100"
              />
              {errors.speakerRole && <span className="field-error">{errors.speakerRole}</span>}
            </div>
          </div>

          <div className="form-group">
            <label htmlFor="speakerImage" className="form-label">
              Speaker Photo
              <span className="field-hint">Upload a professional photo of the speaker (optional)</span>
            </label>
            <div className="file-input-wrapper">
              <input
                id="speakerImage"
                type="file"
                accept="image/*"
                onChange={(e) => handleImageChange(e, 'speakerImage')}
                disabled={loading}
                className="file-input"
              />
              <label htmlFor="speakerImage" className="file-input-label">
                {imagePreviewUrls.speakerImage ? 'Change Photo' : 'Choose Photo'}
              </label>
            </div>
            {imagePreviewUrls.speakerImage && (
              <div className="image-preview-container">
                <img
                  src={imagePreviewUrls.speakerImage}
                  alt="Speaker preview"
                  className="image-preview speaker-preview"
                />
                <button
                  type="button"
                  onClick={() => {
                    setFormData(prev => ({ ...prev, speakerImage: null }));
                    setImagePreviewUrls(prev => ({ ...prev, speakerImage: null }));
                    document.getElementById('speakerImage').value = '';
                  }}
                  className="remove-image-btn"
                  disabled={loading}
                >
                  Remove
                </button>
              </div>
            )}
            {errors.speakerImage && <span className="field-error">{errors.speakerImage}</span>}
          </div>
        </div>

        {/* Form Actions */}
        <div className="form-actions">
          <button
            type="button"
            onClick={handleReset}
            disabled={loading}
            className="btn btn-secondary"
          >
            Reset Form
          </button>
          
          <button
            type="submit"
            disabled={loading || !isFormValid()}
            className="btn btn-primary"
          >
            {loading ? (
              <>
                <span className="btn-spinner"></span>
                Generating...
              </>
            ) : (
              'Generate Poster'
            )}
          </button>
        </div>

        {loading && (
          <div className="form-loading-overlay">
            <LoadingSpinner />
          </div>
        )}
      </form>
    </div>
  );
}
