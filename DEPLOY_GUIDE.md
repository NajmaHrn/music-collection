# 🖤 Deploy Website Musik Kamu ke GitHub Pages

---

## 📍 OPSI 1: GITHUB PAGES (RECOMMENDED - GRATIS & MUDAH)

GitHub Pages = hosting gratis langsung dari GitHub repo!

### Step 1: Buat Repository Baru di GitHub

1. Buka https://github.com/new
2. Isi:
   - **Repository name**: `music-collection` (atau nama lain)
   - **Description**: "My music collection - songs that changed me"
   - **Public** (PENTING!)
3. Click **Create repository**

---

### Step 2: Upload File Lokal ke GitHub

**Cara A: Drag-drop (Paling Mudah)**
1. Di GitHub, di halaman repo yang baru dibuat, click **"uploading an existing file"**
2. Drag-drop file `index.html` ke box
3. Write commit message: `Initial commit: music collection website`
4. Click **Commit changes**

**Cara B: Via Terminal (Jika mau lebih proper)**

```bash
cd D:\music-collection-folder  (folder dimana index.html berada)
git init
git add index.html
git commit -m "Initial commit: music collection website"
git branch -M main
git remote add origin https://github.com/USERNAME/music-collection.git
git push -u origin main
```

(Ganti USERNAME dengan GitHub username kamu)

---

### Step 3: Enable GitHub Pages

1. Di GitHub repo, click **Settings** (tab atas)
2. Di sidebar kiri, click **Pages** (under "Code and automation")
3. Pada **Source**, pilih:
   - **Branch**: `main`
   - **Folder**: `/ (root)`
4. Click **Save**

GitHub akan kasih URL-nya, contoh: `https://username.github.io/music-collection`

**Tunggu 1-2 menit**, terus buka URL tersebut! ✨

---

## 📍 OPSI 2: VERCEL (ALTERNATIVE - EVEN EASIER)

Vercel = auto-deploy dari GitHub, dengan custom domain support!

### Step 1: Push ke GitHub dulu (sama seperti di atas)

---

### Step 2: Connect ke Vercel

1. Buka https://vercel.com
2. Click **Sign up with GitHub**
3. Authorize Vercel
4. Click **Add New** → **Project**
5. Select repo `music-collection`
6. Click **Import**
7. Click **Deploy**

Vercel akan kasih URL: `https://music-collection-USERNAME.vercel.app`

**Bonus**: Bisa pakai custom domain jika ada!

---

## ✅ CHECKLIST SEBELUM DEPLOY:

- [ ] File `index.html` ada di laptop
- [ ] Buka `index.html` di browser lokal, lihat website tampil dengan benar
- [ ] GitHub repo sudah dibuat & public
- [ ] File sudah di-push ke GitHub
- [ ] GitHub Pages / Vercel sudah dikonfigurasi
- [ ] URL website bisa diakses dari browser

---

## 🎨 CUSTOMIZE WEBSITE (OPTIONAL):

Kalau mau edit:
1. Edit file `index.html` di VS Code
2. Save
3. Upload ke GitHub (atau git push)
4. GitHub Pages/Vercel auto-update!

---

## 📝 STRUKTUR FILE YANG DIBUTUHKAN:

```
music-collection/ (folder repo)
├── index.html        (file website kamu)
└── README.md         (optional, deskripsi repo)
```

Itu aja! Semua CSS dan JavaScript sudah di-embed dalam `index.html`.

---

## 🚀 SELESAI!

Website kamu udah live! Share URL-nya ke guru dan teman-teman! 🖤

---

## 🆘 TROUBLESHOOTING:

**Q: URL GitHub Pages menunjukkan 404**
A: Pastikan file bernama `index.html` (bukan `Index.html` atau nama lain)

**Q: Website tampil tapi layout berantakan**
A: Browser cache, coba refresh dengan Ctrl+Shift+R (hard refresh)

**Q: Mau custom domain?**
A: Di GitHub Pages Settings, add domain (butuh beli domain dulu)
   Di Vercel, lebih mudah - langsung bisa add domain gratis!

---

Itu dia! Website musikmu siap dipublikasikan! 🖤✨
