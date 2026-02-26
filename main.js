// main.js

// Gerekli modülleri import ediyoruz.
const { app, BrowserWindow, shell } = require('electron');
const path = require('path');

// Ana pencereyi tutacak bir değişken tanımlıyoruz.
let mainWindow;

function createWindow() {
  // Yeni bir tarayıcı penceresi oluşturuyoruz.
  mainWindow = new BrowserWindow({
    width: 1200,
    height: 800,
    icon: path.join(__dirname, 'icon.png'), // Opsiyonel: Uygulama ikonu
    webPreferences: {
      // Oturumun (session) kalıcı olmasını sağlayarak her açılışta QR kod okutmayı engeller.
      partition: 'persist:whatsapp' 
    }
  });

  // WhatsApp Web'in URL'sini yüklüyoruz.
  mainWindow.loadURL('https://web.whatsapp.com/');

  // Tarayıcının User Agent'ını değiştirerek Electron'un engellenmesini önleyebiliriz.
  mainWindow.webContents.setUserAgent('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/108.0.0.0 Safari/537.36');

  // Menü çubuğunu kaldırıyoruz (isteğe bağlı).
  mainWindow.setMenu(null);

  // Dış linklerin (sohbetteki linkler) varsayılan tarayıcıda açılmasını sağlıyoruz.
  mainWindow.webContents.on('new-window', function(e, url) {
    e.preventDefault();
    shell.openExternal(url);
  });

  // Pencere kapatıldığında referansı temizliyoruz.
  mainWindow.on('closed', function () {
    mainWindow = null;
  });
}

// Electron hazır olduğunda penceremizi oluşturuyoruz.
app.whenReady().then(createWindow);

// Tüm pencereler kapandığında uygulamadan çık (macOS hariç).
app.on('window-all-closed', function () {
  if (process.platform !== 'darwin') {
    app.quit();
  }
});

// Uygulama aktif olduğunda (macOS'te Dock'tan tıklandığında) pencere oluştur.
app.on('activate', function () {
  if (BrowserWindow.getAllWindows().length === 0) {
    createWindow();
  }
});
