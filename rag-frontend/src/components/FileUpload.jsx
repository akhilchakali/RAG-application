
import { useState } from "react";
import { uploadDocument } from "../services/api";

function FileUpload() {

  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState("");

  const handleUpload = async () => {

    if (!file) {
      setMessage("Please select a PDF file");
      return;
    }

    try {

      setLoading(true);
      setMessage("");

      const result = await uploadDocument(file);

      setMessage(
        `Uploaded successfully! ${result.total_chunks} chunks created.`
      );

    } catch (error) {

      setMessage(error.message);

    } finally {

      setLoading(false);

    }
  };

  return (
    <div className="upload-section">

      <h3>Upload Document</h3>

      <input
        type="file"
        accept=".pdf,application/pdf"
        onChange={(e) => {
          setFile(e.target.files[0]);
          setMessage("");
        }}
      />

      <button
        onClick={handleUpload}
        disabled={loading}
      >
        {loading ? "Uploading..." : "Upload PDF"}
      </button>

      {message && <p>{message}</p>}

    </div>
  );
}

export default FileUpload;
