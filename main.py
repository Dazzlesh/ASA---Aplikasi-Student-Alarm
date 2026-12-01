import json
import os
import random
from datetime import datetime
from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.spinner import Spinner
from kivy.uix.textinput import TextInput
from kivy.utils import platform

# Koneksi ke sistem Android saat dijalankan sebagai APK
if platform == 'android':
    from jnius import autoclass
    PythonActivity = autoclass('org.kivy.android.PythonActivity')
    Intent = autoclass('android.content.Intent')
    Uri = autoclass('android.net.Uri')

CONFIG_FILE = "asa_study_config.json"

HOTS_QUESTION_BANK = {
    "IPAS": [
        {
            "q": "Ekosistem danau mengalami eutrofikasi akibat limpasan pupuk nitrat dan fosfat. Urutan proses yang menyebabkan kematian massal ikan di dasar danau adalah...",
            "opts": [
                "Alga tumbuh pesat -> cahaya matahari terhalang -> tumbuhan air mati -> bakteri pengurai menghabiskan oksigen",
                "Kadar oksigen terlarut meningkat tajam -> alga mati -> pH air menjadi sangat basa sehingga insang ikan rusak",
                "Ikan herbivora berkembang biak tak terkendali -> fitoplankton habis -> rantai makanan terputus dari puncak",
                "Suhu dasar danau turun drastis akibat nitrat -> enzim pencernaan ikan berhenti bekerja permanen"
            ],
            "ans": 0,
            "exp": "Blooming alga menghalangi cahaya matahari ke dasar. Saat alga mati, bakteri dekomposer menghabiskan oksigen terlarut."
        },
        {
            "q": "Dua balok logam A dan B bermassa sama dipanaskan dengan kalor identik. Jika kalor jenis A dua kali kalor jenis B (cA = 2 cB), perbandingan kenaikan suhu ΔTA : ΔTB adalah...",
            "opts": [
                "2 : 1",
                "1 : 2",
                "1 : 4",
                "4 : 1"
            ],
            "ans": 1,
            "exp": "Dari Q = m * c * ΔT, karena Q dan m sama, ΔT berbanding terbalik dengan kalor jenis (c), sehingga ΔTA : ΔTB = 1 : 2."
        },
        {
            "q": "Sebuah benda diletakkan 15 cm di depan cermin cekung yang memiliki jari-jari kelengkungan 20 cm. Sifat bayangan yang terbentuk adalah...",
            "opts": [
                "Maya, tegak, dan diperkecil",
                "Nyata, terbalik, dan diperbesar",
                "Nyata, terbalik, dan diperkecil",
                "Maya, tegak, dan sama besar"
            ],
            "ans": 1,
            "exp": "Jari-jari R = 20 cm -> fokus f = 10 cm. Benda di s = 15 cm berada di ruang II, sehingga bayangan di ruang III bersifat nyata, terbalik, diperbesar."
        },
        {
            "q": "Tiga hambatan identik masing-masing 6 Ω disusun paralel lalu dihubungkan seri dengan hambatan 4 Ω dan baterai 12 V. Kuat arus utama dari baterai adalah...",
            "opts": [
                "1,0 A",
                "1,5 A",
                "2,0 A",
                "3,0 A"
            ],
            "ans": 2,
            "exp": "Rp = 6/3 = 2 Ω. Rtotal = 2 + 4 = 6 Ω. Kuat arus I = V / Rtotal = 12 / 6 = 2,0 A."
        },
        {
            "q": "Jika posisi Bulan berada tepat di antara Matahari dan Bumi pada satu garis lurus saat Bulan di titik terjauhnya (apogee), peristiwa yang terjadi adalah...",
            "opts": [
                "Gerhana Bulan total berwarna merah darah",
                "Gerhana Matahari cincin karena piringan Bulan tampak lebih kecil",
                "Gerhana Matahari total dengan korona penuh di seluruh Bumi",
                "Pasang surut perbani dengan tinggi air laut paling rendah"
            ],
            "ans": 1,
            "exp": "Saat di apogee, diameter sudut Bulan lebih kecil dari Matahari sehingga menyisakan cincin cahaya (gerhana Matahari cincin)."
        }
    ],
    "Matematika": [
        {
            "q": "Diketahui sistem persamaan: 2/x + 3/y = 13 dan 5/x - 2/y = 4 (x, y ≠ 0). Nilai dari 6x + 3y adalah...",
            "opts": [
                "4",
                "5",
                "6",
                "7"
            ],
            "ans": 0,
            "exp": "Misal a = 1/x, b = 1/y. Diperoleh a = 2 (x = 1/2) dan b = 3 (y = 1/3). Maka 6(1/2) + 3(1/3) = 3 + 1 = 4."
        },
        {
            "q": "Keran A mengisi penuh bak dalam 4 jam, keran B dalam 6 jam, dan keran C mengosongkan dalam 12 jam. Jika dibuka bersamaan dari kosong, waktu penuh adalah...",
            "opts": [
                "2 jam 24 menit",
                "3 jam 00 menit",
                "3 jam 20 menit",
                "4 jam 00 menit"
            ],
            "ans": 1,
            "exp": "Laju gabungan = 1/4 + 1/6 - 1/12 = 4/12 = 1/3 bagian/jam. Waktu penuh = 3 jam 00 menit."
        },
        {
            "q": "Jumlah tak hingga deret geometri konvergen adalah 24, sedangkan jumlah suku bernomor genapnya adalah 8. Suku pertama deret tersebut adalah...",
            "opts": [
                "8",
                "10",
                "12",
                "16"
            ],
            "ans": 2,
            "exp": "r/(1+r) = 8/24 = 1/3 -> r = 1/2. Maka a = 24 * (1 - 1/2) = 12."
        },
        {
            "q": "Kotak berisi 5 bola merah, 4 biru, dan 3 kuning. Diambil 3 bola sekaligus secara acak. Peluang terambil tepat 2 merah dan 1 bukan merah adalah...",
            "opts": [
                "7/22",
                "14/44",
                "35/110",
                "7/44"
            ],
            "ans": 0,
            "exp": "n(S) = C(12,3) = 220. Banyak cara = C(5,2) * C(7,1) = 10 * 7 = 70. Peluang = 70/220 = 7/22."
        },
        {
            "q": "Jika x1 dan x2 akar-akar persamaan 2x^2 - 6x - 5 = 0, nilai dari x1^2 + x2^2 - 3(x1*x2) adalah...",
            "opts": [
                "14,5",
                "19,0",
                "21,5",
                "24,0"
            ],
            "ans": 2,
            "exp": "x1 + x2 = 3; x1*x2 = -2,5. Nilai = (3)^2 - 5(-2,5) = 9 + 12,5 = 21,5."
        }
    ],
    "Bahasa Indonesia": [
        {
            "q": "Manakah kalimat berikut yang seluruh penulisan gabungan kata, partikel, dan tanda bacanya sesuai kaidah EYD Edisi V?",
            "opts": [
                "Walaupun sudah diberitahukan berkali-kali, ia pun tetap tidak mengacuhkan peringatan itu.",
                "Pertanggung jawaban panitia atas ketidak-nyamanan peserta disampaikan secara tertulis.",
                "Di mana pun kita berada, tata tertib harus dipatuhi demi kenyamanan bersama.",
                "Para siswa-siswi diwajibkan membawa alat tulis masing-masing saat ujian berlangsung."
            ],
            "ans": 2,
            "exp": "'Di mana pun' dan 'tata tertib' ditulis terpisah sesuai EYD V."
        },
        {
            "q": "Premis 1: Semua penelitian ilmiah yang layak publikasi harus melewati uji validitas data.\nPremis 2: Sebagian laporan praktikum tidak melewati uji validitas data.\nSimpulan sahih adalah...",
            "opts": [
                "Semua laporan praktikum tidak layak publikasi.",
                "Sebagian laporan praktikum tidak layak publikasi sebagai penelitian ilmiah.",
                "Sebagian penelitian layak publikasi tidak melewati uji validitas data.",
                "Semua laporan yang melewati uji validitas pasti dipublikasikan."
            ],
            "ans": 1,
            "exp": "Sebagian laporan yang tidak memenuhi syarat uji validitas otomatis tidak layak publikasi."
        },
        {
            "q": "Perbaikan kalimat rancu: 'Dalam penelitian ini membahas tentang pengaruh intensitas cahaya terhadap laju fotosintesis.' agar efektif adalah...",
            "opts": [
                "Dalam penelitian ini membahas pengaruh intensitas cahaya terhadap laju fotosintesis.",
                "Penelitian ini membahas pengaruh intensitas cahaya terhadap laju fotosintesis.",
                "Penelitian ini membahas tentang pengaruh intensitas cahaya pada laju fotosintesis.",
                "Di dalam penelitian ini dibahas tentang pengaruh intensitas cahaya terhadap laju fotosintesis."
            ],
            "ans": 1,
            "exp": "Menghilangkan preposisi 'Dalam' di awal subjek dan kata 'tentang' setelah verba transitif 'membahas'."
        },
        {
            "q": "Manakah deretan kata berikut yang seluruhnya merupakan bentuk baku sesuai KBBI?",
            "opts": [
                "Hierarki, kualitas, objektif, risiko",
                "Hirarki, kwalitas, obyektif, resiko",
                "Hierarki, kwalitas, obyektif, risiko",
                "Hirarki, kualitas, objektif, resiko"
            ],
            "ans": 0,
            "exp": "Bentuk baku KBBI adalah hierarki, kualitas, objektif, dan risiko."
        },
        {
            "q": "Kalimat yang mengalami pergeseran makna ameliorasi (makna baru dirasakan lebih halus/tinggi) adalah...",
            "opts": [
                "Setelah pensiun, beliau aktif menjadi tunakarya di lingkungannya.",
                "Penyandang disabilitas kini memperoleh akses fasilitas publik yang lebih setara.",
                "Oknum pejabat tersebut akhirnya diringkus karena terbukti melakukan korupsi.",
                "Gerombolan perusuh itu segera dibubarkan oleh petugas keamanan."
            ],
            "ans": 1,
            "exp": "Istilah 'penyandang disabilitas' memiliki nilai rasa lebih menghormati dibanding istilah lama."
        }
    ],
    "Bahasa Inggris": [
        {
            "q": "Had the local government _____ stricter zoning regulations a decade ago, the severe flooding _____ prevented.",
            "opts": [
                "implemented / could have been",
                "implement / could be",
                "been implementing / would have",
                "implemented / would be"
            ],
            "ans": 0,
            "exp": "Inversi Conditional Type 3 pasif: Had + S + V3, S + could have been + V3."
        },
        {
            "q": "Not only _____ the scholarship requirements, but she also published two peer-reviewed articles.",
            "opts": [
                "she fulfilled",
                "did she fulfill",
                "she has fulfilled",
                "was she fulfill"
            ],
            "ans": 1,
            "exp": "Negative adverb 'Not only' di awal kalimat mewajibkan inversi: 'did she fulfill'."
        },
        {
            "q": "The archaeologist insisted that the newly discovered artifact _____ immediately to a laboratory.",
            "opts": [
                "is transferred",
                "be transferred",
                "was transferred",
                "transfers"
            ],
            "ans": 1,
            "exp": "Subjunctive setelah 'insisted that' memakai bare infinitive pasif: 'be transferred'."
        },
        {
            "q": "Scarcely _____ the auditorium when the keynote speaker began addressing the global climate crisis.",
            "opts": [
                "the students had entered",
                "had the students entered",
                "did the students entered",
                "have the students enter"
            ],
            "ans": 1,
            "exp": "Inversi 'Scarcely + had + S + V3 ... when + Past Simple'."
        },
        {
            "q": "The manuscript, _____ pages had been damaged by humidity over centuries, was restored by specialists.",
            "opts": [
                "which",
                "whose",
                "whom",
                "where"
            ],
            "ans": 1,
            "exp": "Relative pronoun kepemilikan untuk benda ('the manuscript's pages') adalah 'whose'."
        }
    ]
}


