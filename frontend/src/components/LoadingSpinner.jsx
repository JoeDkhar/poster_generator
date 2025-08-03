import React from "react";
import "./../styles/form.css";

export default function LoadingSpinner() {
  return (
    <div className="loading-spinner" role="status" aria-live="polite">
      <div className="spinner" />
      <span>Generating poster...</span>
    </div>
  );
}