# Kamu dapat taruh script game mu di file ini.

# Deklarasikan gambar di bawah line ini, menggunakan pernyataan image.
# ========================================================================
# SMA KUSUMA BANGSA - VISUAL NOVEL INTERAKTIF
# Versi User-Friendly dengan Petunjuk Navigasi & Main Menu Background
# ========================================================================

# ----- PETUNJUK NAVIGASI (SPLASHSCREEN) -----
label splashscreen:
    scene black
    pause 1.0
    show text "SMA KUSUMA BANGSA\n\nVisual Novel Interaktif\n\n---\nPetunjuk Navigasi\n\n- Klik kiri / Tap layar = Lanjutkan dialog\n- Spasi / Enter = Lanjutkan dialog\n- Gulir mouse / Swipe = Baca ulang teks\n- Pilihan muncul di bagian bawah layar\n- Klik pilihan untuk memilih\n\nSelamat bermain!" with dissolve
    pause 8.0
    hide text with dissolve
    return

# ========================================================================
# PATH GAMBAR
# ========================================================================
image home_morning = "CHOICE ASSETS/background/rumah.png"
image gate = "CHOICE ASSETS/background/gerbang.png"
image classroom = "CHOICE ASSETS/background/kelas.png"
image corridor = "CHOICE ASSETS/background/koridor.png"
image canteen = "CHOICE ASSETS/background/kantin.png"
image garden = "CHOICE ASSETS/background/taman.png"
image library = "CHOICE ASSETS/background/perpus.png"
image bedroom = "CHOICE ASSETS/background/kamar.png"
image bk_room = "CHOICE ASSETS/background/bk.png"
image auditorium = "CHOICE ASSETS/background/auditorium.png"
image tutoring = "CHOICE ASSETS/background/tutor.png"
image application = "CHOICE ASSETS/background/laptop.png"
image home = "CHOICE ASSETS/background/rumah.png"
image kafe = "CHOICE ASSETS/background/kafe.png"
image main = "CHOICE ASSETS/background/mainmenu1.png"

# ----- MAIN MENU BACKGROUND (menggunakan gambar gerbang) -----
define gui.main_menu_background = "main"

# ----- DEFINISI GAMBAR (KARAKTER) -----
image niskala = "CHOICE ASSETS/character/niskala_smile.png"
image niskala smile = "CHOICE ASSETS/character/niskala_smile.png"
image niskala hai = "CHOICE ASSETS/character/niskala_hai.png"
image niskala sad = "CHOICE ASSETS/character/niskala_sad.png"
image niskala think = "CHOICE ASSETS/character/niskala_think.png"

image raka = "CHOICE ASSETS/character/raka.png"
image raka smile = "CHOICE ASSETS/character/raka_smile.png"
image raka laugh = "CHOICE ASSETS/character/raka_laugh.png"

image alya = "CHOICE ASSETS/character/alya_smile.png"
image alya serious = "CHOICE ASSETS/character/alya_serious.png"
image alya smile = "CHOICE ASSETS/character/alya_smile.png"

image dimas = "CHOICE ASSETS/character/dimas.png"
image dimas book = "CHOICE ASSETS/character/dimas_ipad or book.png"
image dimas think = "CHOICE ASSETS/character/dimas_think.png"

image pakarif = "CHOICE ASSETS/character/pakarif.png"
image pakarif serious = "CHOICE ASSETS/character/pakarif_serious.png"

image guru = "CHOICE ASSETS/character/guru or wali kelas or guru fisika.png"
image guru_fis = "CHOICE ASSETS/character/guru or wali kelas or guru fisika.png"
image wali = "CHOICE ASSETS/character/guru or wali kelas or guru fisika.png"
image guru_bing = "CHOICE ASSETS/character/guru bimbingan.png"

image ibu = "CHOICE ASSETS/character/ibu.png"
image ayah = "CHOICE ASSETS/character/ayah.png"
image kasek = "CHOICE ASSETS/character/kepala sekolah.png"
image teman_r = "CHOICE ASSETS/character/teman raka.png"
image siswa_a = "CHOICE ASSETS/character/siswa a,b.png"
image siswa_b = "CHOICE ASSETS/character/siswa a,b.png"
image teman = "CHOICE ASSETS/character/teman raka.png"

# ----- DEFINISI AUDIO (MENGGUNAKAN PATH LENGKAP) -----
define audio.morning = "CHOICE ASSETS/audio/morning.mp3"
define audio.school = "CHOICE ASSETS/audio/school_ambience.mp3"
define audio.tense = "CHOICE ASSETS/audio/tense moment.mp3"
define audio.happy = "CHOICE ASSETS/audio/happy achievement.mp3"
define audio.sad = "CHOICE ASSETS/audio/sad reflection.mp3"
define audio.end_good = "CHOICE ASSETS/audio/ending good.mp3"
define audio.end_bittersweet = "CHOICE ASSETS/audio/ending bittersweet.mp3"
define audio.end_bad = "CHOICE ASSETS/audio/ending bad.mp3"

define audio.click = "CHOICE ASSETS/audio/click.mp3"
define audio.typewriter = "CHOICE ASSETS/audio/typewriter.mp3"
define audio.notif = "CHOICE ASSETS/audio/notification.mp3"
define audio.bell = "CHOICE ASSETS/audio/school_bell.mp3"
define audio.book = "CHOICE ASSETS/audio/book_flip.mp3"
define audio.applause = "CHOICE ASSETS/audio/applause.mp3"

# ----- KARAKTER -----
define n = Character("Niskala", color="#ffffff")
define r = Character("Raka", color="#ffcc00")
define a = Character("Alya", color="#66ccff")
define d = Character("Dimas", color="#99ff99")
define p = Character("Pak Arif", color="#ff9966")
define g = Character("Guru", color="#cccccc")
define ibu = Character("Ibu Niskala", color="#ffb3b3")
define ayah = Character("Ayah Niskala", color="#b3b3ff")
define nar = Character("Narator", color="#aaaaaa")
define teman = Character("Teman", color="#bbbbbb")
define kasek = Character("Kepala Sekolah", color="#ffaa66")
define guru_fis = Character("Guru Fisika", color="#99ccff")
define guru_pemb = Character("Guru Pembina", color="#cccc99")
define siswa_a = Character("Siswa A", color="#dddddd")
define siswa_b = Character("Siswa B", color="#dddddd")
define teman_r = Character("Teman Raka", color="#ddbb88")
define wali = Character("Wali Kelas", color="#cc99ff")
define guru_bing = Character("Guru Bimbingan", color="#99cc99")
define admin = Character("Admin Pendaftaran", color="#99ccff")

# ----- VARIABEL GAME -----
default points_self_control = 0
default points_academic = 0
default points_integrity = 0
default points_emotional = 0
default points_social = 0
default friend = None
default pernah_bolos = False
default status_ptln = "belum"
default chosen_lomba = False
default lomba_jujur = False
default lomba_curang = False
default ikut_panitia = False
default nongkrong_ikut = False
default nongkrong_tidak = False
default pilihan_raka_kedua = None
default pilihan_alya_kedua = None
default pilihan_dimas_kedua = None
default nilai_uts = 0
default nilai_uas = 0
default sudah_belajar = False
default toefl_score = 0
default esai_draft = 0
default rekomendasi_guru = False
default portofolio_lengkap = False
default univ_choice = None
default application_status = "pending"
default bimbingan_intensif = False
default punya_sertifikat = False

