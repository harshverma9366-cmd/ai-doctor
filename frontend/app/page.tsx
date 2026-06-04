"use client";

import { useState } from "react";
import axios from "axios";

export default function Home() {

  const [file, setFile] = useState<File | null>(null);

  const [question, setQuestion] = useState("");

  const [answer, setAnswer] = useState("");

  const [loading, setLoading] = useState(false);

  // ==========================================
  // Upload File
  // ==========================================
  const uploadFile = async () => {

    if (!file) {
      alert("Please select a file");
      return;
    }

    try {

      setLoading(true);

      const formData = new FormData();

      formData.append("file", file);

      const res = await axios.post(
        "http://127.0.0.1:8000/upload/",
        formData,
        {
          headers: {
            "Content-Type": "multipart/form-data",
          },
        }
      );

      alert("File uploaded successfully");

      console.log(res.data);

    } catch (error) {

      console.log(error);

      alert("Upload failed");

    } finally {

      setLoading(false);

    }
  };

  // ==========================================
  // Ask AI
  // ==========================================
  const askAI = async () => {

    if (!question) return;

    try {

      setLoading(true);

      const res = await axios.post(
        "http://127.0.0.1:8000/ask/",
        {
          question,
        }
      );

      setAnswer(res.data.answer);

    } catch (error) {

      console.log(error);

      alert("Error getting answer");

    } finally {

      setLoading(false);

    }
  };

  return (

    <main className="min-h-screen bg-black text-white p-10">

      <div className="max-w-5xl mx-auto">

        <h1 className="text-6xl font-bold text-center mb-10">
          AI Doctor RAG App
        </h1>

        {/* Upload Section */}
        <div className="bg-zinc-900 p-8 rounded-3xl mb-8">

          <h2 className="text-3xl font-bold mb-5">
            Upload Medical File
          </h2>

          <input
            type="file"
            onChange={(e) =>
              setFile(e.target.files?.[0] || null)
            }
            className="mb-5"
          />

          <br />

          <button
            onClick={uploadFile}
            className="bg-blue-600 hover:bg-blue-700 px-8 py-4 rounded-2xl"
          >
            {loading ? "Uploading..." : "Upload File"}
          </button>

        </div>

        {/* AI Question */}
        <div className="bg-zinc-900 p-8 rounded-3xl">

          <h2 className="text-3xl font-bold mb-5">
            Ask AI Doctor
          </h2>

          <textarea
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            placeholder="Ask medical question..."
            className="w-full h-40 bg-black border border-zinc-700 rounded-2xl p-5"
          />

          <button
            onClick={askAI}
            className="mt-6 bg-green-600 hover:bg-green-700 px-8 py-4 rounded-2xl"
          >
            {loading ? "Thinking..." : "Ask AI"}
          </button>

          {answer && (

            <div className="mt-8 bg-black border border-zinc-700 p-6 rounded-2xl">

              <h3 className="text-2xl font-bold mb-4">
                AI Response
              </h3>

              <p className="whitespace-pre-wrap text-zinc-300">
                {answer}
              </p>

            </div>

          )}

        </div>

      </div>

    </main>
  );
}

