import React, { useState } from "react";
import "./App.css";

function App() {
  const [plotId, setPlotId] = useState("");
  const [file, setFile] = useState(null);
  const [response, setResponse] = useState(null);

  const uploadImage = async () => {
    if (!plotId || !file) {
      alert("Please enter Plot ID and select an image");
      return;
    }

    const formData = new FormData();
    formData.append("plot_id", plotId);
    formData.append("file", file);

    try {
      const res = await fetch("http://127.0.0.1:8000/images/", {
        method: "POST",
        body: formData,
      });

      const data = await res.json();
      setResponse(data);
    } catch (err) {
      alert("Upload failed");
    }
  };

  return (
    <div className="container">
      <h2>🌱 Carbon MVR – Image Upload</h2>

      <input
        type="number"
        placeholder="Plot ID"
        value={plotId}
        onChange={(e) => setPlotId(e.target.value)}
      />

      <input
        type="file"
        accept="image/*"
        onChange={(e) => setFile(e.target.files[0])}
      />

      <button onClick={uploadImage}>Upload Image</button>

      {response && (
        <pre>{JSON.stringify(response, null, 2)}</pre>
      )}
    </div>
  );
}

export default App;
