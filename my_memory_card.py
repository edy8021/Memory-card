from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
        QApplication, QWidget,
        QHBoxLayout, QVBoxLayout,
        QGroupBox, QButtonGroup, QRadioButton,  
        QPushButton, QLabel)
from random import shuffle, randint




class Question():
    ''' contains the question, one correct answer and three incorrect answers'''
    def __init__(self, question, right_answer, wrong1, wrong2, wrong3):
        # all the lines must be given when creating the object, and will be recorded as properties
        self.question = question
        self.right_answer = right_answer
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3


questions_list = []
questions_list.append(Question('The state language of Brazil', 'Portuguese', 'English', 'Spanish', 'Brazilian'))
questions_list.append(Question('Which color does not appear on the American flag?', 'Green', 'Red', 'White', 'Blue'))
questions_list.append(Question('A traditional residence of the Yakut people', 'Urasa', 'Yurt', 'Igloo', 'Hut'))
questions_list.append(Question('What is the capital of France?', 'Paris', ' Berlin', 'Madrid', 'Rome'))
questions_list.append(Question('Which planet is known as the Red Planet?', 'A) Mars', 'B) Venus',  'C) Jupiter', 'D) Saturn'))
questions_list.append(Question('Who wrote Romeo and Juliet?', 'A) William Shakespeare', 'B) Charles Dickens', 'C) Mark Twain', 'D) Jane Austen'))
questions_list.append(Question('What is the largest ocean on Earth?', 'A) Pacific Ocean', 'B) Atlantic Ocean', 'C) Indian Ocean', 'D) Arctic Ocean'))
questions_list.append(Question('Which gas do plants absorb from the atmosphere?', 'A) Carbon Dioxide', 'B) Oxygen', 'C) Nitrogen','D) Hydrogen'))
questions_list.append(Question('How many continents are there on Earth?', 'A) Seven', 'B) Five', 'C) Six', 'D) Eight'))
questions_list.append(Question('What is the boiling point of water at sea level?', 'A) 100°C B)', '75°C C)', '50°C', 'D) 150°C'))

app = QApplication([])
btn_OK = QPushButton('Answer')
lb_Question = QLabel('The most difficult question in the world!')




RadioGroupBox = QGroupBox("Answer options")
rbtn_1 = QRadioButton('Option 1')
rbtn_2 = QRadioButton('Option 2')
rbtn_3 = QRadioButton('Option 3')
rbtn_4 = QRadioButton('Option 4')




RadioGroup = QButtonGroup()
RadioGroup.addButton(rbtn_1)
RadioGroup.addButton(rbtn_2)
RadioGroup.addButton(rbtn_3)
RadioGroup.addButton(rbtn_4)
layout_ans1 = QHBoxLayout()  
layout_ans2 = QVBoxLayout()
layout_ans3 = QVBoxLayout()
layout_ans2.addWidget(rbtn_1)
layout_ans2.addWidget(rbtn_2)
layout_ans3.addWidget(rbtn_3)
layout_ans3.addWidget(rbtn_4)




layout_ans1.addLayout(layout_ans2)
layout_ans1.addLayout(layout_ans3)




RadioGroupBox.setLayout(layout_ans1)




AnsGroupBox = QGroupBox("Test result")
lb_Result = QLabel('Were you correct or not?')
lb_Correct = QLabel('The answer will be here!')
layout_res = QVBoxLayout()
layout_res.addWidget(lb_Result, alignment=(Qt.AlignLeft | Qt.AlignTop))
layout_res.addWidget(lb_Correct, alignment=Qt.AlignHCenter, stretch=2)
AnsGroupBox.setLayout(layout_res)




layout_line1 = QHBoxLayout()
layout_line2 = QHBoxLayout()
layout_line3 = QHBoxLayout()




layout_line1.addWidget(lb_Question, alignment=(Qt.AlignHCenter | Qt.AlignVCenter))
layout_line2.addWidget(RadioGroupBox)  
layout_line2.addWidget(AnsGroupBox)  
AnsGroupBox.hide()




layout_line3.addStretch(1)
layout_line3.addWidget(btn_OK, stretch=2)




layout_card = QVBoxLayout()




layout_card.addLayout(layout_line1, stretch=2)
layout_card.addLayout(layout_line2, stretch=8)
layout_card.addStretch(1)
layout_card.addLayout(layout_line3, stretch=1)
layout_card.addStretch(1)
layout_card.setSpacing(5)




def show_result():
    ''' show answer panel '''
    RadioGroupBox.hide()
    AnsGroupBox.show()
    btn_OK.setText('Next question')




def show_question():
    ''' show question panel '''
    RadioGroupBox.show()
    AnsGroupBox.hide()
    btn_OK.setText('Answer')
    RadioGroup.setExclusive(False)
    rbtn_1.setChecked(False)
    rbtn_2.setChecked(False)
    rbtn_3.setChecked(False)
    rbtn_4.setChecked(False)
    RadioGroup.setExclusive(True)




answers = [rbtn_1, rbtn_2, rbtn_3, rbtn_4]




def ask(q: Question):
    ''' the function writes the value of the question and answers into the corresponding widgets while distributing the answer options randomly'''
    shuffle(answers)
    answers[0].setText(q.right_answer) # fill the first element of the list with the correct answer and the other elements with incorrect answers
    answers[1].setText(q.wrong1)
    answers[2].setText(q.wrong2)
    answers[3].setText(q.wrong3)
    lb_Question.setText(q.question) # question
    lb_Correct.setText(q.right_answer) # answer
    show_question()




def show_correct(res):
    ''' show result - put the written text into "result" and show the corresponding panel '''
    lb_Result.setText(res)
    show_result()




def check_answer():
    ''' if an answer option was selected, check and show answer panel '''
    if answers[0].isChecked():
        # a correct answer!
        show_correct('Correct!')
        window.score += 1
        print('Statisics\n-Total question:', window.total, '\n-Right answers:', window.score)
        print('Rating:', (window.score/window.total*100), '%')
    else:
        if answers[1].isChecked() or answers[2].isChecked() or answers[3].isChecked():
            # an incorrect answer!
            show_correct('Incorrect!')
            print('Rating:', (window.score/window.total*100), '%')




def next_question():
    ''' Asks the next question in the list. '''
    window.total += 1
    print('Statistics\n-Total, questions:', window.total, '\nRight answers:', window.score)
    curr_question = randint(0, len(questions_list)-1)
    q = questions_list[curr_question]
    ask(q)




def click_OK():
    ''' This determines whether to show another question or check the answer to this question. '''
    if btn_OK.text() == 'Answer':
        check_answer() # check the answer
    else:
        next_question() # next question




window = QWidget()
window.setLayout(layout_card)
window.setWindowTitle('Memo Card')
#window.cur_question = -1    


btn_OK.clicked.connect(click_OK)

window.score = 0
window.total = 0
next_question()
window.resize(400, 300)
window.show()
app.exec()


