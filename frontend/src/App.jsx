import { useState } from 'react';

function App() {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (event) => {
    event.preventDefault();
    if (!file) return;

    setLoading(true);
    const formData = new FormData();
    formData.append('file', file);

    const response = await fetch('http://localhost:8000/process', {
      method: 'POST',
      body: formData,
    });
    const data = await response.json();
    setResult(data);
    setLoading(false);
  };

  return (
    <div style={{ fontFamily: 'Arial, sans-serif', maxWidth: 900, margin: '0 auto', padding: 24 }}>
      <h1>AI Meeting Assistant</h1>
      <p>Upload a transcript or meeting note to generate a summary and action items.</p>

      <form onSubmit={handleSubmit} style={{ marginBottom: 24 }}>
        <input type="file" onChange={(e) => setFile(e.target.files[0])} />
        <button type="submit" style={{ marginLeft: 12 }}>Process</button>
      </form>

      {loading && <p>Processing your meeting...</p>}

      {result && (
        <div>
          <h2>{result.title}</h2>
          <h3>Summary</h3>
          <p>{result.summary}</p>

          <h3>Action Items</h3>
          <ul>
            {result.action_items.map((item, index) => (
              <li key={index}>
                <strong>{item.assignee}</strong>: {item.task} — {item.priority} — {item.due_date}
              </li>
            ))}
          </ul>

          <h3>Minutes</h3>
          <pre style={{ whiteSpace: 'pre-wrap' }}>{result.minutes}</pre>
        </div>
      )}
    </div>
  );
}

export default App;
