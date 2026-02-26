# WhatsApp Desktop

WhatsApp Web'i Electron ile masaüstü uygulamasına dönüştüren basit bir uygulama. Bu proje, WhatsApp Web'i yerel bir masaüstü uygulaması olarak çalıştırmanızı sağlar.

## ✨ Özellikler

- 🖥️ WhatsApp Web'i masaüstü uygulaması olarak çalıştırır
- 🔐 Oturum kalıcılığı (her açılışta QR kod okutmanız gerekmez)
- 🔗 Dış linkler varsayılan tarayıcıda açılır
- 🌐 Platformlar arası destek (Windows, macOS, Linux)
- 📦 RPM paketi ile kolay kurulum (Fedora/RHEL/CentOS)
- 🚀 AppImage ile taşınabilir çalıştırma

## 🛠️ Gereksinimler

- Node.js (v14 veya üzeri)
- npm
- Git (projeyi klonlamak için)

### Linux için RPM Paketi Oluşturmak İçin:
- `rpm-build` paketi
- `fuse` ve `fuse-libs` paketleri

## 📥 Kurulum

### 1. Projeyi Klonlayın
```bash
git clone <repository-url>
cd whatsapp-desktop
```

### 2. Bağımlılıkları Yükleyin
```bash
npm install
```

## 🚀 Kullanım

### Geliştirme Modunda Çalıştırma
```bash
npm start
```

### Uygulamayı Paketleme

#### AppImage Oluşturma (Tüm Linux Dağıtımları)
```bash
npm run build
```
Bu komut `dist/WhatsApp Desktop-1.0.0.AppImage` dosyasını oluşturur.

#### RPM Paketi Oluşturma (Fedora/RHEL/CentOS)
```bash
# 1. AppImage'ı oluşturun
npm run build

# 2. Unpacked dosyaları içeren tar.gz oluşturun
tar -czf whatsapp-desktop-1.0.0.tar.gz -C dist linux-unpacked

# 3. SOURCES klasörüne kopyalayın
cp whatsapp-desktop-1.0.0.tar.gz ~/rpmbuild/SOURCES/

# 4. RPM paketini oluşturun
rpmbuild -ba whatsapp-desktop-unpacked.spec

# 5. Oluşturulan RPM paketini kopyalayın
cp ~/rpmbuild/RPMS/x86_64/whatsapp-desktop-1.0.0-1.fc42.x86_64.rpm dist/
```

## 📦 Kurulum Paketleri

### AppImage (Tüm Linux Dağıtımları)
```bash
chmod +x "WhatsApp Desktop-1.0.0.AppImage"
./WhatsApp Desktop-1.0.0.AppImage
```

### RPM Paketi (Fedora/RHEL/CentOS)
```bash
sudo dnf install whatsapp-desktop-1.0.0-1.fc42.x86_64.rpm
whatsapp-desktop
```

## 🔧 Proje Yapısı

```
whatsapp-desktop/
├── main.js                          # Ana Electron dosyası
├── package.json                     # Proje yapılandırması
├── whatsapp-desktop-unpacked.spec   # RPM spec dosyası
├── .gitignore                       # Git ignore dosyası
├── README.md                        # Bu dosya
├── dist/                           # Build çıktıları
│   ├── WhatsApp Desktop-1.0.0.AppImage
│   ├── linux-unpacked/             # Unpacked dosyalar
│   └── whatsapp-desktop-*.rpm      # RPM paketleri
└── node_modules/                   # NPM bağımlılıkları
```

## ⚙️ Yapılandırma

### Ana Uygulama Ayarları (main.js)
- **Pencere Boyutu**: 1200x800 piksel
- **Oturum Kalıcılığı**: `partition: 'persist:whatsapp'`
- **User Agent**: Chrome benzeri user agent
- **Menü**: Gizli (isteğe bağlı)

### RPM Paketi Ayarları (whatsapp-desktop-unpacked.spec)
- **Paket Adı**: whatsapp-desktop
- **Sürüm**: 1.0.0
- **Kurulum Dizini**: `/opt/whatsapp-desktop/`
- **Komut**: `/usr/bin/whatsapp-desktop`

## 🐛 Sorun Giderme

### Uygulama Başlamıyor
1. Node.js ve npm'in doğru kurulu olduğundan emin olun
2. Bağımlılıkları yeniden yükleyin: `npm install`
3. Geliştirme modunda çalıştırın: `npm start`

### RPM Paketi Çalışmıyor
1. `rpm-build` paketinin kurulu olduğundan emin olun
2. `fuse` ve `fuse-libs` paketlerinin kurulu olduğundan emin olun
3. Spec dosyasının doğru olduğundan emin olun

### AppImage Çalışmıyor
1. Dosyanın çalıştırılabilir olduğundan emin olun: `chmod +x`
2. FUSE'nin kurulu olduğundan emin olun
3. Orijinal AppImage'ı test edin

## 🔄 Güncelleme

### Geliştirme Sürümü
```bash
git pull
npm install
npm start
```

### RPM Paketi Güncelleme
```bash
# Yeni sürümü oluşturun
npm run build
tar -czf whatsapp-desktop-1.0.1.tar.gz -C dist linux-unpacked
cp whatsapp-desktop-1.0.1.tar.gz ~/rpmbuild/SOURCES/
rpmbuild -ba whatsapp-desktop-unpacked.spec
```

## 📝 Geliştirme

### Yeni Özellik Ekleme
1. `main.js` dosyasını düzenleyin
2. Değişiklikleri test edin: `npm start`
3. Yeni paket oluşturun: `npm run build`

### RPM Spec Dosyasını Düzenleme
1. `whatsapp-desktop-unpacked.spec` dosyasını düzenleyin
2. RPM paketini yeniden oluşturun
3. Test edin

## 🤝 Katkıda Bulunma

1. Fork yapın
2. Feature branch oluşturun (`git checkout -b feature/amazing-feature`)
3. Commit yapın (`git commit -m 'Add amazing feature'`)
4. Push yapın (`git push origin feature/amazing-feature`)
5. Pull Request oluşturun

## 📄 Lisans

Bu proje MIT lisansı altında lisanslanmıştır. Detaylar için `LICENSE` dosyasına bakın.

## 👨‍💻 Geliştirici

**İsmet Kabatepe**
- GitHub: [@ismetkabatepe](https://github.com/ismetkabatepe)
- Email: ismet@example.com

## 🙏 Teşekkürler

- [Electron](https://electronjs.org/) - Masaüstü uygulama çerçevesi
- [WhatsApp Web](https://web.whatsapp.com/) - Web uygulaması
- [Electron Builder](https://www.electron.build/) - Paketleme aracı

## 📞 Destek

Sorunlarınız için:
1. GitHub Issues bölümünü kullanın
2. Detaylı hata mesajları ekleyin
3. İşletim sistemi ve sürüm bilgilerini belirtin

---

**Not**: Bu uygulama WhatsApp'ın resmi bir ürünü değildir. WhatsApp'ın hizmet şartlarına uygun olarak kullanın.
