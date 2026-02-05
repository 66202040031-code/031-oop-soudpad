class Animal:
    def __init__(self):
        self.sound_text = ""
        self.display_text = ""

    def make_noise(self):
        pass
 
# --- 2. Class ลูก ---
class Dog(Animal):
    def __init__(self):
        self.sound_text = "โฮ่ง โฮ่ง โฮ่ง"
        self.display_text = " สุนัขกำลังเห่า!"

class Cat(Animal):
    def __init__(self):
        self.sound_text = "เมี๊ยว เมี๊ยว"
        self.display_text = " แมวกำลังร้อง!"

class Duck(Animal):
    def __init__(self):
        self.sound_text = "ก้าบ ก้าบ ก้าบ"
        self.display_text = " เป็ดร้องเสียงดัง!"

class Cow(Animal):
    def __init__(self):
        self.sound_text = "มอออมอออมอออ"
        self.display_text = " วัวร้องยาวๆ!"