import requests
import os
from dotenv import load_dotenv

def hava_durumu_tavsiyesi():
    # .env dosyasındaki değişkenleri yükler
    load_dotenv()
    # API anahtarını .env dosyasından okur
    API_KEY = os.getenv("API_KEY")

    # API anahtarının bulunup bulunmadığını kontrol eder
    if not API_KEY:
        print("Hata: API anahtarı .env dosyasında bulunamadı. Lütfen kontrol edin.")
        return  # Anahtar yoksa programı durdurur

    BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

    sehir = input("Lütfen yaşadığınız şehri yazın: ")

    request_url = f"{BASE_URL}?q={sehir}&appid={API_KEY}&units=metric&lang=tr"

    response = requests.get(request_url)

    if response.status_code == 200:
        veri = response.json()

        hava = veri['weather'][0]['description']
        sicaklik = veri['main']['temp']
        hissedilen_sicaklik = veri['main']['feels_like']

        print("-" * 30)
        print(f"{sehir.capitalize()} için hava durumu:")
        print(f"Sıcaklık: {sicaklik:.1f}°C")
        print(f"Hissedilen: {hissedilen_sicaklik:.1f}°C")
        print(f"Durum: {hava.capitalize()}")
        print("-" * 30)

        print("Tavsiyeler:")
        
        if hissedilen_sicaklik > 30:
            print("- Çok sıcak! Bol su için ve gölgede kalmaya çalışın. İnce giysiler tercih edin.")
        elif hissedilen_sicaklik > 20:
            print("- Hava harika! Tişört ve şort için uygun bir gün.")
        elif hissedilen_sicaklik > 10:
            print("- Hava serin. Üzerinize bir hırka veya ince bir ceket almanız iyi olabilir.")
        else:
            print("- Hava soğuk! Kalın giyinmeyi, mont ve bere takmayı unutmayın.")

        if "yağmur" in hava or "sağanak" in hava:
            print("- Dışarı çıkacaksanız şemsiyenizi veya yağmurluğunuzu yanınıza alın.")
        elif "kar" in hava:
            print("- Kar yağıyor! Kaygan zeminlere dikkat edin ve kar botlarınızı giyin.")
        elif "güneşli" in hava or "açık" in hava and hissedilen_sicaklik > 25:
            print("- Güneş gözlüğü ve şapka takmak iyi bir fikir olabilir.")
        elif "rüzgar" in hava:
            print("- Rüzgarlı bir hava, saçlarınızı dağıtabilir!")

    else:
        print("Şehir bulunamadı veya bir hata oluştu. Lütfen tekrar deneyin.")
        print(f"Hata Kodu: {response.status_code}")

# Bu komut, yukarıdaki fonksiyonun çalışmasını sağlar
if __name__ == "__main__":
    hava_durumu_tavsiyesi()