# Benarkah Soda & Mentos Bikin Perut Meledak? — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use `superpowers:subagent-driven-development` or `superpowers:executing-plans` to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Membangun aplikasi web 3D single-file (`soda-mentos-perut-meledak/index.html`) berdurasi **60.0 detik** dalam format vertikal **9:16** bergaya **2.5D Hybrid Stickman** dalam dunia 3D *painterly* (Three.js `r186`) yang merekreasi dan memadatkan video referensi YouTube Shorts [`hW_iZa1wF9c`](https://www.youtube.com/shorts/hW_iZa1wF9c) (*"Benarkah Coca-Cola dan Mentos Bisa Membuat Perut Meledak?"*, FactNest Tv / eksperimen MythBusters), lengkap dengan **3D Cutaway** mekanisme hilangnya gas CO₂, audio narasi `edge-tts`, Web Audio SFX, kompatibilitas penuh `export_mp4.py`, verifikasi Playwright, serta paket metadata SEO.

**Reference Breakdown (`rea-video` / `watch`):**
- **Sumber:** `https://www.youtube.com/shorts/hW_iZa1wF9c` — *FactNest Tv* (`83s`, kredit eksperimen: MythBusters).
- **Struktur Asli:** Hook mitos perut meledak + klip viral pria minum soda usai telan Mentos (`0:00–0:18`) → Setup pembersihan lambung babi, pembuatan asam lambung buatan, pemasangan selang & katup pada kerangka (`0:18–0:37`) → Uji pertama 5 Mentos jatuh lewat magnet tetapi gagal meledak (`0:37–0:46`) → Investigasi: bukan asam lambung melainkan **gas CO₂ kabur saat dituang**; botol disegel langsung ke lambung hingga mengembang seperti balon namun tetap tidak pecah (`0:46–1:10`) → Payoff: udara bertekanan langsung memecahkan lambung (`1:10–1:23`).
- **Adaptasi ke 2.5D Hybrid 60.0 Detik:** Memadatkan bagian pengulangan live-action (`83s → 60.0s`, 5 babak, 16 shot cepat tiap 2.5–6 detik), mengganti footage organ mentah dengan **model lambung anatomis 3D bergaya *painterly* semi-translusen** di dalam rig kerangka lab (aman, bersih, komunikatif), dan menambahkan **3D Cross-Section / Cutaway** khusus untuk memvisualkan lolosnya gelembung CO₂ vs botol tersegel langsung.

**Architecture:** Satu file HTML mandiri (`soda-mentos-perut-meledak/index.html`) dengan ES Modules (`three@0.186.0`) yang memuat tiga *stage group* 3D *painterly* (`stageLab`, `stagePark`, `stageCutaway`), empat karakter 2D Stickman beresolusi tinggi (`scientist`, `chemist`, `engineer`, `viralGuy`) dengan `customDepthMaterial` untuk bayangan siluet akurat, serta mesin timeline murni deterministik `renderAtTime(t)` yang menggerakkan kamera, ekspresi, pembesaran/ledakan model lambung, aliran partikel CO₂, pencahayaan, dan subtitle secara sinkron. Audio narasi dihasilkan melalui `edge-tts` (`audio/ardi/` & `audio/gadis/`) yang dipetakan oleh `VOICEOVER_CUES` agar kompatibel dengan `export_mp4.py`.

**Architecture Diagram:**

