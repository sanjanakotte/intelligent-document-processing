async function uploadPDF() {
    const fileInput = document.getElementById("pdfFile");
    const resultBox = document.getElementById("result");
    const documentDetails = document.getElementById("documentDetails");

    const fileName = document.getElementById("fileName");
    const wordCount = document.getElementById("wordCount");
    const characterCount = document.getElementById("characterCount");
    const status = document.getElementById("status");

    if (!fileInput.files.length) {
        alert("Please choose a PDF file.");
        return;
    }

    const formData = new FormData();
    formData.append("file", fileInput.files[0]);

    resultBox.value = "Uploading and processing document...";
    documentDetails.classList.add("hidden");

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

        fileName.textContent = data.filename || "-";
        wordCount.textContent = data.word_count ?? "-";
        characterCount.textContent = data.character_count ?? "-";
        status.textContent = data.message || "Successfully processed";

        documentDetails.classList.remove("hidden");

        resultBox.value =
            data.extracted_text || "No text was extracted.";

    } catch (error) {
        resultBox.value = "Error: " + error.message;
        documentDetails.classList.add("hidden");
    }
}