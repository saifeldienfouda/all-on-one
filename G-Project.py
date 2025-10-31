
# import tkinter as tk
# from tkinter import messagebox

# # -------- Abstract Window --------
# def open_abstract():
#     abstract_text = (
#         "ملخص عن عسر القراءة (Dyslexia):\n"
#         "عسر القراءة هو صعوبة خاصة في التعلم بتأثر بشكل أساسي على القراءة والكتابة والتهجئة، "
#         "مع إن مستوى الذكاء بيكون عادي أو حتى أعلى من الطبيعي.\n\n"
        
#         "تأثيره على الشخص:\n"
#         "الأشخاص اللي بيعانوا من عسر القراءة ممكن يواجهوا صعوبات في المدرسة أو في حياتهم العملية، "
#         "وده ممكن يقلل من ثقتهم بنفسهم. لكن مع التشخيص المبكر والدعم المناسب، "
#         "بيقدروا يحققوا نجاحات كبيرة في المستقبل.\n\n"
        
#         "ملخص فكرة التطبيق:\n"
#         "التطبيق اتعمل لمساعدة الناس يتعرفوا على عسر القراءة بدري، ويوفر لهم اختبارات بسيطة، "
#         "وتدريبات عملية تساعدهم يحسنوا مهاراتهم، وكمان يوجّههم لمراكز متخصصة. "
#         "هدفنا إن كل شخص عنده صعوبة في التعلم يلاقي أداة تدعمه وتخليه يحقق أقصى إمكانياته."
#     )
#     window = tk.Toplevel(root)
#     window.title("Abstract")
#     window.geometry("500x400")

#     text_widget = tk.Text(window, wrap="word", font=("Arial", 12))
#     text_widget.insert("1.0", abstract_text)
#     text_widget.config(state="disabled")  # للقراءة فقط
#     text_widget.pack(padx=10, pady=10, fill="both", expand=True)


# # -------- Chatbot Window --------
# def open_chatbot():
#     window = tk.Toplevel(root)
#     window.title("Chatbot")
#     window.geometry("500x400")

#     # رسالة البداية
#     label = tk.Label(window, text="How can I help you?\nكيف أقدر أساعدك؟", font=("Arial", 12, "bold"))
#     label.pack(pady=10)

#     # منطقة الردود
#     response_label = tk.Label(window, text="", wraplength=450, justify="left", font=("Arial", 11))
#     response_label.pack(pady=10)

#     # الأسئلة والإجابات الجاهزة
#     qa_pairs = {
#         "ما هو عسر القراءة؟": "عسر القراءة هو اضطراب تعلم يؤثر على القراءة والكتابة والتهجئة.",
#         "هل عسر القراءة مرتبط بالذكاء؟": "لا، الذكاء مش مرتبط بعسر القراءة، المصاب بيكون غالبًا بذكاء طبيعي أو أعلى.",
#         "هل يمكن العلاج؟": "نعم، من خلال التدريب المبكر وبرامج خاصة يتحسن مستوى القراءة والكتابة.",
#         "كيف يساعد التطبيق؟": "التطبيق بيوفر اختبارات وتدريبات، وكمان بيعرض مراكز متخصصة للعلاج.",
#         "هل التدريب مكلف؟": "ده بيعتمد على المركز، بس في اختيارات متنوعة تناسب الجميع."
#     }

#     # دالة عند اختيار سؤال
#     def ask_question(q):
#         response_label.config(text=qa_pairs[q])

#     # إنشاء أزرار الأسئلة
#     for q in qa_pairs.keys():
#         btn = tk.Button(window, text=q, width=50, command=lambda ques=q: ask_question(ques))
#         btn.pack(pady=5)


# # -------- Dummy Functions (اختبارات وتدريبات لسه) --------
# def open_test():
#     messagebox.showinfo("Tests", "هنا هتتحط الاختبارات (لسه).")

# def open_training():
#     messagebox.showinfo("Training", "هنا هتتحط التدريبات (لسه).")


# # -------- Main Window --------
# root = tk.Tk()
# root.title("Dyslexia App")
# root.geometry("400x400")

# tk.Label(root, text="Main Menu", font=("Arial", 14, "bold")).pack(pady=10)

# # الأزرار (بالعربي + إنجليزي)
# tk.Button(root, text="زود معرفتك (Abstract)", width=40, command=open_abstract).pack(pady=5)
# tk.Button(root, text="اختبر نفسك (Tests)", width=40, command=open_test).pack(pady=5)
# tk.Button(root, text="قوي مهاراتك (Training)", width=40, command=open_training).pack(pady=5)
# tk.Button(root, text="محتاج مساعدة؟ (Chatbot)", width=40, command=open_chatbot).pack(pady=5)
# tk.Button(root, text="المراكز (Centers)", width=40).pack(pady=5)  # لسه هنعملها بعدين

# root.mainloop()






# import tkinter as tk


# mcq_questions = [
#     {"q": "لون السماء في النهار......؟", "choices": ["أ- أزرق", "ب- أخضر", "ج- أحمر"], "answer": "أ"},
#     {"q": "عدد إصبع في اليد الواحدة......؟", "choices": ["أ- خمسة", "ب- أربعة", "ج- ستة"], "answer": "أ"},
#     {"q": "عكس كلمة كبير......؟", "choices": ["أ- صغير", "ب- طويل", "ج- قصير"], "answer": "أ"},
#     {"q": "لون الموز......؟", "choices": ["أ- أصفر", "ب- أحمر", "ج- أزرق"], "answer": "أ"},
#     {"q": "عكس كلمة فوق......؟", "choices": ["أ- امام", "ب- تحت", "ج- خلف"], "answer": "ب"},
#     {"q": "الانسان له......عين/عيون؟", "choices": ["أ- واحد", "ب- اثنان", "ج- ثلاث"], "answer": "ب"},
#     {"q": "ننام على......؟", "choices": ["أ- على السرير", "ب- على الطاولة", "ج- في الشارع"], "answer": "أ"},
#     {"q": "لون الحليب......؟", "choices": ["أ- أبيض", "ب- أسود", "ج- أخضر"], "answer": "أ"},
#     {"q": "عكس كلمة طويل......؟", "choices": ["أ- قصير", "ب- عريض", "ج- صغير"], "answer": "أ"},
#     {"q": "عدد ايام الأسبوع......؟", "choices": ["أ- سبعة", "ب- خمسة", "ج- عشرة"], "answer": "أ"},
# ]

# typing_texts = [
#     "أنا أحبك",
#     "هذا بيت",
#     "هذه شمس",
#     "هذا قلم",
#     "أنا سعيد",
#     "هي أمي",
#     "هو أبي",
#     "هذا باب",
#     "هذه يد",
#     "أنا هنا",
# ]

# class DyslexiaExam:
#     def _init_(self, root):
#         self.root = root
#         self.root.title("اختبار بسيط")
#         self.root.configure(bg="#f5f5f5")
#         self.current_mcq = 0
#         self.current_typing = 0
#         self.mcq_score = 0
#         self.typing_score = 0

#         header = tk.Label(self.root, text="✦ اختبار مبسط ✦", font=("Arial", 28, "bold"), bg="#4a90e2", fg="white", pady=15)
#         header.pack(fill="x")

#         self.content_frame = tk.Frame(self.root, bg="#f5f5f5")
#         self.content_frame.pack(expand=True, fill="both", pady=20)

#         self.show_mcq()

#     def show_mcq(self):
#         self.clear_window()
#         if self.current_mcq < len(mcq_questions):
#             q_data = mcq_questions[self.current_mcq]
#             tk.Label(self.content_frame, text=f"سؤال {self.current_mcq+1}: {q_data['q']}", font=("Arial", 22), bg="#f5f5f5").pack(pady=20)
#             self.var = tk.StringVar()
#             for choice in q_data["choices"]:
#                 tk.Radiobutton(self.content_frame, text=choice, variable=self.var, value=choice[0],
#                             font=("Arial", 18), bg="#f5f5f5", anchor="w").pack(fill="x", padx=100, pady=5)
#             tk.Button(self.content_frame, text="التالي", font=("Arial", 18, "bold"), bg="#4a90e2", fg="white",
#                     activebackground="#357ab8", activeforeground="white", command=self.check_mcq).pack(pady=30)
#         else:
#             self.show_typing()

#     def check_mcq(self):
#         selected = self.var.get()
#         correct = mcq_questions[self.current_mcq]["answer"]
#         if selected == correct:
#             self.mcq_score += 1
#         self.current_mcq += 1
#         self.show_mcq()

#     def show_typing(self):
#         self.clear_window()
#         if self.current_typing < len(typing_texts):
#             self.target_text = typing_texts[self.current_typing]
#             tk.Label(self.content_frame, text="اكتب النص التالي:", font=("Arial", 22), bg="#f5f5f5").pack(pady=15)
#             tk.Label(self.content_frame, text=self.target_text, font=("Arial", 26, "bold"), fg="#4a90e2", bg="#f5f5f5").pack(pady=15)
#             self.entry = tk.Entry(self.content_frame, font=("Arial", 22), width=30, justify="center")
#             self.entry.pack(pady=15)
#             tk.Button(self.content_frame, text="تحقق", font=("Arial", 18, "bold"), bg="#4a90e2", fg="white",
#                     activebackground="#357ab8", activeforeground="white", command=self.check_typing).pack(pady=20)
#         else:
#             self.show_result()

