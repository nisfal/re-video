# Tisu Kembalian Barber Shop — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use `superpowers:subagent-driven-development` or `superpowers:executing-plans` to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Membangun aplikasi web 3D single-file (`tisu-kembalian-barbershop/index.html`) berdurasi 58 detik dalam format vertikal **9:16** bergaya **2.5D Hybrid Stickman** dalam dunia 3D *painterly* (Three.js `r186`) yang menceritakan plot twist anak penjual tisu Rp 5.000 di barber shop, lengkap dengan audio narasi `edge-tts`, Web Audio SFX, kompatibilitas penuh dengan `export_mp4.py`, verifikasi Playwright, serta paket metadata SEO.

**Architecture:** Aplikasi dibangun sebagai satu file HTML mandiri (`tisu-kembalian-barbershop/index.html`) dengan ES Modules (`three@0.186.0`) yang memuat tiga *stage group* 3D *painterly* (`stageInterior`, `stageExterior`, `stageTwistCutaway`), tiga karakter 2D Stickman beresolusi tinggi (`barber`, `client`, `kid`) dengan `customDepthMaterial` untuk bayangan siluet akurat, serta mesin timeline murni deterministik `renderAtTime(t)` yang menggerakkan kamera, ekspresi, properti, pencahayaan, dan subtitle secara sinkron. Audio narasi dihasilkan melalui `edge-tts` (`audio/ardi/` & `audio/gadis/`) yang dipetakan oleh `VOICEOVER_CUES` agar bisa langsung dirender ke MP4 Full HD 1080×1920 via `export_mp4.py`.

**Architecture Diagram:**

```mermaid
graph TD
    subgraph "tisu-kembalian-barbershop/index.html"
        A["THREE.Timer + Playback Controller"] --> B["renderAtTime(t) [Deterministic Engine]"]
        B --> C["Camera Director (15 Shots, Easing, Shake)"]
        B --> D["3D Painterly Stages (Interior / Exterior / 3D Cutaway)"]
        B --> E["2.5D Stickman System (512x768 Canvas, 14fps Stepped, Silhouette Shadow)"]
        B --> F["Subtitle & HUD Overlay (9:16 Safe Zone)"]
        B --> G["Audio Engine (VOICEOVER_CUES + Web Audio SFX)"]
    end
    H["export_mp4.py / Playwright"] -->|"window.__director.seek(t)"| B
    I["edge-tts Generator"] -->|"audio/ardi/*.mp3 & audio/gadis/*.mp3"| G
```

**Tech Stack:** HTML5 / CSS3 / ES Modules, Three.js `r186` (`https://cdn.jsdelivr.net/npm/three@0.186.0/build/three.module.js`), Web Audio API, Python 3 (`edge-tts`, Playwright) untuk audio & verifikasi headless.