class ASAMainLayout(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation='vertical', padding=16, spacing=10, **kwargs)
        Window.clearcolor = (0.08, 0.11, 0.09, 1)

        self.is_locked = False
        self.schedule = self.load_schedule()

        # State Latihan Soal
        self.active_questions = []
        self.current_q_index = 0
        self.user_answers = {}
        self.quiz_submitted = False

        # --- HEADER & JAM REAL-TIME ---
        self.lbl_header = Label(
            text="ASA - Aplikasi Student Alarm",
            font_size='20sp',
            bold=True,
            size_hint_y=None,
            height=36
        )
        self.add_widget(self.lbl_header)

        self.lbl_clock = Label(
            text="00:00:00 | Jadwal Siap",
            font_size='14sp',
            color=(0.7, 0.9, 0.78, 1),
            size_hint_y=None,
            height=28
        )
        self.add_widget(self.lbl_clock)

        # --- NAVIGASI TAB ---
        self.nav_bar = BoxLayout(orientation='horizontal', spacing=8, size_hint_y=None, height=44)
        self.btn_tab_lock = Button(
            text="Jadwal & Kunci",
            bold=True,
            background_color=(0.23, 0.43, 0.34, 1)
        )
        self.btn_tab_quiz = Button(
            text="Latihan Soal HOTS",
            bold=True,
            background_color=(0.18, 0.25, 0.22, 1)
        )
        self.btn_tab_lock.bind(on_press=lambda x: self.switch_tab("lock"))
        self.btn_tab_quiz.bind(on_press=lambda x: self.switch_tab("quiz"))
        self.nav_bar.add_widget(self.btn_tab_lock)
        self.nav_bar.add_widget(self.btn_tab_quiz)
        self.add_widget(self.nav_bar)

        # --- AREA KONTEN UTAMA ---
        self.content_area = BoxLayout(orientation='vertical', spacing=10)
        self.add_widget(self.content_area)

        # 1. PANEL JADWAL & KUNCI BELAJAR
        self.panel_lock = BoxLayout(orientation='vertical', spacing=10)

        self.lbl_lock_info = Label(
            text="Atur Jam Belajar Harian (Bisa diubah di luar jam belajar)",
            font_size='15sp',
            halign='center',
            size_hint_y=None,
            height=46
        )
        self.panel_lock.add_widget(self.lbl_lock_info)

        self.setup_box = BoxLayout(orientation='vertical', spacing=8, size_hint_y=None, height=215)
        self.input_start = TextInput(
            text=self.schedule.get("start", "19:00"),
            hint_text="Jam Mulai (HH:MM, contoh 19:00)",
            multiline=False,
            font_size='16sp',
            halign='center'
        )
        self.input_end = TextInput(
            text=self.schedule.get("end", "21:00"),
            hint_text="Jam Selesai (HH:MM, contoh 21:00)",
            multiline=False,
            font_size='16sp',
            halign='center'
        )
        self.input_emergency = TextInput(
            text=self.schedule.get("emergency", "112"),
            hint_text="Nomor Darurat (contoh: 112 atau nomor ortu)",
            multiline=False,
            font_size='16sp',
            halign='center'
        )
        self.btn_save = Button(
            text="Simpan & Aktifkan Jadwal Kunci",
            font_size='15sp',
            bold=True,
            background_color=(0.23, 0.43, 0.34, 1)
        )
        self.btn_save.bind(on_press=self.save_schedule)

        self.setup_box.add_widget(self.input_start)
        self.setup_box.add_widget(self.input_end)
        self.setup_box.add_widget(self.input_emergency)
        self.setup_box.add_widget(self.btn_save)
        self.panel_lock.add_widget(self.setup_box)

        # Tombol Panggilan Darurat (Selalu tampil & aktif meski terkunci)
        self.btn_emergency = Button(
            text=f"PANGGILAN DARURAT ({self.schedule.get('emergency', '112')})",
            font_size='17sp',
            bold=True,
            size_hint_y=None,
            height=64,
            background_color=(0.82, 0.18, 0.18, 1)
        )
        self.btn_emergency.bind(on_press=self.call_emergency)
        self.panel_lock.add_widget(self.btn_emergency)

        # 2. PANEL LATIHAN SOAL HOTS + KOREKSI & SKOR (1-100)
        self.panel_quiz = BoxLayout(orientation='vertical', spacing=8)

        quiz_top_row = BoxLayout(orientation='horizontal', spacing=8, size_hint_y=None, height=44)
        self.spinner_mapel = Spinner(
            text="IPAS",
            values=("IPAS", "Matematika", "Bahasa Indonesia", "Bahasa Inggris"),
            font_size='14sp'
        )
        self.btn_start_quiz = Button(
            text="Mulai Soal HOTS",
            bold=True,
            font_size='14sp',
            background_color=(0.23, 0.43, 0.34, 1)
        )
        self.btn_start_quiz.bind(on_press=self.start_quiz)
        quiz_top_row.add_widget(self.spinner_mapel)
        quiz_top_row.add_widget(self.btn_start_quiz)
        self.panel_quiz.add_widget(quiz_top_row)

        # Area Scroll untuk Pertanyaan, Opsi Jawaban, Koreksi, dan Skor Akhir
        self.quiz_scroll = ScrollView(size_hint=(1, 1))
        self.quiz_body = BoxLayout(orientation='vertical', spacing=8, size_hint_y=None, padding=[4, 4])
        self.quiz_body.bind(minimum_height=self.quiz_body.setter('height'))
        self.quiz_scroll.add_widget(self.quiz_body)
        self.panel_quiz.add_widget(self.quiz_scroll)

        # Tombol Navigasi Soal & Periksa Jawaban
        self.quiz_nav_row = BoxLayout(orientation='horizontal', spacing=6, size_hint_y=None, height=44)
        self.btn_prev_q = Button(text="< Sebelumnya", font_size='13sp')
        self.btn_next_q = Button(text="Berikutnya >", font_size='13sp')
        self.btn_grade_q = Button(
            text="Periksa & Skor",
            bold=True,
            font_size='13sp',
            background_color=(0.23, 0.43, 0.34, 1)
        )
        self.btn_prev_q.bind(on_press=lambda x: self.change_question(-1))
        self.btn_next_q.bind(on_press=lambda x: self.change_question(1))
        self.btn_grade_q.bind(on_press=self.grade_quiz)
        self.quiz_nav_row.add_widget(self.btn_prev_q)
        self.quiz_nav_row.add_widget(self.btn_next_q)
        self.quiz_nav_row.add_widget(self.btn_grade_q)
        self.panel_quiz.add_widget(self.quiz_nav_row)

        # Tampilkan tab default & mulai timer
        self.switch_tab("lock")
        self.start_quiz()
        Window.bind(on_keyboard=self.block_back_button)
        Clock.schedule_interval(self.update_timer, 1.0)
        self.update_status_text()

    def switch_tab(self, tab_name):
        if self.is_locked and tab_name == "quiz":
            return
        self.content_area.clear_widgets()
        if tab_name == "lock":
            self.content_area.add_widget(self.panel_lock)
            self.btn_tab_lock.background_color = (0.23, 0.43, 0.34, 1)
            self.btn_tab_quiz.background_color = (0.18, 0.25, 0.22, 1)
        else:
            self.content_area.add_widget(self.panel_quiz)
            self.btn_tab_quiz.background_color = (0.23, 0.43, 0.34, 1)
            self.btn_tab_lock.background_color = (0.18, 0.25, 0.22, 1)

    # --- LOGIKA JADWAL & PENGUNCI LAYAR ---
    def load_schedule(self):
        if os.path.exists(CONFIG_FILE):
            try:
                with open(CONFIG_FILE, "r") as f:
                    return json.load(f)
            except Exception:
                pass
        return {"start": "19:00", "end": "21:00", "emergency": "112", "active": False}

    def save_schedule(self, instance):
        if self.is_locked:
            return
        start_str = self.input_start.text.strip()
        end_str = self.input_end.text.strip()
        em_str = self.input_emergency.text.strip() or "112"
        try:
            datetime.strptime(start_str, "%H:%M")
            datetime.strptime(end_str, "%H:%M")
        except ValueError:
            self.lbl_lock_info.text = "Format jam salah! Gunakan HH:MM (misal 19:00)"
            return

        self.schedule = {
            "start": start_str,
            "end": end_str,
            "emergency": em_str,
            "active": True
        }
        with open(CONFIG_FILE, "w") as f:
            json.dump(self.schedule, f)
        self.btn_emergency.text = f"PANGGILAN DARURAT ({em_str})"
        self.update_status_text()

    def update_status_text(self):
        if self.is_locked:
            self.lbl_lock_info.text = (
                f"WAKTU FOKUS BELAJAR AKTIF\n"
                f"HP terkunci sampai pukul {self.schedule['end']}"
            )
        elif self.schedule.get("active"):
            self.lbl_lock_info.text = (
                f"Jadwal Harian Aktif: {self.schedule['start']} - {self.schedule['end']}\n"
                "Pastikan 'Sematkan Aplikasi' aktif di Setelan HP"
            )
        else:
            self.lbl_lock_info.text = "Atur Jam Belajar Harian (Bisa diubah di luar jam belajar)"

    def is_within_study_time(self, now_time, start_time, end_time):
        if start_time <= end_time:
            return start_time <= now_time < end_time
        return now_time >= start_time or now_time < end_time

    def update_timer(self, dt):
        now = datetime.now()
        now_hms = now.strftime("%H:%M:%S")
        now_hm = now.strftime("%H:%M")
        status_tag = "TERKUNCI" if self.is_locked else ("Aktif" if self.schedule.get("active") else "Nonaktif")
        self.lbl_clock.text = f"{now_hms} | Jadwal Kunci: {status_tag}"

        if not self.schedule.get("active"):
            return

        should_lock = self.is_within_study_time(now_hm, self.schedule["start"], self.schedule["end"])
        if should_lock and not self.is_locked:
            self.lock_device()
        elif not should_lock and self.is_locked:
            self.unlock_device()

    def lock_device(self):
        self.is_locked = True
        self.switch_tab("lock")
        self.nav_bar.opacity = 0
        self.nav_bar.disabled = True
        self.setup_box.opacity = 0
        self.setup_box.disabled = True
        self.update_status_text()

        if platform == 'android':
            try:
                activity = PythonActivity.mActivity
                activity.startLockTask()
            except Exception as e:
                print("Lock error:", e)

    def unlock_device(self):
        self.is_locked = False
        self.nav_bar.opacity = 1
        self.nav_bar.disabled = False
        self.setup_box.opacity = 1
        self.setup_box.disabled = False
        self.update_status_text()

        if platform == 'android':
            try:
                activity = PythonActivity.mActivity
                activity.stopLockTask()
            except Exception as e:
                print("Unlock error:", e)

    def call_emergency(self, instance):
        em_number = self.schedule.get("emergency", "112")
        if platform == 'android':
            try:
                activity = PythonActivity.mActivity
                intent = Intent(Intent.ACTION_DIAL)
                intent.setData(Uri.parse(f"tel:{em_number}"))
                activity.startActivity(intent)
            except Exception as e:
                print("Call error:", e)
        else:
            self.lbl_lock_info.text = f"Memanggil Kontak Darurat: {em_number}"

    def block_back_button(self, window, key, *args):
        if key == 27 and self.is_locked:
            return True
        return False

    # --- LOGIKA LATIHAN SOAL HOTS & PENILAIAN (SKOR 1-100) ---
    def start_quiz(self, instance=None):
        mapel = self.spinner_mapel.text
        pool = list(HOTS_QUESTION_BANK.get(mapel, HOTS_QUESTION_BANK["IPAS"]))
        random.shuffle(pool)
        self.active_questions = pool
        self.current_q_index = 0
        self.user_answers = {}
        self.quiz_submitted = False
        self.render_current_question()

    def change_question(self, delta):
        if not self.active_questions:
            return
        new_idx = self.current_q_index + delta
        if 0 <= new_idx < len(self.active_questions):
            self.current_q_index = new_idx
            self.render_current_question()

    def select_answer(self, opt_idx):
        if self.quiz_submitted:
            return
        self.user_answers[self.current_q_index] = opt_idx
        self.render_current_question()

    def render_current_question(self):
        self.quiz_body.clear_widgets()
        if not self.active_questions:
            return

        q_data = self.active_questions[self.current_q_index]
        total_q = len(self.active_questions)
        chosen = self.user_answers.get(self.current_q_index, None)
        letters = ["A", "B", "C", "D"]

        # Header nomor soal
        lbl_num = Label(
            text=f"Mapel: {self.spinner_mapel.text} | Soal {self.current_q_index + 1} dari {total_q}",
            font_size='13sp',
            bold=True,
            color=(0.7, 0.9, 0.78, 1),
            size_hint_y=None,
            height=26
        )
        self.quiz_body.add_widget(lbl_num)

        # Teks Soal
        lbl_q = Label(
            text=q_data["q"],
            font_size='14sp',
            bold=True,
            size_hint_y=None,
            text_size=(Window.width - 48, None),
            halign='left',
            valign='top'
        )
        lbl_q.bind(texture_size=lambda inst, val: setattr(inst, 'height', val[1] + 10))
        self.quiz_body.add_widget(lbl_q)

        # Tombol Pilihan A, B, C, D
        for idx, opt_text in enumerate(q_data["opts"]):
            bg = (0.2, 0.24, 0.22, 1)
            if self.quiz_submitted:
                if idx == q_data["ans"]:
                    bg = (0.15, 0.55, 0.25, 1)  # Hijau jawaban benar
                elif chosen == idx and chosen != q_data["ans"]:
                    bg = (0.75, 0.2, 0.2, 1)    # Merah jawaban salah
            elif chosen == idx:
                bg = (0.23, 0.43, 0.34, 1)

            btn_opt = Button(
                text=f"{letters[idx]}. {opt_text}",
                font_size='13sp',
                background_color=bg,
                size_hint_y=None,
                text_size=(Window.width - 64, None),
                halign='left',
                valign='middle'
            )
            btn_opt.bind(texture_size=lambda inst, val: setattr(inst, 'height', max(48, val[1] + 18)))
            btn_opt.bind(on_press=lambda inst, i=idx: self.select_answer(i))
            self.quiz_body.add_widget(btn_opt)

        # Tampilkan Koreksi Benar/Salah & Pembahasan jika sudah dikumpulkan
        if self.quiz_submitted:
            is_correct = (chosen == q_data["ans"])
            status_str = (
                f"[BENAR] Kunci: {letters[q_data['ans']]}"
                if is_correct
                else f"[SALAH] Jawabanmu: {letters[chosen] if chosen is not None else '-'} | Kunci: {letters[q_data['ans']]}"
            )
            lbl_explain = Label(
                text=f"{status_str}\nPembahasan: {q_data['exp']}",
                font_size='13sp',
                color=(0.95, 0.92, 0.65, 1),
                size_hint_y=None,
                text_size=(Window.width - 48, None),
                halign='left',
                valign='top'
            )
            lbl_explain.bind(texture_size=lambda inst, val: setattr(inst, 'height', val[1] + 14))
            self.quiz_body.add_widget(lbl_explain)

    def grade_quiz(self, instance):
        if not self.active_questions:
            return
        self.quiz_submitted = True
        total_q = len(self.active_questions)
        correct_count = sum(
            1 for idx, q in enumerate(self.active_questions)
            if self.user_answers.get(idx) == q["ans"]
        )
        wrong_count = total_q - correct_count

        # Hitung skor skala 1 - 100
        raw_score = round((correct_count / total_q) * 100)
        final_score = max(1, raw_score)

        # Tampilkan rekap skor di bagian paling atas panel soal
        self.render_current_question()

        rekap_lines = [
            f"=== HASIL KOREKSI ({self.spinner_mapel.text}) ===",
            f"SKOR AKHIR: {final_score} / 100",
            f"Benar: {correct_count} soal  |  Salah: {wrong_count} soal",
            "Rincian per Nomor:"
        ]
        letters = ["A", "B", "C", "D"]
        for idx, q in enumerate(self.active_questions):
            ans_u = self.user_answers.get(idx)
            u_char = letters[ans_u] if ans_u is not None else "-"
            k_char = letters[q["ans"]]
            mark = "BENAR" if ans_u == q["ans"] else f"SALAH (Kunci {k_char})"
            rekap_lines.append(f"No.{idx + 1}: Jawab {u_char} -> {mark}")

        lbl_summary = Label(
            text="\n".join(rekap_lines),
            font_size='13sp',
            bold=True,
            color=(0.65, 0.95, 0.75, 1),
            size_hint_y=None,
            text_size=(Window.width - 48, None),
            halign='left',
            valign='top'
        )
        lbl_summary.bind(texture_size=lambda inst, val: setattr(inst, 'height', val[1] + 16))
        self.quiz_body.add_widget(lbl_summary, index=len(self.quiz_body.children))
        self.quiz_scroll.scroll_y = 1.0


class ASAStudentAlarmApp(App):
    def build(self):
        return ASAMainLayout()


if __name__ == '__main__':
    ASAStudentAlarmApp().run()