#     def check_typing(self):
#         user_text = self.entry.get()
#         correct_text = self.target_text
#         correct_letters = sum(1 for u, c in zip(user_text, correct_text) if u == c)
#         accuracy = (correct_letters / len(correct_text)) * 100
#         self.typing_score += accuracy
#         self.current_typing += 1
#         self.show_typing()

#     def show_result(self):
#         self.clear_window()
#         total_mcq = len(mcq_questions)
#         total_typing = len(typing_texts)
#         mcq_percentage = (self.mcq_score / total_mcq) * 100
#         typing_percentage = self.typing_score / total_typing
#         final_score = (mcq_percentage + typing_percentage) / 2
#         result_text = f"""
#         ✦ نتيجة الاختبار ✦
#         نسبة الأسئلة الاختيارية: {mcq_percentage:.2f}%
#         نسبة الكتابة: {typing_percentage:.2f}%
#         النتيجة النهائية: {final_score:.2f}%
#         """
#         tk.Label(self.content_frame, text=result_text, font=("Arial", 22, "bold"), bg="#f5f5f5", fg="#333").pack(pady=40)
#         tk.Button(self.content_frame, text="إنهاء", font=("Arial", 18, "bold"), bg="#d9534f", fg="white",
#                 activebackground="#c9302c", activeforeground="white", command=self.root.quit).pack(pady=20)

#     def clear_window(self):
#         for widget in self.content_frame.winfo_children():
#             widget.destroy()

# if __name__ == "_main_":
#     root = tk.Tk()
#     root.geometry("1100x750")
#     root.geometry("800x520+400+150")
#     root.minsize(800, 520)
#     app = DyslexiaExam(root)
#     root.mainloop()


#/////////////////Finallest///////////////////////////////

# import tkinter as tk
# from tkinter import messagebox

# # -------- Abstract Window --------
# def open_abstract():
#     abstract_text = (
#         "ملخص عن عسر القراءة (Dyslexia):\n"
#         "عسر القراءة هو صعوبة خاصة في التعلم بتأثر بشكل أساسي على القراءة والكتابة والتهجئة، "
#         "مع إن مستوى الذكاء بيكون عادي أو حتى أعلى من الطبيعي.\n\n"
        
#         "تأثيره على الشخص:\n"
#         "الأشخاص اللي بيعانوا من عسر القراءة ممكن يواجهوا صعوبات في المدرسة أو في حياتهم العملية، "
#         "وده ممكن يقلل من ثقتهم بنفسهم. لكن مع التشخيص المبكر والدعم المناسب، "
#         "بيقدروا يحققوا نجاحات كبيرة في المستقبل.\n\n"
        
#         "ملخص فكرة التطبيق:\n"
#         "التطبيق اتعمل لمساعدة الناس يتعرفوا على عسر القراءة بدري، ويوفر لهم اختبارات بسيطة، "
#         "وتدريبات عملية تساعدهم يحسنوا مهاراتهم، وكمان يوجّههم لمراكز متخصصة. "
#         "هدفنا إن كل شخص عنده صعوبة في التعلم يلاقي أداة تدعمه وتخليه يحقق أقصى إمكانياته."
#     )
#     window = tk.Toplevel(root)
#     window.title("Abstract")
#     window.geometry("500x400")

#     text_widget = tk.Text(window, wrap="word", font=("Arial", 12))
#     text_widget.insert("1.0", abstract_text)
#     text_widget.config(state="disabled")  # للقراءة فقط
#     text_widget.pack(padx=10, pady=10, fill="both", expand=True)


# # -------- Chatbot Window --------
# def open_chatbot():
#     window = tk.Toplevel(root)
#     window.title("Chatbot")
#     window.geometry("500x400")

#     # رسالة البداية
#     label = tk.Label(window, text="How can I help you?\nكيف أقدر أساعدك؟", font=("Arial", 12, "bold"))
#     label.pack(pady=10)

#     # منطقة الردود
#     response_label = tk.Label(window, text="", wraplength=450, justify="left", font=("Arial", 11))
#     response_label.pack(pady=10)

#     # الأسئلة والإجابات الجاهزة
#     qa_pairs = {
#         "ما هو عسر القراءة؟": "عسر القراءة هو اضطراب تعلم يؤثر على القراءة والكتابة والتهجئة.",
#         "هل عسر القراءة مرتبط بالذكاء؟": "لا، الذكاء مش مرتبط بعسر القراءة، المصاب بيكون غالبًا بذكاء طبيعي أو أعلى.",
#         "هل يمكن العلاج؟": "نعم، من خلال التدريب المبكر وبرامج خاصة يتحسن مستوى القراءة والكتابة.",
#         "كيف يساعد التطبيق؟": "التطبيق بيوفر اختبارات وتدريبات، وكمان بيعرض مراكز متخصصة للعلاج.",
#         "هل التدريب مكلف؟": "ده بيعتمد على المركز، بس في اختيارات متنوعة تناسب الجميع."
#     }

#     # دالة عند اختيار سؤال
#     def ask_question(q):
#         response_label.config(text=qa_pairs[q])

#     # إنشاء أزرار الأسئلة
#     for q in qa_pairs.keys():
#         btn = tk.Button(window, text=q, width=50, command=lambda ques=q: ask_question(ques))
#         btn.pack(pady=5)


# # -------- Dummy Functions (اختبارات وتدريبات لسه) --------
# def open_test():
#     messagebox.showinfo("Tests", "هنا هتتحط الاختبارات (لسه).")

# def open_training():
#     messagebox.showinfo("Training", "هنا هتتحط التدريبات (لسه).")



# # -------- Centers Window --------
# def open_centers():
#     window = tk.Toplevel(root)
#     window.title("Centers")
#     window.geometry("650x450")

#     centers = [
#         {"name": "مركز النور", "gov": "القاهرة", "time": "9ص - 5م", "price": 150},
#         {"name": "مركز الأمل", "gov": "الجيزة", "time": "10ص - 6م", "price": 120},
#         {"name": "مركز الشفاء", "gov": "الإسكندرية", "time": "8ص - 4م", "price": 200},
#         {"name": "مركز السلام", "gov": "المنصورة", "time": "9ص - 3م", "price": 100},
#         {"name": "مركز الفتح", "gov": "أسيوط", "time": "10ص - 2م", "price": 90},
#         {"name": "مركز الريادة", "gov": "سوهاج", "time": "8ص - 1م", "price": 110},
#         {"name": "مركز الهداية", "gov": "المنيا", "time": "9ص - 5م", "price": 130},
#         {"name": "مركز الحياة", "gov": "طنطا", "time": "10ص - 6م", "price": 140},
#         {"name": "مركز التيسير", "gov": "بورسعيد", "time": "8ص - 4م", "price": 160},
#         {"name": "مركز الهدى", "gov": "الفيوم", "time": "9ص - 2م", "price": 80},
#         {"name": "مركز النخبة", "gov": "الأقصر", "time": "10ص - 3م", "price": 170},
#         {"name": "مركز الصفوة", "gov": "قنا", "time": "9ص - 4م", "price": 95},
#     ]

#     # Bubble sort function
#     def bubble_sort(data, ascending=True):
#         n = len(data)
#         for i in range(n):
#             for j in range(0, n-i-1):
#                 if ascending:
#                     if data[j]["price"] > data[j+1]["price"]:
#                         data[j], data[j+1] = data[j+1], data[j]
#                 else:
#                     if data[j]["price"] < data[j+1]["price"]:
#                         data[j], data[j+1] = data[j+1], data[j]
#         return data

#     # إطار للهيدر
#     header_frame = tk.Frame(window)
#     header_frame.pack(pady=5)

#     tk.Label(header_frame, text="اسم المركز", width=20, font=("Arial", 11, "bold"), borderwidth=1, relief="solid").grid(row=0, column=0)
#     tk.Label(header_frame, text="المحافظة", width=15, font=("Arial", 11, "bold"), borderwidth=1, relief="solid").grid(row=0, column=1)
#     tk.Label(header_frame, text="أوقات العمل", width=15, font=("Arial", 11, "bold"), borderwidth=1, relief="solid").grid(row=0, column=2)
#     tk.Label(header_frame, text="سعر الجلسة", width=15, font=("Arial", 11, "bold"), borderwidth=1, relief="solid").grid(row=0, column=3)

#     # إطار لعرض البيانات
#     data_frame = tk.Frame(window)
#     data_frame.pack(pady=10)

#     rows_labels = []  # نخزن اللابلز عشان نقدر نمسحهم ونعرض الجديد

#     def display_centers(data):
#         # امسح اللي كان موجود
#         for lbl in rows_labels:
#             lbl.destroy()
#         rows_labels.clear()

#         # اعرض البيانات
#         for i, c in enumerate(data):
#             lbl1 = tk.Label(data_frame, text=c['name'], width=20, borderwidth=1, relief="solid")
#             lbl2 = tk.Label(data_frame, text=c['gov'], width=15, borderwidth=1, relief="solid")
#             lbl3 = tk.Label(data_frame, text=c['time'], width=15, borderwidth=1, relief="solid")
#             lbl4 = tk.Label(data_frame, text=f"{c['price']} جنيه", width=15, borderwidth=1, relief="solid")

#             lbl1.grid(row=i, column=0)
#             lbl2.grid(row=i, column=1)
#             lbl3.grid(row=i, column=2)
#             lbl4.grid(row=i, column=3)

#             rows_labels.extend([lbl1, lbl2, lbl3, lbl4])

