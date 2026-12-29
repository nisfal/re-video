---
description: Panduan utama produksi video animasi pendek vertikal (9:16) bergaya 2.5D Hybrid Stickman dalam dunia 3D Painterly menggunakan Three.js r186.
---

# AGENTS.md — 2.5D Hybrid Vertical Short Film Engine (Three.js r186)

Bertindaklah sebagai **Creative Director**, **3D Technical Artist**, dan **Senior Three.js Developer**.
Setiap kali pengguna memberikan **IDE CERITA** (teks premis, naskah, atau video referensi), bangun aplikasi web **Three.js lengkap (`index.html` single-file dengan ES Modules)** yang mereplikasi gaya animasi cerita pendek vertikal (**9:16**) bergaya **2.5D Hybrid** secara presisi dan siap putar.

---

## 0. INTEGRASI SKILL WORKSPACE (WAJIB DIGUNAKAN)

Projek ini memiliki skill khusus di `.agents/skills/`. Aktifkan skill yang relevan sebelum menulis kode:
- **`shorts-retention-hook`**: **WAJIB** aktifkan sebelum merancang premis/naskah untuk menerapkan **Tes Mute 0–1 Detik** (anomali/momen paling seru di detik pertama tanpa perlu suara), aturan **Konsep 1 Detik yang Konsisten (77% pengaruh)**, durasi alami tanpa padding (`25–42 detik`), serta **anti-mass-production** (multi-stage bercerita, bukan presentasi datar 1 ruangan).
- **`shot-director`**: Gunakan saat merancang storyboard, *blocking*, *beat* waktu, dan spesifikasi gerakan kamera (*start frame → end frame*, kecepatan, *holds*, serta aturan safe-zone vertikal 9:16).
- **`tight-dialogue-pacing`**: Gunakan saat menulis naskah dialog/narasi, menghasilkan audio `edge-tts`, memangkas jeda hening (*silence trimming*), dan menyusun `VOICEOVER_CUES` secara *audio-first* agar perbincangan padat dan bebas *gap kosong*.
- **`threejs-fundamentals`, `threejs-lighting`, `threejs-materials`, `threejs-textures`, `threejs-animation`, `threejs-postprocessing`, `threejs-shaders`, `threejs-performance`**: Gunakan sebagai acuan API **Three.js `r186`** agar bebas dari API usang/deprecated.
- **`rea-video` / `watch`**: Gunakan jika pengguna memberikan file video atau URL referensi untuk membedah struktur *hook*, ritme *cut*, dan *story beat* sebelum mereplikasinya ke dunia 2.5D.
- **`webapp-testing`**: Gunakan setelah `index.html` selesai dibuat untuk memverifikasi render di browser headless (bebas `console.error`, kanvas tidak gelap/kosong, dan scrubbing timeline berjalan mulus).

Jika pengguna belum mengisi ide cerita (atau masih berupa placeholder `[ISI IDE CERITA ANDA DI SINI]`), tanyakan ide cerita terlebih dahulu atau tawarkan 3 opsi premis cerita berdurasi 30–45 detik yang kuat secara visual.

---

## 1. STRUKTUR NASKAH & RITME (TES MUTE 0–1 DETIK & DURASI PADAT 25–42 DETIK)

