import { useState } from "react";

function App() {
  const [file, setFile] = useState(null);
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [sources, setSources] = useState([]);
  const [loading, setLoading] = useState(false);

  const handleFileChange = (e) => setFile(e.target.files[0]);

  const handleUpload = async () => {
    if (!file) return alert("Please select a PDF first!");
    const formData = new FormData();
    formData.append("file", file);

    setLoading(true);
    try {
      const res = await fetch("http://127.0.0.1:8000/upload", {
        method: "POST",
        body: formData,
      });
      const data = await res.json();
      alert(data.message || "Upload successful!");
    } catch (err) {
      console.error(err);
      alert("Error uploading file!");
    } finally {
      setLoading(false);
    }
  };

  const handleQuery = async () => {
    if (!question.trim()) return alert("Please enter a question!");
    setLoading(true);
    try {
      const res = await fetch("http://127.0.0.1:8000/query", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ query: question }),
      });
      const data = await res.json();
      setAnswer(data.answer);
      setSources(data.sources);
    } catch (err) {
      console.error(err);
      alert("Error fetching answer!");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-100 px-4">
      <div className="w-full max-w-3xl bg-white shadow-xl rounded-2xl p-8 space-y-8">
        <h1 className="text-3xl font-bold text-center text-indigo-600">
          📚 RAG Document Q&A
        </h1>

        {/* File Upload Section */}
        <div className="flex flex-col space-y-3">
          <label className="font-medium text-gray-700">Upload a PDF:</label>
          <input
            type="file"
            accept="application/pdf"
            onChange={handleFileChange}
            className="border border-gray-300 rounded-md p-2"
          />
          <button
            onClick={handleUpload}
            disabled={loading}
            className="bg-indigo-600 text-white py-2 rounded-md hover:bg-indigo-700 transition"
          >
            {loading ? "Uploading..." : "Upload"}
          </button>
        </div>

        {/* Query Section */}
        <div className="flex flex-col space-y-3">
          <label className="font-medium text-gray-700">Ask a question:</label>
          <textarea
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            placeholder="Ask something about the uploaded document..."
            className="border border-gray-300 rounded-md p-3 min-h-[120px] resize-none"
          />
          <button
            onClick={handleQuery}
            disabled={loading}
            className="bg-green-600 text-white py-2 rounded-md hover:bg-green-700 transition"
          >
            {loading ? "Thinking..." : "Ask"}
          </button>
        </div>

        {/* Answer Section */}
        {answer && (
          <div className="mt-6">
            <h2 className="font-semibold text-lg text-gray-800">Answer:</h2>
            <div className="mt-2 p-4 bg-gray-50 border border-gray-200 rounded-md max-h-80 overflow-y-auto whitespace-pre-wrap">
              {answer}
            </div>

            {sources.length > 0 && (
              <div className="mt-4">
                <h3 className="font-medium text-gray-700">Sources:</h3>
                <ul className="list-disc list-inside text-sm text-gray-600 mt-2 space-y-1">
                  {sources.map((src, i) => (
                    <li key={i}>{src}</li>
                  ))}
                </ul>
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
}

export default App;
