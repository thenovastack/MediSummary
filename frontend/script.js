const fileInput = document.getElementById("fileInput");
const analyzeBtn = document.getElementById("analyzeBtn");
const fileName = document.getElementById("fileName");

let selectedFile = null;

fileInput.addEventListener("change", function () {

    if (this.files.length > 0) {

        selectedFile = this.files[0];

        fileName.textContent = selectedFile.name;

        analyzeBtn.disabled = false;

    }

});

analyzeBtn.addEventListener("click", async () => {

    if (!selectedFile) {

        alert("Please choose a report.");

        return;

    }

    const formData = new FormData();

    formData.append("report", selectedFile);

    analyzeBtn.innerHTML = "Uploading...";

    try {

        const response = await fetch("http://127.0.0.1:5000/upload", {

            method: "POST",

            body: formData

        });

        const data = await response.json();

localStorage.setItem("analysis", JSON.stringify(data));

window.location.href = "pages/result.html";
    }

    catch (error) {

        console.error(error);

        alert("Upload Failed");

    }

});