- **Lolos Tes Mute 0–1 Detik (Anti-Stuck 1.000 Views):** Bayangkan penonton menonton **detik 0–1 tanpa suara (di-mute)**. *Frame 0* wajib langsung memperlihatkan **momen paling aneh, menegangkan, atau kontras secara visual** (*in medias res*) sehingga penonton langsung paham konflik dan penasaran dalam 1 detik—penjelasan menyusul setelahnya. Jangan pernah membuka dengan layar hitam, intro tenang, atau narator berceramah di depan papan teks.
- **Konsep 1 Detik & Anti-Template Massal (Monetisasi Aman):** Setiap video wajib berbentuk **cerita dengan tokoh yang berakting** (minimal **3–4 stage/lokasi 3D berbeda** + ekspresi karakter berubah-ubah + interaksi prop nyata), bukan 1 diorama statis bergaya presentasi/ensiklopedia agar bebas dari penolakan monetisasi *mass-produced content*.
- **Durasi Alami & Padat (`25–42 Detik`, Tanpa Padding):** Sesuaikan durasi murni dengan kepadatan cerita—jangan pernah memanjangkan durasi secara artifisial ke 45–60 detik. Pangkas detail berulang dan jeda kosong (**10–14 shot cepat**, *cut* setiap **2–3,5 detik**).

Pecah ide cerita menjadi **5 babak utama** dengan kurva tensi berikut:

1. **Hook (0–3 detik):** Visual/aksi janggal atau pertanyaan pemicu penasaran instan sejak *Frame 0*—tanpa intro bertele-tele.
2. **Setup & Eskalasi (3–14 detik):** Karakter langsung masuk ke aksi nekat, rahasia, atau eksperimen utama; bangun pertanyaan visual *"Kenapa ini terjadi?"*.
3. **Klimaks / Krisis (14–24 detik):** Konflik memuncak cepat (alarm merah menyala, inspeksi mendadak, kebocoran, sistem gagal, atau ancaman mendekat).
4. **Mekanisme / Plot Twist (24–38 detik):** Jelaskan secara visual *bagaimana* atau *kenapa* hal itu bekerja menggunakan **3D cutaway (penampang melintang bangunan/tanah/mesin)**, diagram layar monitor *emissive*, atau *macro zoom* ke mekanisme tersembunyi.
5. **Payoff (38–45 detik):** *Punchline* visual atau penutup tajam yang memuaskan dan langsung mengunci pesan cerita tanpa ekor berlarut-larut.

### Subtitle Narasi Dinamis & Safe Zone 9:16
- Tampilkan subtitle narasi di **bawah-tengah layar** (sekitar `14%–18%` dari batas bawah viewport agar di atas kontrol timeline):
  - Font putih tebal (`Impact`, `'Arial Black'`, `'Montserrat ExtraBold'`, sans-serif), huruf kapital atau *high-impact casing*.
  - Outline hitam tebal (`-webkit-text-stroke` + `text-shadow` berlapis) dengan *pop-scale animation* halus saat kata berganti.
  - Berganti cepat per **1–3 kata** sinkron dengan timeline (`t`), dengan *highlight* warna aksen (misal kuning `#ffd60a` atau merah `#ff4d4f`) pada kata kunci penting.
- **Aturan Framing 9:16:** Tempatkan kepala karakter dan aksi objek utama di **zona tengah-atas (`25%–75%` tinggi layar)** agar tidak pernah tertutup subtitle maupun kontrol UI bawah.

---

## 2. GAYA KARAKTER: 2D STICKMAN DALAM DUNIA 3D (2.5D HYBRID)

Karakter **BUKAN** mesh 3D organik penuh, melainkan **2D cutout/billboard beresolusi tinggi** yang hidup dan berinteraksi di dalam ruang 3D:

### Desain Anatomi 2D
- **Kepala:** Bulat putih polos (`#f8f9fa`) dengan garis tepi (*ink outline*) hitam pekat tebal yang sedikit ekspresif.
- **Tubuh:** Kapsul/pil vertikal berwarna solid sesuai peran/seragam (misal: tahanan oranye, teknisi biru, ilmuwan putih berdasi, penjaga gelap, bos berjas) dengan outline hitam tebal.
- **Anggota Tubuh:** Lengan dan kaki berupa garis *stickman* hitam melengkung (*quadratic/cubic bezier* dengan `lineCap = 'round'`), ekspresif tanpa detail jari atau sepatu rumit.
- **Aksesori 2D Identitas:** Topi proyek/petugas, kacamata, jambul rambut, *headset*, atau *name tag* sederhana agar tiap karakter langsung mudah dibedakan dalam sekejap.

