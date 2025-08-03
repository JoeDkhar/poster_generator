import React, { useState } from "react";

const initialState = {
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
  speakerImage: "",
  organizationLogo: "",
};

export default function PosterForm({ onGenerate, loading }) {
  const [form, setForm] = useState(initialState);
  const [errors, setErrors] = useState({});

  const handleChange = (e) => {
    const { name, value } = e.target;
    setForm((prev) => ({ ...prev, [name]: value }));
  };

  const handleSpeakerImageChange = (file) => {
    if (!file) return;
    const reader = new FileReader();
    reader.onloadend = () => {
      setForm((prev) => ({ ...prev, speakerImage: reader.result }));
    };
    reader.readAsDataURL(file);
  };

  const handleOrganizationLogoChange = (file) => {
    if (!file) return;
    const reader = new FileReader();
    reader.onloadend = () => {
      setForm((prev) => ({ ...prev, organizationLogo: reader.result }));
    };
    reader.readAsDataURL(file);
  };

  const validate = () => {
    const errs = {};
    if (!form.theme.trim()) errs.theme = "Theme is required.";
    if (!form.title.trim()) errs.title = "Title is required.";
    if (!form.departmentName.trim()) errs.departmentName = "Department name is required.";
    if (!form.campusName.trim()) errs.campusName = "Campus name is required.";
    if (!form.venue.trim()) errs.venue = "Venue is required.";
    if (!form.eventTime.trim()) errs.eventTime = "Event time is required.";
    if (!form.eventDate.trim()) errs.eventDate = "Event date is required.";
    if (!form.schoolName.trim()) errs.schoolName = "School name is required.";
    if (!form.speakerName.trim()) errs.speakerName = "Speaker name is required.";
    if (!form.speakerRole.trim()) errs.speakerRole = "Speaker role is required.";
    setErrors(errs);
    return Object.keys(errs).length === 0;
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!validate()) return;
    onGenerate(form);
  };

  return (
    <form className="poster-form chatgpt-theme" onSubmit={handleSubmit} aria-label="Poster generation form">
      <h2 className="form-header">Create Your Conference Poster</h2>
      
      <div className="form-group">
        <label htmlFor="theme">Poster Theme Prompt*</label>
        <textarea
          id="theme"
          name="theme"
          value={form.theme}
          onChange={handleChange}
          disabled={loading}
          required
          className="form-input"
          placeholder="Describe the theme or mood for your poster (e.g., modern technology, academic conference, innovation)"
        />
        {errors.theme && <span className="form-error">{errors.theme}</span>}
      </div>

      <div className="form-group">
        <label htmlFor="title">Event Title*</label>
        <input
          id="title"
          name="title"
          type="text"
          value={form.title}
          onChange={handleChange}
          disabled={loading}
          required
          className="form-input"
          placeholder="e.g., International Conference on Data Science"
        />
        {errors.title && <span className="form-error">{errors.title}</span>}
      </div>

      <div className="form-row">
        <div className="form-group">
          <label htmlFor="departmentName">Department Name*</label>
          <input
            id="departmentName"
            name="departmentName"
            type="text"
            value={form.departmentName}
            onChange={handleChange}
            disabled={loading}
            required
            className="form-input"
            placeholder="e.g., Computer Science"
          />
          {errors.departmentName && <span className="form-error">{errors.departmentName}</span>}
        </div>

        <div className="form-group">
          <label htmlFor="campusName">Campus Name*</label>
          <input
            id="campusName"
            name="campusName"
            type="text"
            value={form.campusName}
            onChange={handleChange}
            disabled={loading}
            required
            className="form-input"
            placeholder="e.g., BANGALORE CENTRAL"
          />
          {errors.campusName && <span className="form-error">{errors.campusName}</span>}
        </div>
      </div>

      <div className="form-group">
        <label htmlFor="schoolName">School Name*</label>
        <input
          id="schoolName"
          name="schoolName"
          type="text"
          value={form.schoolName}
          onChange={handleChange}
          disabled={loading}
          required
          className="form-input"
          placeholder="e.g., School of Science"
        />
        {errors.schoolName && <span className="form-error">{errors.schoolName}</span>}
      </div>

      <div className="form-row">
        <div className="form-group">
          <label htmlFor="speakerName">Speaker Name*</label>
          <input
            id="speakerName"
            name="speakerName"
            type="text"
            value={form.speakerName}
            onChange={handleChange}
            disabled={loading}
            required
            className="form-input"
            placeholder="e.g., Dr. Jane Smith"
          />
          {errors.speakerName && <span className="form-error">{errors.speakerName}</span>}
        </div>

        <div className="form-group">
          <label htmlFor="speakerRole">Speaker Role*</label>
          <input
            id="speakerRole"
            name="speakerRole"
            type="text"
            value={form.speakerRole}
            onChange={handleChange}
            disabled={loading}
            required
            className="form-input"
            placeholder="e.g., Chief Data Scientist, Google"
          />
          {errors.speakerRole && <span className="form-error">{errors.speakerRole}</span>}
        </div>
      </div>

      <div className="form-group">
        <label htmlFor="speakerImage">Speaker Photo</label>
        <div className="file-input-container">
          <input
            id="speakerImage"
            type="file"
            accept="image/*"
            onChange={e => handleSpeakerImageChange(e.target.files[0])}
            disabled={loading}
            className="file-input"
          />
          {form.speakerImage && (
            <img
              src={form.speakerImage}
              alt="Speaker preview"
              className="image-preview"
            />
          )}
        </div>
      </div>

      <div className="form-group">
        <label htmlFor="venue">Venue Location*</label>
        <input
          id="venue"
          name="venue"
          type="text"
          value={form.venue}
          onChange={handleChange}
          disabled={loading}
          required
          className="form-input"
          placeholder="e.g., Main Auditorium, Building A"
        />
        {errors.venue && <span className="form-error">{errors.venue}</span>}
      </div>

      <div className="form-row">
        <div className="form-group">
          <label htmlFor="eventDate">Event Date*</label>
          <input
            id="eventDate"
            name="eventDate"
            type="date"
            value={form.eventDate}
            onChange={handleChange}
            disabled={loading}
            required
            className="form-input"
          />
          {errors.eventDate && <span className="form-error">{errors.eventDate}</span>}
        </div>

        <div className="form-group">
          <label htmlFor="eventTime">Event Time*</label>
          <input
            id="eventTime"
            name="eventTime"
            type="time"
            value={form.eventTime}
            onChange={handleChange}
            disabled={loading}
            required
            className="form-input"
          />
          {errors.eventTime && <span className="form-error">{errors.eventTime}</span>}
        </div>
      </div>

      <div className="form-group">
        <label htmlFor="organizationLogo">Organization Logo</label>
        <div className="file-input-container">
          <input
            id="organizationLogo"
            type="file"
            accept="image/*"
            onChange={e => handleOrganizationLogoChange(e.target.files[0])}
            disabled={loading}
            className="file-input"
          />
          {form.organizationLogo && (
            <img
              src={form.organizationLogo}
              alt="Organization logo preview"
              className="image-preview logo-preview"
            />
          )}
        </div>
      </div>

      <button type="submit" disabled={loading} className="form-submit-btn">
        Generate Poster
      </button>
    </form>
  );
}