import datetime
import random
from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDLabel
from kivymd.uix.card import MDCard
from kivymd.uix.list import OneLineAvatarIconListItem, IRightBodyTouch
from kivymd.uix.selectioncontrol import MDCheckbox
from kivymd.uix.button import MDIconButton
from kivymd.toast import toast
from kivy.lang import Builder
from kivy.storage.jsonstore import JsonStore
from kivy.properties import StringProperty, BooleanProperty

KV = '''
<HabitItem>:
    text: root.text
    IconLeftWidget:
        icon: root.icon_name
        theme_text_color: "Custom"
        text_color: 1, 0.7, 0, 1

    RightCheckbox:
        id: check
        active: root.is_done
        on_active: app.on_habit_check(root, *args)

<DayBox>:
    size_hint: None, None
    size: "25dp", "25dp"
    md_bg_color: 0.2, 0.2, 0.2, 1
    radius: [4]
    
    MDIcon:
        id: icon
        icon: ""
        halign: "center"
        valign: "center"
        theme_text_color: "Custom"
        text_color: 1, 1, 1, 1
        font_size: "16sp"

<MealCard>:
    orientation: "vertical"
    size_hint_y: None
    height: "100dp"
    padding: "10dp"
    radius: [10]
    md_bg_color: 0.18, 0.18, 0.18, 1
    
    MDLabel:
        text: root.day_name
        theme_text_color: "Custom"
        text_color: 1, 0.8, 0, 1
        bold: True
        size_hint_y: None
        height: "25dp"
    
    MDBoxLayout:
        orientation: "horizontal"
        spacing: "10dp"
        MDIcon:
            icon: "coffee"
            theme_text_color: "Custom"
            text_color: 0.6, 0.6, 0.6, 1
            size_hint_x: None
            width: "20dp"
        MDLabel:
            text: root.breakfast
            theme_text_color: "Custom"
            text_color: 0.9, 0.9, 0.9, 1
            font_style: "Caption"

    MDBoxLayout:
        orientation: "horizontal"
        spacing: "10dp"
        MDIcon:
            icon: "food-drumstick"
            theme_text_color: "Custom"
            text_color: 0.6, 0.6, 0.6, 1
            size_hint_x: None
            width: "20dp"
        MDLabel:
            text: root.dinner
            theme_text_color: "Custom"
            text_color: 0.9, 0.9, 0.9, 1
            font_style: "Caption"

MDScreen:
    md_bg_color: 0.1, 0.1, 0.1, 1

    MDBottomNavigation:
        panel_color: 0.15, 0.15, 0.15, 1
        text_color_active: 1, 0.8, 0, 1

        # --- SEKME 1: BUGÜN ---
        MDBottomNavigationItem:
            name: 'today'
            text: 'Bugün'
            icon: 'checkbox-marked-circle-outline'

            MDBoxLayout:
                orientation: 'vertical'
                padding: 10
                spacing: 10

                MDLabel:
                    id: today_date_label
                    text: "Tarih Yükleniyor..."
                    halign: "center"
                    font_style: "H6"
                    theme_text_color: "Custom"
                    text_color: 0.8, 0.8, 0.8, 1
                    size_hint_y: None
                    height: "40dp"

                ScrollView:
                    MDList:
                        id: today_list
                        spacing: 5

        # --- SEKME 2: YEMEK PLANI ---
        MDBottomNavigationItem:
            name: 'food'
            text: 'Yemek'
            icon: 'silverware-fork-knife'

            MDBoxLayout:
                orientation: 'vertical'
                padding: 10
                spacing: 10

                MDBoxLayout:
                    size_hint_y: None
                    height: "50dp"
                    padding: "5dp"
                    MDLabel:
                        text: "HAFTALIK MENÜ"
                        halign: "center"
                        font_style: "H6"
                        theme_text_color: "Custom"
                        text_color: 1, 1, 1, 1
                    MDIconButton:
                        icon: "refresh"
                        theme_text_color: "Custom"
                        text_color: 1, 0.5, 0, 1
                        on_release: app.force_new_meal_plan()

                ScrollView:
                    MDBoxLayout:
                        id: meal_list
                        orientation: 'vertical'
                        adaptive_height: True
                        spacing: "10dp"
                        padding: "5dp"

        # --- SEKME 3: TAKİP (Grid) ---
        MDBottomNavigationItem:
            name: 'month'
            text: 'Takip'
            icon: 'calendar-grid'

            MDBoxLayout:
                orientation: 'vertical'
                padding: 10
                spacing: 10
                MDLabel:
                    text: "SON 30 GÜNÜN ÖZETİ"
                    halign: "center"
                    bold: True
                    theme_text_color: "Custom"
                    text_color: 1, 1, 1, 1
                    size_hint_y: None
                    height: "30dp"
                MDBoxLayout:
                    size_hint_y: None
                    height: "30dp"
                    MDLabel:
                        text: "ALIŞKANLIK"
                        size_hint_x: 0.4
                        theme_text_color: "Custom"
                        text_color: 0.5, 0.5, 0.5, 1
                        font_style: "Caption"
                    MDLabel:
                        text: "GEÇMİŞ →"
                        size_hint_x: 0.6
                        halign: "right"
                        theme_text_color: "Custom"
                        text_color: 0.5, 0.5, 0.5, 1
                        font_style: "Caption"
                ScrollView:
                    MDList:
                        id: history_grid_list

        # --- SEKME 4: İSTATİSTİK ---
        MDBottomNavigationItem:
            name: 'stats'
            text: 'İlerleme'
            icon: 'chart-bar'

            MDBoxLayout:
                orientation: 'vertical'
                padding: 20
                spacing: 20
                MDCard:
                    orientation: "vertical"
                    padding: "20dp"
                    size_hint_y: None
                    height: "150dp"
                    radius: [20]
                    md_bg_color: 0.2, 0.2, 0.2, 1
                    MDLabel:
                        text: "GENEL BAŞARI"
                        halign: "center"
                        theme_text_color: "Custom"
                        text_color: 0.6, 0.6, 0.6, 1
                    MDLabel:
                        id: total_rate_label
                        text: "%0"
                        halign: "center"
                        font_style: "H2"
                        bold: True
                        theme_text_color: "Custom"
                        text_color: 0, 0.8, 0, 1
                    MDLabel:
                        id: streak_label
                        text: "Seri: 0 Gün"
                        halign: "center"
                        theme_text_color: "Custom"
                        text_color: 1, 0.7, 0, 1
'''