#     # عرض مبدئي (تصاعدي)
#     sorted_centers = bubble_sort(centers, ascending=True)
#     display_centers(sorted_centers)

#     # أزرار التحكم
#     btn_frame = tk.Frame(window)
#     btn_frame.pack()

#     asc_btn = tk.Button(btn_frame, text="ترتيب تصاعدي", command=lambda: display_centers(bubble_sort(centers, True)))
#     asc_btn.grid(row=0, column=0, padx=10)

#     desc_btn = tk.Button(btn_frame, text="ترتيب تنازلي", command=lambda: display_centers(bubble_sort(centers, False)))
#     desc_btn.grid(row=0, column=1, padx=10)


# # -------- Main Window --------
# root = tk.Tk()
# root.title("Dyslexia App")
# root.geometry("400x400")

# tk.Label(root, text="Main Menu", font=("Arial", 14, "bold")).pack(pady=10)

# # الأزرار (بالعربي + إنجليزي)
# tk.Button(root, text="زود معرفتك (Abstract)", width=40, command=open_abstract).pack(pady=5)
# tk.Button(root, text="اختبر نفسك (Tests)", width=40, command=open_test).pack(pady=5)
# tk.Button(root, text="قوي مهاراتك (Training)", width=40, command=open_training).pack(pady=5)
# tk.Button(root, text="محتاج مساعدة؟ (Chatbot)", width=40, command=open_chatbot).pack(pady=5)
# tk.Button(root, text="المراكز (Centers)", width=40, command=open_centers).pack(pady=5)

# root.mainloop()


#/////////////////////////////////////////////////////////////////




# import tkinter as tk
# from tkinter import messagebox, ttk

# # -------- Abstract Window --------
# def open_abstract():
#     abstract_text = (
#         "ملخص عن عسر القراءة:\n"
#         "عسر القراءة هو صعوبة في القراءة والكتابة رغم أن مستوى الذكاء عادي. "
#         "الشخص المصاب قد يواجه مشاكل في تمييز الكلمات أو تهجئتها بشكل صحيح.\n\n"
        
#         "تأثيره على الشخص:\n"
#         "بيأثر على التحصيل الدراسي والثقة بالنفس، ولو متعالجش ممكن يسبب مشاكل في المستقبل "
#         "زي قلة الفرص التعليمية والوظيفية.\n\n"
        
#         "ملخص فكرة التطبيق:\n"
#         "التطبيق معمول لمساعدة الناس في التعرف على عسر القراءة مبكرًا، "
#         "وتقديم تدريبات خاصة أو توجيههم لمراكز علاج. الهدف إننا ندعم الأشخاص دول ونخليهم يحققوا أقصى إمكانياتهم."
#     )
#     window = tk.Toplevel(root)
#     window.title("Abstract")
#     window.geometry("500x400")

#     text_widget = tk.Text(window, wrap="word", font=("Arial", 12))
#     text_widget.insert("1.0", abstract_text)
#     text_widget.config(state="disabled")  # يخليها للقراءة فقط
#     text_widget.pack(padx=10, pady=10, fill="both", expand=True)


# # -------- Chatbot Window --------
# def open_chatbot():
#     window = tk.Toplevel(root)
#     window.title("Chatbot")
#     window.geometry("500x400")

#     # رسالة البداية
#     label = tk.Label(window, text="How can I help you?", font=("Arial", 12, "bold"))
#     label.pack(pady=10)

#     # منطقة الردود
#     response_label = tk.Label(window, text="", wraplength=450, justify="left", font=("Arial", 11))
#     response_label.pack(pady=10)

#     # الأسئلة والإجابات الجاهزة
#     qa_pairs = {
#         "ما هو عسر القراءة؟": "عسر القراءة هو اضطراب تعلم يؤثر على القراءة والكتابة والتهجئة.",
#         "هل عسر القراءة مرتبط بالذكاء؟": "لا، الشخص المصاب بعسر القراءة عادةً عنده مستوى ذكاء طبيعي أو أعلى.",
#         "هل يمكن العلاج؟": "نعم، من خلال التدريب المبكر وبرامج خاصة يتحسن مستوى القراءة والكتابة.",
#         "كيف يساعد التطبيق؟": "التطبيق يوفر اختبارات وتدريبات، ويعرض مراكز متخصصة للعلاج.",
#         "هل التدريب مكلف؟": "بيختلف حسب المركز، لكن فيه اختيارات متنوعة مناسبة للجميع."
#     }

#     # دالة عند اختيار سؤال
#     def ask_question(q):
#         response_label.config(text=qa_pairs[q])

#     # إنشاء أزرار الأسئلة
#     for q in qa_pairs.keys():
#         btn = tk.Button(window, text=q, width=50, command=lambda ques=q: ask_question(ques))
#         btn.pack(pady=5)



# # -------- Centers Window --------
# def open_centers():
#     window = tk.Toplevel(root)
#     window.title("المراكز (Centers)")
#     window.geometry("700x450")

#     # بيانات المراكز — كل مركز له سعر الآن
#     centers = [
#         {"name": "مركز النور", "gov": "القاهرة", "time": "9ص - 5م", "price": 150},
#         {"name": "مركز الأمل", "gov": "الجيزة", "time": "10ص - 6م", "price": 120},
#         {"name": "مركز الشفاء", "gov": "الإسكندرية", "time": "8ص - 4م", "price": 200},
#         {"name": "مركز السلام", "gov": "المنصورة", "time": "9ص - 3م", "price": 100},
#         {"name": "مركز الفتح", "gov": "أسيوط", "time": "10ص - 2م", "price": 90},
#         {"name": "مركز الريادة", "gov": "سوهاج", "time": "8ص - 1م", "price": 110},
#         {"name": "مركز الهداية", "gov": "المنيا", "time": "9ص - 5م", "price": 130},
#         {"name": "مركز الحياة", "gov": "طنطا", "time": "10ص - 6م", "price": 140},
#         {"name": "مركز التيسير", "gov": "بورسعيد", "time": "8ص - 4م", "price": 160},
#         {"name": "مركز الهدى", "gov": "الفيوم", "time": "9ص - 2م", "price": 80},
#         {"name": "مركز النخبة", "gov": "الأقصر", "time": "10ص - 3م", "price": 170},
#         {"name": "مركز الصفوة", "gov": "قنا", "time": "9ص - 4م", "price": 95},
#     ]

#     # تأكد إن كل مركز له مفتاح price (إذا كان ناقص نحط 0)
#     for c in centers:
#         if "price" not in c or c["price"] is None:
#             c["price"] = 0

#     # Bubble sort (يُرجع نسخة مرتبة حتى لا يغيّر الترتيب الأصلي باللمسة)
#     def bubble_sort(data, ascending=True):
#         result = data[:]  # نسخة
#         n = len(result)
#         for i in range(n):
#             for j in range(0, n - i - 1):
#                 val_j = result[j].get("price", 0)
#                 val_j1 = result[j+1].get("price", 0)
#                 if ascending:
#                     if val_j > val_j1:
#                         result[j], result[j+1] = result[j+1], result[j]
#                 else:
#                     if val_j < val_j1:
#                         result[j], result[j+1] = result[j+1], result[j]
#         return result

#     # هيدر الجدول
#     header_frame = tk.Frame(window)
#     header_frame.pack(pady=5)

#     tk.Label(header_frame, text="اسم المركز", width=30, font=("Arial", 11, "bold"), borderwidth=1, relief="solid").grid(row=0, column=0)
#     tk.Label(header_frame, text="المحافظة", width=20, font=("Arial", 11, "bold"), borderwidth=1, relief="solid").grid(row=0, column=1)
#     tk.Label(header_frame, text="أوقات العمل", width=20, font=("Arial", 11, "bold"), borderwidth=1, relief="solid").grid(row=0, column=2)
#     tk.Label(header_frame, text="سعر الجلسة (جنيه)", width=18, font=("Arial", 11, "bold"), borderwidth=1, relief="solid").grid(row=0, column=3)

#     # إطار عرض البيانات (نستخدم grid لعرض كل صف)
#     data_frame = tk.Frame(window)
#     data_frame.pack(pady=10)

#     rows_labels = []  # نخزن اللابلز عشان نمسحهم عند إعادة العرض

#     def display_centers(data):
#         # امسح الموجود
#         for lbl in rows_labels:
#             lbl.destroy()
#         rows_labels.clear()

#         # عرض كل صف
#         for i, c in enumerate(data):
#             lbl1 = tk.Label(data_frame, text=c["name"], width=30, anchor="w", borderwidth=1, relief="solid")
#             lbl2 = tk.Label(data_frame, text=c["gov"], width=20, anchor="w", borderwidth=1, relief="solid")
#             lbl3 = tk.Label(data_frame, text=c["time"], width=20, anchor="w", borderwidth=1, relief="solid")
#             lbl4 = tk.Label(data_frame, text=f"{c['price']}", width=18, anchor="e", borderwidth=1, relief="solid")

#             lbl1.grid(row=i, column=0, sticky="nsew")
#             lbl2.grid(row=i, column=1, sticky="nsew")
#             lbl3.grid(row=i, column=2, sticky="nsew")
#             lbl4.grid(row=i, column=3, sticky="nsew")

#             rows_labels.extend([lbl1, lbl2, lbl3, lbl4])

#     # فرز افتراضي تصاعدي وعرضه
#     sorted_centers = bubble_sort(centers, ascending=True)
#     display_centers(sorted_centers)

