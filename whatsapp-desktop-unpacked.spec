Name:           whatsapp-desktop
Version:        1.0.0
Release:        1%{?dist}
Summary:        WhatsApp Web için masaüstü uygulaması

License:        MIT
URL:            https://github.com/ismetkabatepe/whatsapp-desktop
Source0:        %{name}-%{version}.tar.gz

BuildArch:      x86_64

Requires:       gtk3 libnotify nss libXScrnSaver libXtst xdg-utils at-spi2-core libuuid

%description
WhatsApp Web'i Electron ile masaüstü uygulamasına dönüştüren basit bir uygulama.
Oturum kalıcılığı, dış link desteği ve platformlar arası çalışma özelliklerine sahiptir.

%prep
# Tar.gz dosyasını aç
tar -xzf %{SOURCE0}

%build
# Build gerekli değil

%install
mkdir -p %{buildroot}/opt/whatsapp-desktop
mkdir -p %{buildroot}/usr/bin
mkdir -p %{buildroot}/usr/share/applications

# Unpacked dosyaları kopyala
cp -r linux-unpacked/* %{buildroot}/opt/whatsapp-desktop/

# Executable dosyasını çalıştırılabilir yap
chmod +x %{buildroot}/opt/whatsapp-desktop/whatsapp-desktop

# Symlink oluştur
ln -sf /opt/whatsapp-desktop/whatsapp-desktop %{buildroot}/usr/bin/whatsapp-desktop

# Desktop dosyası oluştur
cat > %{buildroot}/usr/share/applications/whatsapp-desktop.desktop << EOF
[Desktop Entry]
Name=WhatsApp Desktop
Comment=WhatsApp Web için masaüstü uygulaması
Exec=/opt/whatsapp-desktop/whatsapp-desktop
Icon=whatsapp-desktop
Terminal=false
Type=Application
Categories=Network;InstantMessaging;
StartupWMClass=whatsapp-desktop
EOF

%files
/opt/whatsapp-desktop/
/usr/bin/whatsapp-desktop
/usr/share/applications/whatsapp-desktop.desktop

%changelog
* Fri Sep 05 2025 İsmet Kabatepe <ismet@example.com> - 1.0.0-1
- İlk sürüm
- WhatsApp Web için Electron tabanlı masaüstü uygulaması