class RightCheckbox(IRightBodyTouch, MDCheckbox):
    pass

class HabitItem(OneLineAvatarIconListItem):
    text = StringProperty()
    icon_name = StringProperty()
    is_done = BooleanProperty(False)
    code_name = StringProperty()

class DayBox(MDCard):
    pass

class MealCard(MDCard):
    day_name = StringProperty()
    breakfast = StringProperty()
    dinner = StringProperty()

class LifeCoachApp(MDApp):
    store = JsonStore('yasam_takip.json')
    
    days_of_week = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"]

    # --- ALIŞKANLIKLAR ---
    habits_config = [
        # SABAH
        ("SABAH RUTİNİ", "Erken Kalk (08:00)", "alarm", "wake_early"),
        ("SABAH RUTİNİ", "Yatağı Topla", "bed", "bed"),
        ("SABAH RUTİNİ", "El Yüz Yıka", "water-outline", "face_morning"), 
        ("SABAH RUTİNİ", "Diş Fırçala (Sabah)", "tooth", "tooth_m"),
        
        # GELİŞİM
        ("GELİŞİM", "10 Dk Kitap Oku", "book-open-variant", "read"),
        ("GELİŞİM", "20 Dk Ders Çalış", "school", "study"),
        ("GELİŞİM", "YouTube Video 1", "youtube", "yt1"),
        ("GELİŞİM", "YouTube Video 2", "youtube", "yt2"),
        ("GELİŞİM", "YouTube Video 3", "youtube", "yt3"),

        # SAĞLIK
        ("SAĞLIK", "Sıfır Şeker", "leaf", "no_sugar"),
        ("SAĞLIK", "Ev Yemeği (Dışarı Yok)", "pot-steam", "home_food"),
        ("SAĞLIK", "10.000 Adım At", "walk", "step"),
        ("SAĞLIK", "Spor / Egzersiz", "dumbbell", "sport"),
        
        # AKŞAM
        ("AKŞAM RUTİNİ", "El Yüz Yıka", "water", "face_evening"),
        ("AKŞAM RUTİNİ", "Diş Fırçala (Akşam)", "tooth-outline", "tooth_e"),
    ]

    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Amber"
        return Builder.load_string(KV)

    def on_start(self):
        self.load_today()
        self.load_history_grid()
        self.calculate_stats()
        # v6 sürümü ile yeni "Desteden Çekme" (Shuffle) mantığına geçiyoruz
        self.load_meal_plan()

    # --- DENGELİ YEMEK DAĞITIM MANTIĞI ---
    def force_new_meal_plan(self):
        # 1. KAHVALTI HAVUZU
        # Hazır Pizza 1 kez, diğerleri kalan 6 günü dolduracak şekilde ayarlanır.
        regular_breakfasts = ["Omlet", "Haşlanmış Yumurta ve Yulaf", "Yulaflı Omlet", "Lavaş Pizza"]
        
        # Havuzu oluştur: 1 Tane Hazır Pizza + Diğerlerinden karışık 6 tane
        week_breakfasts = ["Hazır Pizza (Ödül!)"]
        
        # Kalan 6 gün için regular listesinden seçim yap (Hepsinden en az 1 tane olsun)
        # Önce listeyi ekle (4 çeşit), sonra rastgele 2 tane daha ekle (toplam 6 olsun)
        fillers = regular_breakfasts.copy()
        while len(fillers) < 6:
            fillers.append(random.choice(regular_breakfasts))
        
        week_breakfasts.extend(fillers)
        random.shuffle(week_breakfasts) # Havuzu karıştır
        
        # 2. AKŞAM YEMEĞİ HAVUZU
        dinner_options = [
            "Tavuk Makarna", "Tavuk Pilav", "Haşlanmış Tavuk Pilav", 
            "Köfte Makarna", "Köfte Patates", "Balık Patates"
        ]
        # 6 çeşit yemek var, 7 gün var. Hepsini al + 1 tane rastgele tekrar et.
        week_dinners = dinner_options.copy()
        week_dinners.append(random.choice(dinner_options))
        random.shuffle(week_dinners)

        # 3. YAN ÜRÜN (SALATA/SEBZE) HAVUZU
        # 4 tane Salata, 3 tane Karışık Sebze (veya tam tersi) olsun ki peş peşe 7 gün salata gelmesin.
        sides = ["Salata"] * 4 + ["Karışık Sebze"] * 3
        random.shuffle(sides)

        # 4. LİSTEYİ BİRLEŞTİR
        new_plan = []
        for i, day in enumerate(self.days_of_week):
            b_fast = week_breakfasts[i]
            dinner = week_dinners[i]
            side = sides[i]
            
            full_dinner = f"{dinner} + {side}"
            new_plan.append({"day": day, "breakfast": b_fast, "dinner": full_dinner})
        
        # 'v6' anahtarı ile kaydediyoruz
        self.store.put("meal_plan_v6", plan=new_plan)
        self.display_meal_plan(new_plan)
        toast("Dengeli Liste Hazırlandı!")

    def load_meal_plan(self):
        if self.store.exists("meal_plan_v6"):
            plan = self.store.get("meal_plan_v6")['plan']
            self.display_meal_plan(plan)
        else:
            self.force_new_meal_plan()

    def display_meal_plan(self, plan):
        self.root.ids.meal_list.clear_widgets()
        for item in plan:
            card = MealCard(
                day_name=item['day'],
                breakfast=item['breakfast'],
                dinner=item['dinner']
            )
            self.root.ids.meal_list.add_widget(card)

    # --- STANDART MANTIK ---
    def load_today(self):
        today_str = datetime.date.today().strftime("%Y-%m-%d")
        self.root.ids.today_date_label.text = datetime.date.today().strftime("%d %B %Y")
        
        if not self.store.exists(today_str):
            self.store.put(today_str, **{h[3]: False for h in self.habits_config})

        current_data = self.store.get(today_str)
        list_widget = self.root.ids.today_list
        list_widget.clear_widgets()

        last_group = ""
        for group, name, icon, code in self.habits_config:
            if group != last_group:
                header = MDLabel(
                    text=group, theme_text_color="Custom", text_color=(0.5, 0.5, 0.5, 1),
                    size_hint_y=None, height="30dp", padding=(20,0)
                )
                list_widget.add_widget(header)
                last_group = group
            
            is_completed = current_data.get(code, False)
            item = HabitItem(text=name, icon_name=icon, code_name=code, is_done=is_completed)
            if is_completed:
                 item.theme_text_color = "Secondary"
                 item.text = f"[s]{name}[/s]"
            list_widget.add_widget(item)

    def on_habit_check(self, item, checkbox, value):
        today_str = datetime.date.today().strftime("%Y-%m-%d")
        if value:
            item.theme_text_color = "Secondary"
            item.text = f"[s]{item.text.replace('[s]','').replace('[/s]','')}[/s]"
        else:
            item.theme_text_color = "Primary"
            item.text = item.text.replace("[s]", "").replace("[/s]", "")

        if self.store.exists(today_str):
            data = self.store.get(today_str)
            data[item.code_name] = value
            self.store.put(today_str, **data)
        
        self.calculate_stats()

    def load_history_grid(self):
        grid_list = self.root.ids.history_grid_list
        grid_list.clear_widgets()
        today = datetime.date.today()
        # 30 GÜNLÜK GEÇMİŞ
        dates = [(today - datetime.timedelta(days=i)).strftime("%Y-%m-%d") for i in range(30)]
        
        for group, name, icon, code in self.habits_config:
            row = MDBoxLayout(orientation="horizontal", size_hint_y=None, height="40dp", spacing=5)
            lbl = MDLabel(
                text=name, size_hint_x=0.4, font_style="Caption", shorten=True,
                theme_text_color="Custom", text_color=(0.9,0.9,0.9,1)
            )
            row.add_widget(lbl)
            scroll = MDBoxLayout(orientation="horizontal", size_hint_x=0.6, spacing=2)
            for d in dates: 
                box = DayBox()
                if self.store.exists(d):
                    day_data = self.store.get(d)
                    if day_data.get(code, False):
                        box.md_bg_color = (0, 0.7, 0, 1)
                    else:
                        box.md_bg_color = (0.2, 0.2, 0.2, 1)
                else:
                    box.md_bg_color = (0.15, 0.15, 0.15, 1)
                scroll.add_widget(box)
            row.add_widget(scroll)
            grid_list.add_widget(row)

    def calculate_stats(self):
        keys = list(self.store.keys()) 
        date_keys = [k for k in keys if k.count('-') == 2 and k[0].isdigit()]
        
        if not date_keys:
            return

        total_habits = 0
        completed_habits = 0
        valid_codes = [h[3] for h in self.habits_config]
        
        for key in date_keys:
            data = self.store.get(key)
            for k, v in data.items():
                if k in valid_codes:
                    total_habits += 1
                    if v:
                        completed_habits += 1
        
        if total_habits > 0:
            rate = int((completed_habits / total_habits) * 100)
            self.root.ids.total_rate_label.text = f"%{rate}"
            if rate > 80: self.root.ids.total_rate_label.text_color = (0, 1, 0, 1)
            elif rate > 50: self.root.ids.total_rate_label.text_color = (1, 0.8, 0, 1)
            else: self.root.ids.total_rate_label.text_color = (1, 0, 0, 1)

        streak = 0
        today = datetime.date.today()
        check_date = today
        while True:
            d_str = check_date.strftime("%Y-%m-%d")
            if self.store.exists(d_str):
                streak += 1
                check_date -= datetime.timedelta(days=1)
            else:
                break
        self.root.ids.streak_label.text = f"Seri: {streak} Gün"

if __name__ == '__main__':
    LifeCoachApp().run()