# ----- FUNGSI BANTU -----
init python:
    def add_points(**kwargs):
        for key, val in kwargs.items():
            if key == "self_control":
                store.points_self_control += val
            elif key == "academic":
                store.points_academic += val
            elif key == "integrity":
                store.points_integrity += val
            elif key == "emotional":
                store.points_emotional += val
            elif key == "social":
                store.points_social += val
            elif key == "friend":
                store.friend = val
            elif key == "bolos":
                store.pernah_bolos = True
            elif key == "ptln":
                store.status_ptln = val
            elif key == "lomba":
                store.chosen_lomba = True
            elif key == "jujur":
                store.lomba_jujur = True
            elif key == "curang":
                store.lomba_curang = True
            elif key == "panitia":
                store.ikut_panitia = True
            elif key == "nongkrong_ikut":
                store.nongkrong_ikut = True
            elif key == "nongkrong_tidak":
                store.nongkrong_tidak = True
            elif key == "raka_kedua":
                store.pilihan_raka_kedua = val
            elif key == "alya_kedua":
                store.pilihan_alya_kedua = val
            elif key == "dimas_kedua":
                store.pilihan_dimas_kedua = val
            elif key == "nilai_uts":
                store.nilai_uts = val
            elif key == "nilai_uas":
                store.nilai_uas = val
            elif key == "belajar":
                store.sudah_belajar = True
            elif key == "toefl":
                store.toefl_score = val
            elif key == "esai":
                store.esai_draft = val
            elif key == "rekomendasi":
                store.rekomendasi_guru = True
            elif key == "portofolio":
                store.portofolio_lengkap = True
            elif key == "univ":
                store.univ_choice = val
            elif key == "app_status":
                store.application_status = val
            elif key == "bimbingan":
                store.bimbingan_intensif = True
            elif key == "sertifikat":
                store.punya_sertifikat = True

# ========================================================================
# PROLOG
# ========================================================================
label start:
    scene black
    play music audio.morning fadein 1.0
    nar "Hari pertama di SMA baru selalu terasa berat. Apalagi jika kamu harus pindah dari kota lain di tengah tahun ajaran."
    nar "Namaku Niskala Arunika. Aku baru saja pindah ke kota ini karena ayah mendapat tugas baru. Keluarga kami memutuskan untuk memulai hidup baru di sini."
    nar "Sekarang aku duduk di kelas 12.2, semester ganjil. Semua orang sudah punya kelompok pertemanan masing-masing. Aku datang sebagai orang asing."
    scene home_morning
    show ibu at center
    ibu "Niskala, sarapan dulu, Nak. Jangan lupa bawa bekal."
    hide ibu
    show niskala hai at center
    n "Iya, Bu. Aku sudah siap."
    hide niskala
    show ayah at center
    ayah "Nak, ayah tahu ini berat. Tapi ayah percaya kamu bisa beradaptasi. Ingat, pengalaman baru akan membentuk karaktermu."
    hide ayah
    show niskala hai at center
    n "Terima kasih, Yah. Aku akan mencoba yang terbaik."
    hide niskala
    nar "Aku melangkah keluar rumah dengan tas ransel berat berisi buku-buku baru. Jalan menuju sekolah terasa asing, tetapi aku bertekad untuk tidak menyerah."
    scene gate
    play music audio.school fadein 1.0
    nar "Gerbang SMA Kusuma Bangsa tampak megah. Ada banyak siswa berlalu-lalang, beberapa di antaranya saling menyapa dengan akrab."
    show niskala think at center
    n "(dalam hati) Ini dia... awal petualangan baruku."
    hide niskala
    jump day1_choice

# ========================================================================
# BAB 1 – HARI PERTAMA
# ========================================================================
label day1_choice:
    scene classroom
    play sound audio.bell
    nar "Bel masuk berbunyi. Niskala memasuki ruang kelas 12.2. Beberapa kursi sudah terisi, dan suasana terasa ramai."
    show wali at center
    wali "Selamat pagi, anak-anak. Kita kedatangan siswa baru. Silakan perkenalkan diri."
    hide wali
    show niskala smile at center
    n "Halo, nama saya Niskala Arunika. Saya pindahan dari Jakarta. Senang bertemu dengan kalian."
    hide niskala
    nar "Beberapa siswa berbisik, tetapi ada juga yang tersenyum ramah."
    show wali at center
    wali "Niskala, silakan pilih tempat duduk yang kosong."
    n "Baik, bu."
    hide wali
    menu:
        "Duduk bersama Raka (siswa populer)":
            $ add_points(friend="raka")
            jump day1_raka
        "Duduk bersama Alya (ketua OSIS)":
            $ add_points(friend="alya")
            jump day1_alya
        "Duduk bersama Dimas (siswa rajin)":
            $ add_points(friend="dimas")
            jump day1_dimas

label day1_raka:
    scene classroom
    nar "Niskala memilih bangku di samping Raka, siswa dengan postur tegap dan senyum ramah."
    show raka smile at center
    r "Hai, aku Raka. Kamu anak pindahan ya? Dari mana?"
    hide raka
    show niskala smile at center
    n "Dari Jakarta."
    hide niskala
    show raka smile at center
    r "Wah, Jakarta! Pasti seru di sana. Di sini mungkin lebih santai, tapi kita tetap punya banyak kegiatan."
    r "Kalau nanti jam istirahat, ikut ke kantin ya. Aku kenalin kamu ke teman-teman."
    hide raka
    show niskala smile at center
    n "Tentu, makasih."
    hide niskala
    show raka smile at center
    r "Oh iya, kamu suka main basket? Kita sering main sepulang sekolah."
    hide raka
    show niskala smile at center
    n "Aku suka olahraga, tapi belum pernah main basket."
    hide niskala
    show raka smile at center
    r "Nanti aku ajarin. Tenang aja, di sini asyik kok."
    hide raka
    nar "Niskala merasa sedikit lega karena disambut dengan hangat."
    jump day1_teacher_help

label day1_alya:
    scene classroom
    nar "Niskala memilih bangku di samping Alya, siswi dengan tatapan tajam dan aura kepemimpinan."
    show alya at center
    a "Halo, aku Alya. Kamu Niskala, kan?"
    hide alya
    show niskala smile at center
    n "Iya, benar. Senang bertemu."
    hide niskala
    show alya at center
    a "Aku ketua OSIS. Kalau kamu tertarik ikut organisasi, langsung aja bilang. Kami sedang butuh anggota baru untuk berbagai kegiatan."
    a "Apa kamu punya pengalaman organisasi sebelumnya?"
    hide alya
    show niskala smile at center
    n "Di Jakarta aku pernah ikut PMR, tapi tidak terlalu aktif."
    hide niskala
    show alya at center
    a "PMR itu bagus. Kita juga punya PMR di sini. Kamu bisa bergabung lagi."
    a "Oh ya, minggu depan ada sosialisasi OSIS. Mungkin kamu tertarik datang."
    hide alya
    show niskala smile at center
    n "Aku akan coba datang, terima kasih."
    hide niskala
    nar "Percakapan singkat namun mendalam. Niskala melihat Alya sebagai sosok yang tegas dan ambisius."
    jump day1_teacher_help

