import undetected_chromedriver as uc
from selenium.webdriver.common.by import By 
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time # Gecikme eklemek için

# Gönderilecek yorumların listesi
comments_to_post = []

# kaç tane yorum atılacaksa bu for döngüsünü o kadar çalıştır 
for i in range(1,100,1):
    comment = f"atılacak mesaj kısmı {i}" # burası atılacak yorum kısmı (sondaki "i" sayaç kalmasında fayda var spamı önler)
    comments_to_post.append(comment)

# Google Chrome'u başlatır (undetected_chromedriver ile)
driver = uc.Chrome()

# YouTube videosuna git
video_url = "" # yorum atılacak video url i 
driver.get(video_url)

print(f"Açılan sayfanın başlığı: {driver.title}")

# ----------------------------------------------------------------------
# KULLANICI GİRİŞİ İÇİN BEKLEME
# ----------------------------------------------------------------------
input("\nLütfen YouTube hesabınıza giriş yapın ve ardından devam etmek için Enter'a basın...")
print("\n✅ Giriş yapıldığı varsayılarak devam ediliyor.")

# ----------------------------------------------------------------------
# 1. Yorum Bölümüne Kaydır
# ----------------------------------------------------------------------
try:
    print("\n🔄 Yorum bölümü aranıyor ve sayfada aşağı iniliyor...")
    # Yorumların yükleneceği yeri bulmaya çalış
    comment_section = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.TAG_NAME, "ytd-comments"))
    )
    # Yorum bölümüne kaydır
    driver.execute_script("arguments[0].scrollIntoView();", comment_section)
    time.sleep(3) # Yorum yapma kutusunun yüklenmesi için bekle
    print("✅ Yorum bölümüne kaydırıldı.")

except Exception as e:
    print(f"\n❌ Hata: Yorum bölümü bulunamadı. Hata: {e}")
    driver.quit()
    exit()

# ----------------------------------------------------------------------
# 2. Yorumları Otomatik Olarak Gönder
# ----------------------------------------------------------------------
for comment_text in comments_to_post:
    try:
        print(f"\n'{comment_text}' yorumu gönderiliyor...")

        # YORUM GİRİŞ KUTUSUNU BUL
        # ---------------------------------
        # Kullanıcının verdiği seçici (ID) ile güncellendi.
        comment_input = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "simplebox-placeholder"))
        )
        comment_input.click()
        
        # Not: YouTube önce bir yer tutucuya tıklatıp sonra gerçek giriş alanını gösterebilir.
        # Bu yüzden, tıkladıktan sonra gerçek metin alanını (genellikle 'contenteditable-root') hedefliyoruz.
        actual_input = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "contenteditable-root"))
        )
        actual_input.send_keys(comment_text)
        time.sleep(1) # Metnin yazılması için kısa bir bekleme

        # YORUM YAP BUTONUNU BUL
        # ---------------------------------
        submit_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "ytd-button-renderer#submit-button"))
        )
        submit_button.click()
        print(f"✅ Yorum gönderildi!")

        time.sleep(2) # Yorumun gönderilmesi ve sayfanın güncellenmesi için 2 saniye bekle

    except Exception as e:
        print(f"❌ Hata: Yorum gönderilemedi. Sonraki yoruma geçiliyor. Hata: {e}")
        # Hata durumunda sayfayı yenileyip tekrar deneyebilir veya devam edebilirsiniz.
        driver.refresh()
        time.sleep(5)
        continue

print("\n" + "=" * 50)
print("🎉 Tüm yorumlar gönderildi!")
print("=" * 50)

input("\nTarayıcıyı kapatmak için herhangi bir tuşa basınız...") 
driver.quit()