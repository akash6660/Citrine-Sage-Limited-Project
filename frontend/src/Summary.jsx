import { useEffect, useState } from "react";

function Summary() {
  const [summary, setSummary] = useState("");

  useEffect(() => {
    fetch("http://localhost:8000/summary")
      .then(res => res.json())
      .then(data => setSummary(data.summary));
  }, []);

  return (
    <>
      <h2>Video & Exam Summary</h2>
      <p>{summary}</p>
    </>
  );
}

export default Summary;