label day1_dimas:
    scene classroom
    nar "Niskala duduk di bangku samping Dimas, siswa yang sedang asyik belajar matematika lewat ipadnya."
    show dimas book at center
    n "Hai, boleh duduk di sini?"
    d "Oh, iya. Silakan. Aku Dimas."
    hide dimas
    show niskala smile at center
    n "Aku Niskala, baru pindah."
    hide niskala
    show dimas book at center
    d "Aku dengar tadi. Kamu suka sains?"
    hide dimas
    show niskala smile at center
    n "Iya, aku suka fisika dan biologi."
    hide niskala
    show dimas book at center
    d "Bagus. Kalau kamu butuh penjelasan materi, aku biasanya di perpustakaan. Kita bisa diskusi."
    hide dimas
    show niskala smile at center
    n "Terima kasih. Aku suka diskusi."
    hide niskala
    show dimas book at center
    d "Oh, dan hati-hati dengan Pak Budi untuk matematika. Soalnya sering menjebak."
    hide dimas
    nar "Niskala tersenyum. Ia merasa nyaman dengan suasana tenang di sekitar Dimas."
    jump day1_teacher_help

label day1_teacher_help:
    scene corridor
    nar "Setelah pelajaran selesai, guru terlihat membawa tumpukan buku."
    show guru at center
    g "Apakah ada yang bersedia membantu saya membawa buku-buku ini ke ruang guru?"
    hide guru
    menu:
        "Membantu":
            $ add_points(social=1)
            jump day1_help_yes
        "Tidak membantu":
            jump day1_help_no

label day1_help_yes:
    show niskala smile at center
    n "Biar saya bantu, Bu."
    hide niskala
    show guru at center
    g "Terima kasih. Saya sangat menghargai bantuanmu."
    hide guru
    nar "Di perjalanan, guru tersebut bercerita tentang sejarah sekolah dan memberitahu Niskala tentang perpustakaan yang bagus. Niskala merasa dihargai."
    jump day1_end

label day1_help_no:
    show niskala at center
    nar "Niskala tetap berjalan menuju kantin bersama siswa lain."
    n "(dalam hati) Mungkin ada siswa lain yang akan membantu."
    nar "Tapi ketika melihat guru itu sedikit kesulitan, ia merasa bersalah. Namun ia sudah terlanjur pergi."
    hide niskala
    jump day1_end

label day1_end:
    scene classroom
    play music audio.school
    nar "Hari pertama pun berakhir. Niskala mengemas tasnya, merenungkan semua yang terjadi."
    nar "Hari pertama sekolah telah selesai. Banyak kesan baru yang mulai terbentuk."
    scene gate
    show pakarif at center
    p "Kamu Niskala, kan? Anak pindahan dari Jakarta, saya Pak Arif guru bk kelas 12. Bagaimana hari pertamamu?"
    hide pakarif
    show niskala smile at center
    n "Cukup menyenangkan, Pak. Banyak teman baru."
    hide niskala
    show pakarif at center
    p "Bagus. Kalau ada masalah, jangan sungkan datang ke ruang BK, ya. Aku selalu siap membantu."
    hide pakarif
    show niskala smile at center
    n "Baik, Pak. Terima kasih."
    hide niskala
    nar "Niskala berjalan pulang dengan perasaan campur aduk. Ia tahu besok akan ada lebih banyak tantangan."
    jump day2_router

# ========================================================================
# BAB 2 – HARI KEDUA
# ========================================================================
label day2_router:
    scene classroom
    play music audio.school
    nar "Keesokan paginya, Niskala tiba lebih awal. Suasana kelas masih sepi, tetapi beberapa teman sudah datang."
    nar "Tergantung dengan siapa ia duduk kemarin, ia akan mengalami kejadian yang berbeda."
    if friend == "raka":
        jump day2_raka
    elif friend == "alya":
        jump day2_alya
    elif friend == "dimas":
        jump day2_dimas
    else:
        jump day2_bk

label day2_raka:
    scene classroom
    show raka laugh at center
    r "Niskala! Nanti jam pelajaran kita keluar sebentar, yuk. Ada sesuatu yang seru."
    hide raka
    show niskala at center
    n "Keluar kelas? Tapi ada pelajaran."
    hide niskala
    show raka laugh at center
    r "Tenang saja, cuma sebentar. Guru fisika biasanya telat."
    hide raka
    menu:
        "Ikut keluar kelas":
            $ add_points(social=1, self_control=-1, integrity=-1, bolos=True)
            jump day2_raka_yes
        "Tidak ikut, tetap di kelas":
            $ add_points(self_control=1, integrity=1)
            jump day2_raka_no

label day2_raka_yes:
    show niskala at center
    n "Baiklah."
    hide niskala
    nar "Mereka pergi ke kantin, membeli jajanan, dan mengobrol tentang rencana akhir pekan. Raka bercerita tentang kafe baru yang viral."
    nar "Saat kembali, guru fisika sudah masuk dan langsung memulai pelajaran. Niskala dan Raka diam-diam masuk dari belakang, tetapi guru melihat mereka."
    show guru_fis at center
    g "Niskala, Raka, kalian terlambat. Ini kedua kalinya dalam dua hari. Saya catat pelanggaran."
    hide guru_fis
    show raka at center
    r "Maaf, Bu. Tadi kami ke kamar mandi."
    hide raka
    show guru_fis at center
    g "Hmm, lain kali jangan sampai."
    hide guru_fis
    nar "Niskala merasa malu dan menyesal. Raka hanya tertawa kecil."
    jump day2_bk

label day2_raka_no:
    show niskala at center
    n "Maaf, aku lebih memilih tetap di kelas. Aku tidak ingin terlambat."
    hide niskala
    show raka at center
    r "Ya sudah, tidak masalah. Aku pergi sendiri."
    hide raka
    nar "Raka pergi sendiri, terlihat sedikit kecewa. Niskala tetap di kelas dan membaca buku pelajaran. Ketika bel berbunyi, guru masuk tepat waktu dan Niskala siap mengikuti pelajaran."
    nar "Raka kembali tepat sebelum bel masuk. Ia terlihat sedikit kesal, tetapi tidak mengatakan apa-apa."
    jump day2_bk

label day2_alya:
    scene classroom
    show alya smile at center
    a "Niskala, hari ini ada sosialisasi OSIS di aula. Kamu mau ikut? Acaranya jam istirahat pertama."
    hide alya
    show niskala at center
    n "Sosialisasi OSIS? Apa yang dibahas?"
    hide niskala
    show alya smile at center
    a "Kita akan menjelaskan program kerja, dan ada pendaftaran pengurus baru. Ini kesempatan bagus untukmu."
    hide alya
    menu:
        "Ikut sosialisasi OSIS":
            $ add_points(social=1, academic=1)
            jump day2_alya_yes
        "Tidak ikut, istirahat":
            jump day2_alya_no

label day2_alya_yes:
    show niskala at center
    n "Aku ikut."
    hide niskala
    show alya smile at center
    a "Bagus! Ayo, kita ke aula."
    hide alya
    scene auditorium
    nar "Niskala mengikuti Alya ke aula. Di sana, ia melihat banyak siswa antusias. Alya memandu sosialisasi dengan lancar. Niskala tertarik dan mendaftar sebagai calon pengurus."
    show alya smile at center
    a "Keputusan tepat. Aku yakin kamu bisa berkontribusi."
    hide alya
    show niskala at center
    n "Terima kasih, Alya."
    hide niskala
    jump day2_bk

label day2_alya_no:
    show niskala at center
    n "Maaf, Alya. Aku butuh istirahat. Mungkin lain kali."
    hide niskala
    show alya smile at center
    a "Tidak apa-apa. Kalau berubah pikiran, bilang saja."
    hide alya
    nar "Niskala menghabiskan istirahat di taman, menikmati ketenangan. Ia melihat sekilas Alya yang sedang sibuk di aula."
    jump day2_bk