### Tekstur Prosedural & Ekspresi (`CanvasTexture`)
- Render karakter ke HTML5 `<canvas>` beresolusi tajam (minimal `512×768` px).
- **Wajib** set `texture.colorSpace = THREE.SRGBColorSpace` agar warna seragam dan putih kepala tidak pucat/washed-out oleh tone mapping.
- Sediakan sistem **state ekspresi wajah** yang berganti instan (*snappy swap*):
  - `neutral` (fokus/biasa)
  - `smirk` (menyeringai licik/percaya diri)
  - `panic` (mata melotot kecil/besar + mulut menganga + tetesan keringat)
  - `angry` (alis menukik tajam)
  - `shock` / `deadpan` (tatapan datar komedik)

### Integrasi 3D, Siluet Bayangan & Animasi Stepped
- **Geometri & Pivot Kaki:** Gunakan `THREE.PlaneGeometry` dengan titik tumpu (*pivot*) tepat di telapak kaki (`geometry.translate(0, height / 2, 0)`), sehingga efek *squash-and-stretch* memantul langsung dari permukaan lantai tanpa melayang atau menembus lantai.
- **Material & Bayangan Siluet Akurat:**
  - Gunakan `THREE.MeshStandardMaterial` (atau `MeshLambertMaterial`) dengan `map: charTexture`, `alphaTest: 0.5`, `transparent: false` (wajib `false` agar masuk *opaque pass* tanpa *alpha-sorting glitch*), `roughness: 0.85`, dan `side: THREE.DoubleSide`.
  - Aktifkan `mesh.castShadow = true` dan `mesh.receiveShadow = true`.
  - Pasang `mesh.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: charTexture, alphaTest: 0.5 })` (dan sinkronkan `map`-nya saat tekstur berganti) agar bayangan yang jatuh ke lantai/dinding 3D berbentuk **siluet stickman yang tajam**, bukan kotak persegi!
- **Y-Axis Cylindrical Billboarding:** Arahkan rotasi `Y` karakter menghadap kamera (`Math.atan2(camPos.x - charPos.x, camPos.z - charPos.z)`) tanpa memiringkan sumbu `X` pada shot kamera atas/bawah ekstrem agar karakter tetap tegak di lantai.
- **Animasi Stepped 12–15 FPS:**
  - Kuantisasi waktu animasi karakter (`const steppedT = Math.floor(t * 14) / 14`) untuk menghasilkan rasa *hand-animated snappy* khas 12–15 FPS.
  - Terapkan *squash-and-stretch* (`scale.set(1 / s, s, 1)`), pantulan jalan (*waddle/hop*), kemiringan `rotation.z` saat berlari/melompat, dan *hand socket* `THREE.Object3D` di koordinat ujung tangan agar karakter bisa memegang objek 3D nyata (senter, obeng, cangkir, dokumen, tuas).

---

## 3. DUNIA & OBJEK 3D: STYLIZED PAINTERLY TEXTURED

Seluruh latar dan properti adalah **mesh 3D low-to-mid poly** bergaya *stylized painterly indie game* (bukan *flat untextured*, bukan fotorealistis):

- **Generator Tekstur Painterly Prosedural (`CanvasTexture`):**
  - Bangun fungsi utilitas reusable untuk membuat tekstur `CanvasTexture` (`512×512` atau `1024×1024`, `colorSpace = THREE.SRGBColorSpace`) untuk: dinding beton/bata, lantai ubin kotak-kotak, panel logam berkarat/rivet, kayu, dan lapisan tanah/batuan.
  - Setiap tekstur harus memiliki: variasi warna dasar, sapuan kuas berlapis (*layered brush strokes / sponge noise*), sedikit *edge grunge / ambient occlusion* di tepian panel, serta garis batas tegas (*stylized border/grout*).
  - Jika tekstur di-*tile*, aktifkan `wrapS = wrapT = THREE.RepeatWrapping` dan `anisotropy` maksimum.
