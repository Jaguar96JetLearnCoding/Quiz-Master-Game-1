import pgzrun
Title="Quiz Master"
width=870
height=650

#Rectangular Boxes
marquee_box=Rect(0,0,880,80)
question_box=Rect(0,0,650,150)
timer_box=Rect(0,0,150,150)
answer1_box=Rect(0,0,300,150)
answer2_box=Rect(0,0,300,150)
answer3_box=Rect(0,0,300,150)
answer4_box=Rect(0,0,300,150)
skip_box=Rect(0,0,150,330)

#Variables
score=0
time_left=10
question_file_name="questions.txt"
marquee_message=""
is_game_over=False

#Lists
answer_boxes=[answer1_box,answer2_box,answer3_box,answer4_box]
questions=[]
question_count=0
question_index=0

#Box.move_ip()
marquee_box.move_ip(0,0)
question_box.move_ip(20,100)
timer_box.move_ip(700,100)
answer1_box.move_ip(20,270)
answer2_box.move_ip(370,270)
answer3_box.move_ip(20,450)
answer4_box.move_ip(370,450)
skip_box.move_ip(700,270)
