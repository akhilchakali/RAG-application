
const API_URL = "http://localhost:3100";

// Upload PDF document
export const uploadDocument = async (file) => {
  const formData = new FormData();

  formData.append("file", file);

  const response = await fetch(
    `${API_URL}/documents/upload`,
    {
      method: "POST",
      body: formData
    }
  );

  const data = await response.json();

  if (!response.ok) {
    throw new Error(data.detail || "Upload failed");
  }

  return data;
};


// Ask question
export const askQuestion = async (question) => {
  const response = await fetch(
    `${API_URL}/chat/ask`,
    {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        question: question
      })
    }
  );

  const data = await response.json();

  if (!response.ok) {
    throw new Error(data.detail || "Question failed");
  }

  return data;
};