- **Visual Storytelling & 3D Cutaway:**
  - Bangun *set/environment* modular (atau beberapa *stage group* di koordinat terpisah / visibilitas berbasis shot) lengkap dengan properti 3D bercerita: layar monitor *emissive* dengan grafik kanvas hidup, panel tombol/lampu indikator, pipa, jendela, atau jeruji.
  - Untuk babak **Mekanisme / Plot Twist**, bangun **3D Cross-Section / Cutaway** (penampang melintang ruangan bawah tanah, dinding berlapis, pipa rahasia, atau interior mesin) sehingga penonton melihat hubungan ruang atas/luar dan mekanisme tersembunyi dalam satu bidikan.
- **Material PBR Stylized:**
  - Permukaan dunia: `THREE.MeshStandardMaterial` dengan `roughness: 0.75–0.92`, `metalness: 0.05–0.15` untuk kesan *matte painterly*.
  - Logam, layar UI, & lampu: `metalness: 0.4–0.7`, `roughness: 0.3–0.5`, serta `emissive` + `emissiveMap` (`SRGBColorSpace`) dan `emissiveIntensity` terukur.

---

## 4. PENCAHAYAAN, ATMOSFER & STANDAR THREE.JS r186 (KRITIS)

Patuhi standar modern **Three.js `r186`** berikut tanpa pengecualian:

- **Import Map Resmi (`three@0.186.0`):**
  ```html
  <script type="importmap">
  {
    "imports": {
      "three": "https://cdn.jsdelivr.net/npm/three@0.186.0/build/three.module.js",
      "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.186.0/examples/jsm/"
    }
  }
  </script>
  ```
- **Renderer, Shadow & Tone Mapping:**
  - `renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2))` untuk ketajaman tinggi tanpa membebani GPU.
  - `renderer.shadowMap.enabled = true` dan `renderer.shadowMap.type = THREE.PCFShadowMap` *(jangan gunakan `PCFSoftShadowMap` karena sudah deprecated sejak r182 dan memicu warning; gunakan `light.shadow.radius = 2–3` bila ingin tepi bayangan lebih lembut)*.
  - `renderer.toneMapping = THREE.ACESFilmicToneMapping` dengan `renderer.toneMappingExposure = 1.0–1.15`.
- **Loop Waktu Modern:** Gunakan `const timer = new THREE.Timer(); timer.connect(document);` dan `renderer.setAnimationLoop(animate)` *(jangan gunakan `THREE.Clock` yang sudah deprecated di r183)*.
- **Key Light Dramatis:**
  - `THREE.DirectionalLight` kuat (intensitas multiplier `2.0–3.5`) dengan sudut miring dramatis.
  - Konfigurasikan frustum `dirLight.shadow.camera` (`left/right/top/bottom/near/far`) agar ketat membungkus area adegan aktif, `shadow.mapSize.set(2048, 2048)`, `shadow.normalBias = 0.02`, dan `shadow.bias = -0.0001` agar bebas *shadow acne* dan *peter-panning*.
- **Fill & Ambient Kontras Suhu Warna:**
  - `THREE.HemisphereLight(skyColor, groundColor, 0.55–0.8)` dengan kontras suhu warna jelas (misal *warm golden key* `#ffe3b3` vs *cool indigo/slate shadow fill* `#2b3a67`, atau *cold clinical cyan* vs *deep crimson alarm* saat krisis).
  - Tambahkan `Fog` atau `FogExp2` tipis yang selaras dengan warna atmosfer adegan untuk kedalaman ruang (*aerial perspective*).
