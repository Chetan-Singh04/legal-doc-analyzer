const uploadForm = document.getElementById("uploadForm");
const loader = document.getElementById("loader");
const resultsDiv = document.getElementById("results");
const downloadBtn = document.getElementById("downloadBtn");

uploadForm.addEventListener("submit", async (e) => {
  e.preventDefault();
  const fileInput = document.getElementById("fileInput");
  const file = fileInput.files[0];
  if (!file) return;

  const formData = new FormData();
  formData.append("file", file);

  loader.classList.remove("hidden");
  resultsDiv.classList.add("hidden");

  try {
    const res = await fetch("http://127.0.0.1:5000/upload", {
      method: "POST",
      body: formData
    });

    if (!res.ok) throw new Error("Server error");

    const data = await res.json();

    document.getElementById("summaryText").innerText = data.summary || "No summary available.";
    document.getElementById("risksText").innerText = data.risks || "No risks detected.";
    const similarity = data.comparison?.similarity_score || "N/A";
    document.getElementById("comparisonText").innerText =
      `Clause Similarity Score: ${similarity}`;

    loader.classList.add("hidden");
    resultsDiv.classList.remove("hidden");
  } catch (err) {
    loader.classList.add("hidden");
    resultsDiv.classList.remove("hidden");
    document.getElementById("summaryText").innerText = "Error analyzing document.";
    document.getElementById("risksText").innerText = err.message;
    document.getElementById("comparisonText").innerText = "";
  }
});

// Download report as PDF
downloadBtn.addEventListener("click", () => {
  const { jsPDF } = window.jspdf;
  const doc = new jsPDF();

  const summary = document.getElementById("summaryText").innerText;
  const risks = document.getElementById("risksText").innerText;
  const comparison = document.getElementById("comparisonText").innerText;

  doc.setFontSize(14);
  doc.text("Legal Document Analysis Report", 10, 10);
  doc.setFontSize(12);
  doc.text("Summary:", 10, 20);
  doc.text(summary, 10, 30, { maxWidth: 180 });
  doc.text("Risks:", 10, 90);
  doc.text(risks, 10, 100, { maxWidth: 180 });
  doc.text("Clause Comparison:", 10, 160);
  doc.text(comparison, 10, 170, { maxWidth: 180 });

  doc.save("LegalDocumentReport.pdf");
});