#     # حالة الترتيب الحالية
#     status_var = tk.StringVar(value="الترتيب الحالي: تصاعدي")

#     status_label = tk.Label(window, textvariable=status_var, font=("Arial", 11, "italic"))
#     status_label.pack(pady=5)

#     # أزرار التحكم بالترتيب
#     btn_frame = tk.Frame(window)
#     btn_frame.pack(pady=5)

#     def set_ascending():
#         display_centers(bubble_sort(centers, True))
#         status_var.set("الترتيب الحالي: تصاعدي")

#     def set_descending():
#         display_centers(bubble_sort(centers, False))
#         status_var.set("الترتيب الحالي: تنازلي")

#     asc_btn = tk.Button(btn_frame, text="ترتيب تصاعدي", width=20, command=set_ascending)
#     asc_btn.grid(row=0, column=0, padx=10)

#     desc_btn = tk.Button(btn_frame, text="ترتيب تنازلي", width=20, command=set_descending)
#     desc_btn.grid(row=0, column=1, padx=10)


# # -------- Tests Window --------
# mcq_questions = [
#     {"q": "لون السماء في النهار......؟", "choices": ["أ- أزرق", "ب- أخضر", "ج- أحمر"], "answer": "أ"},
#     {"q": "عدد إصبع في اليد الواحدة......؟", "choices": ["أ- خمسة", "ب- أربعة", "ج- ستة"], "answer": "أ"},
#     {"q": "عكس كلمة كبير......؟", "choices": ["أ- صغير", "ب- طويل", "ج- قصير"], "answer": "أ"},
#     {"q": "لون الموز......؟", "choices": ["أ- أصفر", "ب- أحمر", "ج- أزرق"], "answer": "أ"},
#     {"q": "عكس كلمة فوق......؟", "choices": ["أ- امام", "ب- تحت", "ج- خلف"], "answer": "ب"},
#     {"q": "الانسان له......عين/عيون؟", "choices": ["أ- واحد", "ب- اثنان", "ج- ثلاث"], "answer": "ب"},
#     {"q": "ننام على......؟", "choices": ["أ- على السرير", "ب- على الطاولة", "ج- في الشارع"], "answer": "أ"},
#     {"q": "لون الحليب......؟", "choices": ["أ- أبيض", "ب- أسود", "ج- أخضر"], "answer": "أ"},
#     {"q": "عكس كلمة طويل......؟", "choices": ["أ- قصير", "ب- عريض", "ج- صغير"], "answer": "أ"},
#     {"q": "عدد ايام الأسبوع......؟", "choices": ["أ- سبعة", "ب- خمسة", "ج- عشرة"], "answer": "أ"},
# ]

# typing_texts = [
#     "أنا أحبك", "هذا بيت", "هذه شمس", "هذا قلم", "أنا سعيد",
#     "هي أمي", "هو أبي", "هذا باب", "هذه يد", "أنا هنا",
# ]

# class DyslexiaExam:
#     def __init__(self, root):
#         self.root = root
#         self.root.title("اختبار بسيط")
#         self.root.configure(bg="#f5f5f5")
#         self.current_mcq = 0
#         self.current_typing = 0
#         self.mcq_score = 0
#         self.typing_score = 0

#         header = tk.Label(self.root, text="✦ اختبار مبسط ✦", font=("Arial", 20, "bold"), bg="#4a90e2", fg="white", pady=10)
#         header.pack(fill="x")

#         self.content_frame = tk.Frame(self.root, bg="#f5f5f5")
#         self.content_frame.pack(expand=True, fill="both", pady=20)

#         self.show_mcq()

#     def show_mcq(self):
#         self.clear_window()
#         if self.current_mcq < len(mcq_questions):
#             q_data = mcq_questions[self.current_mcq]
#             tk.Label(self.content_frame, text=f"سؤال {self.current_mcq+1}: {q_data['q']}", font=("Arial", 18), bg="#f5f5f5").pack(pady=20)
#             self.var = tk.StringVar()
#             for choice in q_data["choices"]:
#                 tk.Radiobutton(self.content_frame, text=choice, variable=self.var, value=choice[0],
#                             font=("Arial", 16), bg="#f5f5f5", anchor="w").pack(fill="x", padx=50, pady=5)
#             tk.Button(self.content_frame, text="التالي", font=("Arial", 14, "bold"), bg="#4a90e2", fg="white",
#                     activebackground="#357ab8", activeforeground="white", command=self.check_mcq).pack(pady=20)
#         else:
#             self.show_typing()

#     def check_mcq(self):
#         selected = self.var.get()
#         correct = mcq_questions[self.current_mcq]["answer"]
#         if selected == correct:
#             self.mcq_score += 1
#         self.current_mcq += 1
#         self.show_mcq()

#     def show_typing(self):
#         self.clear_window()
#         if self.current_typing < len(typing_texts):
#             self.target_text = typing_texts[self.current_typing]
#             tk.Label(self.content_frame, text="اكتب النص التالي:", font=("Arial", 18), bg="#f5f5f5").pack(pady=10)
#             tk.Label(self.content_frame, text=self.target_text, font=("Arial", 22, "bold"), fg="#4a90e2", bg="#f5f5f5").pack(pady=10)
#             self.entry = tk.Entry(self.content_frame, font=("Arial", 18), width=30, justify="center")
#             self.entry.pack(pady=10)
#             tk.Button(self.content_frame, text="تحقق", font=("Arial", 14, "bold"), bg="#4a90e2", fg="white",
#                     activebackground="#357ab8", activeforeground="white", command=self.check_typing).pack(pady=15)
#         else:
#             self.show_result()

#     def check_typing(self):
#         user_text = self.entry.get()
#         correct_text = self.target_text
#         correct_letters = sum(1 for u, c in zip(user_text, correct_text) if u == c)
#         accuracy = (correct_letters / len(correct_text)) * 100
#         self.typing_score += accuracy
#         self.current_typing += 1
#         self.show_typing()

#     def show_result(self):
#         self.clear_window()
#         total_mcq = len(mcq_questions)
#         total_typing = len(typing_texts)
#         mcq_percentage = (self.mcq_score / total_mcq) * 100
#         typing_percentage = self.typing_score / total_typing
#         final_score = (mcq_percentage + typing_percentage) / 2
#         result_text = f"""
#         ✦ نتيجة الاختبار ✦
#         نسبة الأسئلة الاختيارية: {mcq_percentage:.2f}%
#         نسبة الكتابة: {typing_percentage:.2f}%
#         النتيجة النهائية: {final_score:.2f}%
#         """
#         tk.Label(self.content_frame, text=result_text, font=("Arial", 18, "bold"), bg="#f5f5f5", fg="#333").pack(pady=20)
#         tk.Button(self.content_frame, text="إنهاء", font=("Arial", 14, "bold"), bg="#d9534f", fg="white",
#                 activebackground="#c9302c", activeforeground="white", command=self.root.destroy).pack(pady=15)

#     def clear_window(self):
#         for widget in self.content_frame.winfo_children():
#             widget.destroy()


# def open_test():
#     test_window = tk.Toplevel(root)
#     test_window.geometry("800x520+400+150")
#     test_window.minsize(800, 520)
#     DyslexiaExam(test_window)


# # -------- Training Placeholder --------
# def open_training():
#     messagebox.showinfo("Training", "هنا هتتحط التدريبات (لسه).")


# # -------- Main Window --------
# root = tk.Tk()
# root.title("Dyslexia App")
# root.geometry("400x400")

# tk.Label(root, text="Main Menu", font=("Arial", 14, "bold")).pack(pady=10)

# tk.Button(root, text="زود معرفتك (Abstract)", width=40, command=open_abstract).pack(pady=5)
# tk.Button(root, text="اختبر نفسك (Tests)", width=40, command=open_test).pack(pady=5)
# tk.Button(root, text="قوي مهاراتك (Training)", width=40, command=open_training).pack(pady=5)
# tk.Button(root, text="محتاج مساعدة؟ (Chatbot)", width=40, command=open_chatbot).pack(pady=5)
# tk.Button(root, text="المراكز (Centers)", width=40, command=open_centers).pack(pady=5)

# root.mainloop()



#///////////////////////////////////////////////////////////////////////////



# import tkinter as tk
# from tkinter import messagebox, ttk

# # -------- Abstract Window --------

# def open_abstract():
#     abstract_text = (
#         "ملخص عن عسر القراءة(Dyslexia) :\n"
#         "عسر القراءة هو صعوبة في القراءة والكتابة رغم أن مستوى الذكاء عادي. "
#         "الشخص المصاب قد يواجه مشاكل في تمييز الكلمات أو تهجئتها بشكل صحيح.\n\n"
        
#         "تأثيره على الشخص :\n"
#         "بيأثر على التحصيل الدراسي والثقة بالنفس، ولو متعالجش ممكن يسبب مشاكل في المستقبل "
#         "زي قلة الفرص التعليمية والوظيفية.\n\n"
        
#         "ملخص فكرة التطبيق :\n"
#         "التطبيق معمول لمساعدة الناس في التعرف على عسر القراءة مبكرًا، "
#         "وتقديم تدريبات خاصة أو توجيههم لمراكز علاج. الهدف إننا ندعم الأشخاص دول ونخليهم يحققوا أقصى إمكانياتهم."
#     )
#     window = tk.Toplevel(root)
#     window.title("Abstract")
#     window.geometry("500x400")

