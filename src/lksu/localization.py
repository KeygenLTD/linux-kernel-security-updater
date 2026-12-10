"""Türkçe bildirim metinleri; özgün teknik hatalar günlüklerde korunur."""
import re

ERROR_TR = {
    "Insufficient /boot space; only two installed kernels remain": "/boot bölümünde yeterli boş alan yok. Yalnızca iki çekirdek kaldığı için güvenlik nedeniyle daha fazla otomatik temizliğe izin verilmiyor.",
    "Insufficient /boot space; all remaining kernels are protected": "/boot bölümünde yeterli boş alan yok. Kalan tüm çekirdekler güvenlik nedeniyle korunuyor.",
    "Insufficient /boot space for estimated kernel installation": "/boot bölümündeki boş alan, yeni çekirdek için hesaplanan güvenli alan tahmininin altında.",
    "Less than 500 MiB free on /boot": "/boot bölümünde 500 MiB'den az boş alan var.",
    "Cannot safely interpret installed kernel RPM metadata": "Kurulu çekirdek RPM bilgileri güvenli biçimde okunamadı.",
    "Ambiguous kernel RPM architecture or duplicate version": "Çekirdek mimarisi belirsiz veya yinelenen sürüm bulundu.",
    "No kernel-core RPMs found": "Kurulu çekirdek RPM paketi bulunamadı; temizleme yapılmadı.",
    "Automatic kernel cleanup requires the running kernel to be the GRUB default": "Otomatik temizleme için çalışan çekirdeğin GRUB varsayılanı olması gerekiyor.",
    "Cannot clean kernels while a reboot is pending verification": "Yeniden başlatma doğrulaması beklerken çekirdekler temizlenemez.",
    "Invalid LKSU kernel state": "LKSU çekirdek durum kaydı geçersiz; temizleme yapılmadı.",
    "Invalid rollback kernel state": "Geri dönüş çekirdeğinin durum kaydı geçersiz; temizleme yapılmadı.",
    "Unexpected kernel package match": "Beklenmeyen çekirdek paketi eşleşmesi; temizleme yapılmadı.",
    "Selected kernel has no matching core package": "Seçilen çekirdeğin ana RPM paketi bulunamadı.",
    "Kernel cleanup postcondition failed": "Çekirdek temizleme sonrası doğrulama başarısız; RPM durumunu inceleyin.",
    "Kernel cleanup changed the GRUB default": "Temizleme sonrası GRUB varsayılanı değişti; önyükleme durumunu inceleyin.",
    "Kernel cleanup unexpectedly removed the fallback kernel": "Temizleme sonrası geri dönüş çekirdeği bulunamadı; sunucuyu yeniden başlatmayın.",
    "Root required": "İşlem için yönetici yetkisi gerekiyor.",
    "Root privileges are required": "İşlem için yönetici yetkisi gerekiyor.",
    "Run 'lksu configure' first": "Önce LKSU yapılandırmasını tamamlayın.",
    "Config must be readable only by root": "Yapılandırma dosyası yalnızca yönetici tarafından okunabilmeli (chmod 600).",
    "Unexpected default boot entry": "Beklenmeyen varsayılan önyükleme kaydı bulundu.",
    "GRUB configuration not found": "GRUB yapılandırması bulunamadı.",
    "Running kernel has no verified boot image": "Çalışan çekirdeğin doğrulanmış önyükleme görüntüsü yok.",
    "Running kernel is not represented by an installed kernel-core RPM": "Çalışan çekirdeğin kurulu ana RPM paketi bulunamadı.",
    "DNF repoquery failed": "DNF depo paket sorgusu başarısız.",
    "DNF updateinfo failed": "DNF güvenlik güncellemesi bilgileri alınamadı.",
    "DNF metadata request failed": "DNF depo bilgisi isteği başarısız.",
    "Unexpected DNF repoquery output": "DNF depo sorgusu beklenmeyen çıktı verdi.",
    "Could not read advisory details": "Güvenlik duyurusunun ayrıntıları okunamadı.",
    "Installation requires policy": "Kurulum için uygun güncelleme politikası seçilmeli.",
    "Prior update still awaits post-boot verification": "Önceki güncellemenin yeniden başlatma sonrası doğrulaması bekleniyor.",
    "Old kernel disappeared": "Önceki çekirdek bulunamadı; yeniden başlatmadan önce sunucuyu inceleyin.",
    "New kernel was not selected as default": "Yeni çekirdek varsayılan olarak seçilemedi; DNF sonucunu inceleyin.",
    "New kernel health passed but persistent default could not be verified": "Yeni çekirdek sağlık kontrolünü geçti ancak kalıcı önyükleme varsayılanı doğrulanamadı.",
    "No pending update": "Bekleyen güncelleme bulunmuyor.",
    "Trial boot already staged": "Deneme önyüklemesi zaten hazırlandı; tekrar denemeden önce inceleme gerekiyor.",
    "Invalid saved kernel path": "Kayıtlı çekirdek yolu geçersiz; önyükleme değişikliği yapılmadı.",
    "Kernel RPM or image missing": "Çekirdeğin RPM paketi veya önyükleme görüntüsü eksik.",
    "Kernel RPM or boot image unavailable": "Çekirdeğin RPM paketi veya önyükleme görüntüsü bulunamadı.",
    "Could not preserve old kernel as persistent default": "Eski çekirdek kalıcı önyükleme varsayılanı olarak korunamadı.",
    "Could not derive safe GRUB entry id": "Deneme önyüklemesi için güvenli GRUB kayıt kimliği belirlenemedi.",
    "grub2-reboot is required": "Tek seferlik deneme önyüklemesi için grub2-reboot gerekiyor.",
    "No saved update state": "Kayıtlı güncelleme durumu bulunamadı.",
    "Old kernel is unavailable": "Eski çekirdek bulunamadı; önyükleme değişikliği yapılmadı.",
    "Failed to verify old kernel as default": "Eski çekirdek önyükleme varsayılanı olarak doğrulanamadı.",
    "Another LKSU kernel operation is running": "Başka bir LKSU çekirdek işlemi devam ediyor.",
    "Invalid update state": "Güncelleme durum kaydı geçersiz.",
    "Invalid kernel RPM release": "Çekirdek RPM sürümü geçersiz.",
    "Cannot determine installed kernel RPM version": "Kurulu çekirdek RPM sürümü belirlenemedi.",
    "Invalid kernel RPM EVR output": "Çekirdek RPM sürüm bilgisi geçersiz.",
    "Invalid kernel RPM epoch": "Çekirdek RPM sürüm önceliği geçersiz.",
    "System Python missing": "RPM sürümlerini karşılaştırmak için gerekli sistem Python çalıştırıcısı bulunamadı.",
    "System RPM version comparison failed": "Sistem RPM sürüm karşılaştırması başarısız.",
    "Unexpected RPM version comparison result": "RPM sürüm karşılaştırması beklenmeyen sonuç verdi; önyükleme değiştirilmedi.",
    "Existing pending update requires verification first": "Önce bekleyen güncellemenin doğrulanması gerekiyor.",
    "No verified different installed boot target": "Doğrulanmış farklı bir önyükleme hedefi bulunamadı.",
    "Default kernel is not newer than running kernel": "Varsayılan çekirdek çalışan çekirdekten daha yeni değil; otomatik önyükleme engellendi.",
    "Target kernel initramfs is missing": "Hedef çekirdeğin initramfs dosyası eksik.",
    "Automatic reboot blocked: set recovery_ready=true": "Otomatik yeniden başlatma engellendi: harici anlık görüntü ve sağlayıcı konsolundan kurtarma erişimi doğrulanmalı.",
    "Automatic reboot blocked: configure service or HTTP health checks first": "Otomatik yeniden başlatma engellendi: önce servis veya HTTP sağlık kontrolleri yapılandırılmalı.",
    "Automatic reboot blocked: pre-reboot health checks failed": "Otomatik yeniden başlatma engellendi: ön sağlık kontrolleri başarısız.",
    "Automatic reboot blocked: lksu-verify.service must be enabled": "Otomatik yeniden başlatma engellendi: lksu-verify.service etkin olmalı.",
    "Invalid initial-run state": "İlk çalıştırma durum kaydı geçersiz; tekrar denemeden önce inceleyin.",
    "Kernel automation is not supported on this distribution": "Bu Linux dağıtımında otomatik çekirdek güncellemesi desteklenmiyor.",
    "Health URL must use HTTP or HTTPS": "Sağlık kontrolü adresi HTTP veya HTTPS kullanmalı.",
    "Invalid or unsupported LKSU release version": "LKSU sürümü geçersiz veya desteklenmiyor.",
    "Active LKSU release is missing its Python executable": "Etkin LKSU sürümünün Python çalıştırıcısı eksik.",
    "Unexpected GitHub API redirect": "GitHub API beklenmeyen bir yönlendirme yaptı.",
    "Release metadata exceeds safe size limit": "Sürüm bilgileri güvenli boyut sınırını aştı.",
    "No eligible stable LKSU release": "Uygun kararlı LKSU sürümü bulunamadı.",
    "Stable release has no unique wheel asset": "Kararlı sürüme ait benzersiz kurulum paketi bulunamadı; doğrulanmamış güncelleme reddedildi.",
    "Release wheel has no GitHub-provided SHA-256 digest": "Kurulum paketinin GitHub tarafından sağlanan SHA-256 özeti eksik.",
    "Release download URL does not match the trusted repository": "Sürüm indirme adresi güvenilir depoyla eşleşmiyor.",
    "Invalid release wheel size": "Sürüm paketinin boyutu geçersiz.",
    "Wheel download redirected to an untrusted host": "Paket indirmesi güvenilmeyen bir sunucuya yönlendirildi.",
    "Wheel download exceeded size limit": "Paket indirmesi boyut sınırını aştı.",
    "Release wheel SHA-256 or size mismatch": "Sürüm paketinin SHA-256 özeti veya boyutu eşleşmedi; kurulum iptal edildi.",
    "Self-update command timed out": "LKSU güncelleme komutu zaman aşımına uğradı.",
    "Self-update command failed": "LKSU güncelleme komutu başarısız.",
    "Another LKSU self-update is running": "Başka bir LKSU yazılım güncellemesi devam ediyor.",
    "Release directory already exists": "Sürüm dizini zaten mevcut; elle inceleme gerekiyor.",
    "Installed LKSU version does not match the release": "Kurulan LKSU sürümü yayımlanan sürümle eşleşmiyor.",
    "Notification state is unreadable": "Bildirim durum kaydı okunamadı; yinelenen e-posta gönderilmedi.",
    "Invalid notification state": "Bildirim durum kaydı geçersiz.",
    "Invalid install policy": "Güncelleme politikası geçersiz.",
    "Invalid service name": "Servis adı geçersiz.",
}


def error_tr(value):
    if not value:
        return "Bilinmeyen hata."
    raw = str(value)
    for prefix, translated in ERROR_TR.items():
        if raw.startswith(prefix):
            return translated
    match = re.match(r"^([A-Za-z0-9_./-]+) timed out after (\d+)s;", raw)
    if match:
        return f"{match[1]} komutu {match[2]} saniye içinde yanıt vermedi; depo veya ağ bağlantısını kontrol edin."
    match = re.match(r"^([A-Za-z0-9_./-]+) exited (-?\d+):", raw)
    if match:
        return f"{match[1]} komutu {match[2]} hata koduyla sonlandı. Ayrıntılar teknik kayıtlarda."
    match = re.fullmatch(r"Required command missing: ([A-Za-z0-9_.-]+)", raw)
    if match:
        return f"Gerekli komut bulunamadı: {match[1]}."
    return "İşlem sırasında beklenmeyen bir hata oluştu. Hatanın özgün ayrıntıları teknik kayıtlarda."