label day2_dimas:
    scene library
    show dimas book at center
    d "Niskala, perpustakaan baru saja buka. Mau lihat-lihat? Katanya ada koleksi buku sains terbaru."
    hide dimas
    show niskala at center
    n "Wah, menarik! Aku suka sains."
    hide niskala
    menu:
        "Pergi ke perpustakaan":
            $ add_points(academic=3, emotional=1, integrity=1)
            jump day2_dimas_yes
        "Tidak pergi, bersih-bersih kelas":
            $ add_points(self_control=1, social=1)
            jump day2_dimas_no

label day2_dimas_yes:
    show niskala at center
    n "Ayo, Dimas."
    hide niskala
    nar "Mereka pergi ke perpustakaan. Dimas menunjukkan rak-rak buku dan memberikan rekomendasi. Niskala meminjam dua buku tentang fisika dan biologi."
    play sound audio.book
    show dimas book at center
    d "Kamu cepat membaca. Kita bisa diskusi nanti."
    hide dimas
    show niskala at center
    n "Aku suka diskusi. Terima kasih, Dimas."
    hide niskala
    jump day2_bk

label day2_dimas_no:
    show niskala at center
    n "Maaf, Dimas. Aku harus membantu membersihkan kelas. Tugas piket."
    hide niskala
    show dimas book at center
    d "Oh, baik. Lain kali, ya."
    hide dimas
    nar "Niskala membersihkan kelas bersama beberapa teman. Mereka bercanda dan saling membantu. Niskala merasa senang karena bisa berkontribusi."
    jump day2_bk

label day2_bk:
    scene bk_room
    play music audio.sad fadein 1.0
    nar "Di penghujung hari, Pak Arif memanggil Niskala ke ruang BK. Ruangnya nyaman, dengan sofa dan rak buku."
    show pakarif at center
    p "Silakan duduk, Niskala. Bagaimana dua hari pertamamu?"
    hide pakarif
    show niskala at center
    n "Cukup baik, Pak. Aku mulai mengenal teman-teman."
    hide niskala
    show pakarif at center
    p "Apa yang paling berkesan?"
    hide pakarif
    show niskala at center
    n "Hmm... Aku belajar bahwa setiap pilihan membawa konsekuensi. Kadang aku merasa bimbang."
    hide niskala
    show pakarif at center
    p "Itu wajar. Di usiamu, kamu akan sering dihadapkan pada pilihan. Yang penting adalah kamu sadar akan dampaknya."
    p "Menurutmu, apakah keputusan yang kamu ambil selama ini sudah mendekatkanmu pada tujuanmu?"
    hide pakarif
    show niskala at center
    $ tujuan = renpy.input("Masukkan tujuanmu di sini:", length=50)
    n "[tujuan]"
    pause
    hide niskala
    show pakarif at center
    p "Tidak semua keputusan bisa langsung dinilai benar atau salah."
    p "Yang penting adalah bagaimana kita belajar dari konsekuensinya."
    p "Karena apapun yang kita lakukan hari ini adalah apa yang akan kita tuai nantinya."
    p "Jangan sia-siakan masa SMA-mu, silahkan bersosialisasi dan bersenang-senang dengan teman-teman."
    p "Tapi jangan lupa untuk persiapkan masa depanmu. Era SMA itu sangat singkat, sebentar lagi kalian sudah harus mempersiapkan perguruan tinggi."
    n "Baik pak saya mengerti. Tapi saya belum yakin tentang tujuan saya kedepannya. Saya rasa masih terlalu awal."
    hide niskala
    show pakarif at center
    p "Tidak masalah. Yang terpenting adalah kamu belajar dari setiap pengalaman."
    p "Niskala, aku ingin kamu tahu, masa depanmu tidak ditentukan oleh satu keputusan, tetapi oleh serangkaian keputusan yang konsisten."
    nar "Niskala mengangguk. Ia merasa lega bisa berbicara dengan Pak Arif."
    hide pakarif
    show niskala at center
    n "Terima kasih, Pak. Aku akan berusaha lebih baik."
    hide niskala
    show pakarif at center
    p "Aku percaya padamu. Ingat, ruang BK selalu terbuka untukmu."
    hide pakarif
    nar "Niskala keluar dari ruang BK dengan pikiran yang lebih jernih."
    jump ch3_ptln

# ========================================================================
# BAB 3 – PERSIMPANGAN
# ========================================================================
label ch3_ptln:
    scene classroom
    play music audio.school
    nar "Sudah hampir satu bulan berlalu. Niskala mulai terbiasa dengan rutinitas sekolah: upacara hari Senin, pelajaran, tugas kelompok, dan istirahat di kantin."
    nar "Ia sudah mulai akrab dengan beberapa teman, meskipun masih ada rasa canggung."
    nar "Hari itu, Pak Arif masuk dengan membawa berkas-berkas."
    show pakarif at center
    p "Selamat pagi, semuanya. Hari ini sekolah resmi membuka pendaftaran Program Pembinaan PTLN."
    nar "Suasana kelas langsung menjadi lebih hidup. Program ini adalah kesempatan untuk mendapatkan pembinaan khusus menuju universitas favorit."
    p "Siswa yang lolos akan mendapatkan pembinaan khusus hingga akhir semester 2 di kelas dua belas. Penilaiannya bukan hanya berdasarkan nilai akademik, tetapi juga sikap, tanggung jawab, dan pengambilan keputusan."
    nar "Ucapan itu membuat kelas mendadak hening."
    hide pakarif
    show raka at center
    r "Wah... anak-anak rajin pasti senang."
    hide raka
    show alya at center
    a "Kesempatan seperti ini tidak datang dua kali."
    hide alya
    show dimas at center
    d "Aku sudah menunggu pengumuman ini sejak lama."
    hide dimas
    nar "Niskala menatap lembar informasi. Ia merasa tertantang."
    show niskala think at center
    n "(dalam hati) Program PTLN... mungkin inilah jalanku."
    hide niskala
    jump ch3_router

label ch3_router:
    if friend == "raka":
        jump ch3_raka
    elif friend == "alya":
        jump ch3_alya
    elif friend == "dimas":
        jump ch3_dimas
    else:
        jump ch3_bk

# ========================================================================
# CABANG RAKA
# ========================================================================
label ch3_raka:
    scene canteen
    play music audio.school
    nar "Saat istirahat, Raka langsung menghampiri Niskala di kantin."
    show raka smile at center
    r "Nil, akhir pekan ini kita nongkrong di kafe baru, yuk! Tempatnya lagi viral."
    hide raka
    show niskala at center
    n "Tapi, aku ada tugas esai PTLN yang harus dikumpulkan minggu depan."
    hide niskala
    show raka smile at center
    r "Ah, santai aja. Esai itu bisa dikerjakan nanti. Kita butuh refreshing."
    hide raka
    nar "Niskala melihat teman-teman Raka yang sudah menunggu di luar. Mereka tampak antusias."
    menu:
        "Ikut nongkrong (mengabaikan tugas)":
            $ add_points(social=1, academic=-1, self_control=-1, integrity=-1, nongkrong_ikut=True)
            jump ch3_raka_yes
        "Tidak ikut, fokus mengerjakan tugas":
            $ add_points(academic=3, self_control=1, integrity=2, nongkrong_tidak=True)
            jump ch3_raka_no

