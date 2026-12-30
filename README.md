# Tkinter UI Builder

**Design Visually. Generate Python. Build Easily.**

A visual GUI builder for Python Tkinter that makes desktop application design easier for beginners and developers.

برنامج يساعدك تصمم واجهات برامج بايثون بطريقة مرئية وسهلة، بدون ما تحتاج تكتب كل الأكواد بنفسك. اسحب العناصر، عدّل ألوانها وأحجامها، أضف الأحداث، وولّد كود Python جاهز.

---

## 🚀 Features | المميزات

- **Visual Designer:** Design your application interface visually.
  
  مصمم مرئي يخليك تبني واجهة برنامجك وتشوف شكلها وأنت تشتغل.

- **Drag and Drop:** Move widgets anywhere inside the design area.
  
  اسحب العناصر بالماوس وحطها بالمكان اللي يناسبك.

- **Keyboard Movement:** Use arrow keys to move selected widgets.
  
  حرّك العناصر بالأسهم يمين ويسار وفوق وتحت، بدون ما تحتاج تسحبها كل مرة.

- **Double-Click Editing:** Open widget event settings with a double-click.
  
  اضغط دبل كليك على العنصر عشان تفتح إعداداته وتحدد وش يسوي.

- **Event Editor:** Write Python code for button clicks and supported widget events.
  
  اكتب بنفسك وش يصير لما تضغط على الزر أو تغيّر قيمة أحد العناصر.

- **Live Preview:** Preview your interface while designing.
  
  شوف شكل واجهتك مباشرة وأنت تعدّل عليها.

- **Custom Colors:** Customize backgrounds, text, and widget colors.
  
  غيّر لون الخلفية والخط والعناصر بالطريقة اللي تعجبك.

- **Font Customization:** Adjust font size and appearance.
  
  تحكم بحجم الخط وشكله عشان تطلع واجهتك مرتبة.

- **Window Settings:** Customize application title, width, and height.
  
  اختر اسم برنامجك وحدد العرض والطول اللي تبيه.

- **Save and Load:** Save projects as JSON files and edit them later.
  
  احفظ شغلك بملف JSON وارجع له بأي وقت وكمل تطويره.

- **Python Code Generator:** Generate Python source code from your design.
  
  حوّل تصميمك إلى كود Python تقدر تفتحه وتعدّل عليه بنفسك.

---

## 🧩 Supported Widgets | العناصر المدعومة

| Widget | Description | الشرح |
|---|---|---|
| Button | Clickable button | زر ينفذ أمر عند الضغط |
| Label | Text display | يعرض نص |
| Entry | Text input | خانة لكتابة المعلومات |
| Checkbutton | Checkbox | مربع اختيار |
| Combobox | Dropdown menu | قائمة منسدلة |
| Frame | Container | حاوية لترتيب العناصر |

---

## 💻 Requirements | المتطلبات

- Python 3
- Tkinter
- Windows, Linux, or macOS

تحتاج تثبت Python 3 على جهازك، وTkinter غالباً يجي معه. البرنامج مصمم للعمل على أنظمة Windows وLinux وmacOS.

---

## ⚙️ Installation | طريقة التشغيل

**1. Clone the repository**

```bash
git clone https://github.com/iBi0/tkinter-ui-builder.git
```

حمّل المشروع من GitHub أو انسخه لجهازك باستخدام الأمر هذا.

**2. Open the project folder**

```bash
cd tkinter-ui-builder
```

ادخل على مجلد المشروع من PowerShell أو CMD.

**3. Run the application**

```bash
python main.py
```

شغّل البرنامج، وبتفتح معك واجهة المصمم.

---

## 🛠️ How to Use | طريقة الاستخدام

1. **Launch the application:** Open Tkinter UI Builder.
   
   افتح البرنامج وابدأ مشروع جديد.

2. **Add widgets:** Choose elements from the toolbox.
   
   اختر العناصر اللي تحتاجها من قائمة الأدوات.

