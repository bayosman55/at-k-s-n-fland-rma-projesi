# 1. Taban olarak hafif bir Python sürümü kullan (Linux)
FROM python:3.9-slim

# 2. Çalışma klasörünü ayarla
WORKDIR /app

# 3. Gereksinim dosyasını kopyala ve kütüphaneleri yükle
# (Önbellek kullanabilmek için önce bunu yapıyoruz)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Kalan tüm dosyaları (main.py, model dosyası vb.) içeri kopyala
COPY . .

# 5. Konteyner çalıştığında hangi portu dinleyecek?
EXPOSE 8000

# 6. Başlatma komutu (Bizim terminale yazdığımızın aynısı)
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]