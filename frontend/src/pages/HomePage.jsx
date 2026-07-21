import { useEffect, useState } from "react";
import api from "../api/axios.js";

function HomePage() {
  const [apiStatus, setApiStatus] = useState("checking...");

  useEffect(() => {
    api
      .get("/health")
      .then((res) => setApiStatus(res.data.status))
      .catch(() => setApiStatus("unreachable (start the backend)"));
  }, []);

  return (
    <div className="min-h-screen flex items-center justify-center px-4">
      <div className="max-w-lg w-full bg-white rounded-xl shadow-md p-8 text-center">
        <h1 className="text-2xl font-bold text-brand-700 mb-2">
          Student Job & Internship Matching Platform
        </h1>
        <p className="text-gray-600 mb-4">
          Module 1: Project setup complete. This confirms React, Tailwind,
          and the FastAPI backend are wired together.
        </p>
        <span className="inline-block px-3 py-1 rounded-full text-sm font-medium bg-brand-50 text-brand-700">
          Backend status: {apiStatus}
        </span>
      </div>
    </div>
  );
}

export default HomePage;