label ch3_raka_yes:
    scene kafe
    show niskala at center
    n "Oke, aku ikut."
    hide niskala
    nar "Sabtu sore, Niskala pergi ke kafe bersama Raka dan kelompoknya. Suasana kafe ramai, dengan musik dan dekorasi yang instagramable."
    play music audio.tense fadein 0.5
    show raka laugh at center
    r "Nah, gini dong! Sesekali jangan mikirin sekolah terus."
    hide raka
    show niskala at center
    n "Hehe... iya juga."
    hide niskala
    nar "Mereka mengobrol, bermain gim di ponsel, dan berfoto. Niskala merasa senang bisa diterima di kelompok ini."
    nar "Namun, di tengah acara, ponsel Niskala bergetar."
    play sound audio.notif
    nar "Ada pesan dari Alya."
    show alya serious at center
    a "Niskala, Pak Arif mencari peserta PTLN. Ada pengarahan tambahan hari ini."
    a "Kamu di mana? Semua peserta hadir."
    hide alya
    nar "Niskala panik. Ia sama sekali tidak tahu ada pengarahan."
    show niskala sad at center
    n "Raka, aku harus pergi. Ada pengarahan PTLN."
    hide niskala
    show raka at center
    r "Ah, lewatkan saja. Ini baru pertama kali. Tidak akan ada masalah."
    hide raka
    nar "Niskala ragu, tetapi akhirnya tetap tinggal. Saat pulang, ia mendapat pesan dari grup kelas bahwa pengarahan itu sangat penting."
    jump raka_yes_senin

label raka_yes_senin:
    scene classroom
    play music audio.tense
    nar "Pagi Senin, suasana kelas terasa tegang. Pak Arif berdiri di depan."
    show pakarif serious at center
    p "Kemarin saya mengadakan pengarahan tambahan. Sayangnya ada beberapa siswa yang tidak hadir. Saya ingatkan, kehadiran adalah bagian dari komitmen."
    p "Niskala, setelah pelajaran selesai, temui saya."
    hide pakarif
    nar "Niskala menunduk. Beberapa teman berbisik."
    show siswa_a at center
    siswa_a "Katanya dia peserta favorit."
    hide siswa_a
    show siswa_b at center
    siswa_b "Kok malah nggak datang?"
    hide siswa_b
    nar "Niskala merasa malu dan tidak nyaman."
    jump raka_yes_bk

label raka_yes_bk:
    scene bk_room
    play music audio.sad
    show pakarif serious at center
    p "Saya tidak marah. Tapi peserta PTLN harus bisa menentukan prioritas. Kamu kehilangan informasi penting mengenai seleksi. Sekarang kamu harus mengejar materi yang sudah dijelaskan."
    hide pakarif
    nar "Keluar dari ruang BK, Raka menghampirinya."
    show raka at center
    r "Maaf ya..."
    hide raka
    show niskala sad at center
    n "Bukan salahmu. Aku sendiri yang memilih."
    hide niskala
    nar "Niskala sadar bahwa keputusannya berdampak."
    jump raka_yes_choice2

label raka_yes_choice2:
    scene classroom
    play music audio.tense
    nar "Beberapa minggu kemudian, Raka kembali mengajak Niskala nongkrong. Tugas PTLN semakin menumpuk."
    show raka at center
    menu:
        "Terus ikut ajakan Raka":
            $ add_points(social=1, academic=-1, self_control=-1, integrity=-1, raka_kedua="ikut")
            jump raka_continue_yes
        "Fokus pada PTLN":
            $ add_points(academic=1, self_control=1, social=-1, raka_kedua="tidak")
            jump raka_continue_no

label raka_continue_yes:
    nar "Niskala terus mengikuti ajakan Raka. Ia sering bolos belajar, tugas menumpuk, dan nilai ujian hariannya menurun."
    play music audio.sad
    scene bk_room
    nar "Pak Arif memanggilnya lagi."
    show pakarif serious at center
    p "Niskala, nilai akademikmu turun. Saya tidak bisa merekomendasikanmu untuk PTLN jika ini terus berlanjut."
    hide pakarif
    show niskala sad at center
    n "Saya akan berusaha, Pak."
    hide niskala
    show pakarif serious at center
    p "Bukan hanya berusaha, tetapi harus ada perubahan nyata."
    hide pakarif
    nar "Namun, kebiasaan itu sudah menjadi sulit diubah. Saat pengumuman PTLN tiba, nama Niskala tidak ada dalam daftar."
    show raka at center
    r "Nil, maaf ya. Aku ikut campur terlalu banyak."
    hide raka
    show niskala sad at center
    n "Bukan salahmu. Aku yang memilih."
    hide niskala
    $ add_points(ptln="gagal")
    jump bab4_prep_univ

label raka_continue_no:
    nar "Niskala mulai mengurangi pertemuan dengan Raka. Ia mengatakan bahwa ia perlu fokus pada sekolah."
    show raka at center
    r "Serius? Kamu jadi jarang main."
    hide raka
    show niskala at center
    n "Iya, Rak. Aku harus mengejar target PTLN."
    hide niskala
    show raka at center
    r "Baiklah, kalau itu maumu. Tapi jangan lupa, aku tetap temanmu."
    hide raka
    nar "Niskala mulai belajar keras. Ia mengejar semua tugas dan nilai akademiknya naik. Namun, hubungannya dengan Raka dan kelompoknya menjadi renggang."
    nar "Di akhir semester, ia berhasil mempertahankan nilai akademik yang baik dan mendapatkan rekomendasi dari Pak Arif."
    show pakarif smile at center
    p "Niskala, kamu menunjukkan perkembangan yang baik. Saya merekomendasikanmu untuk PTLN."
    hide pakarif
    show niskala smile at center
    n "Terima kasih, Pak."
    hide niskala
    $ add_points(ptln="rekomendasi")
    jump bab4_prep_univ

label ch3_raka_no:
    scene classroom
    show niskala at center
    n "Maaf, Raka. Aku tidak bisa ikut kali ini. Aku harus menyelesaikan esai PTLN."
    hide niskala
    show raka at center
    r "Serius? Kamu gak ikut? Padahal bakal seru."
    hide raka
    show niskala at center
    n "Iya, maaf. Lain kali, ya."
    hide niskala
    nar "Raka pergi dengan sedikit kecewa. Niskala menghabiskan akhir pekan untuk mengerjakan esai dan tugas lainnya. Proposalnya selesai dengan baik."
    nar "Namun, ia mulai merasa kesepian. Teman-temannya sering membicarakan acara yang ia lewatkan."
    nar "Pak Arif memanggilnya."
    show pakarif at center
    p "Niskala, nilai akademikmu bagus, tapi aku perhatikan kamu sering sendiri. Ada masalah?"
    hide pakarif
    show niskala at center
    n "Tidak, Pak. Hanya... terkadang aku harus memilih antara belajar dan bersosialisasi."
    hide niskala
    show pakarif at center
    p "Itu dilema yang wajar. Tapi ingat, keseimbangan adalah kunci. Jangan sampai kamu kehilangan kedua-duanya."
    hide pakarif
    nar "Niskala merenung. Ia mulai mencoba menemukan waktu untuk bersosialisasi tanpa mengorbankan belajar."
    nar "Akhirnya, ia berhasil lolos PTLN dan juga memiliki beberapa teman dekat."
    $ add_points(ptln="lolos")
    jump bab4_prep_univ