#     text_widget = tk.Text(window, wrap="word", font=("Arial", 12))
#     text_widget.insert("1.0", abstract_text)
#     text_widget.config(state="disabled")  
#     text_widget.pack(padx=10, pady=10, fill="both", expand=True)


# # -------- Chatbot Window --------

# def open_chatbot():
#     window = tk.Toplevel(root)
#     window.title("Chatbot")
#     window.geometry("500x400")


#     label = tk.Label(window, text="How can I help you?", font=("Arial", 12, "bold"))
#     label.pack(pady=10)


#     response_label = tk.Label(window, text="", wraplength=450, justify="left", font=("Arial", 11))
#     response_label.pack(pady=10)


#     qa_pairs = {
#         "ما هو عسر القراءة؟": "عسر القراءة هو اضطراب تعلم يؤثر على القراءة والكتابة والتهجئة.",
#         "هل عسر القراءة مرتبط بالذكاء؟": "لا، الشخص المصاب بعسر القراءة عادةً عنده مستوى ذكاء طبيعي أو أعلى.",
#         "هل يمكن العلاج؟": "نعم، من خلال التدريب المبكر وبرامج خاصة يتحسن مستوى القراءة والكتابة.",
#         "كيف يساعد التطبيق؟": "التطبيق يوفر اختبارات وتدريبات، ويعرض مراكز متخصصة للعلاج.",
#         "هل التدريب مكلف؟": "بيختلف حسب المركز، لكن فيه اختيارات متنوعة مناسبة للجميع."
#     }


#     def ask_question(q):
#         response_label.config(text=qa_pairs[q])


#     for q in qa_pairs.keys():
#         btn = tk.Button(window, text=q, width=50, command=lambda ques=q: ask_question(ques))
#         btn.pack(pady=5)



# # -------- Centers Window --------


# def open_centers():
#     window = tk.Toplevel(root)
#     window.title("المراكز (Centers)")
#     window.geometry("700x450")


#     centers = [
#         {"name": "مركز النور", "gov": "القاهرة", "time": "9ص - 5م", "price": 150},
#         {"name": "مركز الأمل", "gov": "الجيزة", "time": "10ص - 6م", "price": 120},
#         {"name": "مركز الشفاء", "gov": "الإسكندرية", "time": "8ص - 4م", "price": 200},
#         {"name": "مركز السلام", "gov": "المنصورة", "time": "9ص - 3م", "price": 100},
#         {"name": "مركز الفتح", "gov": "أسيوط", "time": "10ص - 2م", "price": 90},
#         {"name": "مركز الريادة", "gov": "سوهاج", "time": "8ص - 1م", "price": 110},
#         {"name": "مركز الهداية", "gov": "المنيا", "time": "9ص - 5م", "price": 130},
#         {"name": "مركز الحياة", "gov": "طنطا", "time": "10ص - 6م", "price": 140},
#         {"name": "مركز التيسير", "gov": "بورسعيد", "time": "8ص - 4م", "price": 160},
#         {"name": "مركز الهدى", "gov": "الفيوم", "time": "9ص - 2م", "price": 80},
#         {"name": "مركز النخبة", "gov": "الأقصر", "time": "10ص - 3م", "price": 170},
#         {"name": "مركز الصفوة", "gov": "قنا", "time": "9ص - 4م", "price": 95},
#     ]


#     for c in centers:
#         if "price" not in c or c["price"] is None:
#             c["price"] = 0


#     def bubble_sort(data, ascending=True):
#         result = data[:]  
#         n = len(result)
#         for i in range(n):
#             for j in range(0, n - i - 1):
#                 val_j = result[j].get("price", 0)
#                 val_j1 = result[j+1].get("price", 0)
#                 if ascending:
#                     if val_j > val_j1:
#                         result[j], result[j+1] = result[j+1], result[j]
#                 else:
#                     if val_j < val_j1:
#                         result[j], result[j+1] = result[j+1], result[j]
#         return result


#     header_frame = tk.Frame(window)
#     header_frame.pack(pady=5)

#     tk.Label(header_frame, text="اسم المركز", width=30, font=("Arial", 11, "bold"), borderwidth=1, relief="solid").grid(row=0, column=0)
#     tk.Label(header_frame, text="المحافظة", width=20, font=("Arial", 11, "bold"), borderwidth=1, relief="solid").grid(row=0, column=1)
#     tk.Label(header_frame, text="أوقات العمل", width=20, font=("Arial", 11, "bold"), borderwidth=1, relief="solid").grid(row=0, column=2)
#     tk.Label(header_frame, text="سعر الجلسة (جنيه)", width=18, font=("Arial", 11, "bold"), borderwidth=1, relief="solid").grid(row=0, column=3)


#     data_frame = tk.Frame(window)
#     data_frame.pack(pady=10)

#     rows_labels = []  

#     def display_centers(data):

#         for lbl in rows_labels:
#             lbl.destroy()
#         rows_labels.clear()


#         for i, c in enumerate(data):
#             lbl1 = tk.Label(data_frame, text=c["name"], width=30, anchor="w", borderwidth=1, relief="solid")
#             lbl2 = tk.Label(data_frame, text=c["gov"], width=20, anchor="w", borderwidth=1, relief="solid")
#             lbl3 = tk.Label(data_frame, text=c["time"], width=20, anchor="w", borderwidth=1, relief="solid")
#             lbl4 = tk.Label(data_frame, text=f"{c['price']}", width=18, anchor="e", borderwidth=1, relief="solid")

#             lbl1.grid(row=i, column=0, sticky="nsew")
#             lbl2.grid(row=i, column=1, sticky="nsew")
#             lbl3.grid(row=i, column=2, sticky="nsew")
#             lbl4.grid(row=i, column=3, sticky="nsew")

#             rows_labels.extend([lbl1, lbl2, lbl3, lbl4])


#     sorted_centers = bubble_sort(centers, ascending=True)
#     display_centers(sorted_centers)


#     status_var = tk.StringVar(value="الترتيب الحالي: تصاعدي")

#     status_label = tk.Label(window, textvariable=status_var, font=("Arial", 11, "italic"))
#     status_label.pack(pady=5)


#     btn_frame = tk.Frame(window)
#     btn_frame.pack(pady=5)

#     def set_ascending():
#         display_centers(bubble_sort(centers, True))
#         status_var.set("الترتيب الحالي: تصاعدي")

#     def set_descending():
#         display_centers(bubble_sort(centers, False))
#         status_var.set("الترتيب الحالي: تنازلي")

#     asc_btn = tk.Button(btn_frame, text="ترتيب تصاعدي", width=20, command=set_ascending)
#     asc_btn.grid(row=0, column=0, padx=10)

#     desc_btn = tk.Button(btn_frame, text="ترتيب تنازلي", width=20, command=set_descending)
#     desc_btn.grid(row=0, column=1, padx=10)


# # -------- Tests Window --------


# mcq_questions = [
#     {"q": "لون السماء في النهار......؟", "choices": ["أ- أزرق", "ب- أخضر", "ج- أحمر"], "answer": "أ"},
#     {"q": "عدد إصبع في اليد الواحدة......؟", "choices": ["أ- خمسة", "ب- أربعة", "ج- ستة"], "answer": "أ"},
#     {"q": "عكس كلمة كبير......؟", "choices": ["أ- صغير", "ب- طويل", "ج- قصير"], "answer": "أ"},
#     {"q": "لون الموز......؟", "choices": ["أ- أصفر", "ب- أحمر", "ج- أزرق"], "answer": "أ"},
#     {"q": "عكس كلمة فوق......؟", "choices": ["أ- امام", "ب- تحت", "ج- خلف"], "answer": "ب"},
#     {"q": "الانسان له......عين/عيون؟", "choices": ["أ- واحد", "ب- اثنان", "ج- ثلاث"], "answer": "ب"},
#     {"q": "ننام على......؟", "choices": ["أ- على السرير", "ب- على الطاولة", "ج- في الشارع"], "answer": "أ"},
#     {"q": "لون الحليب......؟", "choices": ["أ- أبيض", "ب- أسود", "ج- أخضر"], "answer": "أ"},
#     {"q": "عكس كلمة طويل......؟", "choices": ["أ- قصير", "ب- عريض", "ج- صغير"], "answer": "أ"},
#     {"q": "عدد ايام الأسبوع......؟", "choices": ["أ- سبعة", "ب- خمسة", "ج- عشرة"], "answer": "أ"},
# ]

# typing_texts = [
#     "أنا أحبك", "هذا بيت", "هذه شمس", "هذا قلم", "أنا سعيد",
#     "هي أمي", "هو أبي", "هذا باب", "هذه يد", "أنا هنا",
# ]

# class DyslexiaExam:
#     def __init__(self, root):
#         self.root = root
#         self.root.title("اختبار بسيط")
#         self.root.configure(bg="#f5f5f5")
#         self.current_mcq = 0
#         self.current_typing = 0
#         self.mcq_score = 0
#         self.typing_score = 0

#         header = tk.Label(self.root, text="✦ اختبار مبسط ✦", font=("Arial", 20, "bold"), bg="#4a90e2", fg="white", pady=10)
#         header.pack(fill="x")

#         self.content_frame = tk.Frame(self.root, bg="#f5f5f5")
#         self.content_frame.pack(expand=True, fill="both", pady=20)

#         self.show_mcq()