3. **Position widgets:** Drag and drop them into the design area.
   
   اسحب العناصر وحطها في المكان المناسب.

4. **Customize properties:** Change colors, fonts, text, and sizes.
   
   عدّل الألوان والخطوط والأحجام والنصوص.

5. **Edit events:** Double-click a widget to configure its actions.
   
   اضغط دبل كليك على العنصر واكتب الكود اللي تبيه ينفذ.

6. **Preview:** Check your design using the live preview.
   
   راجع شكل برنامجك من المعاينة المباشرة.

7. **Generate code:** Export your design as Python code.
   
   ولّد كود Python النهائي وابدأ طوّره بالطريقة اللي تناسبك.

---

## ⚡ Event Editor Example | مثال على برمجة الأزرار

You can write Python code to define what happens when a button is clicked.

تقدر تحدد بنفسك وش يصير لما المستخدم يضغط على الزر. مثلاً، هذا الكود يعرض رسالة ترحيب:

```python
from tkinter import messagebox

messagebox.showinfo(
    "Welcome",
    "Hello! Welcome to my application."
)
```

When the generated application runs, clicking the button displays a welcome message.

يعني بعد ما تولّد البرنامج وتشغّله، إذا ضغطت الزر بتطلع لك رسالة ترحيب.

---

## 📁 Project Structure | ملفات المشروع

```text
tkinter-ui-builder/
│
├── main.py
├── code_generator.py
└── README.md
```

- `main.py` – Main application and visual designer.
  
  الملف الرئيسي، فيه واجهة المصمم والأدوات والتحكم بالعناصر.

- `code_generator.py` – Generates Python code from the design.
  
  مسؤول عن تحويل التصميم إلى كود Python.

- `README.md` – Project documentation.
  
  ملف الشرح والتوثيق اللي تقرأه الحين.

---

## 🔒 Important Notes | ملاحظات مهمة

- Generated Python code can be edited manually.
  
  الكود الناتج مو مقفل عليك، تقدر تفتحه وتعدّل عليه وتضيف ميزات جديدة.

- Event scripts execute actual Python code.
  
  الأكواد اللي تكتبها في محرر الأحداث تنفذ أوامر Python فعلية، لذلك لا تشغّل أكواد مجهولة أو غير موثوقة.

- Review generated code before distributing your application.
  
  راجع الكود الناتج قبل ما تشارك برنامجك مع الآخرين.

---

## 🔮 Future Development | التطوير المستقبلي

This project is open to improvements and community contributions.

المشروع قابل للتطوير، وأي مطور يقدر يقترح إضافات أو يساهم في تحسينه.

Future ideas include:

- More widgets and interface components.
  
  إضافة عناصر وأدوات جديدة للتصميم.

- More event types and actions.
  
  دعم أحداث وأوامر أكثر.

- Advanced layout customization.
  
  خيارات متقدمة لترتيب العناصر والتحكم فيها.

- Improved code generation.
  
  تحسين طريقة توليد الكود وتنظيمه.

---

## 🤝 Contributions | المساهمة

Found a bug or have an idea? Feel free to open an Issue or submit a Pull Request.

لقيت مشكلة أو عندك فكرة حلوة؟ افتح Issue أو شاركنا بتطوير المشروع عن طريق Pull Request.

---

## 📜 License | الترخيص

Released under the MIT License.

المشروع متاح برخصة MIT، وتقدر تستخدمه وتطوره وتعيد توزيعه حسب شروط الرخصة.

---

**Built with Python and Tkinter.**

**Made for beginners. Open for developers.**

سويته عشان يسهل عليك تعلم تصميم الواجهات، وافتح المجال لأي شخص يطوره ويضيف عليه. ❤️



وسلامتكم ههههه تعبت والله وانا اكتب الشرح ان شاء الله يكون مفهوم  :D 
