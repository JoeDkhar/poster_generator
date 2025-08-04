import React from "react";
import "./../styles/poster.css";
import logo from "../assets/logo.png";
import { MapPin, Clock, Calendar } from "lucide-react";

// Helper to generate theme-appropriate background
function getThemeBackground(design, theme) {
  const colors = design.colorPalette || {};
  const background = design.background || {};
  const themeElements = design.themeElements || {};
  
  // Generate theme-specific background styles
  const themeStyles = {
    tech: {
      background: `linear-gradient(135deg, ${colors.primary}10, ${colors.accent}05), 
                   radial-gradient(circle at 20% 80%, ${colors.accent}15 0%, transparent 50%),
                   radial-gradient(circle at 80% 20%, ${colors.primary}10 0%, transparent 50%)`,
      pattern: 'circuit-pattern'
    },
    academic: {
      background: `linear-gradient(135deg, ${colors.background || '#f8fafc'}, ${colors.secondary}08)`,
      pattern: 'academic-pattern'
    },
    creative: {
      background: `linear-gradient(145deg, ${colors.primary}12, ${colors.accent}08, ${colors.secondary}05)`,
      pattern: 'creative-pattern'
    },
    environment: {
      background: `linear-gradient(135deg, #f0f9f005, #10b98110, #059669)08`,
      pattern: 'nature-pattern'
    },
    default: {
      background: `linear-gradient(135deg, ${colors.primary}08, ${colors.background || '#f8fafc'})`,
      pattern: 'default-pattern'
    }
  };

  // Determine theme from background description or theme elements
  const detectedTheme = theme.toLowerCase().includes('tech') ? 'tech' :
                       theme.toLowerCase().includes('academic') ? 'academic' :
                       theme.toLowerCase().includes('environment') ? 'environment' :
                       theme.toLowerCase().includes('creative') ? 'creative' : 'default';

  return themeStyles[detectedTheme] || themeStyles.default;
}

// Layout variants for visual uniqueness
function getLayoutVariant(design) {
  const layout = design.layout || {};
  const variant = layout.type || 'variant1';
  
  return {
    variant1: { // Classic centered layout
      headerAlign: 'center',
      speakerPosition: 'center',
      detailsLayout: 'horizontal',
      titlePosition: 'top-center'
    },
    variant2: { // Left-aligned modern layout
      headerAlign: 'left',
      speakerPosition: 'left',
      detailsLayout: 'vertical-compact',
      titlePosition: 'top-left'
    },
    variant3: { // Mixed alignment creative layout
      headerAlign: 'center',
      speakerPosition: 'right',
      detailsLayout: 'grid',
      titlePosition: 'center-emphasized'
    }
  }[variant] || {
    headerAlign: 'center',
    speakerPosition: 'center', 
    detailsLayout: 'horizontal',
    titlePosition: 'top-center'
  };
}

