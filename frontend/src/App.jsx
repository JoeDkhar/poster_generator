import React, { useState, useEffect } from "react";
import PosterCreationForm from "./components/PosterCreationForm";
import PosterPreview from "./components/PosterPreview";
import LoadingSpinner from "./components/LoadingSpinner";
import ErrorMessage from "./components/ErrorMessage";
import { checkAPIHealth } from "./utils/api";
import "./styles/poster.css";
import "./styles/form.css";

function App() {
  const [posterData, setPosterData] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [apiStatus, setApiStatus] = useState({ checking: true, available: false });

  // Check API health on component mount
  useEffect(() => {
    const checkAPI = async () => {
      try {
        const health = await checkAPIHealth();
        setApiStatus({ 
          checking: false, 
          available: health.status === 'ok' || health.status === 'healthy',
          message: health.message 
        });
      } catch (error) {
        setApiStatus({ 
          checking: false, 
          available: false, 
          message: "API server is not responding" 
        });
      }
    };

    checkAPI();
  }, []);

  const handleGeneratePoster = async (posterResult) => {
    // The PosterCreationForm now handles the API call
    // This function receives the result
    try {
      setPosterData(posterResult);
      setError("");
    } catch (err) {
      console.error("Error handling poster result:", err);
      setError("Failed to process poster data");
    }
  };

  const handleRetry = () => {
    setError("");
    setPosterData(null);
  };

  if (apiStatus.checking) {
    return (
      <div className="app-container">
        <div className="api-status-check">
          <LoadingSpinner />
          <p>Checking API connection...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="app-container">
      <header className="app-header">
        <h1>Dynamic Conference Poster Generator</h1>
        <p className="app-description">
          Create professional conference posters with AI-powered design and customization
        </p>
        
        {!apiStatus.available && (
          <div className="api-warning">
            <ErrorMessage message={`API Status: ${apiStatus.message || 'Server unavailable'}`} />
            <p className="api-warning-text">
              Some features may not work properly. Please ensure the backend server is running.
            </p>
          </div>
        )}
      </header>

      <main className="app-main">
        <PosterCreationForm 
          onGenerate={handleGeneratePoster} 
          loading={loading}
          apiAvailable={apiStatus.available}
        />
        
        {error && (
          <div className="error-container">
            <ErrorMessage message={error} />
            <button onClick={handleRetry} className="btn btn-secondary">
              Try Again
            </button>
          </div>
        )}
        
        {posterData && !loading && (
          <div className="preview-container">
            <PosterPreview data={posterData} />
          </div>
        )}
      </main>
    </div>
  );
}

export default App;