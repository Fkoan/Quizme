from tkinter import *
from tkinter import ttk,messagebox

class Quiz:
	def __init__(self,root):
		self.root = root
		self.root.title("Quiz")
		self.root.geometry("340x350")
		self.root.config(bg="orange")
		self.root.resizable(width="false",height="false")
		try:
			self.root.iconbitmap("pics/my_nick_name.ico")
		except:
			pass
		instructions = [
			"1. You must not cheat",
			"2. You can't afford to lose",
			"3. If you lose you are starting all over again",
			"4. Have fun!",
		]
		for instruction in instructions:
			messagebox.showinfo("Attention",f"Note: \n{instruction}")	
		self.frame_test_1()
		self.frame_test_2()
		self.frame_test_3()
		self.frame_test_4()
		#~ self.root.bind("<Return>",self.open_application)
		
	def frame_test_1(self):
		self.frame1 = Frame(self.root,bg="orange")
		self.frame1.grid(row=0,column=0)
		self.t = Label(self.frame1,text="Quiz me",bg="light sea green",fg="white",font=("Arial",15,"bold"))
		self.t.grid(row=0,column=0,padx=(2,0),pady=(2,0),ipadx=126,ipady=10,sticky=W)
		self.dum_dir = Label(self.frame1,text="welcome to quiz me",bg="black",fg="white")
		self.dum_dir.grid(row=1,column=0,padx=(2,0),pady=(2,0),ipadx=2,sticky=EW)

	def frame_test_2(self):
		self.frame2 = Frame(self.root,bg="green")
		self.frame2.grid(row=1,column=0,pady=9)
		self.prep1 = Label(self.frame2)
		self.prep1.grid(row=0,column=0,padx=9,pady=(2,2))
		#~ self.app_con_btn = Button(self.frame2,text="Customize",bg="violet",font=("Arial",10,"bold"),command=self.open_application)

	def frame_test_3(self):
		self.frame3 = Frame(self.root,bg="orange")
		self.frame3.grid(row=2,column=0,sticky=W,padx=(10,0),pady=(20,4))
		self.t2 = Label(self.frame3,text="Are you ready?",bg="green",fg="white",font=("Arial",10,"bold"))
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=104,ipady=15)

	def frame_test_4(self):
		self.frame4 = Frame(self.root,bg="orange")
		self.frame4.grid(row=3,column=0,pady=(10,0),sticky=W)
		self.prep_y = Button(self.frame4, text="Yes",font=("arial",20,"bold"),command=self.f_quiz)
		self.prep_y.grid(row=0,column=0,padx=(50,0))
		self.prep_n = Button(self.frame4, text="No",font=("arial",20,"bold"),command=lambda: self.root.quit())
		self.prep_n.grid(row=0,column=1,padx=(80,0))

	def f_quiz(self):
		self.prep_y.grid_forget()
		self.prep_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=55,ipady=15)
		self.t2.config(text="Do you believe that God exist?")
		self.q1_y = Button(self.frame4, text="Yes",font=("arial",20,"bold"),command=self.q1_r)
		self.q1_y.grid(row=0,column=0,padx=(50,0))
		self.q1_n = Button(self.frame4, text="No",font=("arial",20,"bold"),command=self.q1_w)
		self.q1_n.grid(row=0,column=1,padx=(80,0))

	def q1_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f1_quiz()
	def q1_w(self):
		messagebox.showerror("Wrong","You are wrong God exist")
		self.root.quit()

	def f1_quiz(self):
		self.q1_y.grid_forget()
		self.q1_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=60,ipady=15)
		self.t2.config(text="Jesus christ is the son of God")
		self.q2_y = Button(self.frame4, text="Yes",font=("arial",20,"bold"),command=self.q2_r)
		self.q2_y.grid(row=0,column=0,padx=(50,0))
		self.q2_n = Button(self.frame4, text="No",font=("arial",20,"bold"),command=self.q2_w)
		self.q2_n.grid(row=0,column=1,padx=(80,0))

	def q2_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f2_quiz()
		
	def q2_w(self):
		messagebox.showerror("Wrong","Jesus Christ is the son of God \nRead the book of John")
		self.root.quit()
		
	def f2_quiz(self):
		self.q2_y.grid_forget()
		self.q2_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=95,ipady=15)
		self.t2.config(text="Is the holy trinity 3?")
		self.q3_y = Button(self.frame4, text="Yes",font=("arial",20,"bold"),command=self.q3_r)
		self.q3_y.grid(row=0,column=0,padx=(50,0))
		self.q3_n = Button(self.frame4, text="No",font=("arial",20,"bold"),command=self.q3_w)
		self.q3_n.grid(row=0,column=1,padx=(80,0))

	def q3_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f3_quiz()

	def q3_w(self):
		messagebox.showerror("Wrong","The Holy trinity is 3 \nGod the Father, Son and Holy Spirit")
		self.root.quit()

	def f3_quiz(self):
		self.q3_y.grid_forget()
		self.q3_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=70,ipady=15)
		self.t2.config(text="Faith without work is alive?")
		self.q4_y = Button(self.frame4, text="Yes",font=("arial",20,"bold"),command=self.q4_w)
		self.q4_y.grid(row=0,column=0,padx=(50,0))
		self.q4_n = Button(self.frame4, text="NO",font=("arial",20,"bold"),command=self.q4_r)
		self.q4_n.grid(row=0,column=1,padx=(80,0))

	def q4_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f4_quiz()

	def q4_w(self):
		messagebox.showerror("Wrong","Faith without work is dead")
		self.root.quit()

	def f4_quiz(self):
		self.q4_y.grid_forget()
		self.q4_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=90,ipady=15)
		self.t2.config(text="Who said that \nHe is the fore-runner")
		self.q5_y = Button(self.frame4, text="Jesus",font=("arial",15,"bold"),command=self.q5_w)
		self.q5_y.grid(row=0,column=0,padx=(50,0))
		self.q5_n = Button(self.frame4, text="John",font=("arial",15,"bold"),command=self.q5_r)
		self.q5_n.grid(row=0,column=1,padx=(80,0))

	def q5_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f5_quiz()

	def q5_w(self):
		messagebox.showerror("Wrong","It was John \nread the book of John")
		self.root.quit()
	
	def f5_quiz(self):
		self.q5_y.grid_forget()
		self.q5_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=65,ipady=15)
		self.t2.config(text="He that worship God must \nworship him in spirit and in _")
		self.q6_y = Button(self.frame4, text="Truth",font=("arial",15,"bold"),command=self.q6_r)
		self.q6_y.grid(row=0,column=0,padx=(50,0))
		self.q6_n = Button(self.frame4, text="Praise",font=("arial",15,"bold"),command=self.q6_w)
		self.q6_n.grid(row=0,column=1,padx=(80,0))

	def q6_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f6_quiz()

	def q6_w(self):
		messagebox.showerror("Wrong","Spiri and Truth")
		self.root.quit()
	
	def f6_quiz(self):
		self.q6_y.grid_forget()
		self.q6_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=115,ipady=15)
		self.t2.config(text="Pray without ?")
		self.q7_y = Button(self.frame4, text="Resting",font=("arial",15,"bold"),command=self.q7_w)
		self.q7_y.grid(row=0,column=0,padx=(50,0))
		self.q7_n = Button(self.frame4, text="Season",font=("arial",15,"bold"),command=self.q7_r)
		self.q7_n.grid(row=0,column=1,padx=(80,0))

	def q7_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f7_quiz()

	def q7_w(self):
		messagebox.showerror("Wrong","Pray without season")
		self.root.quit()

	def f7_quiz(self):
		self.q7_y.grid_forget()
		self.q7_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=60,ipady=15)
		self.t2.config(text="For God so loved the world \nthat he gave his only begotten?")
		self.q8_y = Button(self.frame4, text="Son",font=("arial",15,"bold"),command=self.q8_r)
		self.q8_y.grid(row=0,column=0,padx=(50,0))
		self.q8_n = Button(self.frame4, text="Prophet",font=("arial",15,"bold"),command=self.q8_w)
		self.q8_n.grid(row=0,column=1,padx=(80,0))

	def q8_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f8_quiz()

	def q8_w(self):
		messagebox.showerror("Wrong","For God so loved the world that he gave his only begotten son (John 3:16)")
		self.root.quit()

	def f8_quiz(self):
		self.q8_y.grid_forget()
		self.q8_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=80,ipady=15)
		self.t2.config(text="The fruit of the spirit \nis love, joy, peace and ?")
		self.q9_y = Button(self.frame4, text="Kindness",font=("arial",15,"bold"),command=self.q9_r)
		self.q9_y.grid(row=0,column=0,padx=(50,0))
		self.q9_n = Button(self.frame4, text="Anger",font=("arial",15,"bold"),command=self.q9_w)
		self.q9_n.grid(row=0,column=1,padx=(80,0))

	def q9_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f9_quiz()

	def q9_w(self):
		messagebox.showerror("Wrong","Love, joy, peace and kindness")
		self.root.quit()

	def f9_quiz(self):
		self.q9_y.grid_forget()
		self.q9_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=66,ipady=15)
		self.t2.config(text="In the beginning God\ncreated the heaven and the ?")
		self.q10_y = Button(self.frame4, text="Universe",font=("arial",15,"bold"),command=self.q10_w)
		self.q10_y.grid(row=0,column=0,padx=(50,0))
		self.q10_n = Button(self.frame4, text="Earth",font=("arial",15,"bold"),command=self.q10_r)
		self.q10_n.grid(row=0,column=1,padx=(80,0))

	def q10_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f10_quiz()

	def q10_w(self):
		messagebox.showerror("Wrong","In the beginning God created the heaven and the earth")
		self.root.quit()

	def f10_quiz(self):
		self.q10_y.grid_forget()
		self.q10_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=85,ipady=15)
		self.t2.config(text="David was known\nas a man after God's ?")
		self.q11_y = Button(self.frame4, text="Heart",font=("arial",15,"bold"),command=self.q11_r)
		self.q11_y.grid(row=0,column=0,padx=(50,0))
		self.q11_n = Button(self.frame4, text="Eye",font=("arial",15,"bold"),command=self.q11_w)
		self.q11_n.grid(row=0,column=1,padx=(80,0))

	def q11_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f11_quiz()

	def q11_w(self):
		messagebox.showerror("Wrong","A man after God's heart")
		self.root.quit()		

	def f11_quiz(self):
		self.q11_y.grid_forget()
		self.q11_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=107,ipady=15)
		self.t2.config(text="The Lord is my?")
		self.q12_y = Button(self.frame4, text="Shepherd",font=("arial",15,"bold"),command=self.q12_r)
		self.q12_y.grid(row=0,column=0,padx=(50,0))
		self.q12_n = Button(self.frame4, text="King",font=("arial",15,"bold"),command=self.q12_w)
		self.q12_n.grid(row=0,column=1,padx=(80,0))

	def q12_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f12_quiz()

	def q12_w(self):
		messagebox.showerror("Wrong","The lord is my shepherd (psalm 23:1)")
		self.root.quit()


	def f12_quiz(self):
		self.q12_y.grid_forget()
		self.q12_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=62,ipady=15)
		self.t2.config(text="What did Jesus turn water \ninto at the wedding in Cana?")
		self.q13_y = Button(self.frame4, text="Wine",font=("arial",15,"bold"),command=self.q13_r)
		self.q13_y.grid(row=0,column=0,padx=(50,0))
		self.q13_n = Button(self.frame4, text="Juice",font=("arial",15,"bold"),command=self.q13_w)
		self.q13_n.grid(row=0,column=1,padx=(80,0))

	def q13_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f13_quiz()

	def q13_w(self):
		messagebox.showerror("Wrong","Jesus turn water into wine")
		self.root.quit()

	def f13_quiz(self):
		self.q13_y.grid_forget()
		self.q13_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=70,ipady=15)
		self.t2.config(text="Thou shall not bear false _")
		self.q14_y = Button(self.frame4, text="Hope",font=("arial",15,"bold"),command=self.q14_w)
		self.q14_y.grid(row=0,column=0,padx=(50,0))
		self.q14_n = Button(self.frame4, text="Witness",font=("arial",15,"bold"),command=self.q14_r)
		self.q14_n.grid(row=0,column=1,padx=(80,0))

	def q14_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f14_quiz()

	def q14_w(self):
		messagebox.showerror("Wrong","Thou shall not bear false witness")
		self.root.quit()

	def f14_quiz(self):
		self.q14_y.grid_forget()
		self.q14_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=58,ipady=15)
		self.t2.config(text="Who was the first king of Israel?")
		self.q15_y = Button(self.frame4, text="Saul",font=("arial",15,"bold"),command=self.q15_r)
		self.q15_y.grid(row=0,column=0,padx=(50,0))
		self.q15_n = Button(self.frame4, text="David",font=("arial",15,"bold"),command=self.q15_w)
		self.q15_n.grid(row=0,column=1,padx=(80,0))

	def q15_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f15_quiz()

	def q15_w(self):
		messagebox.showerror("Wrong","The first king of Israel was Saul")
		self.root.quit()

	def f15_quiz(self):
		self.q15_y.grid_forget()
		self.q15_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=72,ipady=15)
		self.t2.config(text="With God all things are?")
		self.q16_y = Button(self.frame4, text="Impossible",font=("arial",15,"bold"),command=self.q16_w)
		self.q16_y.grid(row=0,column=0,padx=(40,0))
		self.q16_n = Button(self.frame4, text="Possible",font=("arial",15,"bold"),command=self.q16_r)
		self.q16_n.grid(row=0,column=1,padx=(70,0))

	def q16_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f16_quiz()

	def q16_w(self):
		messagebox.showerror("Wrong","With God all things are possible")
		self.root.quit()

	def f16_quiz(self):
		self.q16_y.grid_forget()
		self.q16_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=79,ipady=15)
		self.t2.config(text="Jesus said,\n'I am the way, the truth \nand the_'")
		self.q17_y = Button(self.frame4, text="Life",font=("arial",15,"bold"),command=self.q17_r)
		self.q17_y.grid(row=0,column=0,padx=(50,0))
		self.q17_n = Button(self.frame4, text="Death",font=("arial",15,"bold"),command=self.q17_w)
		self.q17_n.grid(row=0,column=1,padx=(80,0))

	def q17_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f17_quiz()

	def q17_w(self):
		messagebox.showerror("Wrong","Jesus said that 'I am the way, the truth and the life '")
		self.root.quit()

	def f17_quiz(self):
		self.q17_y.grid_forget()
		self.q17_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=80,ipady=15)
		self.t2.config(text="Who parted the red sea?")
		self.q18_y = Button(self.frame4, text="Moses",font=("arial",15,"bold"),command=self.q18_r)
		self.q18_y.grid(row=0,column=0,padx=(50,0))
		self.q18_n = Button(self.frame4, text="Abraham",font=("arial",15,"bold"),command=self.q18_w)
		self.q18_n.grid(row=0,column=1,padx=(80,0))

	def q18_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f18_quiz()

	def q18_w(self):
		messagebox.showerror("Wrong","Moses parted the red sea")
		self.root.quit()

	def f18_quiz(self):
		self.q18_y.grid_forget()
		self.q18_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=50,ipady=15)
		self.t2.config(text="What is the last book of the bible?")
		self.q19_y = Button(self.frame4, text="Genesis",font=("arial",15,"bold"),command=self.q19_w)
		self.q19_y.grid(row=0,column=0,padx=(30,0))
		self.q19_n = Button(self.frame4, text="Revelation",font=("arial",15,"bold"),command=self.q19_r)
		self.q19_n.grid(row=0,column=1,padx=(60,0))

	def q19_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f19_quiz()

	def q19_w(self):
		messagebox.showerror("Wrong","Revelation")
		self.root.quit()

	def f19_quiz(self):
		self.q19_y.grid_forget()
		self.q19_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=45,ipady=15)
		self.t2.config(text="The ten commandments were given \nto Moses on?")
		self.q20_y = Button(self.frame4, text="Mount Sinai",font=("arial",15,"bold"),command=self.q20_r)
		self.q20_y.grid(row=0,column=0,padx=(20,0))
		self.q20_n = Button(self.frame4, text="Mount Everest",font=("arial",15,"bold"),command=self.q20_w)
		self.q20_n.grid(row=0,column=1,padx=(30,0))

	def q20_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f20_quiz()

	def q20_w(self):
		messagebox.showerror("Wrong","Mount Sinai")
		self.root.quit()

	def f20_quiz(self):
		self.q20_y.grid_forget()
		self.q20_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=60,ipady=15)
		self.t2.config(text="Who betrayed Jesus for thirty \npieces of silver?")
		self.q21_y = Button(self.frame4, text="Judas",font=("arial",15,"bold"),command=self.q21_r)
		self.q21_y.grid(row=0,column=0,padx=(50,0))
		self.q21_n = Button(self.frame4, text="Peter",font=("arial",15,"bold"),command=self.q21_w)
		self.q21_n.grid(row=0,column=1,padx=(80,0))

	def q21_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f21_quiz()

	def q21_w(self):
		messagebox.showerror("Wrong","Judas")
		self.root.quit()

	def f21_quiz(self):
		self.q21_y.grid_forget()
		self.q21_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=77,ipady=15)
		self.t2.config(text="Which book follows the \ngospel of John?")
		self.q22_y = Button(self.frame4, text="Acts",font=("arial",15,"bold"),command=self.q22_r)
		self.q22_y.grid(row=0,column=0,padx=(50,0))
		self.q22_n = Button(self.frame4, text="Romans",font=("arial",15,"bold"),command=self.q22_w)
		self.q22_n.grid(row=0,column=1,padx=(80,0))

	def q22_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f22_quiz()

	def q22_w(self):
		messagebox.showerror("Wrong","Remember \nMatthew,Mark,Luke,John then Acts")
		self.root.quit()

	def f22_quiz(self):
		self.q22_y.grid_forget()
		self.q22_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=54,ipady=15)
		self.t2.config(text="Which disciple walked on water?")
		self.q23_y = Button(self.frame4, text="John",font=("arial",15,"bold"),command=self.q23_w)
		self.q23_y.grid(row=0,column=0,padx=(50,0))
		self.q23_n = Button(self.frame4, text="Peter",font=("arial",15,"bold"),command=self.q23_r)
		self.q23_n.grid(row=0,column=1,padx=(80,0))

	def q23_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f23_quiz()

	def q23_w(self):
		messagebox.showerror("Wrong","It was Peter")
		self.root.quit()

	def f23_quiz(self):
		self.q23_y.grid_forget()
		self.q23_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=54,ipady=15)
		self.t2.config(text="Who wrote most of the psalms?")
		self.q24_y = Button(self.frame4, text="Solomon",font=("arial",15,"bold"),command=self.q24_w)
		self.q24_y.grid(row=0,column=0,padx=(47,0))
		self.q24_n = Button(self.frame4, text="David",font=("arial",15,"bold"),command=self.q24_r)
		self.q24_n.grid(row=0,column=1,padx=(80,0))

	def q24_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f24_quiz()

	def q24_w(self):
		messagebox.showerror("Wrong","It was David")
		self.root.quit()

	def f24_quiz(self):
		self.q24_y.grid_forget()
		self.q24_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=82,ipady=15)
		self.t2.config(text="The Good Samaritan \nis a parable told by?")
		self.q25_y = Button(self.frame4, text="Jesus",font=("arial",15,"bold"),command=self.q25_r)
		self.q25_y.grid(row=0,column=0,padx=(50,0))
		self.q25_n = Button(self.frame4, text="Moses",font=("arial",15,"bold"),command=self.q25_w)
		self.q25_n.grid(row=0,column=1,padx=(80,0))

	def q25_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f25_quiz()

	def q25_w(self):
		messagebox.showerror("Wrong","The answer is Jesus")
		self.root.quit()

	def f25_quiz(self):
		self.q25_y.grid_forget()
		self.q25_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=60,ipady=15)
		self.t2.config(text="The name Emmanuel means?")
		self.q26_y = Button(self.frame4, text="God with us",font=("arial",15,"bold"),command=self.q26_r)
		self.q26_y.grid(row=0,column=0,padx=(20,0))
		self.q26_n = Button(self.frame4, text="King of Kings",font=("arial",15,"bold"),command=self.q26_w)
		self.q26_n.grid(row=0,column=1,padx=(30,0))

	def q26_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f26_quiz()

	def q26_w(self):
		messagebox.showerror("Wrong","Emmanuel means God with us")
		self.root.quit()

	def f26_quiz(self):
		self.q26_y.grid_forget()
		self.q26_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=40,ipady=15)
		self.t2.config(text="The story of the prodigal son is found \nin the book of?")
		self.q27_y = Button(self.frame4, text="Luke",font=("arial",15,"bold"),command=self.q27_r)
		self.q27_y.grid(row=0,column=0,padx=(40,0))
		self.q27_n = Button(self.frame4, text="Matthew",font=("arial",15,"bold"),command=self.q27_w)
		self.q27_n.grid(row=0,column=1,padx=(80,0))

	def q27_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f27_quiz()

	def q27_w(self):
		messagebox.showerror("Wrong","The story of the prodigal son \ncan be found in the Luke 15:11-32")
		self.root.quit()

	def f27_quiz(self):
		self.q27_y.grid_forget()
		self.q27_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=40,ipady=15)
		self.t2.config(text="How many days and nights did it rain \nduring the flood?")
		self.q28_y = Button(self.frame4, text="40",font=("arial",15,"bold"),command=self.q28_w)
		self.q28_y.grid(row=0,column=0,padx=(40,0))
		self.q28_n = Button(self.frame4, text="30",font=("arial",15,"bold"),command=self.q28_r)
		self.q28_n.grid(row=0,column=1,padx=(160,0))

	def q28_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f28_quiz()

	def q28_w(self):
		messagebox.showerror("Wrong","It rained for 30 days")
		self.root.quit()

	def f28_quiz(self):
		self.q28_y.grid_forget()
		self.q28_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=40,ipady=15)
		self.t2.config(text="Who was swallowed by a great fish?")
		self.q29_y = Button(self.frame4, text="Jonah",font=("arial",15,"bold"),command=self.q29_r)
		self.q29_y.grid(row=0,column=0,padx=(40,0))
		self.q29_n = Button(self.frame4, text="Noah",font=("arial",15,"bold"),command=self.q29_w)
		self.q29_n.grid(row=0,column=1,padx=(80,0))

	def q29_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f29_quiz()

	def q29_w(self):
		messagebox.showerror("Wrong","Jonah is the correct answer")
		self.root.quit()

	def f29_quiz(self):
		self.q29_y.grid_forget()
		self.q29_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=20,ipady=15)
		self.t2.config(text="How many books are in the new testament?")
		self.q30_y = Button(self.frame4, text="27",font=("arial",15,"bold"),command=self.q30_r)
		self.q30_y.grid(row=0,column=0,padx=(40,0))
		self.q30_n = Button(self.frame4, text="39",font=("arial",15,"bold"),command=self.q30_w)
		self.q30_n.grid(row=0,column=1,padx=(130,0))

	def q30_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f30_quiz()

	def q30_w(self):
		messagebox.showerror("Wrong","The new testament is 27 books in total")
		self.root.quit()

	def f30_quiz(self):
		self.q30_y.grid_forget()
		self.q30_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=50,ipady=15)
		self.t2.config(text="According to proverbs, \n'Trust in the Lord with all your _'")
		self.q31_y = Button(self.frame4, text="Heart",font=("arial",15,"bold"),command=self.q31_r)
		self.q31_y.grid(row=0,column=0,padx=(40,0))
		self.q31_n = Button(self.frame4, text="Strength",font=("arial",15,"bold"),command=self.q31_w)
		self.q31_n.grid(row=0,column=1,padx=(50,0))

	def q31_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f31_quiz()

	def q31_w(self):
		messagebox.showerror("Wrong","Trust the Lord with all heart")
		self.root.quit()

	def f31_quiz(self):
		self.q31_y.grid_forget()
		self.q31_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=50,ipady=15)
		self.t2.config(text="The armor of God is described \nin the book of?")
		self.q32_y = Button(self.frame4, text="Ephesians",font=("arial",15,"bold"),command=self.q32_r)
		self.q32_y.grid(row=0,column=0,padx=(20,0))
		self.q32_n = Button(self.frame4, text="Philippians",font=("arial",15,"bold"),command=self.q32_w)
		self.q32_n.grid(row=0,column=1,padx=(30,0))

	def q32_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f32_quiz()

	def q32_w(self):
		messagebox.showerror("Wrong","The armor of God is described in Ephesians")
		self.root.quit()

	def f32_quiz(self):
		self.q32_y.grid_forget()
		self.q32_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=10,ipady=15)
		self.t2.config(text="Who was the strong man who lost his strength?")
		self.q33_y = Button(self.frame4, text="Goliath",font=("arial",15,"bold"),command=self.q33_w)
		self.q33_y.grid(row=0,column=0,padx=(30,0))
		self.q33_n = Button(self.frame4, text="Samson",font=("arial",15,"bold"),command=self.q33_r)
		self.q33_n.grid(row=0,column=1,padx=(100,0))

	def q33_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f33_quiz()

	def q33_w(self):
		messagebox.showerror("Wrong","The correct answer is Samson")
		self.root.quit()

	def f33_quiz(self):
		self.q33_y.grid_forget()
		self.q33_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=36,ipady=15)
		self.t2.config(text="Which prophet confronted King Ahab?")
		self.q34_y = Button(self.frame4, text="Elijah",font=("arial",15,"bold"),command=self.q34_r)
		self.q34_y.grid(row=0,column=0,padx=(40,0))
		self.q34_n = Button(self.frame4, text="Elisah",font=("arial",15,"bold"),command=self.q34_w)
		self.q34_n.grid(row=0,column=1,padx=(110,0))

	def q34_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f34_quiz()

	def q34_w(self):
		messagebox.showerror("Wrong","The correct answer is Elijah")
		self.root.quit()

	def f34_quiz(self):
		self.q34_y.grid_forget()
		self.q34_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=57,ipady=15)
		self.t2.config(text="What animal spoke to Balaam?")
		self.q35_y = Button(self.frame4, text="Donkey",font=("arial",15,"bold"),command=self.q35_r)
		self.q35_y.grid(row=0,column=0,padx=(40,0))
		self.q35_n = Button(self.frame4, text="Horse",font=("arial",15,"bold"),command=self.q35_w)
		self.q35_n.grid(row=0,column=1,padx=(95,0))

	def q35_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f35_quiz()

	def q35_w(self):
		messagebox.showerror("Wrong","The correct answer is Donkey")
		self.root.quit()

	def f35_quiz(self):
		self.q35_y.grid_forget()
		self.q35_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=60,ipady=15)
		self.t2.config(text="In which city was Jesus born?")
		self.q36_y = Button(self.frame4, text="Nazareth",font=("arial",15,"bold"),command=self.q36_w)
		self.q36_y.grid(row=0,column=0,padx=(35,0))
		self.q36_n = Button(self.frame4, text="Bethlehem",font=("arial",15,"bold"),command=self.q36_r)
		self.q36_n.grid(row=0,column=1,padx=(47,0))

	def q36_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f36_quiz()

	def q36_w(self):
		messagebox.showerror("Wrong","The correct answer is Bethlehem")
		self.root.quit()

	def f36_quiz(self):
		self.q36_y.grid_forget()
		self.q36_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=22,ipady=15)
		self.t2.config(text="Who is known for his wisdom in the bible?")
		self.q37_y = Button(self.frame4, text="Solomon",font=("arial",15,"bold"),command=self.q37_r)
		self.q37_y.grid(row=0,column=0,padx=(50,0))
		self.q37_n = Button(self.frame4, text="Saul",font=("arial",15,"bold"),command=self.q37_w)
		self.q37_n.grid(row=0,column=1,padx=(75,0))

	def q37_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f37_quiz()

	def q37_w(self):
		messagebox.showerror("Wrong","The correct answer is Solomon")
		self.root.quit()

	def f37_quiz(self):
		self.q37_y.grid_forget()
		self.q37_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=8,ipady=15)
		self.t2.config(text="Who ascended into heaven in a chariot of fire?")
		self.q38_y = Button(self.frame4, text="Elijah",font=("arial",15,"bold"),command=self.q38_r)
		self.q38_y.grid(row=0,column=0,padx=(50,0))
		self.q38_n = Button(self.frame4, text="Enoch",font=("arial",15,"bold"),command=self.q38_w)
		self.q38_n.grid(row=0,column=1,padx=(87,0))

	def q38_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f38_quiz()

	def q38_w(self):
		messagebox.showerror("Wrong","The correct answer is Elijah")
		self.root.quit()

	def f38_quiz(self):
		self.q38_y.grid_forget()
		self.q38_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=2,ipady=15)
		self.t2.config(text="'Cast all your anxiety on him for he cares for you' \nis found in _")
		self.q39_y = Button(self.frame4, text="Philippians",font=("arial",15,"bold"),command=self.q39_w)
		self.q39_y.grid(row=0,column=0,padx=(30,0))
		self.q39_n = Button(self.frame4, text="1Peter",font=("arial",15,"bold"),command=self.q39_r)
		self.q39_n.grid(row=0,column=1,padx=(70,0))

	def q39_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f39_quiz()

	def q39_w(self):
		messagebox.showerror("Wrong","The correct answer is 1Peter")
		self.root.quit()

	def f39_quiz(self):
		self.q39_y.grid_forget()
		self.q39_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=27,ipady=15)
		self.t2.config(text="Abraham was asked to sacrifice his son _")
		self.q40_y = Button(self.frame4, text="Issac",font=("arial",15,"bold"),command=self.q40_r)
		self.q40_y.grid(row=0,column=0,padx=(50,0))
		self.q40_n = Button(self.frame4, text="Jacob",font=("arial",15,"bold"),command=self.q40_w)
		self.q40_n.grid(row=0,column=1,padx=(100,0))

	def q40_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f40_quiz()

	def q40_w(self):
		messagebox.showerror("Wrong","The correct answer is Issac")
		self.root.quit()

	def f40_quiz(self):
		self.q40_y.grid_forget()
		self.q40_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=60,ipady=15)
		self.t2.config(text="What is the primary language \nof the old testament?")
		self.q41_y = Button(self.frame4, text="Hebrew",font=("arial",15,"bold"),command=self.q41_r)
		self.q41_y.grid(row=0,column=0,padx=(50,0))
		self.q41_n = Button(self.frame4, text="Greek",font=("arial",15,"bold"),command=self.q41_w)
		self.q41_n.grid(row=0,column=1,padx=(75,0))

	def q41_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f41_quiz()

	def q41_w(self):
		messagebox.showerror("Wrong","The correct answer is Hebrew")
		self.root.quit()

	def f41_quiz(self):
		self.q41_y.grid_forget()
		self.q41_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=20,ipady=15)
		self.t2.config(text="The book of revelation focus primarily on?")
		self.q42_y = Button(self.frame4, text="Law",font=("arial",15,"bold"),command=self.q42_w)
		self.q42_y.grid(row=0,column=0,padx=(50,0))
		self.q42_n = Button(self.frame4, text="Prophecy",font=("arial",15,"bold"),command=self.q42_r)
		self.q42_n.grid(row=0,column=1,padx=(75,0))

	def q42_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f42_quiz()

	def q42_w(self):
		messagebox.showerror("Wrong","The correct answer is Hebrew")
		self.root.quit()

	def f42_quiz(self):
		self.q42_y.grid_forget()
		self.q42_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=54,ipady=15)
		self.t2.config(text="Who wrote the book of proverb?")
		self.q43_y = Button(self.frame4, text="Solomon",font=("arial",15,"bold"),command=self.q43_r)
		self.q43_y.grid(row=0,column=0,padx=(50,0))
		self.q43_n = Button(self.frame4, text="David",font=("arial",15,"bold"),command=self.q43_w)
		self.q43_n.grid(row=0,column=1,padx=(70,0))

	def q43_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f43_quiz()

	def q43_w(self):
		messagebox.showerror("Wrong","The correct answer is Solomon")
		self.root.quit()

	def f43_quiz(self):
		self.q43_y.grid_forget()
		self.q43_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=39,ipady=15)
		self.t2.config(text="'I can do all things through christ that \nstrengthens me' is found in ?")
		self.q44_y = Button(self.frame4, text="Ephesians",font=("arial",15,"bold"),command=self.q44_w)
		self.q44_y.grid(row=0,column=0,padx=(40,0))
		self.q44_n = Button(self.frame4, text="Phillipians",font=("arial",15,"bold"),command=self.q44_r)
		self.q44_n.grid(row=0,column=1,padx=(33,0))

	def q44_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f44_quiz()

	def q44_w(self):
		messagebox.showerror("Wrong","The correct answer is Solomon")
		self.root.quit()

	def f44_quiz(self):
		self.q44_y.grid_forget()
		self.q44_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=9,ipady=15)
		self.t2.config(text="Who was raised from the dead after four days?")
		self.q45_y = Button(self.frame4, text="Lazarus",font=("arial",15,"bold"),command=self.q45_r)
		self.q45_y.grid(row=0,column=0,padx=(40,0))
		self.q45_n = Button(self.frame4, text="Elijah",font=("arial",15,"bold"),command=self.q45_w)
		self.q45_n.grid(row=0,column=1,padx=(100,0))

	def q45_r(self):
		messagebox.showinfo("Right","You are correct \nlet's continue")
		self.f45_quiz()

	def q45_w(self):
		messagebox.showerror("Wrong","The correct answer is Lazarus")
		self.root.quit()

	def f45_quiz(self):
		self.q45_y.grid_forget()
		self.q45_n.grid_forget()
		self.t2.grid(row=0,column=0,pady=(2,0),ipadx=65,ipady=15)
		self.t2.config(text="Congratulations for reaching \nthe end of this bible quiz")
		self.q46_y = Button(self.frame4, text="EXIT",font=("arial",15,"bold"),command=self.q46_w)
		self.q46_y.grid(row=0,column=0,padx=(140,0),pady=40)

	def q46_w(self):
		messagebox.showinfo("END","Read your bible and pray everyday")
		self.root.quit()
								
if __name__ == "__main__":
	root = Tk()
	App = Quiz(root)
	root.mainloop()
