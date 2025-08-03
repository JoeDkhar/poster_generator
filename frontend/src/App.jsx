import React, { useState } from "react";
import PosterForm from "./components/PosterForm";
import PosterPreview from "./components/PosterPreview";
import LoadingSpinner from "./components/LoadingSpinner";
import ErrorMessage from "./components/ErrorMessage";
import "./styles/poster.css";
import "./styles/form.css";

function App() {
  const [posterData, setPosterData] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleGeneratePoster = async (formData) => {
    setLoading(true);
    setError("");
    setPosterData(null);
    try {
      const response = await fetch("http://localhost:5000/api/generate-poster", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(formData),
      });
      const data = await response.json();
      if (response.ok) {
        setPosterData(data);
      } else {
        setError(data.error || "An error occurred.");
      }
    } catch (err) {
      setError("Network error. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app-container">
      <h1>Dynamic Conference Poster Generator</h1>
      <PosterForm onGenerate={handleGeneratePoster} loading={loading} />
      {loading && <LoadingSpinner />}
      {error && <ErrorMessage message={error} />}
      {posterData && <PosterPreview data={posterData} />}
    </div>
  );
}

export default App;