#     def show_mcq(self):
#         self.clear_window()
#         if self.current_mcq < len(mcq_questions):
#             q_data = mcq_questions[self.current_mcq]
#             tk.Label(self.content_frame, text=f"سؤال {self.current_mcq+1}: {q_data['q']}", font=("Arial", 18), bg="#f5f5f5").pack(pady=20)
#             self.var = tk.StringVar()
#             for choice in q_data["choices"]:
#                 tk.Radiobutton(self.content_frame, text=choice, variable=self.var, value=choice[0],
#                             font=("Arial", 16), bg="#f5f5f5", anchor="w").pack(fill="x", padx=50, pady=5)
#             tk.Button(self.content_frame, text="التالي", font=("Arial", 14, "bold"), bg="#4a90e2", fg="white",
#                     activebackground="#357ab8", activeforeground="white", command=self.check_mcq).pack(pady=20)
#         else:
#             self.show_typing()



#     def check_mcq(self):
#         selected = self.var.get()
#         correct = mcq_questions[self.current_mcq]["answer"]
#         if selected == correct:
#             self.mcq_score += 1
#         self.current_mcq += 1
#         self.show_mcq()



#     def show_typing(self):
#         self.clear_window()
#         if self.current_typing < len(typing_texts):
#             self.target_text = typing_texts[self.current_typing]
#             tk.Label(self.content_frame, text="اكتب النص التالي:", font=("Arial", 18), bg="#f5f5f5").pack(pady=10)
#             tk.Label(self.content_frame, text=self.target_text, font=("Arial", 22, "bold"), fg="#4a90e2", bg="#f5f5f5").pack(pady=10)
#             self.entry = tk.Entry(self.content_frame, font=("Arial", 18), width=30, justify="center")
#             self.entry.pack(pady=10)
#             tk.Button(self.content_frame, text="تحقق", font=("Arial", 14, "bold"), bg="#4a90e2", fg="white",
#                     activebackground="#357ab8", activeforeground="white", command=self.check_typing).pack(pady=15)
#         else:
#             self.show_result()



#     def check_typing(self):
#         user_text = self.entry.get()
#         correct_text = self.target_text
#         correct_letters = sum(1 for u, c in zip(user_text, correct_text) if u == c)
#         accuracy = (correct_letters / len(correct_text)) * 100
#         self.typing_score += accuracy
#         self.current_typing += 1
#         self.show_typing()



#     def show_result(self):
#         self.clear_window()
#         total_mcq = len(mcq_questions)
#         total_typing = len(typing_texts)
#         mcq_percentage = (self.mcq_score / total_mcq) * 100
#         typing_percentage = self.typing_score / total_typing
#         final_score = (mcq_percentage + typing_percentage) / 2
#         result_text = f"""
#         ✦ نتيجة الاختبار ✦
#         نسبة الأسئلة الاختيارية: {mcq_percentage:.2f}%
#         نسبة الكتابة: {typing_percentage:.2f}%
#         النتيجة النهائية: {final_score:.2f}%
#         """
#         tk.Label(self.content_frame, text=result_text, font=("Arial", 18, "bold"), bg="#f5f5f5", fg="#333").pack(pady=20)
#         tk.Button(self.content_frame, text="إنهاء", font=("Arial", 14, "bold"), bg="#d9534f", fg="white",
#                 activebackground="#c9302c", activeforeground="white", command=self.root.destroy).pack(pady=15)



#     def clear_window(self):
#         for widget in self.content_frame.winfo_children():
#             widget.destroy()



# def open_test():
#     test_window = tk.Toplevel(root)
#     test_window.geometry("800x520+400+150")
#     test_window.minsize(800, 520)
#     DyslexiaExam(test_window)


# # -------- Training Placeholder --------
# def open_training():
#     messagebox.showinfo("Training", "هنا هتتحط التدريبات (لسه).")


# # -------- Main Window --------

# root = tk.Tk()
# root.title("Dyslexia App")
# root.geometry("400x400")

# tk.Label(root, text="Main Menu", font=("Arial", 14, "bold")).pack(pady=10)

# tk.Button(root, text="زود معرفتك (Abstract)", width=40, command=open_abstract).pack(pady=5)
# tk.Button(root, text="اختبر نفسك (Tests)", width=40, command=open_test).pack(pady=5)
# tk.Button(root, text="قوي مهاراتك (Training)", width=40, command=open_training).pack(pady=5)
# tk.Button(root, text="محتاج مساعدة؟ (Chatbot)", width=40, command=open_chatbot).pack(pady=5)
# tk.Button(root, text="المراكز (Centers)", width=40, command=open_centers).pack(pady=5)

# root.mainloop()



import tkinter as tk
from tkinter import messagebox
import hashlib
import json
import os

# ---------------- Security / Auth ----------------
# start training locked
training_key = False

USERS_FILE = "users.json"

