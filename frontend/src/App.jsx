import { useEffect, useState } from "react";
import axios from "axios";

function App() {
  const [message, setMessage] = useState("Loading...");

  useEffect(() => {
    axios
      .get("http://127.0.0.1:8000/")
      .then((response) => {
        console.log(response.data);
        setMessage(JSON.stringify(response.data));
      })
      .catch((error) => {
        console.error(error);
        setMessage("Connection Failed");
      });
  }, []);

  return (
    <div style={{ padding: "20px" }}>
      <h1>Student Job Platform</h1>
      <h2>{message}</h2>
    </div>
  );
}

export default App;