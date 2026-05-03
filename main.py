<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>EcoSort AI - Akıllı Atık Ayrıştırma</title>
    <style>
        body { font-family: 'Segoe UI', sans-serif; background-color: #f0fdf4; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; }
        .container { background: white; padding: 2rem; border-radius: 15px; box-shadow: 0 10px 25px rgba(0,0,0,0.1); text-align: center; max-width: 400px; width: 100%; }
        h1 { color: #166534; margin-bottom: 0.5rem; }
        p { color: #64748b; margin-bottom: 1.5rem; }
        .upload-box { border: 2px dashed #4ade80; padding: 2rem; border-radius: 10px; cursor: pointer; transition: 0.3s; background: #f0fdf4; }
        .upload-box:hover { background: #dcfce7; border-color: #16a34a; }
        input[type="file"] { display: none; }
        .btn { background: #16a34a; color: white; border: none; padding: 10px 20px; border-radius: 5px; font-size: 1rem; cursor: pointer; margin-top: 1rem; width: 100%; transition: 0.3s; }
        .btn:hover { background: #15803d; }
        .btn:disabled { background: #ccc; cursor: not-allowed; }
        #result { margin-top: 1.5rem; display: none; padding: 1rem; border-radius: 8px; font-weight: bold; }
        .success { background: #dcfce7; color: #166534; border: 1px solid #86efac; }
        .loading { color: #ca8a04; font-style: italic; }
        img { max-width: 100%; border-radius: 8px; margin-top: 10px; display: none; }
    </style>
</head>
<body>

<div class="container">
    <h1>♻️ EcoSort AI</h1>
    <p> </p>
    <p>Atık fotoğrafını yükle, yapay zeka nereye atacağını söylesin.</p>
    <p> </p>
    
    <label class="upload-box" id="drop-area">
        <span id="file-label">📸 Fotoğraf Seç veya Sürükle</span>
        <input type="file" id="fileInput" accept="image/*">
    </label>

    <img id="preview" src="" alt="Önizleme">

    <button class="btn" onclick="analizEt()" id="analyzeBtn" disabled>🔍 Analiz Et</button>

    <div id="result"></div>
</div>

<script>
    const fileInput = document.getElementById('fileInput');
    const fileLabel = document.getElementById('file-label');
    const analyzeBtn = document.getElementById('analyzeBtn');
    const preview = document.getElementById('preview');
    const resultDiv = document.getElementById('result');

    // Dosya seçilince çalışır
    fileInput.addEventListener('change', function() {
        if (this.files && this.files[0]) {
            fileLabel.innerText = "✅ " + this.files[0].name;
            analyzeBtn.disabled = false;
            
            // Önizleme göster
            const reader = new FileReader();
            reader.onload = function(e) {
                preview.src = e.target.result;
                preview.style.display = 'block';
            }
            reader.readAsDataURL(this.files[0]);
            resultDiv.style.display = 'none'; // Eski sonucu gizle
        }
    });

    // API'ye İstek Atan Fonksiyon
    async function analizEt() {
        const file = fileInput.files[0];
        if (!file) return;

        // Yükleniyor efekti
        analyzeBtn.innerText = "⏳ Analiz Ediliyor...";
        analyzeBtn.disabled = true;
        resultDiv.className = "";
        resultDiv.style.display = 'none';

        const formData = new FormData();
        formData.append("file", file);

        try {
            // Backend'e istek at (Senin /predict endpointin)
            const response = await fetch('/predict', {
                method: 'POST',
                body: formData
            });

            const data = await response.json();

            // Sonucu Göster
            resultDiv.style.display = 'block';
            resultDiv.className = "success";
            resultDiv.innerHTML = `
                Sonuç: <strong>${data.sonuc}</strong><br>
                Güven: <strong>${data.guven_orani}</strong>
            `;
        } catch (error) {
            resultDiv.style.display = 'block';
            resultDiv.innerHTML = "❌ Bir hata oluştu!";
            resultDiv.style.color = "red";
        } finally {
            analyzeBtn.innerText = "🔍 Analiz Et";
            analyzeBtn.disabled = false;
        }
    }
</script>

</body>
</html>