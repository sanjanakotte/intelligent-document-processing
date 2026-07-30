async function uploadPDF() {
    const fileInput = document.getElementById("pdfFile");
    const resultBox = document.getElementById("result");

    if (!fileInput.files.length) {
        alert("Please choose a PDF file.");
        return;
    }

    const formData = new FormData();
    formData.append("file", fileInput.files[0]);

    resultBox.value = "Uploading and processing document...";

    try {
        const response = await fetch(
            "https://intelligent-document-processing-xp9q.onrender.com/upload",
            {
                method: "POST",
                body: formData
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Document processing failed.");
        }

        resultBox.value = data.extracted_text || "No text was extracted.";
    } catch (error) {
        resultBox.value = "Error: " + error.message;
    }
}