# ========================================================================
# CABANG ALYA
# ========================================================================
label ch3_alya:
    scene garden
    play music audio.school
    nar "Di taman sekolah, Alya mengajak Niskala duduk di bangku taman."
    show alya smile at center
    a "Niskala, seleksi panitia Seminar Pendidikan besok. Kamu harus ikut, ini kesempatan besar."
    hide alya
    show niskala at center
    n "Tapi aku masih belum siap, Alya."
    hide niskala
    show alya smile at center
    a "Kamu punya potensi. Aku melihatmu di OSIS. Kamu bisa mengatur waktu dan berbicara di depan umum."
    hide alya
    nar "Niskala mempertimbangkan. Jika ikut, ia akan sibuk dan mungkin mengorbankan belajar. Jika tidak, ia kehilangan pengalaman."
    menu:
        "Ikut menjadi panitia seminar":
            $ add_points(social=1, integrity=1, academic=4, self_control=-1, panitia=True)
            jump ch3_alya_yes
        "Tidak ikut, fokus belajar":
            $ add_points(academic=2, self_control=1, social=-1, integrity=-1)
            jump ch3_alya_no

label ch3_alya_yes:
    show niskala at center
    n "Baik, aku ikut."
    hide niskala
    show alya smile at center
    a "Bagus! Aku yakin kita bisa sukses."
    hide alya
    nar "Niskala terjun ke persiapan seminar. Ia membantu koordinasi, mendesain spanduk, dan mengatur jadwal. Semua berjalan lancar sampai malam sebelum seminar."
    show dimas book at center
    d "Niskala, besok ada kuis fisika. Aku dengar soalnya sulit. Kamu sudah belajar?"
    hide dimas
    show niskala at center
    n "Belum, aku sibuk seminar."
    hide niskala
    show dimas book at center
    d "Hati-hati, Nil. Jangan sampai nilai akademikmu turun."
    hide dimas
    nar "Niskala mengabaikan peringatan Dimas. Ia fokus pada seminar yang sukses besar. Namun, kuis fisika keesokan harinya membuat nilainya anjlok."
    play music audio.sad
    nar "Pak Arif memanggilnya."
    show pakarif serious at center
    p "Niskala, nilai fisika kamu turun. Saya tahu kamu sibuk dengan seminar, tapi ingat, PTLN juga menilai akademik."
    hide pakarif
    show niskala sad at center
    n "Saya menyesal, Pak. Saya kewalahan."
    hide niskala
    show pakarif serious at center
    p "Kamu harus belajar mengatur prioritas. Ambil pelajaran dari ini."
    hide pakarif
    nar "Niskala mulai menyeimbangkan kegiatan. Ia tetap aktif di OSIS tetapi juga menyisihkan waktu belajar. Akhirnya, ia berhasil mempertahankan nilai dan lolos PTLN."
    $ add_points(ptln="lolos")
    jump bab4_prep_univ

label ch3_alya_no:
    show niskala at center
    n "Maaf, Alya. Aku tidak bisa ikut. Aku harus mempersiapkan ujian dan esai PTLN."
    hide niskala
    show alya smile at center
    a "Kamu yakin? Ini kesempatan emas."
    hide alya
    show niskala at center
    n "Iya, aku sudah mengambil keputusan."
    hide niskala
    show alya smile at center
    a "Baiklah. Semoga keputusanmu tepat."
    hide alya
    nar "Niskala fokus pada akademik dan berhasil mendapatkan nilai bagus. Namun, ia melewatkan pengalaman organisasi yang penting."
    nar "Saat pengumuman PTLN, ia lolos, tetapi dalam wawancara, ia kurang memiliki pengalaman kepemimpinan yang cukup."
    show pakarif serious at center
    p "Niskala, nilai akademikmu bagus, tetapi kami juga mencari siswa yang aktif dan berorganisasi. Nilaimu cukup, tetapi ada kandidat lain yang lebih unggul."
    hide pakarif
    nar "Niskala tidak mendapatkan rekomendasi utama, tetapi tetap bisa masuk universitas melalui jalur mandiri."
    $ add_points(ptln="rekomendasi")
    jump bab4_prep_univ

# ========================================================================
# CABANG DIMAS
# ========================================================================
label ch3_dimas:
    scene library
    play music audio.school
    nar "Di perpustakaan, Dimas membawa brosur lomba penelitian."
    show dimas book at center
    d "Niskala, aku dapat info lomba penelitian nasional tentang inovasi sosial. Mau ikut tim denganku?"
    hide dimas
    show niskala at center
    n "Lomba penelitian? Aku belum pernah ikut lomba seperti ini."
    hide niskala
    show dimas book at center
    d "Kita belajar bersama. Aku yakin kita bisa. Tema kali ini tentang sampah plastik di perkotaan. Kita bisa buat proposal yang kuat."
    hide dimas
    nar "Niskala melihat brosur itu. Ada hadiah besar dan kesempatan untuk mempublikasikan hasil."
    menu:
        "Ikut lomba":
            $ add_points(academic=5, integrity=1, emotional=1, lomba=True)
            jump ch3_dimas_yes
        "Tidak ikut, takut gagal":
            $ add_points(academic=-1, integrity=-1, emotional=-1)
            jump ch3_dimas_no

label ch3_dimas_yes:
    show niskala at center
    n "Oke, aku ikut."
    hide niskala
    show dimas book at center
    d "Bagus! Kita mulai minggu depan."
    hide dimas
    nar "Mereka mulai mengerjakan penelitian. Niskala belajar banyak tentang metodologi dan analisis data. Namun, di tengah jalan, ia menemukan data yang mirip dengan penelitian orang lain."
    nar "Ia tergoda untuk menyalin data tersebut agar pekerjaan cepat selesai."
    menu:
        "Tetap jujur (mengerjakan sendiri)":
            $ add_points(integrity=2, self_control=1, academic=1, jujur=True, sertifikat=True)
            jump dimas_yes_jujur
        "Menyalin data (plagiarisme)":
            $ add_points(integrity=-3, self_control=-1, academic=-3, curang=True)
            jump dimas_yes_curang

label dimas_yes_jujur:
    nar "Niskala memilih kejujuran. Ia bekerja keras mengumpulkan data sendiri. Hasil penelitian mereka orisinal dan mendapat pujian dari juri, meskipun hanya juara ketiga."
    show dimas at center
    d "Kita tidak menang, tapi kita bisa bangga karena itu karya kita."
    hide dimas
    show niskala smile at center
    n "Aku setuju. Pengalaman ini sangat berharga."
    hide niskala
    nar "Berkat penelitian ini, Niskala berhasil mengikuti pembinaan PTLN di sekolahnya."
    $ add_points(ptln="lolos")
    jump bab4_prep_univ

label dimas_yes_curang:
    nar "Niskala menyalin data. Penelitian mereka mendapat nilai bagus dan masuk nominasi juara. Namun, guru pembimbing mencurigai ketidaksesuaian data."
    play music audio.tense
    nar "Setelah investigasi, terbukti ada plagiarisme. Nama mereka dicoret, dan Niskala mendapat peringatan keras."
    show pakarif serious at center
    p "Niskala, saya sangat kecewa. Integritas adalah hal yang paling penting dalam dunia akademik."
    hide pakarif
    show niskala sad at center
    n "Saya menyesal, Pak."
    hide niskala
    nar "Akibatnya, Niskala tidak bisa mengikuti PTLN dan portofolionya ternoda. Universitas impiannya menolak lamarannya."
    $ add_points(ptln="gagal")
    jump bad_ending_dimas

label ch3_dimas_no:
    show niskala at center
    n "Maaf, Dimas. Aku tidak berani. Aku takut gagal."
    hide niskala
    show dimas book at center
    d "Sayang sekali. Ini kesempatan bagus. Tapi, keputusan ada di tanganmu."
    hide dimas
    nar "Niskala melewatkan lomba. Ia tetap fokus pada belajar dan mendapatkan nilai tinggi. Namun, saat mendaftar universitas, ia kekurangan prestasi non-akademik."
    nar "Ia tidak lolos ke universitas pilihan pertama, tetapi ia memilih jalur lain dan tetap bisa kuliah."
    nar "Ia menyesali ketidakberaniannya, tetapi belajar untuk lebih berani di masa depan."
    $ add_points(ptln="rekomendasi")
    jump bab4_prep_univ