```mermaid
graph TD
    subgraph "soda-mentos-perut-meledak/index.html"
        A["THREE.Timer + Playback Controller"] --> B["renderAtTime(t) [Deterministic Engine]"]
        B --> C["Camera Director (16 Shots, Easing, Impact Shake)"]
        B --> D["3D Painterly Stages (Lab / Park / 3D Cutaway)"]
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
- **Deterministic Timeline:** Seluruh posisi, rotasi, skala lambung, partikel gelembung/ledakan, ekspresi, visibilitas stage, cahaya, dan subtitle wajib fungsi murni dari `t` (`0 <= t <= 60.0`). Ekspos `window.__director = { seek, pause, play, getDuration }`.
- **Frame 0 Poster Rule:** Detik `t = 0.0` wajib langsung terkomposisi penuh sebagai poster/thumbnail (bukan layar hitam).
- **9:16 Safe Zone:** Subjek utama & kepala karakter berada di zona `25%–75%` tinggi viewport; subtitle di `14%–18%` dari bawah viewport (di atas HUD player).
- **Export Compatibility:** Definisikan `const VOICEOVER_CUES = [ { id: '...', t: ... }, ... ];` sesuai regex `export_mp4.py`.

## Review Focus

1. **Bayangan karakter berbentuk kotak persegi:** `customDepthMaterial.map` wajib diperbarui setiap ekspresi/pose stickman berganti — diuji di Task 2 & diverifikasi visual di Task 5.
2. **State bocor saat scrubbing mundur (`seek(52)` → `seek(2)`):** Posisi 5 Mentos, skala/pecahnya model lambung, partikel ledakan, dan `stage.visible` wajib di-reset murni dari `t` di setiap panggilan `renderAtTime(t)` — diuji scrubbing bolak-balik di Task 5.
3. **Framing 9:16 terpotong atau tertutup subtitle:** Rig kerangka + tabung Mentos + panel diagram 3D Cutaway harus tetap berada di zona `25%–75%` vertikal agar tidak tertutup subtitle — diverifikasi pada 6 screenshot babak di Task 5.
4. **Kegelapan atau wash-out karena lupa `SRGBColorSpace` / candela kecil:** Semua `PointLight` memakai `60–350` cd (`decay = 2`), tekstur warna memakai `THREE.SRGBColorSpace` — diverifikasi visual di Task 5.
5. **Audio autoplay policy & format `VOICEOVER_CUES`:** Bungkus `audioCtx.resume()` / `audio.play()` dengan `try/catch` / `.catch(() => {})` agar 0 `console.error`, dan pastikan regex `export_mp4.py` membaca seluruh `VOICEOVER_CUES`.

---

## Storyboard & Shot List (60.0 Detik · 5 Babak · 16 Shot)

| # | Timestamp | Babak | Set 3D | Aksi & Ekspresi Stickman | Gerakan Kamera & FOV (Shot Director) | Skema Cahaya | Subtitle (1–3 kata/beat) |
|---|---|---|---|---|---|---|---|
| 1 | `0.0–2.8s` | **Hook** | `stageLab` | **Frame 0 Poster:** Rig kerangka 3D + model lambung mengembang di tengah, tabung bening berisi 5 Mentos tepat di atasnya; Scientist (`smirk`) angkat botol soda merah 2L di kiri, Engineer (`shock`) menunjuk lambung di kanan. | Medium Two-Shot · Eye-level · FOV `46°` · Slow Dolly-In halus, berhenti sebelum tabung memenuhi 45% frame. | Warm tungsten workshop key + cool cyan backlight + god ray jendela. | `SODA + MENTOS` / `BIKIN PERUT` / `MELEDAK?!` |
| 2 | `2.8–5.5s` | **Hook** | `stagePark` | Whip-cut ke halaman rumput: Viral Guy (`panic`) menenggak botol soda usai menelan Mentos, memegangi perut, lalu tumbang tengkurap di rumput. Badge tipis `EDUKASI • JANGAN DITIRU` di pojok atas. | Medium Outdoor · Slight high-angle · FOV `48°` · Quick Push-In → impact shake ringan saat jatuh. | Daylight terang + rim shadow kontras. | `MITOS VIRAL:` / `LAMBUNG ROBEK` / `MASUK UGD!` |
| 3 | `5.5–9.5s` | **Setup** | `stageLab` | Wide establishing lab eksperimen: Scientist (jas lab + kacamata, `neutral`), Chemist (jaket mustard + sarung tangan karet, `neutral`), dan Engineer (hoodie biru + beanie, `neutral`) mengelilingi meja rig kerangka 3D. | Wide Establishing · Eye-level · FOV `54°` · Gentle Crane-Down dari rak botol ke meja uji. | Warm overhead shop light + slate fill sejuk. | `BENARKAH GAS SODA` / `BISA MEMECAHKAN` / `PERUT MANUSIA?` |
| 4 | `9.5–13.5s` | **Setup** | `stageLab` | Chemist menuang cairan asam lambung buatan (kuning-hijau bercahaya) dari labu kaca `5000ml` ke corong lambung; uap bau hijau naik, Engineer menutup hidung & mengibas tangan (`panic`). | Medium Close-Up · Eye-level · FOV `44°` · Static hold → handheld micro-bounce ringan. | Emissive acid glow (`140 cd`) + key hangat. | `TIM EKSPERIMEN` / `ISI LAMBUNG` / `ASAM BUATAN.` |
| 5 | `13.5–17.5s` | **Setup** | `stageLab` | Engineer mengunci selang bening & katup kuningan pada tulang rusuk kerangka; Scientist menuang soda dari botol 2L ke corong atas. Model lambung membesar nyata (`scale 1.0 → 1.38`). | Medium Shot · Slight low-angle · FOV `46°` · Smooth Dolly-In menuju lambung yang mengembang. | Highlight key jatuh tepat ke permukaan lambung. | `PASANG SELANG,` / `TUANG SODA...` / `PERUT MENGEMBANG!` |
| 6 | `17.5–21.5s` | **Setup** | `stageLab` | Extreme Close-Up tabung akrilik bening berisi **5 butir Mentos putih** tertahan magnet hitam; tangan bersarung menarik magnet → kelima Mentos meluncur jatuh beruntun ke dalam lambung! | Macro Close-Up · Eye-level · FOV `40°` · Crisp Tilt-Down mengikuti jatuhnya 5 Mentos. | Rim light tajam pada tepi tabung bening. | `LIMA MENTOS` / `DIJATUHKAN` / `SEKALIGUS!` |
| 7 | `21.5–25.5s` | **Klimaks** | `stageLab` | Low-angle ke lambung di dalam kerangka — lampu alarm kuning-merah berdenyut, ketiga stickman merunduk di balik perisai akrilik (`panic`). **Held beat 0.7 detik** hening... lalu cuma bunyi *plop* pelan. Zonk! | Low-Angle Medium · FOV `42°` · Slow Dolly-In lalu berhenti total (*dead hold*) saat antiklimaks. | Amber-crimson pulse (`180 cd`) meredup jadi cahaya normal. | `SEMUA SIAP` / `MELEDAK...` / `TAPI ZONK?!` |
| 8 | `25.5–29.0s` | **Klimaks** | `stageLab` | Scientist mengintip bingung (`confused`), Chemist mengangkat bahu (`deadpan`). Cut cepat ke teko plastik di meja kerja berisi larutan asam + soda + Mentos yang hanya meluap busa lembut. | Medium Close-Up → Overhead Angle · FOV `44°` · Snap Cut ke teko berbusa + gentle push-in. | Clinical neutral key + kontras shadow dingin. | `"ASAM LAMBUNG` / `MATIIN REAKSI?"` / `BUKAN ITU!` |
| 9 | `29.0–32.5s` | **Klimaks** | `stageLab` | Engineer mengetuk layar monitor *emissive* di dinding (`CO2 LOSS: 82% · TEKANAN RENDAH!`) dengan ekspresi sadar (`smirk`), sementara indikator merah berkedip. | Medium Shot · Eye-level · FOV `46°` · Fast Truck-Left mengunci monitor diagnostik. | Monitor cyan/red emissive (`200 cd`) di ruang redup. | `TERNYATA` / `BIANG KEROKNYA` / `HILANGNYA GAS!` |
| 10 | `32.5–38.5s` | **Twist (Cutaway)** | `stageCutaway` | **3D Cross-Section / Cutaway:** Penampang melintang kerongkongan & lambung transparan di studio gelap. Saat soda dituang, partikel gelembung **CO₂ (cyan/putih)** menyembur kabur ke atas (`GAS CO2 KABUR!`); saat 5 Mentos jatuh ke bawah, soda sudah datar dan cuma berbuih tipis. | Dramatic Crane Pull-Back & Orbit 15° · Elevated 3/4 · FOV `50°` · Smooth arc menyingkap jalur gas kabur. | Dark slate studio + cyan emissive spotlight (`220 cd`) + partikel CO₂ bercahaya. | `SAAT DITUANG,` / `GAS CO2 KABUR` / `DULUAN!` |
| 11 | `38.5–43.5s` | **Twist (Cutaway)** | `stageCutaway` | **3D Cutaway Perbandingan:** Sisi kiri (`TUANG BIASA: 15%`) tetap kempis; sisi kanan (`SEGEL LANGSUNG: 100% GAS`) menampilkan botol 2L terpasang kedap langsung di katup lambung tanpa guncangan — bar tekanan naik ke kuning-oranye (`68%`) dan lambung menggelembung besar! | Medium 3/4 Cutaway · FOV `46°` · Smooth Dolly-In mengarah ke rig tersegel di kanan. | Dual contrast: dim blue kiri vs warm amber-gold (`240 cd`) kanan. | `BOTOL DISEGEL` / `LANGSUNG KE LAMBUNG` / `TANPA GUNCANGAN!` |
| 12 | `43.5–47.0s` | **Twist** | `stageLab` | Kembali ke lab (dramatic low-angle): ketiga stickman menahan botol 2L yang tersegel langsung ke lambung; lambung mengembang **raksasa seperti balon** (`scale 1.72`, ekspresi `shock`)... berderit kencang, tapi **tetap tidak pecah!** | Dramatic Low-Angle · FOV `42°` · Held tension + micro handheld tremor. | Rim light keemasan + backlight kuat di balik balon lambung. | `MENGEMBANG` / `SEPERTI BALON...` / `TETAP GAK PECAH!` |
| 13 | `47.0–50.5s` | **Twist** | `stageLab` | Close-up ketat: Engineer (`smirk`) mengklik selang **udara bertekanan** (`COMPRESSED AIR`) dengan konektor kuningan ke katup kerangka; jarum manometer melonjak ke **ZONA MERAH** sementara lampu alarm merah menyala (`260 cd`). | Tight Close-Up · Eye-level · FOV `38°` · Fast Push-In ke konektor kuningan & jarum manometer. | Deep crimson alarm strobe (`260 cd`) + specular logam tajam. | `GANTI PAKAI` / `UDARA BERTEKANAN` / `TINGGI...` |
| 14 | `50.5–54.5s` | **Payoff** | `stageLab` | **BOOM!** Lambung di dalam kerangka mengembang ekstrem lalu **pecah meledak** (cincin gelombang kejut 3D + ledakan partikel busa/uap + camera impact shake kuat!). Ketiga stickman melompat kaget (`shock` → `panic`). | Dynamic Medium Shot · Slight low-angle · FOV `50°` · Snap Pull-Back + damped impact shake kuat. | Flash hangat terukur (`300 cd` peak, no white strobe) + asap partikel diterangi rim. | `DUAARR!!` / `LANGSUNG ROBEK` / `SEKEJAP!` |
| 15 | `54.5–57.5s` | **Payoff** | `stageCutaway` | Papan vonis 3D bersih di studio gelap: Kiri `UDARA BERTEKANAN` = **PECAH (✓)** (aksen merah) vs Kanan `SODA + MENTOS` = **MITOS BUSTED (✗)** (aksen cyan/emas). | Medium Front · Eye-level · FOV `46°` · Crisp static hold dengan micro drift 3°. | Dual studio spotlight (`200 cd` merah kiri / `200 cd` cyan kanan). | `UDARA TEKANAN` / `BISA MEROBEK,` / `SODA + MENTOS TIDAK!` |
| 16 | `57.5–60.0s` | **Payoff** | `stageLab` | Medium Three-Shot hangat di meja kerja: Scientist (`smirk`), Chemist (`laugh`), dan Engineer (`smirk`) mengacungkan jempol di sekitar teko berbusa lembut & 5 Mentos rapi. Hold akhir bersih. | Medium-Wide · Eye-level · FOV `46°` · Slow Tilt-Up ringan & settle bersih di `59.2s`. | Warm golden sunset key dari jendela + debu partikel lembut. | `MITOS TERBANTAHKAN.` / `PERUTMU AMAN!` |

---

## File Structure

- Create: `soda-mentos-perut-meledak/index.html` — Aplikasi Three.js `r186` single-file lengkap (HTML/CSS 9:16, procedural painterly textures, 3D stages + 3D cutaway CO₂, 2.5D stickman sprites + expressions, deterministic timeline `renderAtTime(t)`, Web Audio SFX, voiceover player, HUD).
- Create: `soda-mentos-perut-meledak/audio/ardi/*.mp3` dan `soda-mentos-perut-meledak/audio/gadis/*.mp3` — Klip voiceover Bahasa Indonesia via `edge-tts` sesuai `VOICEOVER_CUES`.
- Modify: `README.md` — Menambahkan entri `soda-mentos-perut-meledak` ke tabel daftar video dan contoh perintah `export_mp4.py`.

---

## Tasks

### Task 1: Scaffold `index.html`, Viewport 9:16, Three.js r186 Core & Painterly Texture Generator

**Files:**
- Create: `soda-mentos-perut-meledak/index.html`

**Interfaces:**
- Produces:
  - DOM layout 9:16 (`#stage-wrap`, `#gl-canvas`, `#subtitle-box`, `#hud-bar`, `#disclaimer-badge`, tombol Play/Pause, Replay, Mute, Voice toggle `ardi|gadis|off`, Scrubber).
  - Three.js `r186` core: `scene`, `camera`, `renderer` (`PCFShadowMap`, `ACESFilmicToneMapping`), `timer` (`THREE.Timer`).
  - Painterly texture generators (`colorSpace = THREE.SRGBColorSpace`):
    - `makeConcreteFloorTex()` (lantai beton workshop bernoda *painterly*)
    - `makeWorkshopWallTex()` (dinding panel bengkel & pegboard oranye/slate)
    - `makeWoodBenchTex()` (meja kerja kayu tergores *painterly*)
    - `makeGrassTex()` (rumput taman untuk Shot 2)
    - `makeSodaLabelTex()` (label botol soda merah-putih ikonik tanpa merek dagang sensitif: `"COLA 2L"`)
    - `makeMonitorTex(title, metric, accentHex)` (layar monitor diagnostik *emissive* `CO2 LOSS: 82%`)
    - `makeGaugeTex()` (dial manometer tekanan dengan zona hijau/kuning/merah)
    - `makeVerdictBoardTex()` (papan vonis 3D *emissive* untuk Shot 15)
    - `makeGodRayTex()` & `makeSoftParticleTex()` (berkas cahaya, gelembung CO₂, uap bau, dan partikel ledakan)

- [ ] **Step 1: Buat struktur HTML, CSS 9:16 safe-zone, dan import map `three@0.186.0`**
  Pastikan `#stage-wrap` terkunci pada `aspect-ratio: 9 / 16; height: min(94vh, 960px);` (serta full-bleed di mobile) dan `#subtitle-box` berada pada `bottom: 15%` dengan font tebal ber-outline hitam berlapis dan animasi pop-scale.

- [ ] **Step 2: Inisialisasi renderer, kamera, pool lampu statis, dan fungsi generator tekstur *painterly***
  Setup `DirectionalLight` (shadow map `2048×2048`, `shadow.radius = 2.5`, `normalBias = 0.02`, `bias = -0.0001`), `HemisphereLight`, serta 4 `PointLight` ber-intensitas candela (`60–350` cd, `decay = 2`) yang tidak pernah ditambah/dihapus saat runtime.

- [ ] **Step 3: Verifikasi syntax & load awal**
  Pastikan halaman terbuka bersih tanpa error sintaks JS.

---

### Task 2: Sistem Karakter 2.5D Stickman (`scientist`, `chemist`, `engineer`, `viralGuy`) & Properti Tangan 3D

**Files:**
- Modify: `soda-mentos-perut-meledak/index.html`

**Interfaces:**
- Consumes: `THREE`, `scene`, `makeSodaLabelTex` dari Task 1.
- Produces:
  - `createStickman(config)` → `{ group, mesh, handSocket, setPose(expr, pose, steppedT), faceCamera(camPos) }`
  - Instance:
    - `scientist` (jas lab putih + kacamata safety + dasi tipis)
    - `chemist` (jaket kuning mustard + sarung tangan karet hitam + rambut ikat)
    - `engineer` (hoodie biru gelap + beanie + sarung tangan nitril biru)
    - `viralGuy` (kemeja putih kasual untuk Shot 2 di taman)
  - Properti 3D: `sodaBottleProp`, `acidFlaskProp`, `magnetBlockProp`, `airCouplerProp`, `mentosRollProp`.

- [ ] **Step 1: Implementasi renderer kanvas karakter `512×768` (`SRGBColorSpace`)**
  Gambar kepala bulat putih `#f8f9fa` + outline hitam tebal, tubuh kapsul berwarna peran, lengan & kaki kurva bezier hitam (`lineCap = 'round'`), serta aksesori identitas unik untuk keempat karakter.

- [ ] **Step 2: Implementasi state ekspresi instan & cache tekstur**
  Sediakan cache `CanvasTexture` per kombinasi `(role, expr, poseFrame)` untuk ekspresi `neutral`, `smirk`, `panic`, `confused`, `deadpan`, `shock`, `laugh` agar nol redraw per frame.

- [ ] **Step 3: Setup geometri pivot kaki, `customDepthMaterial` siluet, billboarding Y-axis, & animasi 14 FPS**
  Gunakan `PlaneGeometry` dengan `geometry.translate(0, height / 2, 0)`, `alphaTest: 0.5`, `transparent: false`, `side: THREE.DoubleSide`, sinkronisasi `mesh.customDepthMaterial.map = tex`, *Y-axis cylindrical billboarding*, dan `steppedT = Math.floor(t * 14) / 14`.

---

### Task 3: Membangun 3 Stage 3D Painterly (`stageLab`, `stagePark`, `stageCutaway`)

**Files:**
- Modify: `soda-mentos-perut-meledak/index.html`

**Interfaces:**
- Consumes: Semua generator tekstur *painterly* dari Task 1.
- Produces:
  - `stageLab` (`THREE.Group`): lantai beton workshop, dinding panel + rak botol + monitor diagnostik *emissive*, meja kerja kayu & baja, **rig kerangka 3D modular** (tulang belakang + rusuk + penyangga logam), **model lambung 3D stylized** yang bisa membesar deterministik dan pecah menjadi fragmen + partikel pada `t >= 51.0s`, tabung akrilik bening + **5 butir Mentos 3D** + blok magnet, perisai keselamatan akrilik, teko berbusa (Shot 8 & 16), selang udara bertekanan + manometer 3D berjarum dinamis, volumetric god ray + partikel debu.
  - `stagePark` (`THREE.Group`): rumput *painterly*, pagar kayu & siluet rumah latar, botol soda terguling + bungkus Mentos untuk Shot 2.
  - `stageCutaway` (`THREE.Group`): panggung gelap studio berisi (a) **Penampang Melintang 3D Kerongkongan & Lambung** dengan aliran 60+ partikel gelembung CO₂ deterministik yang kabur ke atas saat dituang (Shot 10), (b) **Panel Perbandingan Kiri vs Kanan** (`TUANG BIASA 15%` vs `SEGEL LANGSUNG 100%`) dengan botol 2L tersegel + meteran tekanan 3D (Shot 11), dan (c) **Papan Vonis 3D Emissive** `UDARA BERTEKANAN (✓)` vs `SODA + MENTOS (✗)` (Shot 15).

- [ ] **Step 1: Bangun `stageLab` (Workshop Eksperimen + Rig Kerangka & Model Lambung)**
  Susun semua mesh dengan `castShadow = true` / `receiveShadow = true`; pastikan kerangka, tabung 5 Mentos, dan lambung terbaca jelas dalam rasio vertikal 9:16.

- [ ] **Step 2: Bangun `stagePark` (Set Outdoor Mitos Viral)**
  Susun bidang rumput, latar rumah/pagar sederhana bergaya *painterly*, dan properti botol jatuh.

- [ ] **Step 3: Bangun `stageCutaway` (3D Cutaway Mekanisme CO₂ & Papan Vonis)**
  Bangun penampang kerongkongan/lambung, sistem partikel CO₂ murni deterministik berbasis `t`, perbandingan botol tersegel, serta papan vonis 3D untuk Shot 15.

---

### Task 4: Mesin Timeline Deterministik (`renderAtTime(t)`), Subtitle, Web Audio SFX & Voiceover `edge-tts`

**Files:**
- Modify: `soda-mentos-perut-meledak/index.html`
- Create: `soda-mentos-perut-meledak/audio/ardi/*.mp3`
- Create: `soda-mentos-perut-meledak/audio/gadis/*.mp3`

**Interfaces:**
- Consumes: `stageLab`, `stagePark`, `stageCutaway`, 4 stickmen, props, lights, `camera`.
- Produces:
  - `const DURATION = 60.0;`
  - `const VOICEOVER_CUES = [ ... ];` (16 cue sesuai Shot 1–16, cocok dengan regex `export_mp4.py`).
  - `const SUBTITLES = [ ... ];` (beat 1–3 kata dengan highlight kuning `#ffd60a` / merah `#ff4d4f` / cyan `#38bdf8`).
  - `renderAtTime(t)` (100% deterministik, reset visibilitas semua stage/prop/fragmen ledakan di setiap panggilan).
  - `window.__director = { seek, pause, play, getDuration }`.
  - Synthesizer Web Audio API ringan: `whoosh` (transisi), `fizz` (soda dituang/busa), `clink` (5 Mentos jatuh), `alarmPulse` (tekanan naik), `airHiss` (udara bertekanan), `boom` (lambung pecah Shot 14), `chime` (vonis Shot 15).

- [ ] **Step 1: Implementasi `renderAtTime(t)` untuk seluruh 16 shot (`0.0–60.0s`)**
  Terapkan fungsi easing (`easeInOutCubic`, `easeOutQuart`, `easeOutBack`), handheld micro-bobbing (`sin(t * 1.7)`, `cos(t * 2.3)`), impact shake teredam pada Shot 2 & Shot 14, FOV dinamis + `camera.updateProjectionMatrix()`, serta pembaruan subtitle & HUD.

- [ ] **Step 2: Implementasi Web Audio SFX + Voiceover Player + `window.__director`**
  Pastikan 0 `console.error` saat autoplay diblokir browser; bungkus `audioCtx.resume()` dan `audio.play()` dengan pengaman error.

- [ ] **Step 3: Generate klip audio narasi `edge-tts` (`ardi` dan `gadis`)**
  Jalankan skrip Python satu kali (di folder scratch) memakai `edge-tts` (`id-ID-ArdiNeural` dan `id-ID-GadisNeural`) untuk menghasilkan seluruh file MP3 di `soda-mentos-perut-meledak/audio/ardi/` dan `soda-mentos-perut-meledak/audio/gadis/`, lalu verifikasi durasi tiap klip terhadap `VOICEOVER_CUES` agar tidak ada narasi yang bertabrakan.

---

### Task 5: Verifikasi Headless Playwright (`webapp-testing`), Update `README.md` & Paket Metadata SEO

**Files:**
- Modify: `README.md`

**Interfaces:**
- Consumes: `soda-mentos-perut-meledak/index.html`, `window.__director`.
- Produces: Bukti verifikasi 0 `console.error`, 6 screenshot babak (Hook, Setup, Klimaks, Cutaway CO₂, Ledakan Payoff, Scrubbing Mundur), entri `README.md`, serta paket Metadata SEO siap upload.

- [ ] **Step 1: Jalankan uji Playwright headless pada `soda-mentos-perut-meledak/index.html`**
  Buka lewat server lokal `127.0.0.1`, kumpulkan `console` error & `pageerror`, panggil `window.__director.seek(t)` pada:
  - `t = 0.0` (Frame 0 poster check)
  - `t = 15.5` (Setup: soda dituang, lambung mengembang)
  - `t = 23.5` (Klimaks: antiklimaks 5 Mentos zonk)
  - `t = 36.0` (Twist: 3D Cutaway gas CO₂ kabur ke atas)
  - `t = 51.8` (Payoff: ledakan udara bertekanan)
  - `t = 1.5` (Scrubbing mundur untuk memastikan zero state leak)
  Simpan screenshot ke direktori scratch dan inspeksi visual setiap gambar via `read_file`.

- [ ] **Step 2: Verifikasi parser `export_mp4.py` pada `soda-mentos-perut-meledak/index.html`**
  Jalankan cek Python bahwa `parse_voiceover_cues` di `export_mp4.py` membaca seluruh `VOICEOVER_CUES` dan seluruh file MP3 di `audio/ardi/` & `audio/gadis/` tersedia.

- [ ] **Step 3: Perbarui `README.md` dan finalisasi Paket Metadata SEO**
  Tambahkan baris baru di tabel `README.md` untuk `soda-mentos-perut-meledak/`.

---

## Paket Metadata SEO Siap Upload (Draft Awal)

### Titles
1. **Relatable/Emosional:** `Pernah Takut Minum Soda Habis Makan Mentos? Ini Faktanya!` *(58 kar)*
2. **Curiosity/Plot Twist:** `Soda + Mentos Bikin Perut Meledak? Hasil Ujinya Mengejutkan!` *(60 kar)*
3. **Search-Intent:** `Benarkah Coca-Cola dan Mentos Bisa Bikin Perut Meledak?` *(55 kar)*

### Description
Benarkah minum soda dan Mentos bisa membuat perut manusia meledak? Eksperimen ilmiah dengan simulasi asam lambung mengungkap alasan sebenarnya kenapa gas CO₂ justru kabur duluan. Kamu dulu pernah percaya mitos ini gak? *(222 kar)*

### Hashtags
**Space-separated (TikTok / Reels / YouTube Shorts Description):**
`#eksperimen #sains #sodamentos #mitosfaktasains #faktamenarik #nolmenitaneh`

**Comma-separated (YouTube Studio Tags):**
`eksperimen, sains, sodamentos, mitosfaktasains, faktamenarik, nolmenitaneh`

### Pinned Comment
`Jujur, dulu siapa yang paling takut minum soda habis makan permen mint gara-gara mitos ini? 😂 Tulis mitos sains lain yang pengin kita bedah di episode berikutnya!`
