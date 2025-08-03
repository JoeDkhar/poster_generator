import React from "react";
import "./../styles/poster.css";
import logo from "../assets/logo.png";

// Helper to generate a CSS gradient from Gemini's colorPalette
function getBackgroundStyle(design) {
  const colors = design.colorPalette || {};
  if (colors.primary && colors.secondary) {
    return {
      background: `linear-gradient(135deg, ${colors.primary}15, ${colors.secondary}10, #f8fafc)`
    };
  }
  return {
    background: colors.background || "#f8fafc"
  };
}

// Modern icon components
const LocationIcon = () => (
  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
    <path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/>
    <circle cx="12" cy="10" r="3"/>
  </svg>
);

const ClockIcon = () => (
  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
    <circle cx="12" cy="12" r="10"/>
    <polyline points="12,6 12,12 16,14"/>
  </svg>
);

const CalendarIcon = () => (
  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
    <rect x="3" y="4" width="18" height="18" rx="2" ry="2"/>
    <line x1="16" y1="2" x2="16" y2="6"/>
    <line x1="8" y1="2" x2="8" y2="6"/>
    <line x1="3" y1="10" x2="21" y2="10"/>
  </svg>
);

export default function PosterPreview({ data }) {
  const design = data.designElements || {};
  const colors = design.colorPalette || {};
  const typography = design.typography || {};

  const titleFont = (typography.titleFont || { name: "Inter", color: "#1e3a8a" });
  const bodyFont = (typography.bodyFont || { name: "Inter", color: "#334155" });

  // Modern SVG geometric overlay
  const svgOverlay = (
    <svg
      className="poster-svg-overlay"
      width="100%"
      height="100%"
      viewBox="0 0 800 1000"
      preserveAspectRatio="none"
      aria-hidden="true"
      style={{ position: "absolute", top: 0, left: 0, zIndex: 0, pointerEvents: "none" }}
    >
      {/* Blue gradient backgrounds */}
      <defs>
        <linearGradient id="blueGradient" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stopColor="#3b82f6" stopOpacity="0.08"/>
          <stop offset="100%" stopColor="#1e40af" stopOpacity="0.12"/>
        </linearGradient>
        <linearGradient id="silverGradient" x1="0%" y1="0%" x2="100%" y2="0%">
          <stop offset="0%" stopColor="#e5e7eb" stopOpacity="0.6"/>
          <stop offset="100%" stopColor="#f3f4f6" stopOpacity="0.3"/>
        </linearGradient>
      </defs>
      
      {/* Geometric shapes */}
      <polygon points="0,0 800,0 800,120 0,80" fill="url(#blueGradient)" />
      <polygon points="0,880 800,920 800,1000 0,1000" fill="url(#silverGradient)" />
      
      {/* Modern tech lines */}
      <line x1="50" y1="200" x2="750" y2="250" stroke="#3b82f6" strokeWidth="2" opacity="0.15" />
      <line x1="100" y1="700" x2="700" y2="750" stroke="#6b7280" strokeWidth="1" opacity="0.1" />
      
      {/* Tech dots */}
      <circle cx="120" cy="180" r="4" fill="#3b82f6" opacity="0.2" />
      <circle cx="680" cy="820" r="3" fill="#6b7280" opacity="0.15" />
    </svg>
  );

  const logoSrc = data.organizationLogo || logo;

  return (
    <div
      className="poster-preview-modern"
      id="poster-preview"
      style={{
        ...getBackgroundStyle(design),
        color: colors.text || "#1e293b",
        fontFamily: bodyFont.name || "Inter",
      }}
      aria-label="Poster preview"
    >
      {svgOverlay}
      
      {/* Header Section */}
      <header className="poster-header">
        <div className="department-info">
          <div className="department-line">Department of {data.departmentName || "Computer Science"}</div>
          <div className="campus-line">{data.campusName || "BANGALORE CENTRAL"} CAMPUS</div>
          <div className="organizes-line">organises</div>
        </div>
        <div className="organization-logo-container">
          <img src={logoSrc} alt="Organization Logo" className="organization-logo" />
        </div>
      </header>

      {/* Event Title Section */}
      <section className="event-title-section">
        <h1 className="event-title" style={{ fontFamily: titleFont.name, color: titleFont.color }}>
          "{data.title || "Conference Title"}"
        </h1>
      </section>

      {/* Speaker Section */}
      <section className="speaker-section-single">
        <div className="speaker-image-container">
          {data.speakerImage ? (
            <img
              src={data.speakerImage}
              alt="Speaker"
              className="speaker-image-circular"
            />
          ) : (
            <div className="speaker-placeholder-circular">
              <svg width="60" height="60" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.5">
                <path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/>
                <circle cx="12" cy="7" r="4"/>
              </svg>
            </div>
          )}
        </div>
        <div className="speaker-info-container">
          <div className="speaker-name-modern">{data.speakerName || "Speaker Name"}</div>
          <div className="speaker-role-modern">{data.speakerRole || "Speaker Role"}</div>
        </div>
      </section>

      {/* Event Details Section */}
      <section className="event-details-section-modern">
        <div className="event-detail-modern">
          <LocationIcon />
          <span>{data.venue || "Venue Location"}</span>
        </div>
        <div className="event-detail-modern">
          <ClockIcon />
          <span>{data.eventTime || "Event Time"}</span>
        </div>
        <div className="event-detail-modern">
          <CalendarIcon />
          <span>{data.eventDate || "Event Date"}</span>
        </div>
      </section>

      {/* School Information */}
      <section className="school-info-section">
        <div className="school-name">{data.schoolName || "School of Science"}</div>
      </section>

      {/* Footer Section - QR Code placeholder */}
      <footer className="poster-footer">
        <div className="qr-code-placeholder">
          <div className="qr-code-box">QR</div>
          <span className="qr-label">Scan for more info</span>
        </div>
      </footer>
    </div>
  );
}