# ========================================================================
# BAB 4 – PERSIAPAN UNIVERSITAS
# ========================================================================
label bab4_prep_univ:
    scene bk_room
    play music audio.sad fadein 1.0
    nar "Setelah melewati berbagai keputusan, kini tiba saatnya Niskala mempersiapkan diri untuk melanjutkan pendidikan ke perguruan tinggi."
    show pakarif at center
    p "Niskala, sekarang kita bicarakan tentang rencana kuliahmu. Kamu sudah punya gambaran ingin kuliah di mana?"
    hide pakarif
    show niskala at center
    n "Aku ingin mencoba ke luar negeri, Pak. Mungkin Singapura atau Australia. Tapi aku juga mempertimbangkan universitas negeri di dalam negeri sebagai cadangan."
    hide niskala
    show pakarif at center
    p "Bagus! Tapi persiapannya tidak mudah. Kamu perlu mempersiapkan berbagai hal: nilai akademik, surat rekomendasi, esai motivasi, sertifikat prestasi, dan hasil tes bahasa Inggris."
    nar "Pak Arif menjelaskan secara rinci persyaratan pendaftaran universitas luar negeri."
    hide pakarif

    if status_ptln == "lolos":
        show pakarif at center
        p "Karena kamu lolos pembinaan PTLN, kamu memiliki keunggulan. Nilaimu bagus dan pengalamanmu beragam. Tapi tetap, persaingan ketat."
        hide pakarif
    elif status_ptln == "rekomendasi":
        show pakarif at center
        p "Kamu mendapat rekomendasi, tapi masih ada kekurangan di beberapa aspek. Kita perlu bekerja lebih keras untuk melengkapi portofoliomu."
        hide pakarif
    else:
        show pakarif at center
        p "Kamu tidak lolos PTLN, tapi itu bukan akhir segalanya. Masih ada jalur mandiri. Kita harus fokus pada perbaikan nilai dan pengalaman."
        hide pakarif

    menu:
        "Mengikuti bimbingan belajar intensif":
            $ add_points(bimbingan=True, toefl=640, esai=2)
            jump prep_bimbingan
        "Belajar mandiri dengan buku dan internet":
            $ add_points(toefl=590, esai=1)
            jump prep_mandiri

label prep_bimbingan:
    scene tutoring
    play music audio.happy
    nar "Niskala mendaftar di lembaga bimbingan 'EduGlobal'. Di sana ia belajar strategi mengerjakan tes TOEFL, menulis esai, dan mempersiapkan wawancara."
    show guru_bing at center
    guru_bing "Niskala, esai personal statement adalah kunci. Kamu harus menceritakan perjalanan hidupmu dengan jujur dan menarik. Ceritakan tantangan yang kamu hadapi dan bagaimana kamu mengatasinya."
    hide guru_bing
    show niskala think at center
    n "Saya bisa menceritakan pengalaman pindah sekolah dan beradaptasi."
    hide niskala
    show guru_bing at center
    guru_bing "Itu bagus. Tapi jangan lupa untuk menyoroti nilai-nilai yang kamu pegang, seperti integritas dan ketekunan."
    hide guru_bing
    nar "Niskala rajin mengikuti bimbingan dan berlatih menulis esai setiap hari. Ia juga mengikuti try out TOEFL dan mendapatkan skor yang terus meningkat."
    jump prep_dokumen

label prep_mandiri:
    scene bedroom
    play music audio.sad
    nar "Niskala memilih untuk belajar mandiri. Ia membeli buku persiapan TOEFL dan mencari contoh esai di internet."
    nar "Ia sering begadang untuk berlatih soal-soal tes, tetapi terkadang merasa kesulitan tanpa bimbingan."
    show niskala think at center
    n "(dalam hati) Semoga usahaku cukup..."
    hide niskala
    nar "Setelah beberapa minggu, ia mengikuti tes TOEFL secara mandiri di pusat tes resmi."
    jump prep_dokumen

label prep_dokumen:
    scene classroom
    play music audio.school
    nar "Selain nilai tes, Niskala juga harus mengumpulkan dokumen-dokumen penting."
    show pakarif at center
    p "Kamu perlu surat rekomendasi dari guru. Saya bisa memberikannya untukmu, tetapi saya ingin melihat perkembanganmu selama ini."
    hide pakarif
    show niskala smile at center
    n "Terima kasih, Pak. Saya sudah menyiapkan portofolio."
    hide niskala
    nar "Niskala mengumpulkan semua sertifikat yang ia dapatkan: sertifikat lomba, piagam OSIS, dan surat penghargaan lainnya."

    if lomba_jujur:
        show dimas book at center
        d "Sertifikat penelitian kita sangat bagus, Niskala. Ini akan menjadi nilai tambah."
        hide dimas
        show niskala smile at center
        n "Terima kasih, Dimas."
        hide niskala
        $ add_points(sertifikat=True)
    elif lomba_curang:
        nar "Sayangnya, Niskala tidak memiliki sertifikat lomba karena kasus plagiarisme. Ia hanya bisa mengandalkan nilai akademik."
        show niskala sad at center
        n "(dalam hati) Andai aku tidak melakukan kesalahan itu..."
        hide niskala
        $ add_points(sertifikat=False)
    elif ikut_panitia:
        nar "Niskala memiliki pengalaman organisasi yang cukup dari OSIS, meskipun tidak ada sertifikat lomba."
        $ add_points(sertifikat=False)
    else:
        nar "Niskala hanya memiliki beberapa sertifikat dari kegiatan OSIS dan PMR. Ia merasa kurang kompetitif."
        $ add_points(sertifikat=False)

    if rekomendasi_guru == False:
        show pakarif at center
        p "Saya akan memberikan surat rekomendasi untukmu. Tapi ingat, ini berdasarkan apa yang saya lihat selama ini. Jangan sia-siakan."
        hide pakarif
        $ add_points(rekomendasi=True)

    jump prep_pilih_univ

label prep_pilih_univ:
    scene home
    play music audio.school
    nar "Niskala membuka situs pendaftaran universitas pilihannya."
    show niskala think at center
    n "Aku ingin mengejar mimpiku di University of Melbourne."
    hide niskala
    menu:
        "Memilih University of Melbourne Australia sebagai prioritas utama":
            $ add_points(univ="University of Melbourne")
            jump prep_nus

label prep_nus:
    scene application
    nar "Niskala mengisi formulir pendaftaran UoM secara online. Ia harus mengunggah semua dokumen, termasuk esai personal statement."
    nar "Esai yang ia tulis berjudul 'Finding My Place: A Journey of Adaptation and Growth'."
    show niskala smile at center
    n "Semoga esai ini cukup kuat untuk meyakinkan mereka."
    hide niskala
    nar "Setelah mengirimkan aplikasi, Niskala harus menunggu selama 2-3 bulan untuk hasilnya."
    $ add_points(app_status="submitted")
    jump prep_waiting

label prep_waiting:
    scene home
    play music audio.sad
    nar "Masa penantian adalah yang paling menegangkan. Niskala sering membuka email dan portal pendaftaran setiap hari."
    nar "Ia mencoba tetap tenang, tetapi pikiran selalu melayang pada hasil yang akan datang."
    show niskala think at center
    n "(dalam hati) Apakah aku sudah melakukan yang terbaik? Apakah semua usaha ini cukup?"
    hide niskala
    nar "Pak Arif memberinya nasihat."
    show pakarif at center
    p "Niskala, kamu sudah berusaha keras. Apapun hasilnya, ini adalah pembelajaran berharga. Kamu sudah tumbuh menjadi pribadi yang lebih matang."
    hide pakarif
    nar "Akhirnya, suatu pagi, email masuk..."
    jump result_decision