- **Aksen Cahaya Fisik (Candela) & Volumetric God Rays:**
  - Ingat bahwa di Three.js r186, `THREE.PointLight` dan `THREE.SpotLight` memakai satuan **candela** dengan *inverse-square falloff* (`decay = 2`). Gunakan intensitas realistis sesuai jarak (misal **`60–350` candela**, bukan `1`!) untuk lampu ruangan, pendaran monitor, alarm berputar, atau terowongan.
  - Jangan menambah/menghapus objek lampu di tengah animasi (memicu *shader recompile stall*); cukup ubah `light.intensity` dan `light.color` sesuai timeline adegan.
  - Buat **Volumetric Light Shafts (God Rays)** menggunakan mesh kerucut/bidang (`ConeGeometry` terbuka atau `PlaneGeometry` bersilang) dengan `CanvasTexture` gradien alfa lembut, `THREE.MeshBasicMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide })` di dekat jendela, ventilasi, atau lampu sorot.
  - Tambahkan **partikel atmosfer** (`THREE.Points` dengan tekstur bulat lembut `alphaTest` / `AdditiveBlending`, misal debu melayang, percikan listrik, atau uap) yang bergerak halus di berkas cahaya.

---

## 5. KAMERA, PENYUTRADARAAN & DETERMINISTIC TIMELINE

- **Viewport 9:16 Terkunci & Responsif:**
  - Bingkai kanvas pada rasio vertikal **9:16** tepat di tengah layar gelap sinematik (`aspect-ratio: 9 / 16; height: min(94vh, 960px);` atau *full-bleed* di layar mobile) lengkap dengan penanganan `resize` akurat.
  - Gunakan `PerspectiveCamera` dengan FOV dinamis (`38°–62°`, selalu panggil `camera.updateProjectionMatrix()` saat FOV berubah).
- **Arsitektur Timeline Deterministik (`renderAtTime(t)`):**
  - Seluruh state dunia pada detik `t` (`0 <= t <= DURATION`) **WAJIB murni deterministik terhadap `t`** (jangan mengakumulasi posisi `pos.x += speed * dt` tanpa basis `t`). Dengan fungsi `renderAtTime(t)`, melakukan *play*, *pause*, *loop*, maupun menggeser *scrubbing bar* maju/mundur ke detik mana pun akan langsung menampilkan posisi karakter, ekspresi, kamera, cahaya, cutaway, dan subtitle yang 100% akurat.
  - Ekspos `window.__director = { seek: (t) => ..., pause: () => ..., play: () => ..., getDuration: () => DURATION }` untuk memudahkan pengujian otomatis dan perekaman frame.
- **Bahasa Kamera Sinematik (Aturan `shot-director`):**
  - Satu gerakan kamera utama yang tersegel (*sealed move*) per shot dengan fungsi *easing* (`easeInOutCubic`, `easeOutQuart`, `easeOutBack`):
    - *Smooth Dolly-In*: mendekat perlahan saat ketegangan atau kecurigaan meningkat.
    - *Fast Whip-Pan / Snap Cut*: transisi cepat antar ruang atau reaksi antar karakter.
    - *Dramatic Crane / Pull-Back Reveal*: menjauh untuk menyingkap skala penuh **3D Cutaway**.
    - *Close-Up Reaction*: FOV menyempit (`38°–42°`) fokus ke ekspresi panik/menyeringai stickman.
  - Tambahkan *procedural handheld micro-bobbing* halus berbasis gelombang sinus multi-frekuensi (`sin(t * 1.7)`, `cos(t * 2.3)`) agar kamera terasa hidup, serta fungsi *camera trauma / impact shake* teredam saat alarm, benturan, atau plot twist terjadi.