**Spec:** User prompt + [`AGENTS.md`](file:///c:/Users/asset/OneDrive/Documents/workspace/re-video/AGENTS.md) + [`export_mp4.py`](file:///c:/Users/asset/OneDrive/Documents/workspace/re-video/export_mp4.py)

---

## Global Constraints

- **Three.js Version:** `three@0.186.0` via CDN import map resmi (`three` dan `three/addons/`).
- **No Deprecated APIs:** Wajib `THREE.Timer` (bukan `THREE.Clock`), `THREE.PCFShadowMap` + `shadow.radius` (bukan `PCFSoftShadowMap`), `THREE.SRGBColorSpace` untuk semua `CanvasTexture` warna/emissive, `THREE.ACESFilmicToneMapping`.
- **Physical Lighting:** `PointLight` dan `SpotLight` memakai intensitas candela realistis (`60–350` cd, `decay = 2`). Tidak boleh menambah/menghapus lampu saat runtime; hanya ubah `intensity`/`color`.
- **2.5D Stickman Standard:** `CanvasTexture` minimal `512×768`, pivot tepat di telapak kaki (`geometry.translate(0, height / 2, 0)`), `alphaTest: 0.5`, `transparent: false`, `customDepthMaterial` tersinkronisasi untuk bayangan siluet tajam, *Y-axis cylindrical billboarding*, dan animasi *stepped* `14 FPS`.
- **Deterministic Timeline:** Seluruh posisi, rotasi, ekspresi, visibilitas stage, cahaya, dan subtitle wajib fungsi murni dari `t` (`0 <= t <= 58.0`). Ekspos `window.__director = { seek, pause, play, getDuration }`.
- **Frame 0 Poster Rule:** Detik `t = 0.0` wajib langsung terkomposisi penuh sebagai poster/thumbnail (bukan layar hitam).
- **9:16 Safe Zone:** Subjek utama & kepala karakter berada di zona `25%–75%` tinggi viewport; subtitle di `14%–18%` dari bawah viewport (di atas HUD player).
- **Export Compatibility:** Definisikan `const VOICEOVER_CUES = [ { id: '...', t: ... }, ... ];` sesuai regex `export_mp4.py`.

## Review Focus

1. **Bayangan karakter berbentuk kotak persegi:** Jika `customDepthMaterial.map` lupa diperbarui saat ekspresi/pose stickman berganti, bayangan akan tidak sinkron atau persegi — diuji di Task 2 & diverifikasi visual pada Task 5.
2. **State bocor saat scrubbing mundur (`seek(45)` → `seek(2)`):** Jika ada variabel akumulatif (`+= dt`) atau `stage.visible` tidak di-reset di awal `renderAtTime(t)`, objek dari babak lain akan tertinggal — diuji dengan uji scrubbing bolak-balik di Task 5.
3. **Framing 9:16 terpotong atau tertutup subtitle:** Kamera terlalu dekat/rendah dapat membuat kepala karakter atau teks cutaway 3D tertimpa subtitle bawah — diverifikasi pada 5 screenshot babak di Task 5.
4. **Kegelapan atau wash-out karena lupa `SRGBColorSpace` / intensitas candela terlalu kecil:** `PointLight` dengan intensitas `1.5` akan tampak gelap total di r186 — dipastikan dengan range `60–350` cd dan diverifikasi kecerahan pixel kanvas di Task 5.
5. **Audio autoplay policy & format `VOICEOVER_CUES` tidak terbaca `export_mp4.py`:** Web Audio context yang gagal resume tanpa interaksi user tidak boleh melempar `console.error`, dan `VOICEOVER_CUES` harus cocok dengan parser regex di `export_mp4.py` — diverifikasi di Task 4 & Task 5.

---

## Storyboard & Shot List (58.0 Detik · 5 Babak · 15 Shot)

| # | Timestamp | Babak | Set 3D | Aksi & Ekspresi Stickman | Gerakan Kamera & FOV (Shot Director) | Skema Cahaya | Subtitle (1–3 kata/beat) |
|---|---|---|---|---|---|---|---|
| 1 | `0.0–2.8s` | **Hook** | `stageInterior` | **Frame 0 Poster:** Barber (`smirk`) mengacungkan uang Rp 20.000 di depan Kid (`innocent`) yang memegang kotak tisu; Client (`neutral`) duduk di latar. | Medium Two-Shot · Eye-level · FOV `46°` · Slow Dolly-In (halus, berhenti sebelum uang memenuhi 40% frame). | Warm golden key dari jendela + god ray + lampu cermin warm. | `ANAK INI` / `DIANGGAP BODOH` / `TIAP MINGGU...` |
| 2 | `2.8–5.5s` | **Hook** | `stageInterior` | Cut cepat: Barber menyeringai (`smirk`), lalu Kid berkedip polos (`innocent`) sambil memeluk tisu. | Close-Up · Slight low-angle · FOV `40°` · Static hold 0.6s → snap cut ke Kid. | Rim light hangat di kepala karakter. | `PADAHAL DIA` / `YANG PALING` / `JENIUS!` |
| 3 | `5.5–9.0s` | **Setup** | `stageInterior` | Establishing barber shop: Barber memotong rambut Client (gunting bergerak 14fps); pintu terbuka & Kid masuk membawa keranjang tisu. | Wide Establishing · Eye-level · FOV `54°` · Gentle Crane-Down dari barber pole jendela ke kursi cukur. | Warm interior + sinar matahari sore dari kaca depan. | `DI BARBER SHOP,` / `ANAK KECIL` / `JUAL TISU 5 RIBU.` |
| 4 | `9.0–13.0s` | **Setup** | `stageInterior` | Over-the-shoulder Client: Barber berhenti mencukur, menyodorkan uang hijau Rp 20.000 ke Kid sambil menantang (`smirk`). | OTS Medium · Eye-level · FOV `48°` · Smooth Dolly-In ke lembaran Rp 20.000. | Highlight lampu cermin jatuh tepat ke uang 20rb. | `TUKANG CUKUR` / `KASIH 20 RIBU.` / `"KEMBALIANNYA BERAPA?"` |
| 5 | `13.0–17.0s` | **Setup** | `stageInterior` | Kid menatap uang polos (`innocent`), lalu menyodorkan 1 bungkus tisu + 1 lembar uang ungu Rp 10.000. | Medium Close-Up · Slight high-angle (POV dewasa) · FOV `42°` · Static hold saat tangan menyodorkan 10rb. | Fill sejuk kontras dengan key hangat. | `SI ANAK JAWAB:` / `"SEPULUH RIBU,` / `OM!"` |
| 6 | `17.0–21.0s` | **Setup** | `stageInterior` | Barber tertawa terbahak (`laugh`, squash-stretch cepat), menyambar tisu & uang Rp 10.000. Kid berbalik pergi santai. | Medium Shot · Eye-level · FOV `48°` · Slight handheld bounce mengikuti tawa Barber. | Warm key stabil, partikel debu melayang. | `TUKANG CUKUR` / `NGAKAK PUAS` / `AMBIL 10 RIBU.` |
| 7 | `21.0–25.5s` | **Klimaks** | `stageInterior` | Client di kursi cukur menatap Barber lewat cermin dengan ekspresi heran (`confused`), bahu terangkat bertanya. | Close-Up · Eye-level · FOV `40°` · Slow Dolly-In ke ekspresi Client. | Kontras shadow diperdalam sedikit (slate blue fill). | `KLIEN HERAN:` / `"KOK GAK DIKASIH` / `TAHU YANG BENAR?"` |
| 8 | `25.5–30.0s` | **Klimaks** | `stageInterior` | Barber tertawa sombong (`laugh` → `smirk`), menunjuk arah pintu; siluet kalender mingguan memantul di dinding belakang. | Medium Close-Up · Slight low-angle (arogan) · FOV `42°` · Push-In tegas + micro impact shake di puncak tawa. | Key kontras tinggi + rim amber tajam. | `"ANAK ITU BODOH!` / `TIAP MINGGU DATANG,` / `BELUM BISA NGITUNG!"` |
| 9 | `30.0–33.5s` | **Klimaks** | `stageExterior` | Whip-cut ke trotoar depan barber shop (golden hour). Client (berjaket kasual, rambut rapi) keluar pintu dan melihat Kid duduk menghitung uang. | Wide Exterior · Eye-level · FOV `52°` · Truck-Right mengikuti langkah Client menuju bangku Kid. | Golden hour orange key + cool violet shadow + lampu barber pole. | `SELESAI CUKUR,` / `KLIEN MENYAMPERI` / `SI ANAK.` |
| 10 | `33.5–37.5s` | **Twist** | `stageExterior` | Client membungkuk ke Kid (`confused`); Kid mendongak datar (`deadpan`) sambil memegang lembaran uang. | Medium Two-Shot · Eye-level Kid · FOV `46°` · Slow Dolly-In merapatkan keduanya. | Golden backlight menciptakan siluet hangat. | `"DEK, HITUNGAN` / `MUDAH GITU` / `KOK SALAH TERUS?"` |
| 11 | `37.5–41.5s` | **Twist** | `stageExterior` | Close-up Kid: **held beat** 0.5 detik diam (`deadpan`), lalu mata menyipit & bibir menyeringai tajam (`smirk`!). | Tight Close-Up · Eye-level · FOV `38°` · Static hold 0.5s → snappy micro push-in saat `smirk`. | Rim emas dramatis menyala di sisi wajah Kid. | `"AKU TAHU` / `JAWABAN BENARNYA,` / `OM..."` |
| 12 | `41.5–47.5s` | **Twist (Cutaway)** | `stageTwistCutaway` | **3D Cutaway / Visualisasi Aliran Uang:** Penampang meja/ruang gelap dengan label 3D emissive: `Rp 20.000` masuk → keluar `Tisu (5rb)` + `Kembalian (10rb)` → sisa **`+Rp 5.000` emas** jatuh menumpuk jadi menara mingguan (`M1–M8`) di sisi Kid! | Dramatic Crane Pull-Back & Orbit 15° · Elevated 3/4 · FOV `50°` · Smooth arc menyingkap menara uang. | Dark studio slate + cyan/gold emissive spotlight (`180–260` cd) + partikel kilau emas. | `20 RIBU - 10 RIBU` / `= 10 RIBU MASUK!` / `UNTUNG EKSTRA 5 RIBU!` |
| 13 | `47.5–52.0s` | **Twist (Cutaway)** | `stageTwistCutaway` | Sisi kanan cutaway menyala merah redup: skenario `"JAWAB BENAR: 15 RIBU"` — tumpukan bonus `+5 RIBU` langsung runtuh/menghilang, menyisakan hanya 1 lembar tipis. | Medium 3/4 Cutaway · FOV `44°` · Quick Dolly-In + camera shake lembut saat menara bonus lenyap. | Crimson warning accent (`200` cd) kontras dengan gold di kiri. | `"KALAU AKU` / `JAWAB 15 RIBU,` / `UNTUNG 5 RIBU HILANG!"` |
| 14 | `52.0–55.5s` | **Payoff** | `stageExterior` | Kembali ke trotoar: Client melongo kaku (`shock`, rahang jatuh) menoleh ke jendela barber shop tempat Barber masih cengengesan di dalam. | Medium Shot · Eye-level · FOV `46°` · Slight Pull-Back memperlihatkan kontras Client vs Barber di jendela. | Golden sunset hangat + lampu interior barber shop menyala. | `KLIEN TERDIAM.` / `SIAPA YANG` / `SEBENARNYA BODOH?` |
| 15 | `55.5–58.0s` | **Payoff** | `stageExterior` | Kid memasukkan uang ke saku, menyeringai (`smirk`), lalu berjalan santai menjauh ke cahaya sore. Hold akhir bersih. | Medium-Wide · Low-angle heroik ringan · FOV `46°` · Slow Tilt-Up ringan & settle di `57.2s`. | Warm sunset rim + bokeh/dust particles. | `DIAM-DIAM CUAN` / `TIAP MINGGU.` |

---

## File Structure

- Create: `tisu-kembalian-barbershop/index.html` — Aplikasi Three.js `r186` single-file lengkap (HTML/CSS 9:16, procedural painterly textures, 3D stages + cutaway, 2.5D stickman sprites + expressions, deterministic timeline `renderAtTime(t)`, Web Audio SFX, voiceover player, HUD).
- Create: `tisu-kembalian-barbershop/audio/ardi/*.mp3` dan `tisu-kembalian-barbershop/audio/gadis/*.mp3` — Klip voiceover Bahasa Indonesia via `edge-tts` sesuai `VOICEOVER_CUES`.
- Modify: `README.md` — Menambahkan entri `tisu-kembalian-barbershop` ke tabel daftar video dan contoh perintah `export_mp4.py`.

---

## Tasks

### Task 1: Scaffold `index.html`, Viewport 9:16, Three.js r186 Core & Painterly Texture Generator

**Files:**
- Create: `tisu-kembalian-barbershop/index.html`

**Interfaces:**
- Produces:
  - DOM layout 9:16 (`#stage-wrap`, `#gl-canvas`, `#subtitle-box`, `#hud-bar`, tombol Play/Pause, Replay, Mute, Voice toggle `ardi|gadis|off`, Scrubber).
  - Three.js `r186` core: `scene`, `camera`, `renderer` (`PCFShadowMap`, `ACESFilmicToneMapping`), `timer` (`THREE.Timer`).
  - Painterly texture generators (`colorSpace = THREE.SRGBColorSpace`):
    - `makeCheckerTileTex()` (lantai barber shop hitam-putih *painterly*)
    - `makeWallPanelTex(topHex, bottomHex)` (dinding wainscotting kayu + cat sage)
    - `makeWoodTex(baseHex)` (meja, bingkai cermin, bangku trotoar)
    - `makeAsphaltTex()` & `makeBrickFacadeTex()` (trotoar & fasad luar)
    - `makeBarberPoleTex()` (strip merah-putih-biru diagonal untuk silinder berputar)
    - `makeMoneyTex(nominal, bgHex)` (`"20.000"` hijau, `"10.000"` ungu, `"5.000"` emas)
    - `makeCutawayBoardTex(title, lines, accentHex)` (papan diagram *emissive* untuk 3D cutaway)
    - `makeGodRayTex()` & `makeDustTex()` (volumetric shaft & partikel lembut)

- [ ] **Step 1: Buat struktur HTML, CSS 9:16 safe-zone, dan import map `three@0.186.0`**
  Pastikan `#stage-wrap` terkunci pada `aspect-ratio: 9 / 16; height: min(94vh, 960px);` (serta full-bleed di mobile) dan `#subtitle-box` berada pada `bottom: 15%` dengan font tebal ber-outline hitam berlapis dan animasi pop-scale.

- [ ] **Step 2: Inisialisasi renderer, kamera, lights pool statis, dan fungsi generator tekstur *painterly***
  Setup `DirectionalLight` (shadow map `2048×2048`, `shadow.radius = 2.5`, `normalBias = 0.02`, `bias = -0.0001`), `HemisphereLight`, serta 3 `PointLight` ber-intensitas candela (`60–350` cd) yang tidak pernah ditambah/dihapus saat runtime.

- [ ] **Step 3: Verifikasi syntax & load awal**
  Jalankan server lokal singkat atau buka via Playwright untuk memastikan halaman terbuka tanpa error sintaks JS.

---

### Task 2: Sistem Karakter 2.5D Stickman (`barber`, `client`, `kid`) & Properti Tangan 3D

**Files:**
- Modify: `tisu-kembalian-barbershop/index.html`

**Interfaces:**
- Consumes: `THREE`, `scene`, `makeMoneyTex` dari Task 1.
- Produces:
  - `createStickman(config)` → `{ group, mesh, handSocket, setPose(expr, pose, steppedT), faceCamera(camPos) }`
  - Instance: `barber`, `client` (mode `cape` saat di dalam & `jacket` saat di luar), `kid` (`height: 1.32`).
  - Properti 3D: `scissorsProp`, `bill20kProp`, `bill10kProp`, `tissuePackProp`, `tissueBasketProp`.

- [ ] **Step 1: Implementasi renderer kanvas karakter `512×768` (`SRGBColorSpace`)**
  Gambar kepala bulat putih `#f8f9fa` + outline hitam tebal, tubuh kapsul berwarna peran (Barber: biru tua + apron garis; Client: jubah cukur krem / jaket hijau zaitun; Kid: kuning mustard + topi baseball), lengan & kaki kurva bezier hitam (`lineCap = 'round'`), serta aksesori identitas.

- [ ] **Step 2: Implementasi state ekspresi instan & cache tekstur**
  Sediakan cache `CanvasTexture` per kombinasi `(role, outfit, expr, poseFrame)` untuk ekspresi `neutral`, `innocent`, `smirk`, `laugh`, `confused`, `deadpan`, `shock` sehingga tidak ada redraw per frame yang membebani CPU.

- [ ] **Step 3: Setup geometri pivot kaki, `customDepthMaterial` siluet, billboarding Y-axis, & animasi 14 FPS**
  Gunakan `PlaneGeometry` dengan `geometry.translate(0, height / 2, 0)`, `alphaTest: 0.5`, `transparent: false`, `side: THREE.DoubleSide`. Sinkronkan `mesh.customDepthMaterial.map = tex` setiap kali tekstur berubah agar bayangan di lantai tetap berbentuk siluet stickman. Terapkan kuantisasi `steppedT = Math.floor(t * 14) / 14` untuk *squash-and-stretch*, *waddle/hop*, dan *handSocket*.

---

### Task 3: Membangun 3 Stage 3D Painterly (`stageInterior`, `stageExterior`, `stageTwistCutaway`)

**Files:**
- Modify: `tisu-kembalian-barbershop/index.html`

**Interfaces:**
- Consumes: Semua generator tekstur *painterly* dari Task 1.
- Produces:
  - `stageInterior` (`THREE.Group`): lantai ubin kotak-kotak, dinding wainscotting, cermin bingkai kayu + 4 lampu bohlam *emissive*, kursi cukur merah marun hidrolik, meja konter & botol tonik, pintu kaca + lonceng kuningan, barber pole terlihat di luar jendela, volumetric god ray + partikel debu.
  - `stageExterior` (`THREE.Group`): fasad toko barber shop dengan awning bergaris merah-putih, jendela tembus pandang (memperlihatkan siluet Barber di dalam untuk Shot 14), barber pole berputar 3D, trotoar + bangku kayu tempat Kid duduk, aspal & lampu jalan *golden hour*.
  - `stageTwistCutaway` (`THREE.Group`): panggung penampang 3D melintang gelap dramatis berisi papan diagram *emissive* (`20rb - 10rb = 10rb`), jalur aliran 3D lembaran uang & tisu yang teranimasi deterministik terhadap `t`, **menara tumpukan uang emas `+Rp 5.000` (8 tingkat mingguan)** di sisi kiri, serta **skenario "Jawab Benar 15rb"** di sisi kanan yang runtuh saat `t >= 48.0s`.

- [ ] **Step 1: Bangun `stageInterior` (Barber Shop Klasik)**
  Susun semua mesh dengan `castShadow = true` / `receiveShadow = true`, pastikan proporsi ruangan nyaman untuk framing vertikal 9:16 tanpa objek depan menghalangi wajah karakter.

- [ ] **Step 2: Bangun `stageExterior` (Trotoar Golden Hour)**
  Susun fasad barber shop, barber pole yang rotasi Y-nya deterministik (`t * 2.4`), bangku trotoar, dan jendela depan agar Shot 14 bisa menampakkan Barber di dalam secara kontras.

- [ ] **Step 3: Bangun `stageTwistCutaway` (3D Cutaway Mekanisme Plot Twist)**
  Buat objek lembaran uang 3D yang bergerak di sepanjang kurva deterministik (`lerp`), 8 balok/tumpukan uang emas `+5.000` yang muncul berurutan (`Minggu 1..8`), serta grup sisi kanan (`wrongPathGroup`) yang tumbang/meredup pada Shot 13.

---

### Task 4: Mesin Timeline Deterministik (`renderAtTime(t)`), Subtitle, Web Audio SFX & Voiceover `edge-tts`

**Files:**
- Modify: `tisu-kembalian-barbershop/index.html`
- Create: `tisu-kembalian-barbershop/audio/ardi/*.mp3`
- Create: `tisu-kembalian-barbershop/audio/gadis/*.mp3`

**Interfaces:**
- Consumes: `stageInterior`, `stageExterior`, `stageTwistCutaway`, `barber`, `client`, `kid`, props, lights, `camera`.
- Produces:
  - `const DURATION = 58.0;`
  - `const VOICEOVER_CUES = [ ... ];` (15 cue sesuai Shot 1–15, cocok dengan regex `export_mp4.py`).
  - `const SUBTITLES = [ ... ];` (beat 1–3 kata dengan highlight warna kuning `#ffd60a` / merah `#ff4d4f`).
  - `renderAtTime(t)` (100% deterministik, reset visibilitas semua stage/prop di setiap panggilan).
  - `window.__director = { seek, pause, play, getDuration }`.
  - Synthesizer Web Audio API ringan: `whoosh` (transisi cut), `bell` (lonceng pintu barber shop), `chime` (uang/tumpukan +5rb), `laughPop`, `bassDrop` (plot twist Shot 11–12), `thud` (menara bonus lenyap Shot 13).

- [ ] **Step 1: Implementasi `renderAtTime(t)` untuk seluruh 15 shot (0.0–58.0s)**
  Terapkan fungsi easing (`easeInOutCubic`, `easeOutQuart`, `easeOutBack`), handheld micro-bobbing (`sin(t * 1.7)`, `cos(t * 2.3)`), impact shake teredam, FOV dinamis + `camera.updateProjectionMatrix()`, serta pembaruan subtitle & HUD.

- [ ] **Step 2: Implementasi Web Audio SFX + Voiceover Player + `window.__director`**
  Pastikan tidak ada `console.error` ketika browser memblokir autoplay sebelum user klik Play; bungkus `audioCtx.resume()` dan `audio.play()` dalam `try/catch` / `.catch(() => {})`.

- [ ] **Step 3: Generate klip audio narasi `edge-tts` (`ardi` dan `gadis`)**
  Jalankan skrip Python satu kali (di folder scratch) memakai `edge-tts` (`id-ID-ArdiNeural` dan `id-ID-GadisNeural`) untuk menghasilkan seluruh file MP3 di `tisu-kembalian-barbershop/audio/ardi/` dan `tisu-kembalian-barbershop/audio/gadis/`, lalu cocokkan durasi tiap klip dengan `VOICEOVER_CUES` agar tidak ada narasi yang tumpang tindih.

---

### Task 5: Verifikasi Headless Playwright (`webapp-testing`), Update `README.md` & Paket Metadata SEO

**Files:**
- Modify: `README.md`

**Interfaces:**
- Consumes: `tisu-kembalian-barbershop/index.html`, `window.__director`.
- Produces: Bukti verifikasi 0 `console.error`, 5 screenshot babak (Hook, Setup, Klimaks, Twist/Cutaway, Payoff), uji scrubbing bolak-balik, entri `README.md`, serta paket Metadata SEO siap upload (`Titles`, `Description`, `Hashtags`, `Pinned Comment`).

- [ ] **Step 1: Jalankan uji Playwright headless pada `tisu-kembalian-barbershop/index.html`**
  Buka lewat server lokal `127.0.0.1`, kumpulkan `console` error & `pageerror`, panggil `window.__director.seek(t)` pada:
  - `t = 0.0` (Frame 0 poster check)
  - `t = 11.0` (Setup: uang 20rb ditawarkan)
  - `t = 27.5` (Klimaks: tukang cukur tertawa sombong)
  - `t = 45.0` (Twist: 3D Cutaway menara +5rb)
  - `t = 54.0` (Payoff: klien melongo di depan jendela)
  - `t = 2.0` (Scrubbing mundur untuk memastikan zero state leak)
  Simpan screenshot ke direktori scratch dan inspeksi visual setiap gambar via `read_file` untuk memastikan: kanvas tidak gelap/kosong, bayangan siluet stickman tajam, subtitle 1–3 kata sinkron dan tidak menimpa wajah, serta 3D cutaway terbaca jelas.

- [ ] **Step 2: Verifikasi parser `export_mp4.py` pada `tisu-kembalian-barbershop/index.html`**
  Jalankan cek singkat Python bahwa `parse_voiceover_cues` di `export_mp4.py` membaca seluruh `VOICEOVER_CUES` dan seluruh file MP3 di `audio/ardi/` & `audio/gadis/` tersedia.

- [ ] **Step 3: Perbarui `README.md` dan siapkan Paket Metadata SEO**
  Tambahkan baris baru di tabel `README.md` untuk `tisu-kembalian-barbershop/`, lalu tampilkan ringkasan Storyboard + Paket Metadata SEO (`Titles`, `Description`, `Hashtags` 2 versi, `Pinned Comment`) pada laporan akhir.