# ========================================================================
# KEPUTUSAN AKHIR
# ========================================================================
label result_decision:
    if points_academic >= 3 and points_integrity >= 1 and toefl_score >= 600 and (lomba_jujur or ikut_panitia) and status_ptln != "gagal":
        jump good_ending_success
    elif points_academic >= 2 and points_integrity >= 1 and toefl_score >= 500 and status_ptln != "gagal":
        jump bittersweet_ending_alternative
    else:
        jump bad_ending_fail

# ========================================================================
# GOOD ENDING
# ========================================================================
label good_ending_success:
    scene bedroom
    play music audio.happy
    nar "Niskala membuka email dari UoM. Tangannya gemetar."
    nar "Subject: Admission Decision – University of Melbourne"
    nar "Dear Ms. Niskala Arunika,"
    nar "We are pleased to inform you that you have been offered admission to the University of Melbourne for the Bachelor of Computing in Computer Science programme."
    nar "Your application demonstrated strong academic performance, personal growth, leadership experience, and commitment to continuous learning."
    nar "We look forward to welcoming you to the University of Melbourne community."
    nar "Congratulations once again on your achievement."
    nar "Warm regards, Office of Admissions, University of Melbourne"
    show niskala smile at center
    n "Aku diterima, Yah, Bu!"
    hide niskala
    show ibu at center
    ibu "Kami bangga padamu, Nak."
    hide ibu
    show ayah at center
    ayah "Ini semua berkat kerja kerasmu."
    hide ayah
    nar "Niskala berhasil mencapai impiannya. Ia belajar bahwa keputusan-keputusan kecil yang diambil dengan bijak, ketekunan, dan integritas membawanya menuju kesuksesan."
    jump show_good_ending

# ========================================================================
# BITTERSWEET ENDING
# ========================================================================
label bittersweet_ending_alternative:
    scene bedroom
    play music audio.sad
    nar "Niskala membuka email. Hasilnya tidak sesuai harapan. Ia tidak diterima di UoM, tetapi ia mendapatkan tawaran dari universitas lain di dalam negeri."
    nar "Subject: Admission Decision – Universitas Indonesia"
    nar "Dear Ms. Niskala Arunika,"
    nar "Congratulations! You have been accepted to the International Undergraduate Program - Faculty of Computer Science at Universitas Indonesia."
    nar "We believe you will contribute positively to our academic community."
    show niskala smile at center
    n "Aku mungkin tidak mendapat yang pertama, tapi aku masih bisa mengejar mimpiku dari sini."
    hide niskala
    nar "Ia belajar bahwa terkadang jalan yang berbeda tetap membawa kita ke tujuan yang sama, asalkan kita tidak menyerah."
    jump show_bittersweet_ending

# ========================================================================
# BAD ENDING
# ========================================================================
label bad_ending_fail:
    scene bedroom
    play music audio.sad
    nar "Niskala membuka email dengan hati berdebar. Namun, isinya adalah penolakan."
    nar "Subject: Admission Decision – University of Melbourne"
    nar "Dear Ms. Niskala Arunika,"
    nar "We regret to inform you that we are unable to offer you admission at this time."
    nar "The competition was very strong, and while your application was promising, we have decided to admit other candidates."
    show niskala sad at center
    n "Aku... gagal."
    hide niskala
    nar "Ia menyesali semua keputusan yang diambil: terlalu banyak bermain, tidak serius dalam belajar, dan mengabaikan integritas."
    nar "Namun, dari kegagalan ini, ia belajar bahwa setiap pilihan memiliki konsekuensi, dan ia harus bertanggung jawab atas semua itu."
    jump show_bad_ending

label bad_ending_dimas:
    scene bk_room
    play music audio.sad
    nar "Setelah kejadian tersebut, Niskala dikeluarkan dari program pembinaan PTLN."
    show pakarif serious at center
    p "Pihak sekolah memutuskan untuk tidak melanjutkan program pembinaan PTLN untukmu Niskala."
    p "Ini adalah konsekuensi dari semua hal yang telah kamu lakukan. Integritas dan Kejujuran adalah hal yang paling utama, kami tidak hanya melihat kemampuan akademik siswa."
    p "Artinya sekarang, kamu tidak akan lagi mendapatkan kesempatan untuk masuk ke Perguruan Tinggi Luar Negeri."
    hide pakarif
    show niskala sad at center
    n "Saya mohon maaf pak, saya tahu saya salah."
    hide niskala
    nar "Ia menyesali semua keputusan yang diambil: terlalu banyak bermain, tidak serius dalam belajar, dan mengabaikan integritas."
    nar "Namun, dari kegagalan ini, ia belajar bahwa setiap pilihan memiliki konsekuensi, dan ia harus bertanggung jawab atas semua itu."
    jump show_bad_ending

# ========================================================================
# MENAMPILKAN ENDING DAN POIN
# ========================================================================
label show_good_ending:
    scene black
    play music audio.end_good
    nar "--- GOOD ENDING ---"
    nar "The Dream Achieved"
    nar "Niskala berhasil mewujudkan mimpinya berkat kerja keras, integritas, dan keseimbangan hidup."
    nar "Ia membuktikan bahwa keputusan yang bertanggung jawab akan membawa hasil yang membanggakan."
    call show_points
    menu:
        "Mainkan Lagi (Klik untuk restart)":
            jump start
    return

label show_bittersweet_ending:
    scene black
    play music audio.end_bittersweet
    nar "--- BITTERSWEET ENDING ---"
    nar "A Different Path"
    nar "Niskala tidak mendapatkan yang ia impikan, tetapi ia tetap melangkah maju dengan pengalaman berharga."
    nar "Ia belajar bahwa kegagalan bukanlah akhir, melainkan awal dari perjalanan baru."
    call show_points
    menu:
        "Mainkan Lagi (Klik untuk restart)":
            jump start
    return

label show_bad_ending:
    scene black
    play music audio.end_bad
    nar "--- BAD ENDING ---"
    nar "The Price of Choices"
    nar "Niskala gagal karena keputusan-keputusan kecil yang diabaikan. Ia harus memulai dari awal."
    nar "Namun, ia juga belajar bahwa dari keterpurukan, ia bisa bangkit dan menjadi lebih baik."
    call show_points
    menu:
        "Mainkan Lagi (Klik untuk restart)":
            jump start
    return

# ========================================================================
# MENAMPILKAN POIN
# ========================================================================
label show_points:
    nar "Skor Akhir:"
    nar "Self Control: [points_self_control]"
    nar "Academic: [points_academic]"
    nar "Integrity: [points_integrity]"
    nar "Emotional Control: [points_emotional]"
    nar "Social: [points_social]"
    nar ""
    nar "TOEFL Score: [toefl_score]"
    nar "Esai Quality: [esai_draft]"
    nar "Rekomendasi Guru: [rekomendasi_guru]"
    nar "Portofolio Lengkap: [portofolio_lengkap]"
    nar "Universitas Pilihan: [univ_choice]"
    nar "Status Aplikasi: [application_status]"
    nar ""
    nar "Niskala telah belajar banyak dari perjalanan ini. Setiap poin adalah cerminan dari keputusan yang diambil."
    return