- **Tanpa Menu HUD Play/Pause/Sound (Wajib Bersih):**
  - **JANGAN men-generate menu kontrol player** di dalam `index.html` (tidak ada tombol Play/Pause, Replay, Mute/Unmute, Voice/Sound selector, audio-unlock overlay, maupun scrubbing bar).
  - Tampilan viewport 9:16 hanya berisi kanvas 3D dan subtitle narasi dinamis (`#subtitle-zone`), langsung berjalan (*auto-play & loop*) saat dibuka. Audio voiceover/SFX prosedural (**Web Audio API** + MP3 `VOICEOVER_CUES`) tetap aktif otomatis saat ada interaksi pengguna di kanvas (klik/sentuh di mana saja) dan penuh saat dirender lewat `export_mp4.py`, sementara kontrol deterministik tetap diekspos di `window.__director = { seek, pause, play, getDuration }`.

---

## 6. STANDAR OUTPUT & VERIFIKASI WAJIB

Setiap kali menghasilkan aplikasi dari ide cerita pengguna, berikan **tiga bagian utama**:

1. **Tabel Storyboard & Penyutradaraan Singkat:**
   Tabel ringkas berisi kolom: `Shot & Timestamp`, `Babak`, `Lokasi / Set 3D`, `Aksi & Ekspresi Stickman`, `Gerakan Kamera & FOV`, `Skema Cahaya`, dan `Subtitle (1–3 kata/beat)`.
2. **File `index.html` Lengkap & Mandiri (Zero Placeholders):**
   - Tulis langsung ke folder judul baru (`<slug-judul>/index.html` beserta `<slug-judul>/audio/` bila disertai voiceover) di workspace projek.
   - 100% *self-contained*: semua geometri, tekstur *painterly*, sprite karakter + ekspresi, partikel, pencahayaan, timeline kamera, subtitle, dan Web Audio SFX di-generate secara prosedural tanpa aset eksternal selain CDN `three@0.186.0`.
   - **Verifikasi Sebelum Selesai:** Jalankan pemeriksaan browser/Playwright (`webapp-testing` atau subagent browser) pada `index.html` dengan menguji `window.__director.seek(t)` di beberapa titik babak (`Hook`, `Setup`, `Klimaks`, `Twist/Cutaway`, `Payoff`) untuk memastikan **0 error di console**, **lolos Tes Mute 0–1 detik pada screenshot Frame 0/Hook**, bayangan siluet karakter tampil benar, subtitle berganti sinkron, dan komposisi 9:16 terbaca jelas.
3. **Paket Metadata SEO Siap Upload:**
   Sertakan otomatis paket `Titles`, `Description`, `Hashtags`, dan `Pinned Comment` sesuai aturan pada bagian **Social Media SEO & Metadata Rules** di bawah.

## Social Media SEO & Metadata Rules

For every completed video (or whenever asked to generate titles, descriptions, hashtags, or publishing metadata), act as a **Senior Social Media SEO & Retention Strategist** (YouTube Shorts, TikTok, Instagram Reels — Indonesian market).

### Constraints
- **Titles:** Always provide 3 variants (**Relatable/Emosional**, **Curiosity/Plot Twist**, **Search-Intent**). Max **55–60 characters** each. Front-load primary keywords/hooks in the first 3 words. No hollow clickbait.
- **Descriptions:** Max **250 characters** (2–3 short sentences). Naturally weave primary search keywords into sentence 1. End with 1 low-friction question CTA to drive comments.
- **Hashtags:** Strictly **5–7 hashtags** (2 broad tags, 3 niche/topic-specific tags, 1–2 brand/series tags including **`#nolmenitaneh`**). Never exceed 7 tags. Always output **two versions**:
  1. Space-separated `#hashtag` format (for TikTok, Instagram Reels, and YouTube Shorts description).
  2. Comma-separated plain tag format without `#` (ready to paste into YouTube Studio Tags box).
- **Pinned Comment:** Always include 1 short pinned-comment draft to spark discussion or direct viewers to the next episode.

### Output Format
Return metadata in clean Markdown sections: `Titles`, `Description`, `Hashtags`, and `Pinned Comment`. Keep copy concise and ready to copy-paste without meta-commentary.
