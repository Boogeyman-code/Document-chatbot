import { useState, useCallback } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [file, setFile] = useState(null);
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);
  const [uploadStatus, setUploadStatus] = useState("");
  const [chunkcount, setChunkCount] = useState(0);

  const uploadFile = useCallback(async () => {
    if (!file) {
      alert("Please select a file first");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    try {
      setUploadStatus("📤 Uploading document...");

      const response = await axios.post("http://127.0.0.1:8000/upload", formData);

      console.log("Upload Response:", response.data);

      if (response.data.status === "error") {
        console.error("UPLOAD ERROR:", response.data.message);
        setUploadStatus(`❌ ${response.data.message}`);
        return;
      }

      setChunkCount(Number(response.data.chunks));
      setUploadStatus("✅ Document Upload Successful");
    } catch (error) {
      console.error("UPLOAD ERROR:", error);
      setUploadStatus("❌ Upload Failed");
    }
  }, [file]);

  const askQuestion = useCallback(async (q = null) => {
    const finalQuestion = q || question;

    if (!finalQuestion) return;

    setMessages((prev) => [...prev, { role: "user", content: finalQuestion }]);
    setLoading(true);

    try {
      const response = await axios.post("http://127.0.0.1:8000/chat", {
        question: finalQuestion,
      });

      console.log("Chat Response:", response.data);

      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: response.data.answer || "No answer received.",
        },
      ]);
    } catch (error) {
      console.error("CHAT ERROR:", error);
      setMessages((prev) => [
        ...prev,
        { role: "assistant", content: "❌ Unable to connect to backend." },
      ]);
    } finally {
      setLoading(false);
    }

    setQuestion("");
  }, [question]);

  const handleFileChange = useCallback((e) => setFile(e.target.files[0]), []);
  const handleQuestionChange = useCallback((e) => setQuestion(e.target.value), []);
  const handleSendQuestion = useCallback(() => askQuestion(), [askQuestion]);
  const handleSummarize = useCallback(() => askQuestion("Summarize this document"), [askQuestion]);
  const handleMainTopics = useCallback(() => askQuestion("What are the main topics discussed?"), [askQuestion]);
  const handleKeyInfo = useCallback(() => askQuestion("What is the key information in this document?"), [askQuestion]);
  const handleInsights = useCallback(() => askQuestion("What are the important insights?"), [askQuestion]);
  const handleOverview = useCallback(() => askQuestion("What is this document about?"), [askQuestion]);

  return (
    <div className="main-layout">

      {/* SIDEBAR */}
      <div className="sidebar">

        <div className="logo">DOCUMENT AI ASSISTANT</div>
        <div className="subtitle">AI Powered Document Intelligence</div>

        {/* Upload Section */}
        <div className="section">
          <h3>UPLOAD DOCUMENT</h3>

          <input type="file" accept=".pdf" onChange={handleFileChange} />

          <button className="upload-btn" onClick={uploadFile}>
            UPLOAD PDF
          </button>

          {file && (
            <div className="file-name">
              <strong>Selected File</strong>
              <br />
              📄 {file.name}
              <br />
              <br />
              {uploadStatus || "🟡 Ready To Upload"}
            </div>
          )}
        </div>

        {/* Document Status */}
        <div className="section">
          <h3>DOCUMENT STATUS</h3>
          {uploadStatus.includes("✅") ? (
            <div className="status-card">
              <p>📄 {file.name}</p>
              <p>✅ Uploaded</p>
              <p>✅ Text Extracted</p>
              <p>✅ Embeddings Generated</p>
              <p>✅ Vector Database Ready</p>
            </div>
          ) : (
            <div className="status-card">
              {file ? "🟡 Upload in progress..." : "No document uploaded"}
            </div>
          )}
        </div>

        {/* Document Analytics */}
        <div className="section">
          <h3>DOCUMENT ANALYTICS</h3>
          <div className="analytics-card">
            <p>📊 Total Chunks: {chunkcount}</p>
            <p>🧠 Model: Mistral</p>
            <p>📚 Vector DB: FAISS</p>
            <p>🟢 Status: Online</p>
          </div>
        </div>

        {/* Suggested Queries */}
        <div className="section">
          <h3>SUGGESTED QUERIES</h3>

          <button className="query-btn" onClick={handleSummarize}>
            📄 Summarize Document
          </button>
          <button className="query-btn" onClick={handleMainTopics}>
            📌 Main Topics
          </button>
          <button className="query-btn" onClick={handleKeyInfo}>
            📋 Key Information
          </button>
          <button className="query-btn" onClick={handleInsights}>
            💡 Important Insights
          </button>
          <button className="query-btn" onClick={handleOverview}>
            ❓ Document Overview
          </button>
        </div>

        {/* System Status */}
        <div className="section">
          <h3>SYSTEM STATUS</h3>
          <div className="system-box">
            🟢 STATUS: ONLINE<br />
            🧠 MODEL: MISTRAL<br />
            📚 VECTOR DB: FAISS<br />
            ⚡ API: FASTAPI
          </div>
        </div>

      </div>

      {/* CHAT AREA */}
      <div className="chat-area">

        <div className="chat-header">
          <div className="chat-title">AI CHAT TERMINAL</div>
          <div className="chat-subtitle">Ask questions about uploaded documents</div>
        </div>

        <div className="chat-box">

          {messages.length === 0 && (
            <div className="welcome-card">
              <h2>📄 Document AI Assistant</h2>
              <p>Upload any PDF and ask intelligent questions about its contents.</p>
              <div className="welcome-grid">
                <div className="info-card">
                  <h4>Supported Documents</h4>
                  <p>✓ Resume</p>
                  <p>✓ Research Papers</p>
                  <p>✓ Reports</p>
                  <p>✓ Policies</p>
                </div>
                <div className="info-card">
                  <h4>AI Pipeline</h4>
                  <p>✓ Text Extraction</p>
                  <p>✓ Chunking</p>
                  <p>✓ Embeddings</p>
                  <p>✓ FAISS Retrieval</p>
                </div>
              </div>
            </div>
          )}

          {messages.map((msg, index) => (
            <div key={index} className={`message ${msg.role}`}>
              {msg.role === "user" ? "👤 " : "🤖 "}
              {msg.content}
            </div>
          ))}

          {loading && (
            <div className="message assistant">🤖 Analyzing document...</div>
          )}

        </div>

        <div className="input-area">
          <input
            type="text"
            value={question}
            placeholder="Ask a question..."
            onChange={handleQuestionChange}
          />
          <button onClick={handleSendQuestion}>SEND</button>
        </div>

      </div>

    </div>
  );
}

export default App;