export default function PosterPreview({ data }) {
  const design = data.designElements || {};
  const colors = design.colorPalette || {};
  const typography = design.typography || {};
  const themeElements = design.themeElements || {};

  const titleFont = (typography.titleFont || { name: "Inter", color: "#1e3a8a" });
  const bodyFont = (typography.bodyFont || { name: "Inter", color: "#334155" });
  
  const themeBackground = getThemeBackground(design, data.theme || "");
  const layoutConfig = getLayoutVariant(design);
  const logoSrc = data.organizationLogo || logo;

  // Dynamic SVG patterns based on theme
  const ThemePattern = () => {
    const theme = (data.theme || "").toLowerCase();
    
    if (theme.includes('tech')) {
      return (
        <svg className="theme-pattern tech-pattern" viewBox="0 0 800 1000" preserveAspectRatio="none">
          <defs>
            <pattern id="circuitPattern" x="0" y="0" width="100" height="100" patternUnits="userSpaceOnUse">
              <path d="M10,10 L90,10 M50,0 L50,20 M10,50 L90,50 M0,50 L20,50 M80,50 L100,50" 
                    stroke={colors.accent || "#3b82f6"} strokeWidth="1" opacity="0.1"/>
              <circle cx="10" cy="10" r="2" fill={colors.accent || "#3b82f6"} opacity="0.15"/>
              <circle cx="90" cy="50" r="2" fill={colors.primary || "#1e3a8a"} opacity="0.15"/>
            </pattern>
          </defs>
          <rect width="100%" height="100%" fill="url(#circuitPattern)"/>
          <polygon points="0,0 800,0 800,150 0,100" fill={colors.primary || "#1e3a8a"} opacity="0.05"/>
          <polygon points="0,850 800,950 800,1000 0,1000" fill={colors.accent || "#3b82f6"} opacity="0.08"/>
        </svg>
      );
    } else if (theme.includes('environment')) {
      return (
        <svg className="theme-pattern nature-pattern" viewBox="0 0 800 1000" preserveAspectRatio="none">
          <defs>
            <radialGradient id="leafGradient" cx="50%" cy="50%" r="50%">
              <stop offset="0%" stopColor="#10b981" stopOpacity="0.1"/>
              <stop offset="100%" stopColor="#059669" stopOpacity="0.05"/>
            </radialGradient>
          </defs>
          <circle cx="150" cy="200" r="80" fill="url(#leafGradient)"/>
          <circle cx="650" cy="400" r="60" fill="url(#leafGradient)"/>
          <circle cx="200" cy="700" r="70" fill="url(#leafGradient)"/>
          <path d="M0,800 Q200,750 400,800 T800,850" stroke="#10b981" strokeWidth="2" opacity="0.1" fill="none"/>
        </svg>
      );
    } else {
      return (
        <svg className="theme-pattern default-pattern" viewBox="0 0 800 1000" preserveAspectRatio="none">
          <defs>
            <linearGradient id="defaultGradient" x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" stopColor={colors.primary || "#1e3a8a"} stopOpacity="0.08"/>
              <stop offset="100%" stopColor={colors.accent || "#3b82f6"} stopOpacity="0.05"/>
            </linearGradient>
          </defs>
          <polygon points="0,0 800,0 800,120 0,80" fill="url(#defaultGradient)"/>
          <polygon points="0,880 800,920 800,1000 0,1000" fill={colors.secondary || "#6b7280"} opacity="0.05"/>
          <line x1="50" y1="300" x2="750" y2="350" stroke={colors.accent || "#3b82f6"} strokeWidth="1" opacity="0.1"/>
        </svg>
      );
    }
  };

  return (
    <div
      className={`poster-a4 layout-${layoutConfig.headerAlign}`}
      id="poster-preview"
      style={{
        background: themeBackground.background,
        color: colors.text || "#1e293b",
        fontFamily: bodyFont.name || "Inter",
      }}
      aria-label="A4 Poster preview"
    >
      <ThemePattern />
      
      {/* Header Section with Logo */}
      <header className={`poster-header-a4 align-${layoutConfig.headerAlign}`}>
        <div className="institution-block">
          <h2 className="department-heading" style={{ color: colors.primary || "#1e3a8a" }}>
            Department of {data.departmentName || "Computer Science"}
          </h2>
          <h3 className="campus-heading" style={{ color: colors.secondary || "#6b7280" }}>
            {data.campusName || "BANGALORE CENTRAL"} CAMPUS
          </h3>
          <p className="organizes-text">organises</p>
        </div>
        <div className="logo-container">
          <img src={logoSrc} alt="University Logo" className="university-logo" />
        </div>
      </header>

      {/* Title Section */}
      <section className={`title-section position-${layoutConfig.titlePosition}`}>
        <h1 
          className="event-title-a4" 
          style={{ 
            fontFamily: titleFont.name || "Inter", 
            color: titleFont.color || "#1e3a8a",
            fontSize: typography.titleFont?.size === "large" ? "3.5rem" : "3rem"
          }}
        >
          {data.title || "Conference Title"}
        </h1>
      </section>

      {/* Speaker Section */}
      <section className={`speaker-section-a4 position-${layoutConfig.speakerPosition}`}>
        <div className="speaker-content">
          <div className="speaker-image-wrapper">
            {data.speakerImage ? (
              <img
                src={data.speakerImage}
                alt="Speaker"
                className="speaker-image-a4"
              />
            ) : (
              <div className="speaker-placeholder-a4">
                <svg width="80" height="80" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.5">
                  <path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/>
                  <circle cx="12" cy="7" r="4"/>
                </svg>
              </div>
            )}
          </div>
          <div className="speaker-details">
            <h3 className="speaker-name-a4" style={{ color: colors.primary || "#1e3a8a" }}>
              {data.speakerName || "Speaker Name"}
            </h3>
            <p className="speaker-role-a4" style={{ color: colors.secondary || "#6b7280" }}>
              {data.speakerRole || "Speaker Role"}
            </p>
          </div>
        </div>
      </section>

      {/* Event Details */}
      <section className={`event-details-a4 layout-${layoutConfig.detailsLayout}`}>
        <div className="detail-item">
          <MapPin size={24} color={colors.accent || "#3b82f6"} />
          <span>{data.venue || "Venue Location"}</span>
        </div>
        <div className="detail-item">
          <Clock size={24} color={colors.accent || "#3b82f6"} />
          <span>{data.eventTime || "Event Time"}</span>
        </div>
        <div className="detail-item">
          <Calendar size={24} color={colors.accent || "#3b82f6"} />
          <span>{data.eventDate || "Event Date"}</span>
        </div>
      </section>

      {/* School Information */}
      <section className="school-section-a4">
        <h4 className="school-name-a4" style={{ color: colors.primary || "#1e3a8a" }}>
          {data.schoolName || "School of Science"}
        </h4>
      </section>

      {/* Theme-specific decorative elements */}
      <div className="theme-decorations">
        {themeElements.visualMotifs && themeElements.visualMotifs.map((motif, index) => (
          <div key={index} className={`motif motif-${motif.toLowerCase().replace(/\s+/g, '-')}`}></div>
        ))}
      </div>
    </div>
  );
}