def load_users():
    if not os.path.exists(USERS_FILE):
        return {}
    with open(USERS_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except:
            return {}

def save_users(users):
    with open(USERS_FILE, "w", encoding="utf-8") as f:
        json.dump(users, f, ensure_ascii=False, indent=2)

def hash_password(password):
    return hashlib.sha256(password.encode("utf-8")).hexdigest()

def open_register():
    reg_win = tk.Toplevel(root)
    reg_win.title("تسجيل مستخدم جديد")
    reg_win.geometry("400x300")

    tk.Label(reg_win, text="اسم المستخدم:", font=("Arial", 14)).pack(pady=8)
    username_entry = tk.Entry(reg_win, font=("Arial", 14))
    username_entry.pack(pady=5)

    tk.Label(reg_win, text="كلمة المرور:", font=("Arial", 14)).pack(pady=8)
    password_entry = tk.Entry(reg_win, show="*", font=("Arial", 14))
    password_entry.pack(pady=5)

    def register_action():
        username = username_entry.get().strip()
        password = password_entry.get().strip()
        if not username or not password:
            messagebox.showwarning("تحذير", "يرجى إدخال اسم مستخدم وكلمة مرور.")
            return
        users = load_users()
        if username in users:
            messagebox.showerror("خطأ", "اسم المستخدم موجود بالفعل.")
            return
        users[username] = {"password": hash_password(password)}
        save_users(users)
        messagebox.showinfo("تم", "تم التسجيل بنجاح! يمكنك الآن تسجيل الدخول.")
        reg_win.destroy()

    tk.Button(reg_win, text="تسجيل", font=("Arial", 14), bg="#4a90e2", fg="white",
            command=register_action).pack(pady=20)

def open_login():
    login_win = tk.Toplevel(root)
    login_win.title("تسجيل الدخول")
    login_win.geometry("400x300")

    tk.Label(login_win, text="اسم المستخدم:", font=("Arial", 14)).pack(pady=8)
    username_entry = tk.Entry(login_win, font=("Arial", 14))
    username_entry.pack(pady=5)

    tk.Label(login_win, text="كلمة المرور:", font=("Arial", 14)).pack(pady=8)
    password_entry = tk.Entry(login_win, show="*", font=("Arial", 14))
    password_entry.pack(pady=5)

    def login_action():
        global training_key
        username = username_entry.get().strip()
        password = password_entry.get().strip()
        users = load_users()
        if username not in users:
            messagebox.showerror("خطأ", "اسم المستخدم غير موجود.")
            return
        if users[username]["password"] != hash_password(password):
            messagebox.showerror("خطأ", "كلمة المرور غير صحيحة.")
            return
        training_key = True
        messagebox.showinfo("تم", f"مرحبًا {username} — تم تسجيل الدخول بنجاح!\nالتدريب متاح الآن.")
        login_win.destroy()

    tk.Button(login_win, text="دخول", font=("Arial", 14), bg="#4a90e2", fg="white",
            command=login_action).pack(pady=20)

# ---------------- Abstract ----------------
def open_abstract():
    abstract_text = (
        "✦ ملخص عن عسر القراءة (Dyslexia) ✦\n\n"
        "عسر القراءة هو صعوبة في القراءة والكتابة رغم أن مستوى الذكاء عادي.\n"
        "الشخص المصاب قد يواجه مشاكل في تمييز الكلمات أو تهجئتها بشكل صحيح.\n\n"
        "✦ تأثيره على الشخص:\n"
        "بيأثر على التحصيل الدراسي والثقة بالنفس، ولو متعالجش ممكن يسبب مشاكل "
        "زي قلة الفرص التعليمية والوظيفية.\n\n"
        "✦ ملخص فكرة التطبيق:\n"
        "التطبيق معمول لمساعدة الناس في التعرف على عسر القراءة مبكرًا، "
        "وتقديم تدريبات خاصة أو توجيههم لمراكز علاج."
    )

    window = tk.Toplevel(root)
    window.title("Abstract")
    window.geometry("700x500")

    header = tk.Label(window, text="✦ Abstract ✦", font=("Arial", 26, "bold"),
                    bg="#4a90e2", fg="white", pady=15)
    header.pack(fill="x")

    text_widget = tk.Text(window, wrap="word", font=("Arial", 16), bg="#f5f5f5")
    text_widget.insert("1.0", abstract_text)
    text_widget.config(state="disabled")
    text_widget.pack(padx=15, pady=15, fill="both", expand=True)


# ---------------- Chatbot ----------------
def open_chatbot():
    window = tk.Toplevel(root)
    window.title("Chatbot")
    window.geometry("700x500")

    header = tk.Label(window, text="✦ Chatbot ✦", font=("Arial", 26, "bold"),
                    bg="#4a90e2", fg="white", pady=15)
    header.pack(fill="x")

    label = tk.Label(window, text="كيف أقدر أساعدك؟", font=("Arial", 18, "bold"), bg="#f5f5f5")
    label.pack(pady=20)

    response_label = tk.Label(window, text="", wraplength=600, justify="left",
                            font=("Arial", 16), bg="#f5f5f5")
    response_label.pack(pady=20)

    qa_pairs = {
        "ما هو عسر القراءة؟": "عسر القراءة هو اضطراب تعلم يؤثر على القراءة والكتابة والتهجئة.",
        "هل عسر القراءة مرتبط بالذكاء؟": "لا، الشخص المصاب بعسر القراءة عادةً عنده مستوى ذكاء طبيعي أو أعلى.",
        "هل يمكن العلاج؟": "نعم، من خلال التدريب المبكر وبرامج خاصة يتحسن مستوى القراءة والكتابة.",
        "كيف يساعد التطبيق؟": "التطبيق يوفر اختبارات وتدريبات، ويعرض مراكز متخصصة للعلاج.",
        "هل التدريب مكلف؟": "بيختلف حسب المركز، لكن فيه اختيارات متنوعة مناسبة للجميع."
    }

    def ask_question(q):
        response_label.config(text=qa_pairs[q])

    for q in qa_pairs.keys():
        btn = tk.Button(window, text=q, width=50, font=("Arial", 14),
                        bg="#4a90e2", fg="white",
                        command=lambda ques=q: ask_question(ques))
        btn.pack(pady=5)



# ---------------- Centers ----------------
def open_centers():
    window = tk.Toplevel(root)
    window.title("المراكز")
    window.geometry("1050x600")

    header = tk.Label(window, text="✦ مراكز علاج عسر القراءة ✦", font=("Arial", 24, "bold"),
                    bg="#4a90e2", fg="white", pady=15)
    header.pack(fill="x")

    centers = [
        {"name": "مركز النور", "gov": "القاهرة", "time": "9ص - 5م", "price": 150},
        {"name": "مركز الأمل", "gov": "الجيزة", "time": "10ص - 6م", "price": 120},
        {"name": "مركز الشفاء", "gov": "الإسكندرية", "time": "8ص - 4م", "price": 200},
        {"name": "مركز السلام", "gov": "المنصورة", "time": "9ص - 3م", "price": 100},
        {"name": "مركز الفتح", "gov": "أسيوط", "time": "10ص - 2م", "price": 90},
        {"name": "مركز الهدى", "gov": "سوهاج", "time": "9ص - 4م", "price": 110},
        {"name": "مركز التميز", "gov": "بورسعيد", "time": "10ص - 5م", "price": 130},
        {"name": "مركز البسمة", "gov": "طنطا", "time": "8ص - 2م", "price": 95},
        {"name": "مركز اليقين", "gov": "الإسماعيلية", "time": "9ص - 5م", "price": 160},
        {"name": "مركز الأفق", "gov": "المنيا", "time": "10ص - 6م", "price": 140},
        {"name": "مركز الرحمة", "gov": "الفيوم", "time": "8ص - 3م", "price": 105},
        {"name": "مركز البيان", "gov": "قنا", "time": "9ص - 2م", "price": 115},
    ]

    def bubble_sort(data, ascending=True):
        result = data[:]
        n = len(result)
        for i in range(n):
            for j in range(0, n - i - 1):
                if (ascending and result[j]["price"] > result[j+1]["price"]) or \
                (not ascending and result[j]["price"] < result[j+1]["price"]):
                    result[j], result[j+1] = result[j+1], result[j]
        return result

    data_frame = tk.Frame(window, bg="#f5f5f5")
    data_frame.pack(pady=20, fill="both", expand=True)

    headers = ["اسم المركز", "المحافظة", "أوقات العمل", "سعر الجلسة"]
    for i, h in enumerate(headers):
        tk.Label(data_frame, text=h, font=("Arial", 16, "bold"),
                bg="#4a90e2", fg="white", borderwidth=1, relief="solid", width=20).grid(row=0, column=i)

    rows_labels = []

    def display_centers(data):
        for lbl in rows_labels:
            lbl.destroy()
        rows_labels.clear()
        for r, c in enumerate(data, start=1):
            lbls = [
                tk.Label(data_frame, text=c["name"], font=("Arial", 14), bg="#f5f5f5",
                        borderwidth=1, relief="solid", width=20),
                tk.Label(data_frame, text=c["gov"], font=("Arial", 14), bg="#f5f5f5",
                        borderwidth=1, relief="solid", width=20),
                tk.Label(data_frame, text=c["time"], font=("Arial", 14), bg="#f5f5f5",
                        borderwidth=1, relief="solid", width=20),
                tk.Label(data_frame, text=c["price"], font=("Arial", 14), bg="#f5f5f5",
                        borderwidth=1, relief="solid", width=20),
            ]
            for i, lbl in enumerate(lbls):
                lbl.grid(row=r, column=i, sticky="nsew")
                rows_labels.append(lbl)

    btn_frame_centers = tk.Frame(window, bg="#f5f5f5")
    btn_frame_centers.pack(pady=10)
    tk.Button(btn_frame_centers, text="ترتيب تصاعدي", font=("Arial", 14), bg="#4a90e2", fg="white",
            command=lambda: display_centers(bubble_sort(centers, True))).grid(row=0, column=0, padx=10)
    tk.Button(btn_frame_centers, text="ترتيب تنازلي", font=("Arial", 14), bg="#4a90e2", fg="white",
            command=lambda: display_centers(bubble_sort(centers, False))).grid(row=0, column=1, padx=10)

    display_centers(bubble_sort(centers, True))


# ---------------- Tests ----------------
mcq_questions = [
    {"q": "لون السماء في النهار......؟", "choices": ["أ- أزرق", "ب- أخضر", "ج- أحمر"], "answer": "أ"},
    {"q": "عدد إصبع في اليد الواحدة......؟", "choices": ["أ- خمسة", "ب- أربعة", "ج- ستة"], "answer": "أ"},
    {"q": "عكس كلمة كبير......؟", "choices": ["أ- صغير", "ب- طويل", "ج- قصير"], "answer": "أ"},
    {"q": "لون الموز......؟", "choices": ["أ- أصفر", "ب- أحمر", "ج- أزرق"], "answer": "أ"},
    {"q": "عكس كلمة فوق......؟", "choices": ["أ- امام", "ب- تحت", "ج- خلف"], "answer": "ب"},
    {"q": "الانسان له......عين/عيون؟", "choices": ["أ- واحد", "ب- اثنان", "ج- ثلاث"], "answer": "ب"},
    {"q": "ننام على......؟", "choices": ["أ- على السرير", "ب- على الطاولة", "ج- في الشارع"], "answer": "أ"},
    {"q": "لون الحليب......؟", "choices": ["أ- أبيض", "ب- أسود", "ج- أخضر"], "answer": "أ"},
    {"q": "عكس كلمة طويل......؟", "choices": ["أ- قصير", "ب- عريض", "ج- صغير"], "answer": "أ"},
    {"q": "عدد ايام الأسبوع......؟", "choices": ["أ- سبعة", "ب- خمسة", "ج- عشرة"], "answer": "أ"},
]

typing_texts = [
    "أنا أحبك",
    "هذا بيت",
    "هذه شمس",
    "هذا قلم",
    "أنا سعيد",
    "هي أمي",
    "هو أبي",
    "هذا باب",
    "هذه يد",
    "أنا هنا",
]

class DyslexiaExam:
    def __init__(self, root):
        self.root = root
        self.root.configure(bg="#f5f5f5")
        self.current_mcq = 0
        self.current_typing = 0
        self.mcq_score = 0
        self.typing_score = 0

        header = tk.Label(self.root, text="✦ اختبار مبسط ✦", font=("Arial", 26, "bold"),
                        bg="#4a90e2", fg="white", pady=15)
        header.pack(fill="x")

        self.content_frame = tk.Frame(self.root, bg="#f5f5f5")
        self.content_frame.pack(expand=True, fill="both", pady=20)

        self.show_mcq()

    def show_mcq(self):
        self.clear_window()
        if self.current_mcq < len(mcq_questions):
            q_data = mcq_questions[self.current_mcq]
            tk.Label(self.content_frame, text=f"سؤال {self.current_mcq+1}: {q_data['q']}",
                    font=("Arial", 20), bg="#f5f5f5").pack(pady=20)
            self.var = tk.StringVar()
            for choice in q_data["choices"]:
                tk.Radiobutton(self.content_frame, text=choice, variable=self.var, value=choice[0],
                            font=("Arial", 18), bg="#f5f5f5", anchor="w").pack(fill="x", padx=100, pady=5)
            tk.Button(self.content_frame, text="التالي", font=("Arial", 16, "bold"), bg="#4a90e2", fg="white",
                    command=self.check_mcq).pack(pady=30)
        else:
            self.show_typing()

    def check_mcq(self):
        if self.var.get() == mcq_questions[self.current_mcq]["answer"]:
            self.mcq_score += 1
        self.current_mcq += 1
        self.show_mcq()

    def show_typing(self):
        self.clear_window()
        if self.current_typing < len(typing_texts):
            self.target_text = typing_texts[self.current_typing]
            tk.Label(self.content_frame, text="اكتب النص التالي:", font=("Arial", 20), bg="#f5f5f5").pack(pady=10)
            tk.Label(self.content_frame, text=self.target_text, font=("Arial", 24, "bold"),
                    fg="#4a90e2", bg="#f5f5f5").pack(pady=10)
            self.entry = tk.Entry(self.content_frame, font=("Arial", 20), width=30, justify="center")
            self.entry.pack(pady=10)
            tk.Button(self.content_frame, text="تحقق", font=("Arial", 16, "bold"), bg="#4a90e2", fg="white",
                    command=self.check_typing).pack(pady=15)
        else:
            self.show_result()

    def check_typing(self):
        user_text = self.entry.get()
        correct_letters = sum(1 for u, c in zip(user_text, self.target_text) if u == c)
        accuracy = (correct_letters / len(self.target_text)) * 100
        self.typing_score += accuracy
        self.current_typing += 1
        self.show_typing()

    def show_result(self):
        self.clear_window()
        mcq_percentage = (self.mcq_score / len(mcq_questions)) * 100
        typing_percentage = self.typing_score / len(typing_texts)
        final_score = (mcq_percentage + typing_percentage) / 2
        result_text = f"""
        ✦ نتيجة الاختبار ✦
        نسبة الأسئلة الاختيارية: {mcq_percentage:.2f}%
        نسبة الكتابة: {typing_percentage:.2f}%
        النتيجة النهائية: {final_score:.2f}%
        """
        tk.Label(self.content_frame, text=result_text, font=("Arial", 20, "bold"),
                bg="#f5f5f5", fg="#333").pack(pady=40)
        tk.Button(self.content_frame, text="إنهاء", font=("Arial", 16, "bold"), bg="#d9534f", fg="white",
                command=self.root.destroy).pack(pady=20)

    def clear_window(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()

def open_test():
    test_window = tk.Toplevel(root)
    test_window.geometry("800x520")
    DyslexiaExam(test_window)



# ---------------- Training ----------------
training_mcq = [
    {"q": "الصوت الأول في كلمة (كتاب) هو......؟", "choices": ["أ- ك", "ب- ت", "ج- ب"], "answer": "أ"},
    {"q": "الكلمة (شمس) عدد حروفها......؟", "choices": ["أ- 2", "ب- 3", "ج- 4"], "answer": "ب"},
    {"q": "الحرف الأخير في كلمة (مدرسة) هو......؟", "choices": ["أ- ة", "ب- م", "ج- س"], "answer": "أ"},
    {"q": "لون البحر عادةً......؟", "choices": ["أ- أزرق", "ب- أصفر", "ج- أبيض"], "answer": "أ"},
    {"q": "عدد أيام الأسبوع......؟", "choices": ["أ- 5", "ب- 7", "ج- 6"], "answer": "ب"},
    {"q": "الحرف الأول من كلمة (وردة) هو......؟", "choices": ["أ- و", "ب- ر", "ج- د"], "answer": "أ"},
    {"q": "كلمة (قلم) تبدأ بحرف......؟", "choices": ["أ- ق", "ب- ل", "ج- م"], "answer": "أ"},
    {"q": "عدد العيون في وجه الإنسان......؟", "choices": ["أ- 1", "ب- 2", "ج- 3"], "answer": "ب"},
    {"q": "الحرف الثاني في كلمة (بيت) هو......؟", "choices": ["أ- ب", "ب- ي", "ج- ت"], "answer": "ب"},
    {"q": "الشمس تظهر في......؟", "choices": ["أ- الليل", "ب- النهار", "ج- الشتاء"], "answer": "ب"},
]

training_typing_texts = [
    "أنا أتعلم القراءة",
    "هذا كتاب جديد",
    "الألوان جميلة",
    "القلم أداة مهمة",
    "الطفل يذهب إلى المدرسة",
    "السماء صافية",
    "البحر واسع",
    "الوقت ثمين",
    "العلم نور",
    "التعلم متعة"
]

class DyslexiaTraining:
    def __init__(self, root):
        self.root = root
        self.root.configure(bg="#f5f5f5")
        self.current_mcq = 0
        self.current_typing = 0
        self.mcq_score = 0
        self.typing_score = 0

        header = tk.Label(self.root, text="✦ تدريب مبسط ✦", font=("Arial", 26, "bold"),
                        bg="#4a90e2", fg="white", pady=15)
        header.pack(fill="x")

        self.content_frame = tk.Frame(self.root, bg="#f5f5f5")
        self.content_frame.pack(expand=True, fill="both", pady=20)

        self.show_mcq()

    def show_mcq(self):
        self.clear_window()
        if self.current_mcq < len(training_mcq):
            q_data = training_mcq[self.current_mcq]
            tk.Label(self.content_frame, text=f"سؤال {self.current_mcq+1}: {q_data['q']}",
                    font=("Arial", 20), bg="#f5f5f5").pack(pady=20)
            self.var = tk.StringVar()
            for choice in q_data["choices"]:
                tk.Radiobutton(self.content_frame, text=choice, variable=self.var, value=choice[0],
                            font=("Arial", 18), bg="#f5f5f5", anchor="w").pack(fill="x", padx=100, pady=5)
            tk.Button(self.content_frame, text="التالي", font=("Arial", 16, "bold"), bg="#4a90e2", fg="white",
                    command=self.check_mcq).pack(pady=30)
        else:
            self.show_typing()

    def check_mcq(self):
        if self.var.get() == training_mcq[self.current_mcq]["answer"]:
            self.mcq_score += 1
        self.current_mcq += 1
        self.show_mcq()

    def show_typing(self):
        self.clear_window()
        if self.current_typing < len(training_typing_texts):
            self.target_text = training_typing_texts[self.current_typing]
            tk.Label(self.content_frame, text="اكتب النص التالي:", font=("Arial", 20), bg="#f5f5f5").pack(pady=10)
            tk.Label(self.content_frame, text=self.target_text, font=("Arial", 24, "bold"),
                    fg="#4a90e2", bg="#f5f5f5").pack(pady=10)
            self.entry = tk.Entry(self.content_frame, font=("Arial", 20), width=30, justify="center")
            self.entry.pack(pady=10)
            tk.Button(self.content_frame, text="تحقق", font=("Arial", 16, "bold"), bg="#4a90e2", fg="white",
                    command=self.check_typing).pack(pady=15)
        else:
            self.show_result()

    def check_typing(self):
        user_text = self.entry.get()
        correct_letters = sum(1 for u, c in zip(user_text, self.target_text) if u == c)
        accuracy = (correct_letters / len(self.target_text)) * 100
        self.typing_score += accuracy
        self.current_typing += 1
        self.show_typing()

    def show_result(self):
        self.clear_window()
        mcq_percentage = (self.mcq_score / len(training_mcq)) * 100
        typing_percentage = self.typing_score / len(training_typing_texts)
        final_score = (mcq_percentage + typing_percentage) / 2
        result_text = f"""
        ✦ نتيجة التدريب ✦
        نسبة الأسئلة الاختيارية: {mcq_percentage:.2f}%
        نسبة الكتابة: {typing_percentage:.2f}%
        النتيجة النهائية: {final_score:.2f}%
        """
        tk.Label(self.content_frame, text=result_text, font=("Arial", 20, "bold"),
                bg="#f5f5f5", fg="#333").pack(pady=40)
        tk.Button(self.content_frame, text="إنهاء", font=("Arial", 16, "bold"), bg="#d9534f", fg="white",
                command=self.root.destroy).pack(pady=20)

    def clear_window(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()

def open_training():
    # check training_key (must be True to allow training)
    global training_key
    if not training_key:
        messagebox.showwarning("ممنوع", "الرجاء تسجيل الدخول للوصول إلى التدريب.")
        return
    training_window = tk.Toplevel(root)
    training_window.geometry("800x520")
    DyslexiaTraining(training_window)


# ---------------- Main ----------------
root = tk.Tk()
root.title("Dyslexia App")
root.geometry("500x600")  # made slightly taller to accommodate auth buttons

header = tk.Label(root, text="✦ Dyslexia App ✦", font=("Arial", 28, "bold"),
                bg="#4a90e2", fg="white", pady=20)
header.pack(fill="x")

btn_frame = tk.Frame(root, bg="#f5f5f5")
btn_frame.pack(expand=True)

# Authentication buttons (added)
tk.Button(btn_frame, text="تسجيل جديد", font=("Arial", 14), bg="#5cb85c", fg="white",
        width=30, command=open_register).pack(pady=6)
tk.Button(btn_frame, text="تسجيل دخول", font=("Arial", 14), bg="#337ab7", fg="white",
        width=30, command=open_login).pack(pady=6)

# Original buttons (kept as-is)
tk.Button(btn_frame, text="زود معرفتك (Abstract)", font=("Arial", 16), bg="#4a90e2", fg="white",
        width=30, command=open_abstract).pack(pady=10)
tk.Button(btn_frame, text="اختبر نفسك (Tests)", font=("Arial", 16), bg="#4a90e2", fg="white",
        width=30, command=open_test).pack(pady=10)
tk.Button(btn_frame, text="قوي مهاراتك (Training)", font=("Arial", 16), bg="#4a90e2", fg="white",
        width=30, command=open_training).pack(pady=10)
tk.Button(btn_frame, text="محتاج مساعدة؟ (Chatbot)", font=("Arial", 16), bg="#4a90e2", fg="white",
        width=30, command=open_chatbot).pack(pady=10)
tk.Button(btn_frame, text="المراكز (Centers)", font=("Arial", 16), bg="#4a90e2", fg="white",
        width=30, command=open_centers).pack(pady=10)

root.mainloop()