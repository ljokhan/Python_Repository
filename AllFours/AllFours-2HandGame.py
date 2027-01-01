###########################################################################################
# Import libraries:
###########################################################################################

from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import random

### Commented out 12/29/2026. I don't think this is used:
### import time

###########################################################################################
# Declare global variables:
###########################################################################################

# These set the size of the frames which holds the cards:
global frame_width
global frame_height
global frame_width_normal
global frame_height_normal
global frame_width_reduced
global frame_height_reduced
global frame_width_trump_card
global frame_height_trump_card

# These are the frame sizes for (1) normal size & (2) reducde  size (when there are 12 cards per user):
frame_width_normal = 55
frame_height_normal = 190
frame_width_reduced = int (55 * .75)
frame_height_reduced = int (190 * .75)

# These are the frame sizes for the Trump card:
frame_width_trump_card = 43
frame_height_trump_card = 235

# Initially set the frame sizes to the normal sizes:
frame_width = frame_width_normal
frame_height = frame_height_normal

global image_width
global image_height
global image_width_normal
global image_height_normal
global image_width_reduced
global image_height_reduced
global image_width_trump_card
global image_height_trump_card

# This variable stores whose turn it is to deal:
global is_computer_dealer
is_computer_dealer = True

# These are the image sizes for (1) normal size & (2) reducde  size (when there are 12 cards per user):
image_width_normal = 115
image_height_normal = 170
image_width_reduced = int (115 * .75)
image_height_reduced = int (170 * .75)

# Initially set the frame sizes to the normal sizes:
image_width = image_width_normal
image_height = image_height_normal

# These are the image sizes for the Trump card:
image_width_trump_card = 115
image_height_trump_card = 170

# Variables for tracking total points for the game:
global num_chalks_to_win
global num_chalks_dealer
global num_chalks_player

num_chalks_to_win = 7
num_chalks_dealer = 0
num_chalks_player = 0

# Number of cards per player for this game is 6, since this is a 2-hand game:
num_cards_per_player = 6

# Variables for background colors:
bgcolor = "green"
bgcolor_hands = "green"
bgcolor_right_sidebar = "green"

# Variable for fonts:
#game_font = "Comic Sans MS"
game_font = "Impact"

# These store the total point for a single round of play:
global points_this_round_player
points_this_round_player = 0

global points_this_round_computer
points_this_round_computer = 0

# These variables stores the high card, low card during each round:
#global current_round_high_card_value
global current_round_high_card_name
global current_round_low_card_value
global current_round_low_card_name

#current_round_high_card_value = 0
current_round_high_card_name = ''
current_round_low_card_value = 999
current_round_low_card_name = ''

# These variables keep track of who captured (hung) a Jack and whose Jack escaped;
global JackHangedBy
global JackEscapedBy
#JackHangedBy = ""
#JackEscapedBy = ""

# These global variables hold the cards for each player and the trump card:
deck_of_cards = []
used_deck_of_cards = []
player_1_hand = []
computer_hand = []
board_hand = [None, None]
trump_card = []

###########################################################################################

def create_application ():

    # Creates the main application window:
    # Reviewed 12/29/2026

    global root
    root = Tk()
    root.title("All-Fo's -- The National Card Game of Trinidad & Tobago")

    # Make application window full screen:
    root.attributes('-fullscreen',True)

    # Allow Escape key to exit full screen mode:
    root.bind('<Escape>', lambda e: root.attributes('-fullscreen', False))

###########################################################################################

def hide_cards_6_to_12():

    # Hide Player cards 7-12. They are only used when a player "begs" and receives 6 additional cards:
    player_frame_card_6.grid_remove()
    player_frame_card_7.grid_remove()
    player_frame_card_8.grid_remove()
    player_frame_card_9.grid_remove()
    player_frame_card_10.grid_remove()
    player_frame_card_11.grid_remove()

    # Hide Dealer cards 7-12. They are only used when a player "begs" and receives 6 additional cards:
    dealer_frame_card_6.grid_remove()
    dealer_frame_card_7.grid_remove()
    dealer_frame_card_8.grid_remove()
    dealer_frame_card_9.grid_remove()
    dealer_frame_card_10.grid_remove()
    dealer_frame_card_11.grid_remove()

###########################################################################################

def show_cards_6_to_12():

    # Show Player cards 7-12. They are only used when a player "begs" and receives 6 additional cards:
    player_frame_card_6.grid()
    player_frame_card_7.grid()
    player_frame_card_8.grid()
    player_frame_card_9.grid()
    player_frame_card_10.grid()
    player_frame_card_11.grid()

    # Show Dealer cards 7-12. They are only used when a player "begs" and receives 6 additional cards:
    dealer_frame_card_6.grid()
    dealer_frame_card_7.grid()
    dealer_frame_card_8.grid()
    dealer_frame_card_9.grid()
    dealer_frame_card_10.grid()
    dealer_frame_card_11.grid()

###########################################################################################

def create_frames_and_buttons ():

    global num_chalks_to_win

    ###########################################################################################
    # Split main application window into (1) side-bar to display points and (2) main board where cards are played:
    ###########################################################################################
    root.rowconfigure(0, weight=100)
    #root.columnconfigure(0, weight=0)    
    #root.columnconfigure(1, weight=15)    
    #root.columnconfigure(2, weight=10)

    root.columnconfigure(0, weight=100)    
    #root.columnconfigure(1, weight=1)
    
    # Prepage image of the back of a playing card, so we can start the game with all cards turned over:
    my_image = resize_card_image("back_of_playing_card")

    ###########################################################################################
    # Create frame where cards are played:
    ###########################################################################################

    global frame_main_board
    frame_main_board = Frame(root, bg=bgcolor, bd=2)
    #frame_main_board.grid(row = 0, column=1, sticky="nsew")
    frame_main_board.grid(row = 0, column=0, sticky="nsew")

    frame_main_board.columnconfigure(0, weight=50)    
    frame_main_board.columnconfigure(1, weight=50)

    # Load the background image with Pillow (supports PNG, JPG, etc.)
    pil_img = Image.open("./AllFours/Images/BackgroundRoot.png")
    bg_img = ImageTk.PhotoImage(pil_img)
    
    # Stretch the background label across the entire frame using place()
    bg_label = Label(frame_main_board, image=bg_img)
    bg_label.image = bg_img  # Keep a reference to prevent garbage collection
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)
    bg_label.lower() 

    # Add page header label to the main board:
    frame_main_board_label = Label(frame_main_board, text="All-Fo's -- The National Card Game of Trinidad & Tobago", background="black", foreground="white",font=("Impact", 25), width=75)
    frame_main_board_label.grid(row=0, column=0, columnspan=10, padx=0, pady=0)

    ###########################################################################################
    # Create frames which show dealer cards:
    ###########################################################################################

    global frame_dealer_cards
    frame_dealer_cards = LabelFrame(frame_main_board, width = 1200, height = 5, border=5, background=bgcolor_hands)  
    frame_dealer_cards.grid(row=1, column=0, columnspan=6,  padx=15, pady=15)  
    
    # Add text indicating this section contains the dealer hand:
    frame_main_board_label = Label(frame_dealer_cards, text="Computer Hand", background="green", foreground="white", font=(game_font, 14), width=20)
    frame_main_board_label.grid(row=0, column=0, columnspan=6, padx=5, pady=5)
        
    global dealer_frame_card_0
    dealer_frame_card_0 = LabelFrame(frame_dealer_cards, width = frame_width, height = frame_height, text="",bd=0, background=bgcolor_hands)
    #dealer_frame_card_0.grid(row=2, column=0, padx=20, ipadx=40, pady=20)
    dealer_frame_card_0.grid(row=2, column=0, padx=0, pady=0, ipadx=34, ipady=0)

    global dealer_frame_card_0_label
    dealer_frame_card_0_label = Label(dealer_frame_card_0, text='1. This is a Label.')
    dealer_frame_card_0_label.place(x=0, y=5)

    # Add image of overturned card:
    dealer_frame_card_0_label.configure(image=my_image)
    dealer_frame_card_0_label.image = my_image           

    global dealer_frame_card_1
    dealer_frame_card_1 = LabelFrame(frame_dealer_cards, width = frame_width, height = frame_height, text="",bd=0, background=bgcolor_hands)
    dealer_frame_card_1.grid(row=2, column=1, padx=0, pady=0, ipadx=34, ipady=0)

    global dealer_frame_card_1_label
    dealer_frame_card_1_label = Label(dealer_frame_card_1, text='1. This is a Label.')
    dealer_frame_card_1_label.place(x=0, y=5)

    # Add image of overturned card:
    dealer_frame_card_1_label.configure(image=my_image)
    dealer_frame_card_1_label.image = my_image         

    global dealer_frame_card_2
    dealer_frame_card_2 = LabelFrame(frame_dealer_cards, width = frame_width, height = frame_height, text="", bd=0, background=bgcolor_hands)
    dealer_frame_card_2.grid(row=2, column=2, padx=0, pady=0, ipadx=34, ipady=0)

    global dealer_frame_card_2_label
    dealer_frame_card_2_label = Label(dealer_frame_card_2, text='1. This is a Label.')
    dealer_frame_card_2_label.place(x=0, y=5)

    # Add image of overturned card:
    dealer_frame_card_2_label.configure(image=my_image)
    dealer_frame_card_2_label.image = my_image       

    global dealer_frame_card_3
    dealer_frame_card_3 = LabelFrame(frame_dealer_cards, width = frame_width, height = frame_height, text="", bd=0, background=bgcolor_hands)
    dealer_frame_card_3.grid(row=2, column=3, padx=0, pady=0, ipadx=34, ipady=0)

    global dealer_frame_card_3_label
    dealer_frame_card_3_label = Label(dealer_frame_card_3, text='1. This is a Label.')
    dealer_frame_card_3_label.place(x=0, y=5)

    # Add image of overturned card:
    dealer_frame_card_3_label.configure(image=my_image)
    dealer_frame_card_3_label.image = my_image         

    global dealer_frame_card_4
    dealer_frame_card_4 = LabelFrame(frame_dealer_cards, width = frame_width, height = frame_height, text="", bd=0, background=bgcolor_hands)
    dealer_frame_card_4.grid(row=2, column=4, padx=0, pady=0, ipadx=34, ipady=0)

    global dealer_frame_card_4_label
    dealer_frame_card_4_label = Label(dealer_frame_card_4, text='1. This is a Label.')
    dealer_frame_card_4_label.place(x=0, y=5)

    # Add image of overturned card:
    dealer_frame_card_4_label.configure(image=my_image)
    dealer_frame_card_4_label.image = my_image     

    global dealer_frame_card_5
    dealer_frame_card_5 = LabelFrame(frame_dealer_cards, width = frame_width, height = frame_height, text="", bd=0, background=bgcolor_hands)
    dealer_frame_card_5.grid(row=2, column=5, padx=0, pady=0, ipadx=34, ipady=0)

    global dealer_frame_card_5_label
    dealer_frame_card_5_label = Label(dealer_frame_card_5, text='1. This is a Label.')
    dealer_frame_card_5_label.place(x=0, y=5)

    # Add image of overturned card:
    dealer_frame_card_5_label.configure(image=my_image)
    dealer_frame_card_5_label.image = my_image 

    global dealer_frame_card_6
    dealer_frame_card_6 = LabelFrame(frame_dealer_cards, width = frame_width, height = frame_height, text="", bd=0, background=bgcolor_hands)
    dealer_frame_card_6.grid(row=3, column=0, padx=0, pady=0, ipadx=34, ipady=0)

    global dealer_frame_card_6_label
    dealer_frame_card_6_label = Label(dealer_frame_card_6, text='')
    dealer_frame_card_6_label.place(x=0, y=5)

    # Add image of overturned card:
    dealer_frame_card_6_label.configure(image=my_image)
    dealer_frame_card_6_label.image = my_image

    global dealer_frame_card_7
    dealer_frame_card_7 = LabelFrame(frame_dealer_cards, width = frame_width, height = frame_height, bd=0, background=bgcolor_hands)
    dealer_frame_card_7.grid(row=3, column=1, padx=0, pady=0, ipadx=34, ipady=0)

    global dealer_frame_card_7_label
    dealer_frame_card_7_label = Label(dealer_frame_card_7, text='')
    dealer_frame_card_7_label.place(x=0, y=5)

    # Add image of overturned card:
    dealer_frame_card_7_label.configure(image=my_image)
    dealer_frame_card_7_label.image = my_image

    global dealer_frame_card_8
    dealer_frame_card_8 = LabelFrame(frame_dealer_cards, width = frame_width, height = frame_height, bd=0, background=bgcolor_hands)
    dealer_frame_card_8.grid(row=3, column=2, padx=0, pady=0, ipadx=34, ipady=0)

    global dealer_frame_card_8_label
    dealer_frame_card_8_label = Label(dealer_frame_card_8, text='')
    dealer_frame_card_8_label.place(x=0, y=5)

    # Add image of overturned card:
    dealer_frame_card_8_label.configure(image=my_image)
    dealer_frame_card_8_label.image = my_image

    global dealer_frame_card_9
    dealer_frame_card_9 = LabelFrame(frame_dealer_cards, width = frame_width, height = frame_height, bd=0, background=bgcolor_hands)
    dealer_frame_card_9.grid(row=3, column=3, padx=0, pady=0, ipadx=34, ipady=0)

    global dealer_frame_card_9_label
    dealer_frame_card_9_label = Label(dealer_frame_card_9, text='')
    dealer_frame_card_9_label.place(x=0, y=5)

    # Add image of overturned card:
    dealer_frame_card_9_label.configure(image=my_image)
    dealer_frame_card_9_label.image = my_image    

    global dealer_frame_card_10
    dealer_frame_card_10 = LabelFrame(frame_dealer_cards, width = frame_width, height = frame_height, bd=0, background=bgcolor_hands)
    dealer_frame_card_10.grid(row=3, column=4, padx=0, pady=0, ipadx=34, ipady=0)

    global dealer_frame_card_10_label
    dealer_frame_card_10_label = Label(dealer_frame_card_10, text='')
    dealer_frame_card_10_label.place(x=0, y=5)

    # Add image of overturned card:
    dealer_frame_card_10_label.configure(image=my_image)
    dealer_frame_card_10_label.image = my_image      

    global dealer_frame_card_11
    dealer_frame_card_11 = LabelFrame(frame_dealer_cards, width = frame_width, height = frame_height, bd=0, background=bgcolor_hands)
    dealer_frame_card_11.grid(row=3, column=5, padx=0, pady=0, ipadx=34, ipady=0)

    global dealer_frame_card_11_label
    dealer_frame_card_11_label = Label(dealer_frame_card_11, text='')
    dealer_frame_card_11_label.place(x=0, y=5)

    # Add image of overturned card:
    dealer_frame_card_11_label.configure(image=my_image)
    dealer_frame_card_11_label.image = my_image       

    ##########################################################################################################################
    # Create frames to show cards that are played within each round:
    ##########################################################################################################################



    global frame_playing_board
    frame_playing_board = LabelFrame(frame_main_board, width = 800, height = 200, bd=4, background=bgcolor_hands)    
    frame_playing_board.grid(row=4, column=0)


    #frame_dealer_cards = LabelFrame(frame_main_board, width = 1200, height = 5, border=5, background=bgcolor_hands)  
    #frame_dealer_cards.grid(row=1, column=0, columnspan=6,  padx=15, pady=15)  



    global round_frame_card_0
    round_frame_card_0 = LabelFrame(frame_playing_board, width = frame_width, height = frame_height, bd=0, background=bgcolor)    
    #round_frame_card_0.grid(row=4, column=1) #, padx=20, ipadx=40, pady=20)
    round_frame_card_0.grid(row=4, column=3)

    global round_frame_card_0_label   
    round_frame_card_0_label = Label(round_frame_card_0)
    #round_frame_card_0_label.place(x=0, y=5)
    round_frame_card_0_label.grid(row=4, column=0)

    # The initial image for a board frame is blank, because nobody has played a card yet.
    my_image = resize_card_image("blank_card")
    round_frame_card_0_label.configure(image=my_image)
    round_frame_card_0_label.image = my_image 

    # Configure label to show messages for the current round. This label shows messages as the hands are played:
    global user_message
    user_message = Label(frame_main_board, background=bgcolor, foreground="#FCD503", font=(game_font, 18), width=60) #e0c00b
    user_message.grid(row=6, column=0, columnspan=4) #, padx=0, pady=0)

    # Create frame to hold card 2 for each round:
    global round_frame_card_1
    round_frame_card_1 = LabelFrame(frame_playing_board, width = frame_width, height = frame_height, bd=0, background=bgcolor)    
    round_frame_card_1.grid(row=4, column=1) #, padx=20, ipadx=40, pady=20)

    global round_frame_card_1_label
    round_frame_card_1_label = Label(round_frame_card_1)
    #round_frame_card_1_label.place(x=0, y=5)   
    round_frame_card_1_label.grid(row=4, column=3) #, columnspan=1, padx=0, pady=0)

    # The initial image for a board frame is blank, because nobody has played a card yet.
    my_image = resize_card_image("blank_card")
    round_frame_card_1_label.configure(image=my_image)
    round_frame_card_1_label.image = my_image 

    ##########################################################################################################################
    # Create clickable frames to show player cards:
    ##########################################################################################################################

    # Player 1 frame initially show an overturned playing card;
    my_image = resize_card_image("back_of_playing_card")

    global frame_player_cards
    frame_player_cards = LabelFrame(frame_main_board, width = 1000, height = 20, border=3, background=bgcolor_hands)  
    frame_player_cards.grid(row=7, column=0, columnspan=6,  padx=15, pady=15)  

    # Add text indicating this section contains the dealer hand:
    player_frame_card_label = Label(frame_player_cards, text="Your Hand", background="green", foreground="white", font=(game_font, 14), width=25)
    player_frame_card_label.grid(row=7, column=0, columnspan=6, padx=5, pady=5)

    global player_frame_card_0
    player_frame_card_0 = LabelFrame(frame_player_cards, width = frame_width, height = frame_height, text="",bd=0, background=bgcolor_hands)
    player_frame_card_0.grid(row=8, column=0, padx=0, pady=0, ipadx=34, ipady=0)
    #player_frame_card_1.bind("<Button-1>", player_frame_card_1_click)

    global player_frame_card_0_label
    player_frame_card_0_label = Label(player_frame_card_0, text='1. This is a Label.')
    player_frame_card_0_label.place(x=0, y=5)

    # Add image of overturned card:
    player_frame_card_0_label.configure(image=my_image)
    player_frame_card_0_label.image = my_image 

    global player_frame_card_1
    player_frame_card_1 = LabelFrame(frame_player_cards, width = frame_width, height = frame_height, text="",bd=0, background=bgcolor_hands)
    player_frame_card_1.grid(row=8, column=1, padx=0, pady=0, ipadx=34, ipady=0)
    #player_frame_card_2.bind("<Button-1>", player_frame_card_2_click)

    global player_frame_card_1_label
    player_frame_card_1_label = Label(player_frame_card_1, text='1. This is a Label.')
    player_frame_card_1_label.place(x=0, y=5)

    # Add image of overturned card:
    player_frame_card_1_label.configure(image=my_image)
    player_frame_card_1_label.image = my_image 

    global player_frame_card_2
    player_frame_card_2 = LabelFrame(frame_player_cards, width = frame_width, height = frame_height, text="",bd=0, background=bgcolor_hands)
    player_frame_card_2.grid(row=8, column=2, padx=0, pady=0, ipadx=34, ipady=0)
    #player_frame_card_3.bind("<Button-1>", player_frame_card_3_click)

    global player_frame_card_2_label
    player_frame_card_2_label = Label(player_frame_card_2, text='1. This is a Label.')
    player_frame_card_2_label.place(x=0, y=5)

    # Add image of overturned card:
    player_frame_card_2_label.configure(image=my_image)
    player_frame_card_2_label.image = my_image 

    global player_frame_card_3
    player_frame_card_3 = LabelFrame(frame_player_cards, width = frame_width, height = frame_height, text="",bd=0, background=bgcolor_hands)
    player_frame_card_3.grid(row=8, column=3, padx=0, pady=0, ipadx=34, ipady=0)
    #player_frame_card_4.bind("<Button-1>", player_frame_card_4_click)

    global player_frame_card_3_label
    player_frame_card_3_label = Label(player_frame_card_3, text='1. This is a Label.')
    player_frame_card_3_label.place(x=0, y=5)

    # Add image of overturned card:
    player_frame_card_3_label.configure(image=my_image)
    player_frame_card_3_label.image = my_image 

    global player_frame_card_4
    player_frame_card_4 = LabelFrame(frame_player_cards, width = frame_width, height = frame_height, text="",bd=0, background=bgcolor_hands)
    player_frame_card_4.grid(row=8, column=4, padx=0, pady=0, ipadx=34, ipady=0)
    #player_frame_card_5.bind("<Button-1>", player_frame_card_5_click)

    global player_frame_card_4_label
    player_frame_card_4_label = Label(player_frame_card_4, text='1. This is a Label.')
    player_frame_card_4_label.place(x=0, y=5)

    # Add image of overturned card:
    player_frame_card_4_label.configure(image=my_image)
    player_frame_card_4_label.image = my_image     

    global player_frame_card_5
    player_frame_card_5 = LabelFrame(frame_player_cards, width = frame_width, height = frame_height, text="",bd=0, background=bgcolor_hands)
    player_frame_card_5.grid(row=8, column=5, padx=0, pady=0, ipadx=34, ipady=0)
    ##player_frame_card_6.bind("<Button-1>", player_frame_card_6_click)

    global player_frame_card_5_label
    player_frame_card_5_label = Label(player_frame_card_5, text='1. This is a Label.')
    player_frame_card_5_label.place(x=0, y=5)

    # Add image of overturned card:
    player_frame_card_5_label.configure(image=my_image)
    player_frame_card_5_label.image = my_image   

    global player_frame_card_6
    player_frame_card_6 = LabelFrame(frame_player_cards, width = frame_width, height = frame_height, text="",bd=0, background=bgcolor_hands)
    player_frame_card_6.grid(row=9, column=0, padx=0, pady=0, ipadx=34, ipady=0)
    ##player_frame_card_6.bind("<Button-1>", player_frame_card_6_click)

    global player_frame_card_6_label
    player_frame_card_6_label = Label(player_frame_card_6, text='1. This is a Label.')
    player_frame_card_6_label.place(x=0, y=5)

    # Add image of overturned card:
    player_frame_card_6_label.configure(image=my_image)
    player_frame_card_6_label.image = my_image   
    
    global player_frame_card_7
    player_frame_card_7 = LabelFrame(frame_player_cards, width = frame_width, height = frame_height, text="",bd=0, background=bgcolor_hands)
    player_frame_card_7.grid(row=9, column=1, padx=0, pady=0, ipadx=34, ipady=0)
    ##player_frame_card_6.bind("<Button-1>", player_frame_card_6_click)

    global player_frame_card_7_label
    player_frame_card_7_label = Label(player_frame_card_7, text='1. This is a Label.')
    player_frame_card_7_label.place(x=0, y=5)

    # Add image of overturned card:
    player_frame_card_7_label.configure(image=my_image)
    player_frame_card_7_label.image = my_image   

    global player_frame_card_8
    player_frame_card_8 = LabelFrame(frame_player_cards, width = frame_width, height = frame_height, text="",bd=0, background=bgcolor_hands)
    player_frame_card_8.grid(row=9, column=2, padx=0, pady=0, ipadx=34, ipady=0)

    global player_frame_card_8_label
    player_frame_card_8_label = Label(player_frame_card_8, text='1. This is a Label.')
    player_frame_card_8_label.place(x=0, y=5)

    # Add image of overturned card:
    player_frame_card_8_label.configure(image=my_image)
    player_frame_card_8_label.image = my_image  

    global player_frame_card_9
    player_frame_card_9 = LabelFrame(frame_player_cards, width = frame_width, height = frame_height, text="",bd=0, background=bgcolor_hands)
    player_frame_card_9.grid(row=9, column=3, padx=0, pady=0, ipadx=34, ipady=0)

    global player_frame_card_9_label
    player_frame_card_9_label = Label(player_frame_card_9, text='1. This is a Label.')
    player_frame_card_9_label.place(x=0, y=5)

    # Add image of overturned card:
    player_frame_card_9_label.configure(image=my_image)
    player_frame_card_9_label.image = my_image  

    global player_frame_card_10
    player_frame_card_10 = LabelFrame(frame_player_cards, width = frame_width, height = frame_height, text="",bd=0, background=bgcolor_hands)
    player_frame_card_10.grid(row=9, column=4, padx=0, pady=0, ipadx=34, ipady=0)

    global player_frame_card_10_label
    player_frame_card_10_label = Label(player_frame_card_10, text='1. This is a Label.')
    player_frame_card_10_label.place(x=0, y=5)

    # Add image of overturned card:
    player_frame_card_10_label.configure(image=my_image)
    player_frame_card_10_label.image = my_image      

    global player_frame_card_11
    player_frame_card_11 = LabelFrame(frame_player_cards, width = frame_width, height = frame_height, text="",bd=0, background=bgcolor_hands)
    player_frame_card_11.grid(row=9, column=5, padx=0, pady=0, ipadx=34, ipady=0)

    global player_frame_card_11_label
    player_frame_card_11_label = Label(player_frame_card_11, text='1. This is a Label.')
    player_frame_card_11_label.place(x=0, y=5)

    # Add image of overturned card:
    player_frame_card_11_label.configure(image=my_image)
    player_frame_card_11_label.image = my_image     
   
    ###########################################################################################
    # Create frames, buttons and counters for right side-bar:
    ###########################################################################################

    # Create frame for right-side bar:
    global frame_right_sidebar
    frame_right_sidebar = Frame(root, bg=bgcolor_right_sidebar)
    frame_right_sidebar.grid(row = 0, column=2, sticky="nsew")

    # Configure frame for Trump card within right-side frame:
    global trump_frame
    trump_frame = LabelFrame(frame_right_sidebar, width = frame_width_trump_card, height = frame_height_trump_card, bd=0, text="Trump Card \n", background=bgcolor_right_sidebar, foreground="white", font=(game_font, 16))
    trump_frame.grid(row=0, column=0, padx=20, ipadx=40, pady=20)

    # Start Trump frame with image of overturned card:
    global trump_label
    trump_label = Label(trump_frame, image=my_image)
    trump_label.place(x=0, y=5)  
    trump_label.image = my_image 

    # Create button to shuffle the deck:
    global shuffle_button
    image_raw = Image.open("./AllFours/Images/button_start_new_round.png").resize((130, 25), Image.Resampling.LANCZOS)
    image_resized = ImageTk.PhotoImage(image_raw)
    shuffle_button = Button(frame_right_sidebar, image=image_resized, text="Start New Round", command=start_new_round)
    shuffle_button.image = image_resized
    shuffle_button.grid(row=1, column=0, padx=0, pady=0)

    # Create button to for user to "beg" (or ask for an additional 6 cards):
    global beg_button
    image_raw = Image.open("./AllFours/Images/button_beg.png").resize((110, 25), Image.Resampling.LANCZOS)
    image_resized = ImageTk.PhotoImage(image_raw)
    beg_button = Button(frame_right_sidebar, image=image_resized, command=beg_for_6_more_cards)
    beg_button.image = image_resized
    beg_button.grid(row=2, column=0, padx=5, pady=5)

    # Set "beg" button to hidden:
    beg_button.grid_remove()

    # Create title for the box which shows the points for this round:
    global current_round_point_summary_title
    current_round_point_summary_title = Text(frame_right_sidebar, width=10, height=2, wrap="word", background="green", foreground ="white", font=(game_font, 14), bd =0)
    current_round_point_summary_title.grid(row=8, column=0, sticky="nsew", padx=20, pady=0)
    current_round_point_summary_title.insert("1.0",'\n  Current Round')

    # Create box which shows the accumulated points for this round (dealer points, player points, high card, low card, etc)
    global current_round_point_summary_text
    current_round_point_summary_text = Text(frame_right_sidebar, width=30, height=13, wrap="word", background="black", foreground ="white", font=(game_font, 14))
    current_round_point_summary_text.grid(row=9, column=0, sticky="nsew", padx=20, pady=10)
    current_round_point_summary_text.insert("1.0",'\n  Computer points:\n\n  Player points:\n\n  High card: \n\n  Low card: \n\n  Pass Jack: \n\n  Hang Jack:')

    # Create title for the box which shows the accumulated chalks (points) for this game:
    global game_point_summary_title
    game_point_summary_title = Text(frame_right_sidebar, width=10, height=1, wrap="word", background="green", foreground ="white", font=(game_font, 14), bd =0)
    game_point_summary_title.grid(row=10, column=0, sticky="nsew", padx=20, pady=0)
    game_point_summary_title.insert("1.0"," Current game - " + str(num_chalks_to_win) + " chalks to win\n\n ")

    # Create box which shows the accumulated points for this game:
    global game_point_summary_text
    game_point_summary_text = Text(frame_right_sidebar, width=5, height=5, wrap="word", background="black", foreground ="white", font=(game_font, 14))
    game_point_summary_text.grid (row=11, column=0, sticky="nsew", padx=20, pady=10, ipadx=7)
    game_point_summary_text.insert ("1.0",'\n  Computer chalks: ' +  '\n\n  Your chalks: ' )    

    # Create button to quit the application:
    image_raw = Image.open("./AllFours/Images/button_exit.png").resize((100, 25), Image.Resampling.LANCZOS)
    image_resized = ImageTk.PhotoImage(image_raw)

    # Assign image to button:
    button_quit_game = Button(frame_right_sidebar, image=image_resized, command=quit_game, borderwidth=0, highlightthickness=0, cursor="hand2"    )
    button_quit_game.image = image_resized
    button_quit_game.grid(row=13, column=0, ipadx=3, ipady=3)

###########################################################################################

def clear_highest_Trump_card_played_flag():

    # Clears out "highest Trump card played" flag from all used cards:

    for one_card in used_deck_of_cards:
        one_card.highest_Trump_card_played = 0

###########################################################################################

def clear_lowest_Trump_card_played_flag():

    # Clears out "lowest Trump card played" flag from all used cards:

    for one_card in used_deck_of_cards:
        one_card.lowest_Trump_card_played = 0

###########################################################################################

def get_lowest_Trump_card_played():

    local_lowest_Trump_card_value = 999
    card_to_return = None

    for one_card in used_deck_of_cards:
        if one_card.card_suit == trump_card[0].card_suit and one_card.card_value < local_lowest_Trump_card_value:
            local_lowest_Trump_card_value = one_card.card_value
            card_to_return = one_card

    return card_to_return

###########################################################################################

def get_highest_Trump_card_played():

    local_highest_Trump_card_value = 0
    card_to_return = None

    for one_card in used_deck_of_cards:
        if one_card.card_suit == trump_card[0].card_suit and one_card.card_value > local_highest_Trump_card_value:
            local_highest_Trump_card_value = one_card.card_value
            card_to_return = one_card

    return card_to_return

###########################################################################################

def computer_chooses_card ():

    global num_cards_per_player

    # Determine's which card the dealer will play:
    if board_hand[0] is not None:

        # Get which suit was played by Player 1:
        suit_to_find = board_hand[0].card_suit

        # Create a list of indexes for computer hand with  cards in same suit played by Player 1:
        list_of_indexes = []
        for cardindex in range (0, num_cards_per_player):
            if computer_hand[cardindex] != None and computer_hand[cardindex].card_suit == suit_to_find:
                list_of_indexes.append (cardindex)

        # Determine card to play:
        if len(list_of_indexes) > 0:

            # If computer hand has card with the same suit Player 1 played, choose one of those cards:
            random_card_index = list_of_indexes[0]

        else:
            # Computer hand does not have any cards in the same suit Player 1 played, so randomly choose any of the cards:
            random_card_index = random.randint(0, num_cards_per_player-1)

            # Keep getting random cards from Computer hand until you get a valid one:
            while computer_hand[random_card_index] == None:
                random_card_index = random.randint(0, num_cards_per_player-1)

        # This is the card to return:
        card_to_return = computer_hand[random_card_index]

        #print ("dealer chooses card - card value...")
        #print(computer_hand[random_card_index].card_value)

        #print ("dealer chooses card - board position...")
        #print(computer_hand[random_card_index].board_location)

        # Remove the randomly picked card from the computer hand, so it cannot be played again:
        computer_hand[random_card_index] = None 

    elif board_hand[0] is None:

        # If Player 1 has not played a card yet, then randomly choose any of the cards in the computer hand:
        
        # Create a list of indexes for computer hand:
        list_of_indexes = []
        for cardindex in range (0,num_cards_per_player):
            if computer_hand[cardindex] != None:
                list_of_indexes.append (cardindex)

        # Determine card to play:
        if len(list_of_indexes) > 0:

            # If computer hand has card with the same suit Player 1 played, choose one of those cards:
            random_card_index = list_of_indexes[0]

        # This is the card to return:
        card_to_return = computer_hand[random_card_index]

        # Remove the randomly picked card from the computer hand, so it cannot be played again:
        computer_hand[random_card_index] = None 

    return card_to_return

###########################################################################################

def clear_board_for_next_round():

    # This function clears the board for the next round of play. It replaces the cards on the board with blank cards.
    
    # Get image for blank card:
    my_image = resize_card_image("blank_card")

    # Replace board cards with NULL:
    board_hand[0] = None
    board_hand[1] = None
    
    # Replace both cards on the board with a blank card:
    round_frame_card_0_label.configure(image=my_image)
    round_frame_card_0_label.image = my_image 
    round_frame_card_1_label.configure(image=my_image)
    round_frame_card_1_label.image = my_image 

###########################################################################################

def enable_or_disable_player_1 (enable_or_disable):

    global num_cards_per_player

    if enable_or_disable.upper() == 'ENABLE' and num_cards_per_player == 6:

        player_frame_card_0.bind("<Button-1>", player_frame_card_0_click)
        player_frame_card_1.bind("<Button-1>", player_frame_card_1_click)
        player_frame_card_2.bind("<Button-1>", player_frame_card_2_click)
        player_frame_card_3.bind("<Button-1>", player_frame_card_3_click)
        player_frame_card_4.bind("<Button-1>", player_frame_card_4_click)
        player_frame_card_5.bind("<Button-1>", player_frame_card_5_click)

        player_frame_card_0_label.bind("<Button-1>", player_frame_card_0_click)
        player_frame_card_1_label.bind("<Button-1>", player_frame_card_1_click)
        player_frame_card_2_label.bind("<Button-1>", player_frame_card_2_click)
        player_frame_card_3_label.bind("<Button-1>", player_frame_card_3_click)
        player_frame_card_4_label.bind("<Button-1>", player_frame_card_4_click)
        player_frame_card_5_label.bind("<Button-1>", player_frame_card_5_click)
        
    elif enable_or_disable.upper() == 'ENABLE' and num_cards_per_player == 12:

        # Bind frames to function which handles player clicks:
        player_frame_card_0.bind("<Button-1>", player_frame_card_0_click)
        player_frame_card_1.bind("<Button-1>", player_frame_card_1_click)
        player_frame_card_2.bind("<Button-1>", player_frame_card_2_click)
        player_frame_card_3.bind("<Button-1>", player_frame_card_3_click)
        player_frame_card_4.bind("<Button-1>", player_frame_card_4_click)
        player_frame_card_5.bind("<Button-1>", player_frame_card_5_click)

        player_frame_card_6.bind("<Button-1>", player_frame_card_6_click)
        player_frame_card_7.bind("<Button-1>", player_frame_card_7_click)
        player_frame_card_8.bind("<Button-1>", player_frame_card_8_click)
        player_frame_card_9.bind("<Button-1>", player_frame_card_9_click)
        player_frame_card_10.bind("<Button-1>", player_frame_card_10_click)
        player_frame_card_11.bind("<Button-1>", player_frame_card_11_click)
        
        # Bind labels to function which handles player clicks:
        player_frame_card_0_label.bind("<Button-1>", player_frame_card_0_click)
        player_frame_card_1_label.bind("<Button-1>", player_frame_card_1_click)
        player_frame_card_2_label.bind("<Button-1>", player_frame_card_2_click)
        player_frame_card_3_label.bind("<Button-1>", player_frame_card_3_click)
        player_frame_card_4_label.bind("<Button-1>", player_frame_card_4_click)
        player_frame_card_5_label.bind("<Button-1>", player_frame_card_5_click)

        player_frame_card_6_label.bind("<Button-1>", player_frame_card_6_click)
        player_frame_card_7_label.bind("<Button-1>", player_frame_card_7_click)
        player_frame_card_8_label.bind("<Button-1>", player_frame_card_8_click)
        player_frame_card_9_label.bind("<Button-1>", player_frame_card_9_click)
        player_frame_card_10_label.bind("<Button-1>", player_frame_card_10_click)
        player_frame_card_11_label.bind("<Button-1>", player_frame_card_11_click)
    
    elif enable_or_disable.upper() == 'DISABLE':

        player_frame_card_0.unbind("<Button-1>")
        player_frame_card_1.unbind("<Button-1>")
        player_frame_card_2.unbind("<Button-1>")
        player_frame_card_3.unbind("<Button-1>")
        player_frame_card_4.unbind("<Button-1>")
        player_frame_card_5.unbind("<Button-1>")

        player_frame_card_6.unbind("<Button-1>")
        player_frame_card_7.unbind("<Button-1>")
        player_frame_card_8.unbind("<Button-1>")
        player_frame_card_9.unbind("<Button-1>")
        player_frame_card_10.unbind("<Button-1>")
        player_frame_card_11.unbind("<Button-1>")

        player_frame_card_0_label.unbind("<Button-1>")
        player_frame_card_1_label.unbind("<Button-1>")
        player_frame_card_2_label.unbind("<Button-1>")
        player_frame_card_3_label.unbind("<Button-1>")
        player_frame_card_4_label.unbind("<Button-1>")
        player_frame_card_5_label.unbind("<Button-1>")
        
        player_frame_card_6_label.unbind("<Button-1>")
        player_frame_card_7_label.unbind("<Button-1>")
        player_frame_card_8_label.unbind("<Button-1>")
        player_frame_card_9_label.unbind("<Button-1>")
        player_frame_card_10_label.unbind("<Button-1>")
        player_frame_card_11_label.unbind("<Button-1>")

###########################################################################################

def play_turn (player_or_computer):

    print (f"Play turn for {player_or_computer}...")

    if player_or_computer.upper() == 'PLAYER1':

        # If Player 1 turn to play, enable Player 1 ability to click cards. Then wait for Player 1 to click a card to play:
        print ("Enabling Player 1")
        enable_or_disable_player_1 ('ENABLE')

    elif player_or_computer.upper() == 'COMPUTER':
        
        # If Computer's turn to play, disable Player 1's ability to click cards:
        print ("Disabling Player 1, so computer can play...")
        enable_or_disable_player_1 ('DISABLE')

        # Now is the computer's turn to play a card, so move the card from the computer hand to the board:
        #board_hand[1] = computer_hand[0]
        board_hand[1] = computer_chooses_card()

        #print ("dealer plays card - card value...")
        #print(board_hand[1].card_value)

        #print ("dealer plays card - board position...")
        #print(board_hand[1].board_location)
    
        # Generate image to place on the board:
        my_image = resize_card_image (board_hand[1].card_name)
        round_frame_card_1_label.configure(image=my_image)
        round_frame_card_1_label.image = my_image

        # If this is the 1st card played this round, turn on that flag. This is important because the first card played determines the suit that must be played by the other player:
        if board_hand[0] is None:
            board_hand[1].played_first_this_round = True
        else:
            board_hand[1].played_first_this_round = False 

        # Get highest Trump card played from history of all cards played so far:
        my_highest_Trump_card_played = get_highest_Trump_card_played()

        # Is this card higher than the highest Trump card played so far?
        if board_hand[1].card_suit == trump_card[0].card_suit and my_highest_Trump_card_played is None:

            # No Trump card has been played yet, so set this to be the highest Trump card so far:
            board_hand[1].highest_Trump_card_played = 1
            board_hand[1].highest_Trump_card_played_by = 'COMPUTER'

        elif board_hand[1].card_suit == trump_card[0].card_suit and my_highest_Trump_card_played is not None \
            and board_hand[1].card_value > my_highest_Trump_card_played.card_value:

            # Clear the highest Trump card flag from history:
            clear_highest_Trump_card_played_flag()

            # Set this to be the "new" highest Trump card:
            board_hand[1].highest_Trump_card_played = 1
            board_hand[1].highest_Trump_card_played_by = 'COMPUTER'

        # Get lowest Trump card played from history of all cards played so far:
        my_lowest_Trump_card_played = get_lowest_Trump_card_played()

        # Is this the lowest Trump card played this round?
        if board_hand[1].card_suit == trump_card[0].card_suit and my_lowest_Trump_card_played is None:

            # No Trump card has been played yet, so set this to be the lowest Trump card so far:
            board_hand[1].lowest_Trump_card_played = 1
            board_hand[1].lowest_Trump_card_played_by = 'COMPUTER'      

        elif board_hand[1].card_suit == trump_card[0].card_suit and my_lowest_Trump_card_played is not None \
            and board_hand[1].card_value < my_lowest_Trump_card_played.card_value:

            # Clear the lowest Trump card flag from history:   
            clear_lowest_Trump_card_played_flag()

            # Set this to be the "new" lowest Trump card:
            board_hand[1].lowest_Trump_card_played = 1
            board_hand[1].lowest_Trump_card_played_by = 'COMPUTER'
       
        # Add computer's card to the list of cards that have been used:
        used_deck_of_cards.append (board_hand[1])

        print (f"Board hand, Board location... {board_hand[1].board_location}")

        # Replace the dealer card with NULL. Then replace the card from with a blank card:
        if board_hand[1].board_location == "D0":
            computer_hand[0] = None
            my_image = resize_card_image("blank_card")
            dealer_frame_card_0_label.configure(image=my_image)
            dealer_frame_card_0_label.image = my_image 

            print ("Replacing computer hand 0")

        elif board_hand[1].board_location == "D1":
            computer_hand[1] = None
            my_image = resize_card_image("blank_card")
            dealer_frame_card_1_label.configure(image=my_image)
            dealer_frame_card_1_label.image = my_image 

            print ("Replacing computer hand 1")

        elif board_hand[1].board_location == "D2":
            computer_hand[2] = None
            my_image = resize_card_image("blank_card")
            dealer_frame_card_2_label.configure(image=my_image)
            dealer_frame_card_2_label.image = my_image 

            print ("Replacing computer hand 2")

        elif board_hand[1].board_location == "D3":
            computer_hand[3] = None
            my_image = resize_card_image("blank_card")
            dealer_frame_card_3_label.configure(image=my_image)
            dealer_frame_card_3_label.image = my_image 

            print ("Replacing computer hand 3")

        elif board_hand[1].board_location == "D4":
            computer_hand[4] = None
            my_image = resize_card_image("blank_card")
            dealer_frame_card_4_label.configure(image=my_image)
            dealer_frame_card_4_label.image = my_image 

            print ("Replacing computer hand 4")

        elif board_hand[1].board_location == "D5":
            computer_hand[5] = None
            my_image = resize_card_image("blank_card")
            dealer_frame_card_5_label.configure(image=my_image)
            dealer_frame_card_5_label.image = my_image 

            print ("Replacing computer hand 5")

        elif board_hand[1].board_location == "D6":
            computer_hand[6] = None
            my_image = resize_card_image("blank_card")
            dealer_frame_card_6_label.configure(image=my_image)
            dealer_frame_card_6_label.image = my_image

            print ("Replacing computer hand 6")

        elif board_hand[1].board_location == "D7":
            computer_hand[7] = None
            my_image = resize_card_image("blank_card")
            dealer_frame_card_7_label.configure(image=my_image)
            dealer_frame_card_7_label.image = my_image   

            print ("Replacing computer hand 7")                     

        elif board_hand[1].board_location == "D8":
            computer_hand[8] = None
            my_image = resize_card_image("blank_card")
            dealer_frame_card_8_label.configure(image=my_image)
            dealer_frame_card_8_label.image = my_image 

        elif board_hand[1].board_location == "D9":
            computer_hand[9] = None
            my_image = resize_card_image("blank_card")
            dealer_frame_card_9_label.configure(image=my_image)
            dealer_frame_card_9_label.image = my_image   

        elif board_hand[1].board_location == "D10":
            computer_hand[10] = None
            my_image = resize_card_image("blank_card")
            dealer_frame_card_10_label.configure(image=my_image)
            dealer_frame_card_10_label.image = my_image 

        elif board_hand[1].board_location == "D11":
            computer_hand[11] = None
            my_image = resize_card_image("blank_card")
            dealer_frame_card_11_label.configure(image=my_image)
            dealer_frame_card_11_label.image = my_image   

            print ("Replacing computer hand 11")

###########################################################################################

def show_board_hand():

    print ("\n Board hand....")

    if board_hand[0] is not None:
        print (board_hand[0].card_name)
    if board_hand[1] is not None:
        print (board_hand[1].card_name)        

###########################################################################################

def show_board_hand():

    print ("\n Board hand....")

    if board_hand[0] is not None:
        print (board_hand[0].card_name)
    if board_hand[1] is not None:
        print (board_hand[1].card_name)
    
###########################################################################################

def show_all_hands():

    print ("\n Displaying Player 1 hand....")

    for counter in range (0,num_cards_per_player):

        if player_1_hand [counter] is None:
            print (f"player_1_hand [{counter}] is None")
        else:
            print (f"player_1_hand [{counter}] is {player_1_hand [counter].card_name}")

###########################################################################################

def player_frame_card_0_click (event):

    print("Frame 0 was clicked")

    show_board_hand()

    global current_round_high_card_name
    global current_round_low_card_value
    global current_round_low_card_name

    # Player clicked the card to play, so move the card from the player hand to the board:
    board_hand[0] = player_1_hand[0]

    # Generate image to place on the board:
    my_image = resize_card_image(board_hand[0].card_name)
    round_frame_card_0_label.configure(image=my_image)
    round_frame_card_0_label.image = my_image 

    # If this is the 1st card played this round, turn on that flag. This is important because the first card played determines the suit that must be played by the other player:
    if board_hand[1] is None:
        board_hand[0].played_first_this_round = True
    else:
        board_hand[0].played_first_this_round = False 

    # Get highest Trump card played from history of all cards played:
    my_highest_Trump_card_played = get_highest_Trump_card_played()

    # Is this the highest Trump card played this round?
    if board_hand[0].card_suit == trump_card[0].card_suit and my_highest_Trump_card_played is None:

        # Set this to be the "new" highest Trump card:
        board_hand[0].highest_Trump_card_played = 1
        board_hand[0].highest_Trump_card_played_by = 'PLAYER1'

    elif board_hand[0].card_suit == trump_card[0].card_suit and my_highest_Trump_card_played is not None \
        and board_hand[0].card_value > my_highest_Trump_card_played.card_value:

        # Clear the highest Trump card flag from history:
        clear_highest_Trump_card_played_flag()

        # Set this to be the "new" highest Trump card:
        board_hand[0].highest_Trump_card_played = 1
        board_hand[0].highest_Trump_card_played_by = 'PLAYER1'

    # Get lowest Trump card played from history of all cards played:
    my_lowest_Trump_card_played = get_lowest_Trump_card_played()

    # Is this the lowest Trump card played this round?
    if board_hand[0].card_suit == trump_card[0].card_suit and my_lowest_Trump_card_played is None:
        
        # Set this to be the "new" lowest Trump card:
        board_hand[0].lowest_Trump_card_played = 1
        board_hand[0].lowest_Trump_card_played_by = 'PLAYER1'

    elif board_hand[0].card_suit == trump_card[0].card_suit and my_lowest_Trump_card_played is not None \
        and board_hand[0].card_value < my_lowest_Trump_card_played.card_value:

        # Clear the lowest Trump card flag from history:   
        clear_lowest_Trump_card_played_flag()

        # Set this to be the "new" lowest Trump card:
        board_hand[0].lowest_Trump_card_played = 1
        board_hand[0].lowest_Trump_card_played_by = 'PLAYER1'

    # Add player card to the list of cards that have been used:
    used_deck_of_cards.append (board_hand[0])

    # Replace the player card with NULL:
    player_1_hand[0] = None

    # Generate image of a blank card and place it in player's hand:
    my_image = resize_card_image("blank_card")
    player_frame_card_0_label.configure(image=my_image)
    player_frame_card_0_label.image = my_image 

    show_board_hand()

    # Determine if it is the computer's turn to play a card: 
    if not is_this_hand_over():
        
        # It is the computer's turn to play:
        play_turn ('COMPUTER')

    if is_this_hand_over():
    
        # Determine who won this hand:
        if determine_winner_of_this_hand() == 'COMPUTER':

            calculate_points_this_round(determine_winner_of_this_hand())

            # Update the round summary with the results:
            refresh_round_summary()

            # Now is the computer's turn to play a card, so move the card from the computer frame to the board:
            messagebox.showinfo("", "Computer won this hand!")
            
            # It is the computer's turn to play:
            if is_this_round_over():

                refresh_game_summary()

            elif not is_this_round_over():

                # Clear the board for the next round of play:
                clear_board_for_next_round()

                # Computer won, so computer plays a turn:
                play_turn ('COMPUTER') 

                # Then Player 1 plays a turn:
                play_turn ('PLAYER1') 

        elif determine_winner_of_this_hand() == 'PLAYER1':

            calculate_points_this_round(determine_winner_of_this_hand())

            # Update the round summary with the results:
            refresh_round_summary()

            # Now is the computer's turn to play a card, so move the card from the computer frame to the board:
            messagebox.showinfo("!", "You won this hand! Play again.")

            if is_this_round_over():
                
                refresh_game_summary()

            elif not is_this_round_over ():
 
                # Clear the board for the next round of play:
                clear_board_for_next_round()
                
                play_turn ('PLAYER1') 

    print ("Exitings player_frame_card_0_click")

###########################################################################################

def player_frame_card_1_click (event):

    print("Frame 1 was clicked")

    show_board_hand()

    global current_round_high_card_name
    global current_round_low_card_value
    global current_round_low_card_name  

    # Player clicked the card to play, so move the card from the player hand to the board:
    board_hand[0] = player_1_hand[1]

    # Generate image to place on the board:
    my_image = resize_card_image(board_hand[0].card_name)
    round_frame_card_0_label.configure(image=my_image)
    round_frame_card_0_label.image = my_image

    # If this is the 1st card played this round, turn on that flag. This is important because the first card played determines the suit that must be played by the other player:
    if board_hand[1] is None:
        board_hand[0].played_first_this_round = True
    else:
        board_hand[0].played_first_this_round = False 

    # Get highest Trump card played from history of all cards played:
    my_highest_Trump_card_played = get_highest_Trump_card_played()

    # Is this the highest Trump card played this round?
    if board_hand[0].card_suit == trump_card[0].card_suit and my_highest_Trump_card_played is None:

        # Set this to be the "new" highest Trump card:
        board_hand[0].highest_Trump_card_played = 1
        board_hand[0].highest_Trump_card_played_by = 'PLAYER1'

    elif board_hand[0].card_suit == trump_card[0].card_suit and my_highest_Trump_card_played is not None \
        and board_hand[0].card_value > my_highest_Trump_card_played.card_value:

        # Clear the highest Trump card flag from history:
        clear_highest_Trump_card_played_flag()

        # Set this to be the "new" highest Trump card:
        board_hand[0].highest_Trump_card_played = 1
        board_hand[0].highest_Trump_card_played_by = 'PLAYER1'

    # Get lowest Trump card played from history of all cards played:
    my_lowest_Trump_card_played = get_lowest_Trump_card_played()

    # Is this the lowest Trump card played this round?
    #if board_hand[0].card_suit == trump_card[0].card_suit and my_lowest_Trump_card_played is not None and board_hand[0].card_value < my_lowest_Trump_card_played.card_value:
    if board_hand[0].card_suit == trump_card[0].card_suit and my_lowest_Trump_card_played is None:
        
        # Set this to be the "new" lowest Trump card:
        board_hand[0].lowest_Trump_card_played = 1
        board_hand[0].lowest_Trump_card_played_by = 'PLAYER1'

    elif board_hand[0].card_suit == trump_card[0].card_suit and my_lowest_Trump_card_played is not None and board_hand[0].card_value < my_lowest_Trump_card_played.card_value:

        # Clear the lowest Trump card flag from history:   
        clear_lowest_Trump_card_played_flag()

        # Set this to be the "new" lowest Trump card:
        board_hand[0].lowest_Trump_card_played = 1
        board_hand[0].lowest_Trump_card_played_by = 'PLAYER1'

    # Add player card to the list of cards that have been used:
    used_deck_of_cards.append (board_hand[0])
    
    # Replace the player card with NULL:
    player_1_hand[1] = None

    # Generate image of a blank card and place it in player's hand:
    my_image = resize_card_image("blank_card")
    player_frame_card_1_label.configure(image=my_image)
    player_frame_card_1_label.image = my_image 

    show_board_hand()

    # Determine if it is the computer's turn to play a card: 
    if not is_this_hand_over():
        
        # It is the computer's turn to play:
        play_turn ('COMPUTER')

    if is_this_hand_over():
    
        # Determine who won this hand:
        if determine_winner_of_this_hand() == 'COMPUTER':

            calculate_points_this_round(determine_winner_of_this_hand())

            # Update the round summary with the results:
            refresh_round_summary()

            # Now is the computer's turn to play a card, so move the card from the computer frame to the board:
            messagebox.showinfo("", "Computer won this hand!")
            
            # It is the computer's turn to play:
            if is_this_round_over():

                refresh_game_summary()

            elif not is_this_round_over():

                # Clear the board for the next round of play:
                clear_board_for_next_round()

                # Computer won, so computer plays a turn:
                play_turn ('COMPUTER') 

                # Then Player 1 plays a turn:
                play_turn ('PLAYER1') 

        elif determine_winner_of_this_hand() == 'PLAYER1':

            calculate_points_this_round(determine_winner_of_this_hand())

            # Update the round summary with the results:
            refresh_round_summary()

            # Now is the computer's turn to play a card, so move the card from the computer frame to the board:
            messagebox.showinfo("!", "You won this hand!")

            if is_this_round_over():
                
                refresh_game_summary()

            elif not is_this_round_over ():
 
                # Clear the board for the next round of play:
                clear_board_for_next_round()
                
                play_turn ('PLAYER1') 

    print ("Exitings player_frame_card_1_click")
    
###########################################################################################

def player_frame_card_2_click (event):

    print("Frame 2 was clicked")

    show_board_hand()

    #global current_round_high_card_value
    global current_round_high_card_name
    global current_round_low_card_value
    global current_round_low_card_name 

    # Player clicked the card to play, so move the card from the player hand to the board:
    board_hand[0] = player_1_hand[2]

    # Generate image to place on the board:
    my_image = resize_card_image(board_hand[0].card_name)
    round_frame_card_0_label.configure(image=my_image)
    round_frame_card_0_label.image = my_image

    # If this is the 1st card played this round, turn on that flag. This is important because the first card played determines the suit that must be played by the other player:
    if board_hand[1] is None:
        board_hand[0].played_first_this_round = True
    else:
        board_hand[0].played_first_this_round = False 

    # Get highest Trump card played from history of all cards played:
    my_highest_Trump_card_played = get_highest_Trump_card_played()

    # Is this the highest Trump card played this round?
    if board_hand[0].card_suit == trump_card[0].card_suit and my_highest_Trump_card_played is None:

        # Set this to be the "new" highest Trump card:
        board_hand[0].highest_Trump_card_played = 1
        board_hand[0].highest_Trump_card_played_by = 'PLAYER1'

    elif board_hand[0].card_suit == trump_card[0].card_suit and my_highest_Trump_card_played is not None and board_hand[0].card_value > my_highest_Trump_card_played.card_value:

        # Clear the highest Trump card flag from history:
        clear_highest_Trump_card_played_flag()

        # Set this to be the "new" highest Trump card:
        board_hand[0].highest_Trump_card_played = 1
        board_hand[0].highest_Trump_card_played_by = 'PLAYER1'

    # Get lowest Trump card played from history of all cards played:
    my_lowest_Trump_card_played = get_lowest_Trump_card_played()

    # Is this the lowest Trump card played this round?
    if board_hand[0].card_suit == trump_card[0].card_suit and my_lowest_Trump_card_played is None:
        
        # Set this to be the "new" lowest Trump card:
        board_hand[0].lowest_Trump_card_played = 1
        board_hand[0].lowest_Trump_card_played_by = 'PLAYER1'

    elif board_hand[0].card_suit == trump_card[0].card_suit and my_lowest_Trump_card_played is not None and board_hand[0].card_value < my_lowest_Trump_card_played.card_value:

        # Clear the lowest Trump card flag from history:   
        clear_lowest_Trump_card_played_flag()

        # Set this to be the "new" lowest Trump card:
        board_hand[0].lowest_Trump_card_played = 1
        board_hand[0].lowest_Trump_card_played_by = 'PLAYER1'

    # Add player card to the list of cards that have been used:
    used_deck_of_cards.append (board_hand[0])
    
    # Replace the player card with NULL:
    player_1_hand[2] = None

    # Generate image of a blank card and place it in player's hand:
    my_image = resize_card_image("blank_card")
    player_frame_card_2_label.configure(image=my_image)
    player_frame_card_2_label.image = my_image 

    show_board_hand()

    # Determine if it is the computer's turn to play a card: 
    if not is_this_hand_over():
        
        # It is the computer's turn to play:
        play_turn ('COMPUTER')

    if is_this_hand_over():
    
        # Determine who won this hand:
        if determine_winner_of_this_hand() == 'COMPUTER':

            calculate_points_this_round(determine_winner_of_this_hand())

            # Update the round summary with the results:
            refresh_round_summary()

            # Now is the computer's turn to play a card, so move the card from the computer frame to the board:
            messagebox.showinfo("", "Computer won this hand!")
            
            # It is the computer's turn to play:
            if is_this_round_over():

                refresh_game_summary()

            elif not is_this_round_over():

                # Clear the board for the next round of play:
                clear_board_for_next_round()

                # Computer won, so computer plays a turn:
                play_turn ('COMPUTER') 

                # Then Player 1 plays a turn:
                play_turn ('PLAYER1') 

        elif determine_winner_of_this_hand() == 'PLAYER1':

            calculate_points_this_round(determine_winner_of_this_hand())

            # Update the round summary with the results:
            refresh_round_summary()

            # Now is the computer's turn to play a card, so move the card from the computer frame to the board:
            messagebox.showinfo("!", "You won this hand!")

            if is_this_round_over():
                
                refresh_game_summary()

            elif not is_this_round_over ():
 
                # Clear the board for the next round of play:
                clear_board_for_next_round()
                
                play_turn ('PLAYER1') 

    print ("Exitings player_frame_card_2_click")

###########################################################################################

def player_frame_card_3_click (event):
    
    print("Frame was 3 clicked")

    show_board_hand()

    #global current_round_high_card_value
    global current_round_high_card_name
    global current_round_low_card_value
    global current_round_low_card_name 

    # Player clicked the card to play, so move the card from the player hand to the board:
    board_hand[0] = player_1_hand[3]

    # Generate image to place on the board:
    my_image = resize_card_image(board_hand[0].card_name)
    round_frame_card_0_label.configure(image=my_image)
    round_frame_card_0_label.image = my_image

    # If this is the 1st card played this round, turn on that flag. This is important because the first card played determines the suit that must be played by the other player:
    if board_hand[1] is None:
        board_hand[0].played_first_this_round = True
    else:
        board_hand[0].played_first_this_round = False 

    # Get highest Trump card played from history of all cards played:
    my_highest_Trump_card_played = get_highest_Trump_card_played()

    # Is this the highest Trump card played this round?
    if board_hand[0].card_suit == trump_card[0].card_suit and my_highest_Trump_card_played is None:

        # Set this to be the "new" highest Trump card:
        board_hand[0].highest_Trump_card_played = 1
        board_hand[0].highest_Trump_card_played_by = 'PLAYER1'

    elif board_hand[0].card_suit == trump_card[0].card_suit and my_highest_Trump_card_played is not None and board_hand[0].card_value > my_highest_Trump_card_played.card_value:

        # Clear the highest Trump card flag from history:
        clear_highest_Trump_card_played_flag()

        # Set this to be the "new" highest Trump card:
        board_hand[0].highest_Trump_card_played = 1
        board_hand[0].highest_Trump_card_played_by = 'PLAYER1'

    # Get lowest Trump card played from history of all cards played:
    my_lowest_Trump_card_played = get_lowest_Trump_card_played()

    # Is this the lowest Trump card played this round?
    if board_hand[0].card_suit == trump_card[0].card_suit and my_lowest_Trump_card_played is None:
        
        # Set this to be the "new" lowest Trump card:
        board_hand[0].lowest_Trump_card_played = 1
        board_hand[0].lowest_Trump_card_played_by = 'PLAYER1'

    elif board_hand[0].card_suit == trump_card[0].card_suit and my_lowest_Trump_card_played is not None and board_hand[0].card_value < my_lowest_Trump_card_played.card_value:

        # Clear the lowest Trump card flag from history:   
        clear_lowest_Trump_card_played_flag()

        # Set this to be the "new" lowest Trump card:
        board_hand[0].lowest_Trump_card_played = 1
        board_hand[0].lowest_Trump_card_played_by = 'PLAYER1'

    # Add player card to the list of cards that have been used:
    used_deck_of_cards.append (board_hand[0])
    
    # Replace the player card with NULL:
    player_1_hand[3] = None

    # Generate image of a blank card and place it in player's hand:
    my_image = resize_card_image("blank_card")
    player_frame_card_3_label.configure(image=my_image)
    player_frame_card_3_label.image = my_image 

    show_board_hand()

    # Determine if it is the computer's turn to play a card: 
    if not is_this_hand_over():
        
        # It is the computer's turn to play:
        play_turn ('COMPUTER')

    if is_this_hand_over():
    
        # Determine who won this hand:
        if determine_winner_of_this_hand() == 'COMPUTER':

            calculate_points_this_round(determine_winner_of_this_hand())

            # Update the round summary with the results:
            refresh_round_summary()

            # Now is the computer's turn to play a card, so move the card from the computer frame to the board:
            messagebox.showinfo("", "Computer won this hand!")
            
            # It is the computer's turn to play:
            if is_this_round_over():

                refresh_game_summary()

            elif not is_this_round_over():

                # Clear the board for the next round of play:
                clear_board_for_next_round()

                # Computer won, so computer plays a turn:
                play_turn ('COMPUTER') 

                # Then Player 1 plays a turn:
                play_turn ('PLAYER1') 

        elif determine_winner_of_this_hand() == 'PLAYER1':

            calculate_points_this_round(determine_winner_of_this_hand())

            # Update the round summary with the results:
            refresh_round_summary()

            # Now is the computer's turn to play a card, so move the card from the computer frame to the board:
            messagebox.showinfo("!", "You won this hand!")

            if is_this_round_over():
                
                refresh_game_summary()

            elif not is_this_round_over ():
 
                # Clear the board for the next round of play:
                clear_board_for_next_round()
                
                play_turn ('PLAYER1') 

    print ("Exitings player_frame_card_3_click")

###########################################################################################

def player_frame_card_4_click (event):

    print("Frame was 4 clicked")

    show_board_hand()

    #global current_round_high_card_value
    global current_round_high_card_name
    global current_round_low_card_value
    global current_round_low_card_name 

    # Player clicked the card to play, so move the card from the player hand to the board:
    board_hand[0] = player_1_hand[4]

    # Generate image to place on the board:
    my_image = resize_card_image(board_hand[0].card_name)
    round_frame_card_0_label.configure(image=my_image)
    round_frame_card_0_label.image = my_image

    # If this is the 1st card played this round, turn on that flag. This is important because the first card played determines the suit that must be played by the other player:
    if board_hand[1] is None:
        board_hand[0].played_first_this_round = True
    else:
        board_hand[0].played_first_this_round = False 

    # Get highest Trump card played from history of all cards played:
    my_highest_Trump_card_played = get_highest_Trump_card_played()

    # Is this the highest Trump card played this round?
    if board_hand[0].card_suit == trump_card[0].card_suit and my_highest_Trump_card_played is None:

        # Set this to be the "new" highest Trump card:
        board_hand[0].highest_Trump_card_played = 1
        board_hand[0].highest_Trump_card_played_by = 'PLAYER1'

    elif board_hand[0].card_suit == trump_card[0].card_suit and my_highest_Trump_card_played is not None and board_hand[0].card_value > my_highest_Trump_card_played.card_value:

        # Clear the highest Trump card flag from history:
        clear_highest_Trump_card_played_flag()

        # Set this to be the "new" highest Trump card:
        board_hand[0].highest_Trump_card_played = 1
        board_hand[0].highest_Trump_card_played_by = 'PLAYER1'

    # Get lowest Trump card played from history of all cards played:
    my_lowest_Trump_card_played = get_lowest_Trump_card_played()

    # Is this the lowest Trump card played this round?
    if board_hand[0].card_suit == trump_card[0].card_suit and my_lowest_Trump_card_played is None:
        
        # Set this to be the "new" lowest Trump card:
        board_hand[0].lowest_Trump_card_played = 1
        board_hand[0].lowest_Trump_card_played_by = 'PLAYER1'

    elif board_hand[0].card_suit == trump_card[0].card_suit and my_lowest_Trump_card_played is not None and board_hand[0].card_value < my_lowest_Trump_card_played.card_value:

        # Clear the lowest Trump card flag from history:   
        clear_lowest_Trump_card_played_flag()

        # Set this to be the "new" lowest Trump card:
        board_hand[0].lowest_Trump_card_played = 1
        board_hand[0].lowest_Trump_card_played_by = 'PLAYER1'

    # Add player card to the list of cards that have been used:
    used_deck_of_cards.append (board_hand[0])
    
    # Replace the player card with NULL:
    player_1_hand[4] = None

    # Generate image of a blank card and place it in player's hand:
    my_image = resize_card_image("blank_card")
    player_frame_card_4_label.configure(image=my_image)
    player_frame_card_4_label.image = my_image 

    show_board_hand()

    # Determine if it is the computer's turn to play a card: 
    if not is_this_hand_over():
        
        # It is the computer's turn to play:
        play_turn ('COMPUTER')

    if is_this_hand_over():
    
        # Determine who won this hand:
        if determine_winner_of_this_hand() == 'COMPUTER':

            calculate_points_this_round(determine_winner_of_this_hand())

            # Update the round summary with the results:
            refresh_round_summary()

            # Now is the computer's turn to play a card, so move the card from the computer frame to the board:
            messagebox.showinfo("", "Computer won this hand!")
            
            # It is the computer's turn to play:
            if is_this_round_over():

                refresh_game_summary()

            elif not is_this_round_over():

                # Clear the board for the next round of play:
                clear_board_for_next_round()

                # Computer won, so computer plays a turn:
                play_turn ('COMPUTER') 

                # Then Player 1 plays a turn:
                play_turn ('PLAYER1') 

        elif determine_winner_of_this_hand() == 'PLAYER1':

            calculate_points_this_round(determine_winner_of_this_hand())

            # Update the round summary with the results:
            refresh_round_summary()

            # Now is the computer's turn to play a card, so move the card from the computer frame to the board:
            messagebox.showinfo("!", "You won this hand!")

            if is_this_round_over():
                
                refresh_game_summary()

            elif not is_this_round_over ():
 
                # Clear the board for the next round of play:
                clear_board_for_next_round()
                
                play_turn ('PLAYER1') 

    print ("Exitings player_frame_card_4_click")

###########################################################################################

def player_frame_card_5_click (event):

    print("Frame 5 was clicked")

    show_board_hand()

    #global current_round_high_card_value
    global current_round_high_card_name
    global current_round_low_card_value
    global current_round_low_card_name

    # Player clicked the card to play, so move the card from the player hand to the board:
    board_hand[0] = player_1_hand[5]

    # Generate image to place on the board:
    my_image = resize_card_image(board_hand[0].card_name)
    round_frame_card_0_label.configure(image=my_image)
    round_frame_card_0_label.image = my_image

    # If this is the 1st card played this round, turn on that flag. This is important because the first card played determines the suit that must be played by the other player:
    if board_hand[1] is None:
        board_hand[0].played_first_this_round = True
    else:
        board_hand[0].played_first_this_round = False 

    # Get highest Trump card played from history of all cards played:
    my_highest_Trump_card_played = get_highest_Trump_card_played()

    # Is this the highest Trump card played this round?
    if board_hand[0].card_suit == trump_card[0].card_suit and my_highest_Trump_card_played is None:

        # Set this to be the "new" highest Trump card:
        board_hand[0].highest_Trump_card_played = 1
        board_hand[0].highest_Trump_card_played_by = 'PLAYER1'

    elif board_hand[0].card_suit == trump_card[0].card_suit and my_highest_Trump_card_played is not None and board_hand[0].card_value > my_highest_Trump_card_played.card_value:

        # Clear the highest Trump card flag from history:
        clear_highest_Trump_card_played_flag()

        # Set this to be the "new" highest Trump card:
        board_hand[0].highest_Trump_card_played = 1
        board_hand[0].highest_Trump_card_played_by = 'PLAYER1'

    # Get lowest Trump card played from history of all cards played:
    my_lowest_Trump_card_played = get_lowest_Trump_card_played()

    # Is this the lowest Trump card played this round?
    if board_hand[0].card_suit == trump_card[0].card_suit and my_lowest_Trump_card_played is None:
        
        # Set this to be the "new" lowest Trump card:
        board_hand[0].lowest_Trump_card_played = 1
        board_hand[0].lowest_Trump_card_played_by = 'PLAYER1'

    elif board_hand[0].card_suit == trump_card[0].card_suit and my_lowest_Trump_card_played is not None and board_hand[0].card_value < my_lowest_Trump_card_played.card_value:

        # Clear the lowest Trump card flag from history:   
        clear_lowest_Trump_card_played_flag()

        # Set this to be the "new" lowest Trump card:
        board_hand[0].lowest_Trump_card_played = 1
        board_hand[0].lowest_Trump_card_played_by = 'PLAYER1'

    # Add player card to the list of cards that have been used:
    used_deck_of_cards.append (board_hand[0])
    
    # Replace the player card with NULL:
    player_1_hand[5] = None

    # Generate image of a blank card and place it in player's hand:
    my_image = resize_card_image("blank_card")
    player_frame_card_5_label.configure(image=my_image)
    player_frame_card_5_label.image = my_image 

    show_board_hand()

    # Determine if it is the computer's turn to play a card: 
    if not is_this_hand_over():
        
        # It is the computer's turn to play:
        play_turn ('COMPUTER')

    if is_this_hand_over():
    
        # Determine who won this hand:
        if determine_winner_of_this_hand() == 'COMPUTER':

            calculate_points_this_round(determine_winner_of_this_hand())

            # Update the round summary with the results:
            refresh_round_summary()

            # Now is the computer's turn to play a card, so move the card from the computer frame to the board:
            messagebox.showinfo("", "Computer won this hand!")
            
            # It is the computer's turn to play:
            if is_this_round_over():

                refresh_game_summary()

            elif not is_this_round_over():

                # Clear the board for the next round of play:
                clear_board_for_next_round()

                # Computer won, so computer plays a turn:
                play_turn ('COMPUTER') 

                # Then Player 1 plays a turn:
                play_turn ('PLAYER1') 

        elif determine_winner_of_this_hand() == 'PLAYER1':

            calculate_points_this_round(determine_winner_of_this_hand())

            # Update the round summary with the results:
            refresh_round_summary()

            # Now is the computer's turn to play a card, so move the card from the computer frame to the board:
            messagebox.showinfo("!", "You won this hand!")

            if is_this_round_over():
                
                refresh_game_summary()

            elif not is_this_round_over ():
 
                # Clear the board for the next round of play:
                clear_board_for_next_round()
                
                play_turn ('PLAYER1') 

    print ("Exitings player_frame_card_5_click")
  
#####################################################################################################################################################

def player_frame_card_6_click (event):

    print("Player card 6 was clicked")

    show_board_hand()

    #global current_round_high_card_value
    global current_round_high_card_name
    global current_round_low_card_value
    global current_round_low_card_name

    # Player clicked the card to play, so move the card from the player hand to the board:
    board_hand[0] = player_1_hand[6]

    # Generate image to place on the board:
    my_image = resize_card_image(board_hand[0].card_name)
    round_frame_card_0_label.configure(image=my_image)
    round_frame_card_0_label.image = my_image  

    # If this is the 1st card played this round, turn on that flag. This is important because the first card played determines the suit that must be played by the other player:
    if board_hand[1] is None:
        board_hand[0].played_first_this_round = True
    else:
        board_hand[0].played_first_this_round = False 

    # Get highest Trump card played from history of all cards played:
    my_highest_Trump_card_played = get_highest_Trump_card_played()

    # Is this the highest Trump card played this round?
    if board_hand[0].card_suit == trump_card[0].card_suit and my_highest_Trump_card_played is None:

        # Set this to be the "new" highest Trump card:
        board_hand[0].highest_Trump_card_played = 1
        board_hand[0].highest_Trump_card_played_by = 'PLAYER1'

    elif board_hand[0].card_suit == trump_card[0].card_suit and my_highest_Trump_card_played is not None and board_hand[0].card_value > my_highest_Trump_card_played.card_value:

        # Clear the highest Trump card flag from history:
        clear_highest_Trump_card_played_flag()

        # Set this to be the "new" highest Trump card:
        board_hand[0].highest_Trump_card_played = 1
        board_hand[0].highest_Trump_card_played_by = 'PLAYER1'

    # Get lowest Trump card played from history of all cards played:
    my_lowest_Trump_card_played = get_lowest_Trump_card_played()

    # Is this the lowest Trump card played this round?
    if board_hand[0].card_suit == trump_card[0].card_suit and my_lowest_Trump_card_played is None:
        
        # Set this to be the "new" lowest Trump card:
        board_hand[0].lowest_Trump_card_played = 1
        board_hand[0].lowest_Trump_card_played_by = 'PLAYER1'

    elif board_hand[0].card_suit == trump_card[0].card_suit and my_lowest_Trump_card_played is not None and board_hand[0].card_value < my_lowest_Trump_card_played.card_value:

        # Clear the lowest Trump card flag from history:   
        clear_lowest_Trump_card_played_flag()

        # Set this to be the "new" lowest Trump card:
        board_hand[0].lowest_Trump_card_played = 1
        board_hand[0].lowest_Trump_card_played_by = 'PLAYER1'

    # Add player card to the list of cards that have been used:
    used_deck_of_cards.append (board_hand[0])
    
    # Replace the player card with NULL:
    player_1_hand[6] = None

    # Generate image of a blank card and place it in player's hand:
    my_image = resize_card_image("blank_card")
    player_frame_card_6_label.configure(image=my_image)
    player_frame_card_6_label.image = my_image 

    show_board_hand()

    # Determine if it is the computer's turn to play a card: 
    if not is_this_hand_over():
        
        # It is the computer's turn to play:
        play_turn ('COMPUTER')

    if is_this_hand_over():
    
        # Determine who won this hand:
        if determine_winner_of_this_hand() == 'COMPUTER':

            calculate_points_this_round(determine_winner_of_this_hand())

            # Update the round summary with the results:
            refresh_round_summary()

            # Now is the computer's turn to play a card, so move the card from the computer frame to the board:
            messagebox.showinfo("", "Computer won this hand!")
            
            # It is the computer's turn to play:
            if is_this_round_over():

                refresh_game_summary()

            elif not is_this_round_over():

                # Clear the board for the next round of play:
                clear_board_for_next_round()

                # Computer won, so computer plays a turn:
                play_turn ('COMPUTER') 

                # Then Player 1 plays a turn:
                play_turn ('PLAYER1') 

        elif determine_winner_of_this_hand() == 'PLAYER1':

            calculate_points_this_round(determine_winner_of_this_hand())

            # Update the round summary with the results:
            refresh_round_summary()

            # Now is the computer's turn to play a card, so move the card from the computer frame to the board:
            messagebox.showinfo("!", "You won this hand!")

            if is_this_round_over():
                
                refresh_game_summary()

            elif not is_this_round_over ():
 
                # Clear the board for the next round of play:
                clear_board_for_next_round()
                
                play_turn ('PLAYER1') 

    print ("Exitings player_frame_card_6_click")

#####################################################################################################################################################

def player_frame_card_7_click (event):

    print("Player card 7 was clicked")

    show_board_hand()

    global current_round_high_card_name
    global current_round_low_card_value
    global current_round_low_card_name

    # Player clicked the card to play, so move the card from the player hand to the board:
    board_hand[0] = player_1_hand[7]

    # Generate image to place on the board:
    my_image = resize_card_image(board_hand[0].card_name)
    round_frame_card_0_label.configure(image=my_image)
    round_frame_card_0_label.image = my_image  

    # If this is the 1st card played this round, turn on that flag. This is important because the first card played determines the suit that must be played by the other player:
    if board_hand[1] is None:
        board_hand[0].played_first_this_round = True
    else:
        board_hand[0].played_first_this_round = False 

    # Get highest Trump card played from history of all cards played:
    my_highest_Trump_card_played = get_highest_Trump_card_played()

    # Is this the highest Trump card played this round?
    if board_hand[0].card_suit == trump_card[0].card_suit and my_highest_Trump_card_played is None:

        # Set this to be the "new" highest Trump card:
        board_hand[0].highest_Trump_card_played = 1
        board_hand[0].highest_Trump_card_played_by = 'PLAYER1'

    elif board_hand[0].card_suit == trump_card[0].card_suit and my_highest_Trump_card_played is not None and board_hand[0].card_value > my_highest_Trump_card_played.card_value:

        # Clear the highest Trump card flag from history:
        clear_highest_Trump_card_played_flag()

        # Set this to be the "new" highest Trump card:
        board_hand[0].highest_Trump_card_played = 1
        board_hand[0].highest_Trump_card_played_by = 'PLAYER1'

    # Get lowest Trump card played from history of all cards played:
    my_lowest_Trump_card_played = get_lowest_Trump_card_played()

    # Is this the lowest Trump card played this round?
    if board_hand[0].card_suit == trump_card[0].card_suit and my_lowest_Trump_card_played is None:
        
        # Set this to be the "new" lowest Trump card:
        board_hand[0].lowest_Trump_card_played = 1
        board_hand[0].lowest_Trump_card_played_by = 'PLAYER1'

    elif board_hand[0].card_suit == trump_card[0].card_suit and my_lowest_Trump_card_played is not None and board_hand[0].card_value < my_lowest_Trump_card_played.card_value:

        # Clear the lowest Trump card flag from history:   
        clear_lowest_Trump_card_played_flag()

        # Set this to be the "new" lowest Trump card:
        board_hand[0].lowest_Trump_card_played = 1
        board_hand[0].lowest_Trump_card_played_by = 'PLAYER1'

    # Add player card to the list of cards that have been used:
    used_deck_of_cards.append (board_hand[0])
    
    # Replace the player card with NULL:
    player_1_hand[7] = None

    # Generate image of a blank card and place it in player's hand:
    my_image = resize_card_image("blank_card")
    player_frame_card_7_label.configure(image=my_image)
    player_frame_card_7_label.image = my_image 

    show_board_hand()

    # Determine if it is the computer's turn to play a card: 
    if not is_this_hand_over():
        
        # It is the computer's turn to play:
        play_turn ('COMPUTER')

    if is_this_hand_over():
    
        # Determine who won this hand:
        if determine_winner_of_this_hand() == 'COMPUTER':

            calculate_points_this_round(determine_winner_of_this_hand())

            # Update the round summary with the results:
            refresh_round_summary()

            # Now is the computer's turn to play a card, so move the card from the computer frame to the board:
            messagebox.showinfo("", "Computer won this hand!")
            
            # It is the computer's turn to play:
            if is_this_round_over():

                refresh_game_summary()

            elif not is_this_round_over():

                # Clear the board for the next round of play:
                clear_board_for_next_round()

                # Computer won, so computer plays a turn:
                play_turn ('COMPUTER') 

                # Then Player 1 plays a turn:
                play_turn ('PLAYER1') 

        elif determine_winner_of_this_hand() == 'PLAYER1':

            calculate_points_this_round(determine_winner_of_this_hand())

            # Update the round summary with the results:
            refresh_round_summary()

            # Now is the computer's turn to play a card, so move the card from the computer frame to the board:
            messagebox.showinfo("!", "You won this hand!")

            if is_this_round_over():
                
                refresh_game_summary()

            elif not is_this_round_over ():
 
                # Clear the board for the next round of play:
                clear_board_for_next_round()
                
                play_turn ('PLAYER1') 

    print ("Exitings player_frame_card_7_click")

###########################################################################################################################################

def player_frame_card_8_click (event):

    print("Player card 8 was clicked")

    show_board_hand()

    global current_round_high_card_name
    global current_round_low_card_value
    global current_round_low_card_name

    # Player clicked the card to play, so move the card from the player hand to the board:
    board_hand[0] = player_1_hand[8]

    # Generate image to place on the board:
    my_image = resize_card_image(board_hand[0].card_name)
    round_frame_card_0_label.configure(image=my_image)
    round_frame_card_0_label.image = my_image  

    # If this is the 1st card played this round, turn on that flag. This is important because the first card played determines the suit that must be played by the other player:
    if board_hand[1] is None:
        board_hand[0].played_first_this_round = True
    else:
        board_hand[0].played_first_this_round = False 

    # Get highest Trump card played from history of all cards played:
    my_highest_Trump_card_played = get_highest_Trump_card_played()

    # Is this the highest Trump card played this round?
    if board_hand[0].card_suit == trump_card[0].card_suit and my_highest_Trump_card_played is None:

        # Set this to be the "new" highest Trump card:
        board_hand[0].highest_Trump_card_played = 1
        board_hand[0].highest_Trump_card_played_by = 'PLAYER1'

    elif board_hand[0].card_suit == trump_card[0].card_suit and my_highest_Trump_card_played is not None and board_hand[0].card_value > my_highest_Trump_card_played.card_value:

        # Clear the highest Trump card flag from history:
        clear_highest_Trump_card_played_flag()

        # Set this to be the "new" highest Trump card:
        board_hand[0].highest_Trump_card_played = 1
        board_hand[0].highest_Trump_card_played_by = 'PLAYER1'

    # Get lowest Trump card played from history of all cards played:
    my_lowest_Trump_card_played = get_lowest_Trump_card_played()

    # Is this the lowest Trump card played this round?
    if board_hand[0].card_suit == trump_card[0].card_suit and my_lowest_Trump_card_played is None:
        
        # Set this to be the "new" lowest Trump card:
        board_hand[0].lowest_Trump_card_played = 1
        board_hand[0].lowest_Trump_card_played_by = 'PLAYER1'

    elif board_hand[0].card_suit == trump_card[0].card_suit and my_lowest_Trump_card_played is not None and board_hand[0].card_value < my_lowest_Trump_card_played.card_value:

        # Clear the lowest Trump card flag from history:   
        clear_lowest_Trump_card_played_flag()

        # Set this to be the "new" lowest Trump card:
        board_hand[0].lowest_Trump_card_played = 1
        board_hand[0].lowest_Trump_card_played_by = 'PLAYER1'

    # Add player card to the list of cards that have been used:
    used_deck_of_cards.append (board_hand[0])
    
    # Replace the player card with NULL:
    player_1_hand[8] = None

    # Generate image of a blank card and place it in player's hand:
    my_image = resize_card_image("blank_card")
    player_frame_card_8_label.configure(image=my_image)
    player_frame_card_8_label.image = my_image 

    show_board_hand()

    # Determine if it is the computer's turn to play a card: 
    if not is_this_hand_over():
        
        # It is the computer's turn to play:
        play_turn ('COMPUTER')

    if is_this_hand_over():
    
        # Determine who won this hand:
        if determine_winner_of_this_hand() == 'COMPUTER':

            calculate_points_this_round(determine_winner_of_this_hand())

            # Update the round summary with the results:
            refresh_round_summary()

            # Now is the computer's turn to play a card, so move the card from the computer frame to the board:
            messagebox.showinfo("", "Computer won this hand!")
            
            # It is the computer's turn to play:
            if is_this_round_over():

                refresh_game_summary()

            elif not is_this_round_over():

                # Clear the board for the next round of play:
                clear_board_for_next_round()

                # Computer won, so computer plays a turn:
                play_turn ('COMPUTER') 

                # Then Player 1 plays a turn:
                play_turn ('PLAYER1') 

        elif determine_winner_of_this_hand() == 'PLAYER1':

            calculate_points_this_round(determine_winner_of_this_hand())

            # Update the round summary with the results:
            refresh_round_summary()

            # Now is the computer's turn to play a card, so move the card from the computer frame to the board:
            messagebox.showinfo("!", "You won this hand!")

            if is_this_round_over():
                
                refresh_game_summary()

            elif not is_this_round_over ():
 
                # Clear the board for the next round of play:
                clear_board_for_next_round()
                
                play_turn ('PLAYER1') 

    print ("Exitings player_frame_card_8_click")

###########################################################################################################################################

def player_frame_card_9_click (event):

    print("Player card 9 was clicked")

    show_board_hand()

    global current_round_high_card_name
    global current_round_low_card_value
    global current_round_low_card_name

    # Player clicked the card to play, so move the card from the player hand to the board:
    board_hand[0] = player_1_hand[9]

    # Generate image to place on the board:
    my_image = resize_card_image(board_hand[0].card_name)
    round_frame_card_0_label.configure(image=my_image)
    round_frame_card_0_label.image = my_image

    # If this is the 1st card played this round, turn on that flag. This is important because the first card played determines the suit that must be played by the other player:
    if board_hand[1] is None:
        board_hand[0].played_first_this_round = True
    else:
        board_hand[0].played_first_this_round = False 

    # Get highest Trump card played from history of all cards played:
    my_highest_Trump_card_played = get_highest_Trump_card_played()

    # Is this the highest Trump card played this round?
    if board_hand[0].card_suit == trump_card[0].card_suit and my_highest_Trump_card_played is None:

        # Set this to be the "new" highest Trump card:
        board_hand[0].highest_Trump_card_played = 1
        board_hand[0].highest_Trump_card_played_by = 'PLAYER1'

    elif board_hand[0].card_suit == trump_card[0].card_suit and my_highest_Trump_card_played is not None and board_hand[0].card_value > my_highest_Trump_card_played.card_value:

        # Clear the highest Trump card flag from history:
        clear_highest_Trump_card_played_flag()

        # Set this to be the "new" highest Trump card:
        board_hand[0].highest_Trump_card_played = 1
        board_hand[0].highest_Trump_card_played_by = 'PLAYER1'

    # Get lowest Trump card played from history of all cards played:
    my_lowest_Trump_card_played = get_lowest_Trump_card_played()

    # Is this the lowest Trump card played this round?
    if board_hand[0].card_suit == trump_card[0].card_suit and my_lowest_Trump_card_played is None:
        
        # Set this to be the "new" lowest Trump card:
        board_hand[0].lowest_Trump_card_played = 1
        board_hand[0].lowest_Trump_card_played_by = 'PLAYER1'

    elif board_hand[0].card_suit == trump_card[0].card_suit and my_lowest_Trump_card_played is not None and board_hand[0].card_value < my_lowest_Trump_card_played.card_value:

        # Clear the lowest Trump card flag from history:   
        clear_lowest_Trump_card_played_flag()

        # Set this to be the "new" lowest Trump card:
        board_hand[0].lowest_Trump_card_played = 1
        board_hand[0].lowest_Trump_card_played_by = 'PLAYER1'

    # Add player card to the list of cards that have been used:
    used_deck_of_cards.append (board_hand[0])
    
    # Replace the player card with NULL:
    player_1_hand[9] = None

    # Generate image of a blank card and place it in player's hand:
    my_image = resize_card_image("blank_card")
    player_frame_card_9_label.configure(image=my_image)
    player_frame_card_9_label.image = my_image 

    show_board_hand()

    # Determine if it is the computer's turn to play a card: 
    if not is_this_hand_over():
        
        # It is the computer's turn to play:
        play_turn ('COMPUTER')

    if is_this_hand_over():
    
        # Determine who won this hand:
        if determine_winner_of_this_hand() == 'COMPUTER':

            calculate_points_this_round(determine_winner_of_this_hand())

            # Update the round summary with the results:
            refresh_round_summary()

            # Now is the computer's turn to play a card, so move the card from the computer frame to the board:
            messagebox.showinfo("", "Computer won this hand!")
            
            # It is the computer's turn to play:
            if is_this_round_over():

                refresh_game_summary()

            elif not is_this_round_over():

                # Clear the board for the next round of play:
                clear_board_for_next_round()

                # Computer won, so computer plays a turn:
                play_turn ('COMPUTER') 

                # Then Player 1 plays a turn:
                play_turn ('PLAYER1') 

        elif determine_winner_of_this_hand() == 'PLAYER1':

            calculate_points_this_round(determine_winner_of_this_hand())

            # Update the round summary with the results:
            refresh_round_summary()

            # Now is the computer's turn to play a card, so move the card from the computer frame to the board:
            messagebox.showinfo("!", "You won this hand!")

            if is_this_round_over():
                
                refresh_game_summary()

            elif not is_this_round_over ():
 
                # Clear the board for the next round of play:
                clear_board_for_next_round()
                
                play_turn ('PLAYER1') 

    print ("Exitings player_frame_card_9_click")

###########################################################################################################################################    

def player_frame_card_10_click (event):

    print("Player card 10 was clicked")

    show_board_hand()

    global current_round_high_card_name
    global current_round_low_card_value
    global current_round_low_card_name

    # Player clicked the card to play, so move the card from the player hand to the board:
    board_hand[0] = player_1_hand[10]

    # Generate image to place on the board:
    my_image = resize_card_image(board_hand[0].card_name)
    round_frame_card_0_label.configure(image=my_image)
    round_frame_card_0_label.image = my_image

    # If this is the 1st card played this round, turn on that flag. This is important because the first card played determines the suit that must be played by the other player:
    if board_hand[1] is None:
        board_hand[0].played_first_this_round = True
    else:
        board_hand[0].played_first_this_round = False 

    # Get highest Trump card played from history of all cards played:
    my_highest_Trump_card_played = get_highest_Trump_card_played()

    # Is this the highest Trump card played this round?
    if board_hand[0].card_suit == trump_card[0].card_suit and my_highest_Trump_card_played is None:

        # Set this to be the "new" highest Trump card:
        board_hand[0].highest_Trump_card_played = 1
        board_hand[0].highest_Trump_card_played_by = 'PLAYER1'

    elif board_hand[0].card_suit == trump_card[0].card_suit and my_highest_Trump_card_played is not None and board_hand[0].card_value > my_highest_Trump_card_played.card_value:

        # Clear the highest Trump card flag from history:
        clear_highest_Trump_card_played_flag()

        # Set this to be the "new" highest Trump card:
        board_hand[0].highest_Trump_card_played = 1
        board_hand[0].highest_Trump_card_played_by = 'PLAYER1'

    # Get lowest Trump card played from history of all cards played:
    my_lowest_Trump_card_played = get_lowest_Trump_card_played()

    # Is this the lowest Trump card played this round?
    if board_hand[0].card_suit == trump_card[0].card_suit and my_lowest_Trump_card_played is None:
        
        # Set this to be the "new" lowest Trump card:
        board_hand[0].lowest_Trump_card_played = 1
        board_hand[0].lowest_Trump_card_played_by = 'PLAYER1'

    elif board_hand[0].card_suit == trump_card[0].card_suit and my_lowest_Trump_card_played is not None and board_hand[0].card_value < my_lowest_Trump_card_played.card_value:

        # Clear the lowest Trump card flag from history:   
        clear_lowest_Trump_card_played_flag()

        # Set this to be the "new" lowest Trump card:
        board_hand[0].lowest_Trump_card_played = 1
        board_hand[0].lowest_Trump_card_played_by = 'PLAYER1'

    # Add player card to the list of cards that have been used:
    used_deck_of_cards.append (board_hand[0])
    
    # Replace the player card with NULL:
    player_1_hand[10] = None

    # Generate image of a blank card and place it in player's hand:
    my_image = resize_card_image("blank_card")
    player_frame_card_10_label.configure(image=my_image)
    player_frame_card_10_label.image = my_image 

    show_board_hand()

    # Determine if it is the computer's turn to play a card: 
    if not is_this_hand_over():
        
        # It is the computer's turn to play:
        play_turn ('COMPUTER')

    if is_this_hand_over():
    
        # Determine who won this hand:
        if determine_winner_of_this_hand() == 'COMPUTER':

            calculate_points_this_round(determine_winner_of_this_hand())

            # Update the round summary with the results:
            refresh_round_summary()

            # Now is the computer's turn to play a card, so move the card from the computer frame to the board:
            messagebox.showinfo("", "Computer won this hand!")
            
            # It is the computer's turn to play:
            if is_this_round_over():

                refresh_game_summary()

            elif not is_this_round_over():

                # Clear the board for the next round of play:
                clear_board_for_next_round()

                # Computer won, so computer plays a turn:
                play_turn ('COMPUTER') 

                # Then Player 1 plays a turn:
                play_turn ('PLAYER1') 

        elif determine_winner_of_this_hand() == 'PLAYER1':

            calculate_points_this_round(determine_winner_of_this_hand())

            # Update the round summary with the results:
            refresh_round_summary()

            # Now is the computer's turn to play a card, so move the card from the computer frame to the board:
            messagebox.showinfo("!", "You won this hand!")

            if is_this_round_over():
                
                refresh_game_summary()

            elif not is_this_round_over ():
 
                # Clear the board for the next round of play:
                clear_board_for_next_round()
                
                play_turn ('PLAYER1') 

    print ("Exitings player_frame_card_10_click")

###########################################################################################################################################

def player_frame_card_11_click (event):

    print("Player card 11 was clicked")

    show_board_hand()

    global current_round_high_card_name
    global current_round_low_card_value
    global current_round_low_card_name

    # Player clicked the card to play, so move the card from the player hand to the board:
    board_hand[0] = player_1_hand[11]

    # Generate image to place on the board:
    my_image = resize_card_image(board_hand[0].card_name)
    round_frame_card_0_label.configure(image=my_image)
    round_frame_card_0_label.image = my_image

    # If this is the 1st card played this round, turn on that flag. This is important because the first card played determines the suit that must be played by the other player:
    if board_hand[1] is None:
        board_hand[0].played_first_this_round = True
    else:
        board_hand[0].played_first_this_round = False 

    # Get highest Trump card played from history of all cards played:
    my_highest_Trump_card_played = get_highest_Trump_card_played()

    # Is this the highest Trump card played this round?
    if board_hand[0].card_suit == trump_card[0].card_suit and my_highest_Trump_card_played is None:

        # Set this to be the "new" highest Trump card:
        board_hand[0].highest_Trump_card_played = 1
        board_hand[0].highest_Trump_card_played_by = 'PLAYER1'

    elif board_hand[0].card_suit == trump_card[0].card_suit and my_highest_Trump_card_played is not None and board_hand[0].card_value > my_highest_Trump_card_played.card_value:

        # Clear the highest Trump card flag from history:
        clear_highest_Trump_card_played_flag()

        # Set this to be the "new" highest Trump card:
        board_hand[0].highest_Trump_card_played = 1
        board_hand[0].highest_Trump_card_played_by = 'PLAYER1'

    # Get lowest Trump card played from history of all cards played:
    my_lowest_Trump_card_played = get_lowest_Trump_card_played()

    # Is this the lowest Trump card played this round?
    if board_hand[0].card_suit == trump_card[0].card_suit and my_lowest_Trump_card_played is None:
        
        # Set this to be the "new" lowest Trump card:
        board_hand[0].lowest_Trump_card_played = 1
        board_hand[0].lowest_Trump_card_played_by = 'PLAYER1'

    elif board_hand[0].card_suit == trump_card[0].card_suit and my_lowest_Trump_card_played is not None and board_hand[0].card_value < my_lowest_Trump_card_played.card_value:

        # Clear the lowest Trump card flag from history:   
        clear_lowest_Trump_card_played_flag()

        # Set this to be the "new" lowest Trump card:
        board_hand[0].lowest_Trump_card_played = 1
        board_hand[0].lowest_Trump_card_played_by = 'PLAYER1'

    # Add player card to the list of cards that have been used:
    used_deck_of_cards.append (board_hand[0])
    
    # Replace the player card with NULL:
    player_1_hand[11] = None

    # Generate image of a blank card and place it in player's hand:
    my_image = resize_card_image("blank_card")
    player_frame_card_11_label.configure(image=my_image)
    player_frame_card_11_label.image = my_image 

    show_board_hand()

    # Determine if it is the computer's turn to play a card: 
    if not is_this_hand_over():
        
        # It is the computer's turn to play:
        play_turn ('COMPUTER')

    if is_this_hand_over():
    
        # Determine who won this hand:
        if determine_winner_of_this_hand() == 'COMPUTER':

            calculate_points_this_round(determine_winner_of_this_hand())

            # Update the round summary with the results:
            refresh_round_summary()

            # Now is the computer's turn to play a card, so move the card from the computer frame to the board:
            messagebox.showinfo("", "Computer won this hand!")
            
            # It is the computer's turn to play:
            if is_this_round_over():

                refresh_game_summary()

            elif not is_this_round_over():

                # Clear the board for the next round of play:
                clear_board_for_next_round()

                # Computer won, so computer plays a turn:
                play_turn ('COMPUTER') 

                # Then Player 1 plays a turn:
                play_turn ('PLAYER1') 

        elif determine_winner_of_this_hand() == 'PLAYER1':

            calculate_points_this_round(determine_winner_of_this_hand())

            # Update the round summary with the results:
            refresh_round_summary()

            # Now is the computer's turn to play a card, so move the card from the computer frame to the board:
            messagebox.showinfo("!", "You won this hand!")

            if is_this_round_over():
                
                refresh_game_summary()

            elif not is_this_round_over ():
 
                # Clear the board for the next round of play:
                clear_board_for_next_round()
                
                play_turn ('PLAYER1') 

    print ("Exitings player_frame_card_110_click")

###########################################################################################################################################

def Jack_was_captured ():

    # Determine if Jack was captured, or in AllFos terms...a Jack was hung:

    local_Jack_was_captured = False
    local_Jack_was_captured_by = ""

    for counter in range(0, len(used_deck_of_cards)):

        if used_deck_of_cards[counter].Jack_was_hung == True:
            local_Jack_was_captured = True 
            local_Jack_was_captured_by = used_deck_of_cards[counter].Jack_was_hung_by

    return local_Jack_was_captured

###########################################################################################################################################

def Jack_was_captured_by ():

    # Determine if Jack was captured, or in AllFos terms...a Jack was hung:

    local_Jack_was_captured = False
    local_Jack_was_captured_by = ""

    for counter in range(0, len(used_deck_of_cards)):

        if used_deck_of_cards[counter].Jack_was_hung == True:
            local_Jack_was_captured = True 
            local_Jack_was_captured_by = used_deck_of_cards[counter].Jack_was_hung_by

    return local_Jack_was_captured_by    

###########################################################################################################################################

def Jack_escaped ():

    # Determine if Jack was played and escaped:

    local_Jack_escaped = False
    local_Jack_escaped_by = ""

    for counter in range(0, len(used_deck_of_cards)):

        if used_deck_of_cards[counter].Jack_escaped == True:
            local_Jack_escaped = True 
            local_Jack_escaped_by = used_deck_of_cards[counter].Jack_was_hung_by

    return local_Jack_escaped

###########################################################################################################################################

def Jack_escaped_by ():

    # Determine if Jack was played and escaped:

    local_Jack_escaped = False
    local_Jack_escaped_by = ""

    for counter in range(0, len(used_deck_of_cards)):

        if used_deck_of_cards[counter].Jack_escaped == True:
            local_Jack_escaped = True 
            local_Jack_escaped_by = used_deck_of_cards[counter].Jack_was_hung_by

    return local_Jack_escaped_by

###########################################################################################################################################

def calculate_points_per_card (one_card):

    points_per_card = 0

    if one_card.card_value < 10:

        # No points for cards 2 -> 9:
        points_per_card = 0

    elif one_card.card_value == 10:

        # 10-card gets 10 points:
        points_per_card = 10
    
    elif one_card.card_value == 11:

        # Jack gets 1 point:
        points_per_card = 1

    elif one_card.card_value == 12:

        # Queen  gets 2 points:
        points_per_card = 2

    elif one_card.card_value == 13:

        # King gets 3 points:
        points_per_card = 3
    
    elif one_card.card_value == 14:

        # Ace gets 3 points:
        points_per_card = 4

    return points_per_card

###########################################################################################

def calculate_points_per_hand ():

    points_per_hand = 0

    points_per_hand = points_per_hand + calculate_points_per_card(board_hand[0])

    points_per_hand = points_per_hand + calculate_points_per_card(board_hand[1])

    return points_per_hand

###########################################################################################

def calculate_points_this_round (winner):

    global points_this_round_player
    global points_this_round_computer  
    global JackHangedBy
    global JackEscapedBy

    # Calculate points for this hand:
    points_this_hand = calculate_points_per_hand()

    # Update cumulative point counters for this round:
    if winner == 'PLAYER1':
        points_this_round_player += points_this_hand
    elif winner == 'COMPUTER':
        points_this_round_computer += points_this_hand

    print (f"Total points for this hand...{points_this_hand}")
    print (f"Total cumulative points for Player 1...{points_this_round_player}")
    print (f"Total cumulative points for Computer...{points_this_round_computer}")

    # Determine if Jack was hung. Flag the card as such:
    if board_hand[0].card_suit == trump_card[0].card_suit and board_hand[1].card_suit == trump_card[0].card_suit and board_hand[0].card_value == 11 and board_hand[1].card_value > 11:

        # Jack was captured by the Computer, so flag that card:
        board_hand[0].Jack_was_hung = True
        board_hand[0].Jack_was_hung_by = "COMPUTER"
  
    elif board_hand[0].card_suit == trump_card[0].card_suit and board_hand[1].card_suit == trump_card[0].card_suit and board_hand[1].card_value == 11 and board_hand[0].card_value > 11:

        # Jack was captured by Player1, so flag that card:
        board_hand[0].Jack_was_hung = True
        board_hand[0].Jack_was_hung_by = "PLAYER1"

    # Determine if Jackwas played and escaped:
    if board_hand[0].card_suit == trump_card[0].card_suit and board_hand[1].card_suit == trump_card[0].card_suit and board_hand[0].card_value == 11 and board_hand[1].card_value < 11:

        # Jack was played by Player1 and escaped, so flag that card:
        board_hand[0].Jack_escaped = True
        board_hand[0].Jack_escaped_by = "PLAYER1"

    elif board_hand[0].card_suit == trump_card[0].card_suit and board_hand[1].card_suit == trump_card[0].card_suit and board_hand[1].card_value == 11 and board_hand[0].card_value < 11:

        # Jack was played by Player1 and escaped, so flag that card:
        board_hand[0].Jack_escaped = True
        board_hand[0].Jack_escaped_by = "COMPUTER"

    # Display message showing who won and how many points were won this hand:
    if Jack_was_captured():

        # If someone's Jack was captured, congratulate the winner since that's the main goal of the game:
        JackHangedBy = Jack_was_captured_by()
        user_message.configure(text=(winner.title() if winner == 'COMPUTER' else 'You') + " hung a Jack! Congratulations!!")

    elif Jack_escaped():

        # If someone's Jack was captured, congratulate the winner since that's the main goal of the game:
        JackEscapedBy = Jack_escaped_by()
        user_message.configure(text=(winner.title() if winner == 'COMPUTER''s' else 'Your') + " Jack escaped! Nice playing!!")

    elif points_this_hand == 0:

        # Hand was won, but no points were earned. Inform user:
        if winner == "COMPUTER":
            local_user_message = "Sorry, Computer won this hand."
        else:
            local_user_message = "Nice, you won this hand! Play again!"
        user_message.configure(text=local_user_message)

    elif points_this_hand == 1:

        # Hand was won, but only 1 point was earned:
        user_message.configure(text=(winner.title() if winner == 'COMPUTER' else "You") + " won " + points_this_hand.__str__() + " point!" )

        if winner == "COMPUTER":
            local_user_message = "Sorry, Computer won " + points_this_hand.__str__() + " point!"
        else:
            local_user_message = "Nice, you won " + points_this_hand.__str__() + " point! Play again!"
        user_message.configure(text=local_user_message)        

    elif points_this_hand > 1:

        # Hand was won, but more than 1 point was earned:
        if winner == "COMPUTER":
            local_user_message = "Sorry, Computer won " + points_this_hand.__str__() + " points!"
        else:
            local_user_message = "Nice, you won " + points_this_hand.__str__() + " points! Play again!"
        user_message.configure(text=local_user_message)   
            
###########################################################################################

def determine_winner_of_this_hand ():

    global points_this_round_player
    global points_this_round_computer

    winner = "* ERROR - NO WINNER CALCULATED*"

    # Determine if player or dealer wins this round:
    if (board_hand[0].card_suit == trump_card[0].card_suit) and (board_hand[1].card_suit != trump_card[0].card_suit):

        # Player has trump card. Dealer does not have trump. Player wins:
        winner = 'PLAYER1'

    elif (board_hand[0].card_suit != trump_card[0].card_suit) and (board_hand[1].card_suit == trump_card[0].card_suit):

        # Dealer has trump card. Player does not have trump. Dealer wins:
        winner = 'COMPUTER'
    
    elif (board_hand[0].card_suit == trump_card[0].card_suit) and (board_hand[1].card_suit == trump_card[0].card_suit) and (board_hand[0].card_value > board_hand[1].card_value)   :

        # Both have trump cards. Player card is higher. Player wins:
        winner = 'PLAYER1'

    elif (board_hand[0].card_suit == trump_card[0].card_suit) and (board_hand[1].card_suit == trump_card[0].card_suit) and (board_hand[0].card_value < board_hand[1].card_value)   :

        # Both have trump cards. Dealer card is higher. Dealer wins:
        winner = 'COMPUTER'

    elif (board_hand[0].card_suit != trump_card[0].card_suit) and (board_hand[1].card_suit != trump_card[0].card_suit) and (board_hand[0].card_suit == board_hand[1].card_suit) and (board_hand[0].card_value > board_hand[1].card_value)  :

        # Neither have trump cards. Both have same suit. Player card is higher. Player wins:
        winner = 'PLAYER1'        

    elif (board_hand[0].card_suit != trump_card[0].card_suit) and (board_hand[1].card_suit != trump_card[0].card_suit) and (board_hand[0].card_suit == board_hand[1].card_suit) and (board_hand[0].card_value < board_hand[1].card_value)  :

        # Neither have trump cards. Both have same suit. Dealer card is higher. Dealer wins:
        winner = 'COMPUTER'  

    elif board_hand[0].played_first_this_round and (board_hand[0].card_suit != trump_card[0].card_suit) and (board_hand[1].card_suit != trump_card[0].card_suit) and (board_hand[0].card_suit != board_hand[1].card_suit) :

        # Neither have trump cards. Both have different suits. Player played 1st, so his card makes him the winner:
        winner = 'PLAYER1'  

    elif board_hand[1].played_first_this_round and (board_hand[0].card_suit != trump_card[0].card_suit) and (board_hand[1].card_suit != trump_card[0].card_suit) and (board_hand[0].card_suit != board_hand[1].card_suit) :

        # Neither have trump cards. Both have different suits. Computer played 1st, so his card makes him the winner:
        winner = 'COMPUTER' 

    return winner

###########################################################################################

def is_this_hand_over ():

    # Show all hands for testing:
    show_all_hands

    if board_hand[0] is not None and board_hand[1] is not None:

        print ("This hand is over...")
        
        # Refresh the game summary with the results:
        refresh_round_summary()

        # Turn on the shuffle button:
        shuffle_button.grid()
        
        return True
    
    else:
        print ("This hand is NOT over...")
        return False  

###########################################################################################

def popup_display_round_summary(my_highest_Trump_card_played, my_lowest_Trump_card_played, num_chalks_player, num_chalks_dealer):

    # Displays a popup window with the game summary after the game has completed:

    # Define popup window for displaying round summary:
    popup_display_round_summary = Toplevel(root)
    popup_display_round_summary.title("Round Summary")
    #popup_display_round_summary.geometry("450x300")
    #popup_display_round_summary.configure(bg="#B50001")
    popup_display_round_summary.configure(bg="black")


    # Define the size of the popup window:
    popup_width = 450
    popup_height = 300

    # Get screen dimensions:
    screen_width = popup_display_round_summary.winfo_screenwidth()
    screen_height = popup_display_round_summary.winfo_screenheight()

    # Calculate top-left x and y coordinates for centering
    x = (screen_width // 2) - (popup_width // 2)
    y = (screen_height // 2) - (popup_height // 2)

    #popup_display_round_summary.geometry(f"{popup_width}x{popup_height}")
    popup_display_round_summary.geometry(f"{popup_width}x{popup_height}+{x}+{y}")
        
    # Block interaction with the main window until this popup closes:
    popup_display_round_summary.transient(root)
    popup_display_round_summary.grab_set()

    # Summarize the round results in a text string to display in the popup window:
    round_summary_text = "Round Summary\n\n"

    # Add the highest Trump card played by:
    if my_highest_Trump_card_played is None:
        round_summary_text += "High card: None\n\n"
    else:
        round_summary_text += "High card: Played by " + (my_highest_Trump_card_played.highest_Trump_card_played_by.title() if my_highest_Trump_card_played.highest_Trump_card_played_by == "COMPUTER" else "You") \
                            + ", " + my_highest_Trump_card_played.card_name.replace("_"," ") + "\n\n"

    # Add the lowest Trump card played by:
    if my_lowest_Trump_card_played is None:
        round_summary_text += "Low card: None\n\n"
    else:
        round_summary_text += "Low card: Played by " + (my_lowest_Trump_card_played.lowest_Trump_card_played_by.title() if my_lowest_Trump_card_played.lowest_Trump_card_played_by == "COMPUTER" else "You") \
                            + ", " + my_lowest_Trump_card_played.card_name.replace("_"," ") + "\n\n"

    # Add the winner of game points:
    if num_chalks_player > num_chalks_dealer:
        round_summary_text += "Game: You had more points\n\n"
    elif num_chalks_player < num_chalks_dealer:
        round_summary_text += "Game: Computer had more points\n\n"

    # Summarize the round results in a text string to display in the popup window:
    #round_summary_text = "High card:" + "\n\n" + "Low card:" + "\n\n" + "Game:" + "\n\n" + "Pass Jack:" + "\n\n" + "Hang Jack:"

    # Add a label to the popup window to display the round summary:
    Label(
        popup_display_round_summary,
        text=round_summary_text,
        fg="white",
        bg="black",
        font=(game_font, 14),
        ).grid(row=0, column=0, padx=20, pady=20)

    Button(popup_display_round_summary, text="Continue to Next Round", command=popup_display_round_summary.destroy, width=20).grid(padx=5,pady=5)

######################################################################################################################################################################################

def popup_display_end_of_game_summary():

    # Displays a popup window with the game summary after the game has completed:

    # Define popup window for displaying round summary:
    popup_display_game_summary = Toplevel(root)
    popup_display_game_summary.title("Game Summary")
    popup_display_game_summary.configure(bg="black")

    # Define the size of the popup window:
    popup_width = 450
    popup_height = 300

    # Get screen dimensions:
    screen_width = popup_display_game_summary.winfo_screenwidth()
    screen_height = popup_display_game_summary.winfo_screenheight()

    # Calculate top-left x and y coordinates for centering
    x = (screen_width // 2) - (popup_width // 2)
    y = (screen_height // 2) - (popup_height // 2)

    popup_display_game_summary.geometry(f"{popup_width}x{popup_height}+{x}+{y}")
        
    # Block interaction with the main window until this popup closes:
    popup_display_game_summary.transient(root)
    popup_display_game_summary.grab_set()

    # Summarize the round results in a text string to display in the popup window:
    game_summary_text = "End of Game Summary\n\n"

        # Add a label to the popup window to display the round summary:
    Label(
        popup_display_game_summary,
        text=game_summary_text,
        fg="white",
        bg="black",
        font=(game_font, 14),
        ).grid(row=0, column=0, padx=20, pady=20)

    Button(popup_display_game_summary, text="Start a New Game", command=popup_display_game_summary.destroy, width=20).grid(padx=5,pady=5)

######################################################################################################################################################################################

def is_this_round_over ():

    global is_computer_dealer

    print ("\n Checking if this round is over...")

    # Show all hands for testing:
    show_all_hands

    if ((num_cards_per_player == 6) \
        and (player_1_hand [0] is None and player_1_hand [1] is None and player_1_hand [2] is None and player_1_hand [3] is None and player_1_hand [4] is None and player_1_hand [5] is None    \
        and  computer_hand [0] is None and computer_hand [1] is None and computer_hand [2] is None and computer_hand [3] is None and computer_hand [4] is None and computer_hand [5] is None))   \
        or \
        ((num_cards_per_player == 12) \
        and (player_1_hand [0] is None and player_1_hand [1] is None and player_1_hand [2] is None and player_1_hand [3] is None and player_1_hand [4]  is None and player_1_hand [5] is None \
        and  player_1_hand [6] is None and player_1_hand [7] is None and player_1_hand [8] is None and player_1_hand [9] is None and player_1_hand [10] is None and player_1_hand [11] is None \
        and  computer_hand [0] is None and computer_hand [1] is None and computer_hand [2] is None and computer_hand [3] is None and computer_hand [4]  is None and computer_hand [5] is None \
        and  computer_hand [6] is None and computer_hand [7] is None and computer_hand [8] is None and computer_hand [9] is None and computer_hand [10] is None and computer_hand [11] is None)):

        print ("This round is over...")
        
        # Refresh the game summary with the results:
        #refresh_game_summary()
        #messagebox.showinfo("", "Show round summary here")

        # Display round summary in a popup window:
        #display_round_summary()

        # Flip the dealer, so both Player1 and the Computer can deal cards and kick a card for points:
        is_computer_dealer = not is_computer_dealer

        # Turn on the shuffle button:
        shuffle_button.grid()
        
        return True
    
    else:
        print ("This round is NOT over...")
        return False  

######################################################################################################################################################################################

def is_this_game_over ():

    global num_chalks_to_win
    global num_chalks_dealer
    global num_chalks_player

    print ("\n Checking if game is over...")

    if (num_chalks_dealer >= num_chalks_to_win) or (num_chalks_player >= num_chalks_to_win):

        print ("This game is over...")
        return True
    
    else:
        print ("This game is NOT over...")
        return False  

######################################################################################################################################################################################
    

def refresh_round_summary ():

    # Refreshes the current round summary after every round is complete:

    global num_chalks_dealer
    global num_chalks_player
    global points_this_round_computer
    global points_this_round_player
    global round_summary_text
    global current_round_high_card_name
    global current_round_low_card_value
    global current_round_low_card_name
    global JackHangedBy
    global JackEscapedBy
    global game_point_summary_text

    # Get highest Trump card played this round (if it exists):
    my_highest_Trump_card_played = get_highest_Trump_card_played()

    # Create text to display Highest Trump Card in the round summary box:
    if my_highest_Trump_card_played is None:
        my_highest_Trump_card_played_text = '' 
    elif my_highest_Trump_card_played.card_name is None:
        my_highest_Trump_card_played_text = ''
    else:
        my_highest_Trump_card_played_text = my_highest_Trump_card_played.card_name

    # Get lowest Trump card played this round (if it exists):
    my_lowest_Trump_card_played = get_lowest_Trump_card_played()

    # Create text to display Lowest Trump Card in the round summary box:
    if my_lowest_Trump_card_played is None:
        my_lowest_Trump_card_played_text = '' 
    elif my_lowest_Trump_card_played.card_name is None:
        my_lowest_Trump_card_played_text = ''
    else:
        my_lowest_Trump_card_played_text = my_lowest_Trump_card_played.card_name

    # For the round summary box, if JackEscapedBy or JackHangedBy is "PLAYER1", change it to "You" for clarity:
    #if JackEscapedBy == "PLAYER1":
    #    JackEscapedBy = "You"
    #if JackHangedBy == "PLAYER1":
    #    JackHangedBy = "You"

    # Generate summary of points in this round:
    summary =     '\n  Computer points: ' + points_this_round_computer.__str__() \
                + '\n\n  Player points: ' + points_this_round_player.__str__() \
                + '\n\n  High card: ' + my_highest_Trump_card_played_text.replace("_"," ") \
                + '\n\n  Low card: '  + my_lowest_Trump_card_played_text.replace("_"," ") \
                + '\n\n  Pass Jack: ' + ("True" if Jack_escaped () else "False") \
                + '\n\n  Hang Jack: ' + ("True" if Jack_was_captured () else "False")

    # Update summary box which list all points this round:
    current_round_point_summary_text.delete ("1.0", "end")
    current_round_point_summary_text.insert ("1.0", summary)    
   
    # Delete current contents of text box and recreate the latest game summary:
    game_point_summary_text.delete ("1.0", "end")
    game_point_summary_text.insert ("1.0",'\n  Computer chalks: ' + format_num_chalks_for_display(num_chalks_dealer) + \
                                    '\n\n  Your chalks: ' + format_num_chalks_for_display(num_chalks_player)   ) 

######################################################################################################################################################################################

def format_num_chalks_for_display(num_chalks):

    num_chalks_formatted = ""

    for counter in range(0,num_chalks):

        # Add a dash ("-") to separate every 5th card:
        if counter > 0 and (counter) % 5 == 0 and counter != num_chalks :
            num_chalks_formatted = num_chalks_formatted + "-"

        # Use vertical separator ("|") to represent chalks. This simulates using matchsticks, which is very common in our family:
        num_chalks_formatted = num_chalks_formatted + "|"

    return num_chalks_formatted

######################################################################################################################################################################################

def refresh_game_summary ():

    global num_chalks_dealer
    global num_chalks_player
    global points_this_round_computer
    global points_this_round_player
    global round_summary_text
    global current_round_high_card_name
    global current_round_low_card_value
    global current_round_low_card_name
    global JackHangedBy
    global JackEscapedBy
    global game_point_summary_text
    global is_computer_dealer

    print (f"Function refresh_game_summary...Computer points this round: {points_this_round_computer}, Player points this round: {points_this_round_player}")
    
    # Grant 1 point for whoever score the most points this round:
    if points_this_round_computer == points_this_round_player and not is_computer_dealer:
        num_chalks_player += 1
    elif points_this_round_computer == points_this_round_player and is_computer_dealer:
        num_chalks_dealer += 1
    elif points_this_round_computer > points_this_round_player:
        num_chalks_dealer += 1
    elif points_this_round_computer < points_this_round_player:
        num_chalks_player += 1
    
    # Grant 1 point for highest Trump card played this round:
    my_highest_Trump_card_played = get_highest_Trump_card_played()

    if my_highest_Trump_card_played is not None:
        print (f"\n Highest Trump played...{my_highest_Trump_card_played.card_value}")
        print (f"Highest Trump played by...{my_highest_Trump_card_played.highest_Trump_card_played_by}")        

    if my_highest_Trump_card_played is None:
        num_chalks_dealer += 0     
    elif my_highest_Trump_card_played.highest_Trump_card_played_by == 'COMPUTER':
        num_chalks_dealer += 1
    elif my_highest_Trump_card_played.highest_Trump_card_played_by == 'PLAYER1':
        num_chalks_player += 1
   
    # Grant 1 point for lowest Trump card played this round:
    my_lowest_Trump_card_played = get_lowest_Trump_card_played()
    if my_lowest_Trump_card_played is None:
         num_chalks_dealer += 0
    elif my_lowest_Trump_card_played.lowest_Trump_card_played_by == 'COMPUTER':
         num_chalks_dealer += 1         
    elif my_lowest_Trump_card_played.lowest_Trump_card_played_by == 'PLAYER1':
        num_chalks_player += 1

    # Grant 1 point for playing Jack and getting away:
    if Jack_escaped () and Jack_escaped_by () == 'COMPUTER':
         num_chalks_dealer += 1
    elif Jack_escaped () and Jack_escaped_by () == 'PLAYER1':
        num_chalks_player += 1

    #print (f"Highest Trump card played by {my_highest_Trump_card_played.highest_Trump_card_played_by}")
    #print (f"Highest Trump card {my_highest_Trump_card_played.card_value}")

    #print (f"Lowest Trump card played by {my_lowest_Trump_card_played.lowest_Trump_card_played_by}")
    #print (f"Lowest Trump card {my_lowest_Trump_card_played.card_value}")

    print (f"Number of chalks for dealer {num_chalks_dealer}")
    print (f"Number of chalks for player {num_chalks_player}")

    # Display the game summary in a popup window for the user to see:
    popup_display_round_summary(my_highest_Trump_card_played, my_lowest_Trump_card_played, num_chalks_player, num_chalks_dealer)

    # Delete current contents of text box and recreate the latest game summary:
    game_point_summary_text.delete ("1.0", "end")
    game_point_summary_text.insert ("1.0",'\n  Computer chalks: ' + format_num_chalks_for_display(num_chalks_dealer) + \
                                    '\n\n  Your chalks: ' + format_num_chalks_for_display(num_chalks_player)   ) 

######################################################################################################################################################################################

def create_new_deck ():

    # Create class to store each playing card:
    class class_playing_card:
        def __init__(self, card_name, card_value, card_suit, card_image_path, board_location, highest_Trump_card_played, highest_Trump_card_played_by, 
                     lowest_Trump_card_played, lowest_Trump_card_played_by, played_first_this_round, Jack_was_hung, Jack_was_hung_by, Jack_escaped, Jack_escaped_by):
            self.card_name = card_name
            self.card_value = card_value
            self.card_suit = card_suit
            self.card_image_path = card_image_path
            self.board_location = board_location
            self.highest_Trump_card_played = highest_Trump_card_played
            self.highest_Trump_card_played_by = highest_Trump_card_played_by
            self.lowest_Trump_card_played = lowest_Trump_card_played
            self.lowest_Trump_card_played_by = lowest_Trump_card_played_by
            self.played_first_this_round = played_first_this_round
            self.Jack_was_hung = Jack_was_hung
            self.Jack_was_hung_by = Jack_was_hung_by
            self.Jack_escaped = Jack_escaped
            self.Jack_escaped_by = Jack_escaped_by
    
    # Create suits and individual cards:
    suits = ["Hearts","Diamonds","Clubs","Spades"]
    card_values = [x for x in range (2,15)]

    # Create a full deck of cards:
    for one_suit in suits:
        for one_card_value in card_values:
            if one_card_value == 11:
                tempcard = (f"Jack_of_{one_suit}")
            elif one_card_value == 12:
                tempcard = (f"Queen_of_{one_suit}")
            elif one_card_value == 13:
                tempcard = (f"King_of_{one_suit}")
            elif one_card_value == 14:
                tempcard = (f"Ace_of_{one_suit}")
            else:
                tempcard = (f"{one_card_value}_of_{one_suit}")

            # Generate one instance of the playing card class:
            one_card = class_playing_card (tempcard, one_card_value, one_suit, "./AllFours/PlayingCardImages/" + tempcard + ".png", \
                                            None, None, None, None, None, None, None, None, None, None)

            # Append playing card to list:
            deck_of_cards.append(one_card)

    print (f"Number of cards in deck_of_cards: {len(deck_of_cards)}")
    
###########################################################################################

def deal_cards ():

    global num_cards_per_player

    # Deal cards to each player one at a time until each player has the required number of cards:
    for counter_deal_cards in range(0, num_cards_per_player):

        # Pick a random card:
        one_card = random.choice(deck_of_cards)

        # Add random card to the player hand:
        one_card.board_location = 'P' + counter_deal_cards.__str__()
        player_1_hand.append (one_card)
        deck_of_cards.remove (one_card)

        # Pick another random card:
        one_card = random.choice(deck_of_cards)

        # Add random card to the computer hand:
        one_card.board_location = 'D' + counter_deal_cards.__str__()
        computer_hand.append (one_card)
        deck_of_cards.remove (one_card)

    print (f"Number of cards in player_1_hand: {len(player_1_hand)}")
    print (f"Number of cards in computer_hand: {len(computer_hand)}")

    # Now sort the cards in each player's hand by card suit and then by card value:
    player_1_hand.sort(key=lambda x: (x.card_suit, x.card_value))

###########################################################################################

def deal_6_more_cards ():

    global num_cards_per_player
    global beg_button

    # Increase # cards per player from 6 to 12:
    num_cards_per_player = 12

    # Deal cards to each player one at a time until each player has the required number of cards:
    for counter_deal_cards in range(6, num_cards_per_player):

        # Pick a random card:
        one_card = random.choice(deck_of_cards)

        # Add random card to the player hand:
        one_card.board_location = 'P' + counter_deal_cards.__str__()
        player_1_hand.append (one_card)
        deck_of_cards.remove (one_card)

        # Pick another random card:
        one_card = random.choice(deck_of_cards)

        # Add random card to the computer hand:
        one_card.board_location = 'D' + counter_deal_cards.__str__()
        computer_hand.append (one_card)
        deck_of_cards.remove (one_card)

    print (f"Number of cards in player_1_hand: {len(player_1_hand)}")
    print (f"Number of cards in computer_hand: {len(computer_hand)}")

    # Now sort the cards in each player's hand by card suit and then by card value:
    player_1_hand.sort(key=lambda x: (x.card_suit, x.card_value))

    # Hide the beg button, because you can only beg once:
    beg_button.grid_remove()

###########################################################################################

def shrink_all_cards():

    global frame_width
    global frame_height
    global image_width
    global image_height

    global frame_width_reduced
    global frame_height_reduced
    
    # Reduce size of cards, so that 12 cards per player will fit on the screen:
    #frame_width = int (55 * .75)
    #frame_height = int (190 * .75)
    #image_width = int (115 * .75)
    #image_height = int (170 * .75)
    
    frame_width = frame_width_reduced
    frame_height = frame_height_reduced
    image_width = int (115 * .75)
    image_height = int (170 * .75)

    # Shrink frames which hold each computer card:
    dealer_frame_card_0.config  (width = frame_width, height = frame_height)
    dealer_frame_card_1.config  (width = frame_width, height = frame_height)
    dealer_frame_card_2.config  (width = frame_width, height = frame_height)
    dealer_frame_card_3.config  (width = frame_width, height = frame_height)
    dealer_frame_card_4.config  (width = frame_width, height = frame_height)
    dealer_frame_card_5.config  (width = frame_width, height = frame_height)
    dealer_frame_card_6.config  (width = frame_width, height = frame_height)
    dealer_frame_card_7.config  (width = frame_width, height = frame_height)
    dealer_frame_card_8.config  (width = frame_width, height = frame_height)
    dealer_frame_card_9.config  (width = frame_width, height = frame_height)
    dealer_frame_card_10.config (width = frame_width, height = frame_height)
    dealer_frame_card_11.config (width = frame_width, height = frame_height)

    # Shrink frames which hold each player card:
    player_frame_card_0.config  (width = frame_width, height = frame_height)
    player_frame_card_1.config  (width = frame_width, height = frame_height)
    player_frame_card_2.config  (width = frame_width, height = frame_height)
    player_frame_card_3.config  (width = frame_width, height = frame_height)
    player_frame_card_4.config  (width = frame_width, height = frame_height)
    player_frame_card_5.config  (width = frame_width, height = frame_height)
    player_frame_card_6.config  (width = frame_width, height = frame_height)
    player_frame_card_7.config  (width = frame_width, height = frame_height)
    player_frame_card_8.config  (width = frame_width, height = frame_height)
    player_frame_card_9.config  (width = frame_width, height = frame_height)
    player_frame_card_10.config (width = frame_width, height = frame_height)
    player_frame_card_11.config (width = frame_width, height = frame_height)

    # Shrink frames which hold the cards during each round:
    round_frame_card_0.config (width = frame_width, height = frame_height)
    round_frame_card_1.config (width = frame_width, height = frame_height)

###########################################################################################

def restore_all_cards_sizes():

    global frame_width
    global frame_height
    global frame_width_normal
    global frame_height_normal
    global image_width
    global image_height
    global image_width_normal
    global image_height_normal
    
    # Restore frame sizes to the normal size:
    #frame_width = 55
    #frame_height = 190
    #image_width = 115
    #image_height = 170

    frame_width = frame_width_normal
    frame_height = frame_height_normal

    image_width = image_width_normal
    image_height = image_height_normal

    # Shrink frames which hold each computer card:
    dealer_frame_card_0.config  (width = frame_width, height = frame_height)
    dealer_frame_card_1.config  (width = frame_width, height = frame_height)
    dealer_frame_card_2.config  (width = frame_width, height = frame_height)
    dealer_frame_card_3.config  (width = frame_width, height = frame_height)
    dealer_frame_card_4.config  (width = frame_width, height = frame_height)
    dealer_frame_card_5.config  (width = frame_width, height = frame_height)
    dealer_frame_card_6.config  (width = frame_width, height = frame_height)
    dealer_frame_card_7.config  (width = frame_width, height = frame_height)
    dealer_frame_card_8.config  (width = frame_width, height = frame_height)
    dealer_frame_card_9.config  (width = frame_width, height = frame_height)
    dealer_frame_card_10.config (width = frame_width, height = frame_height)
    dealer_frame_card_11.config (width = frame_width, height = frame_height)

    # Shrink frames which hold each player card:
    player_frame_card_0.config  (width = frame_width, height = frame_height)
    player_frame_card_1.config  (width = frame_width, height = frame_height)
    player_frame_card_2.config  (width = frame_width, height = frame_height)
    player_frame_card_3.config  (width = frame_width, height = frame_height)
    player_frame_card_4.config  (width = frame_width, height = frame_height)
    player_frame_card_5.config  (width = frame_width, height = frame_height)
    player_frame_card_6.config  (width = frame_width, height = frame_height)
    player_frame_card_7.config  (width = frame_width, height = frame_height)
    player_frame_card_8.config  (width = frame_width, height = frame_height)
    player_frame_card_9.config  (width = frame_width, height = frame_height)
    player_frame_card_10.config (width = frame_width, height = frame_height)
    player_frame_card_11.config (width = frame_width, height = frame_height)

    # Shrink frames which hold the cards during each round:
    round_frame_card_0.config (width = frame_width, height = frame_height)
    round_frame_card_1.config (width = frame_width, height = frame_height)

###########################################################################################

def beg_for_6_more_cards():

    # You can only beg once, so hide the beg button after it is clicked:
    beg_button.grid_remove()

    # Deal 6 more cards:
    deal_6_more_cards()

    # Shrink size of all cards, so 12 cards per person can fit:
    shrink_all_cards()

    # Unhide cards 6-12, so now the game is played with 12 cards instead of 6:
    show_cards_6_to_12()

    # Place 12 new cards into frames:
    put_12_cards_in_frames()

    # Save suit of current Trump card, so we can ensure kicking a new suit:
    last_Trump_card_suit = trump_card[0].card_suit

    # Kick new card as Trump:
    kick_trump_card('PLAYER1')
    
    while last_Trump_card_suit == trump_card[0].card_suit:
        print ("Same trump card, so we need to loop")
        kick_trump_card('PLAYER1')

    enable_or_disable_player_1("ENABLE")        

###########################################################################################

def kick_trump_card (player_or_computer):

    global points_this_round_player
    global points_this_round_computer
    global num_chalks_to_win
    global num_chalks_dealer
    global num_chalks_player
    global trump_frame
    global is_computer_dealer

    # Inform user showing who is the dealer:
    user_message.configure(text = ("The Computer is dealing..." if is_computer_dealer else "You are dealing...")) 

    messagebox.showinfo ("","Click to begin dealing...")

    # Pick a random card:
    one_card = random.choice(deck_of_cards)

    # Add random card the trump list and remove it from the deck:
    trump_card.clear ()
    trump_card.append (one_card)
    deck_of_cards.remove (one_card)

    # Update the Trump card frame with the suit of the trump card:
    trump_frame.configure(text=f"Trump Card \n {trump_card[0].card_suit}")

    # Display custom message depending on outcome of kicking a card:
    if not is_computer_dealer:

        # Assign points for kicking any Ace, 6 or Jack:
        if trump_card[0].card_value == 14:
            num_chalks_player += 1
            user_message.configure(text = (user_message.cget("text") + "You kicked an Ace for 1 chalk!"))

        elif trump_card[0].card_value == 6:
            num_chalks_player += 2
            user_message.configure(text = (user_message.cget("text") + "You kicked a 6 for 2 chalks!"))

        elif trump_card[0].card_value == 11:
            num_chalks_player += 3
            user_message.configure(text = (user_message.cget("text") + "You kicked a Jack for 3 chalks!"))

        else: 
            user_message.configure(text = (user_message.cget("text") + trump_card[0].card_suit + " is Trump!"))

    elif is_computer_dealer:

        # Assign points for kicking any Ace, 6 or Jack:
        if trump_card[0].card_value == 14:
            num_chalks_dealer += 1
            user_message.configure(text = ("Computer kicked an Ace for 1 chalk! Your turn to play!"))

        elif trump_card[0].card_value == 6:
            num_chalks_dealer += 2
            user_message.configure(text = ("Computer kicked a 6 for 2 chalks! Your turn to play!"))

        elif trump_card[0].card_value == 11:
            num_chalks_dealer += 3
            user_message.configure(text = ("Computer kicked a Jack for 3 chalks! Your turn to play!"))

        else: 
            user_message.configure(text = (trump_card[0].card_suit + " is Trump! Your turn to play!"))

    # Place the trump card in its frame:
    my_image = resize_Trump_card_image (trump_card[0].card_name)
    trump_label.configure (image=my_image)
    trump_label.image = my_image 

    # Update the round summary with any points earned for kicking the Trump card:
    refresh_round_summary()

    print (f" Dealer chalks...{num_chalks_dealer}")
    print (f" Player chalks...{num_chalks_player}")

###########################################################################################

def put_6_cards_in_frames ():
    
    #######################################################################################
    # Trump card section:
    #######################################################################################
    
    # Place the trump card in its frame:
    #my_image = resize_card_image(trump_card[0].card_name)
    #trump_label.configure(image=my_image)
    #trump_label.image = my_image 

    #######################################################################################
    # Dealer card section
    #######################################################################################
    my_image = resize_card_image(computer_hand[0].card_name)
    my_image = resize_card_image("back_of_playing_card")
    dealer_frame_card_0_label.configure(image=my_image)
    dealer_frame_card_0_label.image = my_image 

    # Update location so we know which card is in which position on the screen:
    computer_hand[0].card_location = 'D0'

    my_image = resize_card_image(computer_hand[1].card_name)
    my_image = resize_card_image("back_of_playing_card")
    dealer_frame_card_1_label.configure(image=my_image)
    dealer_frame_card_1_label.image = my_image  

    # Update location so we know which card is in which position on the screen:
    computer_hand[0].card_location = 'D1'

    my_image = resize_card_image(computer_hand[2].card_name)
    my_image = resize_card_image("back_of_playing_card")
    dealer_frame_card_2_label.configure(image=my_image)
    dealer_frame_card_2_label.image = my_image 

    # Update location so we know which card is in which position on the screen:
    computer_hand[0].card_location = 'D2'

    my_image = resize_card_image(computer_hand[3].card_name)
    my_image = resize_card_image("back_of_playing_card")
    dealer_frame_card_3_label.configure(image=my_image)
    dealer_frame_card_3_label.image = my_image 

    # Update location so we know which card is in which position on the screen:
    computer_hand[0].card_location = 'D3'

    my_image = resize_card_image(computer_hand[4].card_name)
    my_image = resize_card_image("back_of_playing_card")
    dealer_frame_card_4_label.configure(image=my_image)
    dealer_frame_card_4_label.image = my_image 

    # Update location so we know which card is in which position on the screen:
    computer_hand[0].card_location = 'D4'    

    my_image = resize_card_image(computer_hand[5].card_name)
    my_image = resize_card_image("back_of_playing_card")
    dealer_frame_card_5_label.configure(image=my_image)
    dealer_frame_card_5_label.image = my_image      

    # Update location so we know which card is in which position on the screen:
    computer_hand[0].card_location = 'D5'           

    #######################################################################################
    # Player card section
    #######################################################################################

    # Place the player cards in their frames:
    my_image = resize_card_image(player_1_hand[0].card_name)
    player_frame_card_0_label.configure(image=my_image)
    player_frame_card_0_label.image = my_image 
    #player_frame_card_1_label.bind("<Button-1>", player_frame_card_1_click)

    # Update location so we know which card is in which position on the screen:
    player_1_hand[0].card_location = 'P0'

    my_image = resize_card_image(player_1_hand[1].card_name)
    player_frame_card_1_label.configure(image=my_image)
    player_frame_card_1_label.image = my_image 
    #player_frame_card_2_label.bind("<Button-1>", player_frame_card_2_click)

    # Update location so we know which card is in which position on the screen:
    player_1_hand[0].card_location = 'P1'    

    my_image = resize_card_image(player_1_hand[2].card_name)
    player_frame_card_2_label.configure(image=my_image)
    player_frame_card_2_label.image = my_image 
    #player_frame_card_3_label.bind("<Button-1>", player_frame_card_3_click)

    # Update location so we know which card is in which position on the screen:
    player_1_hand[0].card_location = 'P2'    

    my_image = resize_card_image(player_1_hand[3].card_name)
    player_frame_card_3_label.configure(image=my_image)
    player_frame_card_3_label.image = my_image 
    #player_frame_card_4_label.bind("<Button-1>", player_frame_card_4_click)

    # Update location so we know which card is in which position on the screen:
    player_1_hand[0].card_location = 'P3'    

    my_image = resize_card_image(player_1_hand[4].card_name)
    player_frame_card_4_label.configure(image=my_image)
    player_frame_card_4_label.image = my_image 
    #player_frame_card_5_label.bind("<Button-1>", player_frame_card_5_click)

    # Update location so we know which card is in which position on the screen:
    player_1_hand[0].card_location = 'P4'    

    my_image = resize_card_image(player_1_hand[5].card_name)
    player_frame_card_5_label.configure(image=my_image)
    player_frame_card_5_label.image = my_image 
    #player_frame_card_6_label.bind("<Button-1>", player_frame_card_6_click)   

    # Update location so we know which card is in which position on the screen:
    player_1_hand[0].card_location = 'P5'     

    # Indicate to user they can start playing:
    #player_frame_card_label = Label(frame_main_board, text="Your hand", background="red", foreground="white", font=("Arial", 12, "bold"), width=100)
    #player_frame_card_label.grid(row=5, column=0, columnspan=6, padx=5, pady=5)

######################################################################################################################################################################################

def put_12_cards_in_frames ():
    
    #######################################################################################
    # Trump card section:
    #######################################################################################
    
    # Place the trump card in its frame:
    #my_image = resize_card_image(trump_card[0].card_name)
    #trump_label.configure(image=my_image)
    #trump_label.image = my_image 

    #######################################################################################
    # Dealer card section
    #######################################################################################
    my_image = resize_card_image(computer_hand[0].card_name)
    my_image = resize_card_image("back_of_playing_card")
    dealer_frame_card_0_label.configure(image=my_image)
    dealer_frame_card_0_label.image = my_image 

    # Update location so we know which card is in which position on the screen:
    computer_hand[0].card_location = 'D0'

    my_image = resize_card_image(computer_hand[1].card_name)
    my_image = resize_card_image("back_of_playing_card")
    dealer_frame_card_1_label.configure(image=my_image)
    dealer_frame_card_1_label.image = my_image  

    # Update location so we know which card is in which position on the screen:
    computer_hand[0].card_location = 'D1'

    my_image = resize_card_image(computer_hand[2].card_name)
    my_image = resize_card_image("back_of_playing_card")
    dealer_frame_card_2_label.configure(image=my_image)
    dealer_frame_card_2_label.image = my_image 

    # Update location so we know which card is in which position on the screen:
    computer_hand[0].card_location = 'D2'

    my_image = resize_card_image(computer_hand[3].card_name)
    my_image = resize_card_image("back_of_playing_card")
    dealer_frame_card_3_label.configure(image=my_image)
    dealer_frame_card_3_label.image = my_image 

    # Update location so we know which card is in which position on the screen:
    computer_hand[0].card_location = 'D3'

    my_image = resize_card_image(computer_hand[4].card_name)
    my_image = resize_card_image("back_of_playing_card")
    dealer_frame_card_4_label.configure(image=my_image)
    dealer_frame_card_4_label.image = my_image 

    # Update location so we know which card is in which position on the screen:
    computer_hand[0].card_location = 'D4'    

    my_image = resize_card_image(computer_hand[5].card_name)
    my_image = resize_card_image("back_of_playing_card")
    dealer_frame_card_5_label.configure(image=my_image)
    dealer_frame_card_5_label.image = my_image      

    # Update location so we know which card is in which position on the screen:
    computer_hand[0].card_location = 'D5'    

    my_image = resize_card_image(computer_hand[6].card_name)
    my_image = resize_card_image("back_of_playing_card")
    dealer_frame_card_6_label.configure(image=my_image)
    dealer_frame_card_6_label.image = my_image      

    # Update location so we know which card is in which position on the screen:
    computer_hand[0].card_location = 'D6'

    my_image = resize_card_image(computer_hand[7].card_name)
    my_image = resize_card_image("back_of_playing_card")
    dealer_frame_card_7_label.configure(image=my_image)
    dealer_frame_card_7_label.image = my_image      

    # Update location so we know which card is in which position on the screen:
    computer_hand[0].card_location = 'D7'

    my_image = resize_card_image(computer_hand[8].card_name)
    my_image = resize_card_image("back_of_playing_card")
    dealer_frame_card_8_label.configure(image=my_image)
    dealer_frame_card_8_label.image = my_image      

    # Update location so we know which card is in which position on the screen:
    computer_hand[0].card_location = 'D8'

    my_image = resize_card_image(computer_hand[9].card_name)
    my_image = resize_card_image("back_of_playing_card")
    dealer_frame_card_9_label.configure(image=my_image)
    dealer_frame_card_9_label.image = my_image      

    # Update location so we know which card is in which position on the screen:
    computer_hand[0].card_location = 'D9'

    my_image = resize_card_image(computer_hand[10].card_name)
    my_image = resize_card_image("back_of_playing_card")
    dealer_frame_card_10_label.configure(image=my_image)
    dealer_frame_card_10_label.image = my_image      

    # Update location so we know which card is in which position on the screen:
    computer_hand[0].card_location = 'D10'


    my_image = resize_card_image(computer_hand[11].card_name)
    my_image = resize_card_image("back_of_playing_card")
    dealer_frame_card_11_label.configure(image=my_image)
    dealer_frame_card_11_label.image = my_image      

    # Update location so we know which card is in which position on the screen:
    computer_hand[0].card_location = 'D11'
    
    #######################################################################################
    # Player card section
    #######################################################################################

    # Place the player cards in their frames:
    my_image = resize_card_image(player_1_hand[0].card_name)
    player_frame_card_0_label.configure(image=my_image)
    player_frame_card_0_label.image = my_image 
    #player_frame_card_1_label.bind("<Button-1>", player_frame_card_1_click)

    # Update location so we know which card is in which position on the screen:
    player_1_hand[0].card_location = 'P0'

    my_image = resize_card_image(player_1_hand[1].card_name)
    player_frame_card_1_label.configure(image=my_image)
    player_frame_card_1_label.image = my_image 
    #player_frame_card_2_label.bind("<Button-1>", player_frame_card_2_click)

    # Update location so we know which card is in which position on the screen:
    player_1_hand[0].card_location = 'P1'    

    my_image = resize_card_image(player_1_hand[2].card_name)
    player_frame_card_2_label.configure(image=my_image)
    player_frame_card_2_label.image = my_image 
    #player_frame_card_3_label.bind("<Button-1>", player_frame_card_3_click)

    # Update location so we know which card is in which position on the screen:
    player_1_hand[0].card_location = 'P2'    

    my_image = resize_card_image(player_1_hand[3].card_name)
    player_frame_card_3_label.configure(image=my_image)
    player_frame_card_3_label.image = my_image 
    #player_frame_card_4_label.bind("<Button-1>", player_frame_card_4_click)

    # Update location so we know which card is in which position on the screen:
    player_1_hand[0].card_location = 'P3'    

    my_image = resize_card_image(player_1_hand[4].card_name)
    player_frame_card_4_label.configure(image=my_image)
    player_frame_card_4_label.image = my_image 
    #player_frame_card_5_label.bind("<Button-1>", player_frame_card_5_click)

    # Update location so we know which card is in which position on the screen:
    player_1_hand[0].card_location = 'P4'    

    my_image = resize_card_image(player_1_hand[5].card_name)
    player_frame_card_5_label.configure(image=my_image)
    player_frame_card_5_label.image = my_image 
    #player_frame_card_6_label.bind("<Button-1>", player_frame_card_6_click)   

    # Update location so we know which card is in which position on the screen:
    player_1_hand[0].card_location = 'P5'     

    my_image = resize_card_image(player_1_hand[6].card_name)
    player_frame_card_6_label.configure(image=my_image)
    player_frame_card_6_label.image = my_image 
    #player_frame_card_6_label.bind("<Button-1>", player_frame_card_6_click)   

    # Update location so we know which card is in which position on the screen:
    player_1_hand[6].card_location = 'P6' 

    my_image = resize_card_image(player_1_hand[7].card_name)
    player_frame_card_7_label.configure(image=my_image)
    player_frame_card_7_label.image = my_image 

    # Update location so we know which card is in which position on the screen:
    player_1_hand[7].card_location = 'P7'

    my_image = resize_card_image(player_1_hand[8].card_name)
    player_frame_card_8_label.configure(image=my_image)
    player_frame_card_8_label.image = my_image 

    # Update location so we know which card is in which position on the screen:
    player_1_hand[8].card_location = 'P8'

    my_image = resize_card_image(player_1_hand[9].card_name)
    player_frame_card_9_label.configure(image=my_image)
    player_frame_card_9_label.image = my_image 

    # Update location so we know which card is in which position on the screen:
    player_1_hand[9].card_location = 'P9'

    my_image = resize_card_image(player_1_hand[10].card_name)
    player_frame_card_10_label.configure(image=my_image)
    player_frame_card_10_label.image = my_image 

    # Update location so we know which card is in which position on the screen:
    player_1_hand[10].card_location = 'P10'

    my_image = resize_card_image(player_1_hand[11].card_name)
    player_frame_card_11_label.configure(image=my_image)
    player_frame_card_11_label.image = my_image 

    # Update location so we know which card is in which position on the screen:
    player_1_hand[11].card_location = 'P11'

###########################################################################################

def resize_card_image (card):

    # Gets image related to the card and resizes it to fit in the GUI:
    # Reviewed 12/28/2026

    # Global variables which store the card image size:
    global image_width
    global image_height

    # Calculate path to image based on parameter:
    image_path = "./AllFours/PlayingCardImages/" + card + ".png"

    # Open image:
    pil_image = Image.open(image_path)

    # Resize the image and return it:
    resized_image = pil_image.resize((image_width, image_height), Image.Resampling.LANCZOS)
    tk_image = ImageTk.PhotoImage(resized_image)

    return tk_image 

###########################################################################################

def resize_Trump_card_image (card):

    # Gets image related to the Trump card and resizes it to fit in the GUI:
    # Reviewed 12/28/2026

    # Global variables which store the Trump card image size:
    global image_width_trump_card
    global image_height_trump_card

    # Calculate path to image based on parameter:
    image_path = "./AllFours/PlayingCardImages/" + card + ".png"

    # Open image:
    pil_image = Image.open(image_path)

    # Resize the image and return it:
    resized_image = pil_image.resize((image_width_trump_card, image_height_trump_card), Image.Resampling.LANCZOS)
    tk_image = ImageTk.PhotoImage(resized_image)

    return tk_image 

###########################################################################################

#def custom_message_box():

    #popup = Toplevel (root)
    #popup.title ("")
    #popup.geometry ("400x50")

    #popup.transient(root)
    #popup.grab_set()

    #entry = Entry (popup)
    #entry.pack(pady=5)

###########################################################################################

def quit_game():

    # This will close the game window:
    root.destroy() 

###########################################################################################

def start_new_round():

    # For each new round of play, reset all point counters to 0:
    global points_this_round_player
    global points_this_round_computer  

    #global current_round_high_card_value
    global current_round_high_card_name
    global current_round_low_card_value
    global current_round_low_card_name

    global JackHangedBy
    global JackEscapedBy

    global shuffle_button

    JackHangedBy = ""
    JackEscapedBy = ""

    # For each round, reset the points:
    points_this_round_player = 0
    points_this_round_computer = 0

    # For each new round of play, truncate all lists to empty so we can start fresh:
    deck_of_cards.clear()
    used_deck_of_cards.clear()
    player_1_hand.clear()
    computer_hand.clear()
    trump_card.clear()
    board_hand = [None, None]

    #current_round_high_card_value = 0
    current_round_high_card_name = ''
    current_round_low_card_value = 999
    current_round_low_card_name = ''

    # These variables keep track of who captured (hung) a Jack and whose Jack escaped;
    JackHangedBy = ""
    JackEscapedBy = ""

    # At start of every round, restore the original card sizes:
    restore_all_cards_sizes()

    # At the start of every round, hide cards 6-12. They are only used after a user "begs" for 6 more cards:
    hide_cards_6_to_12()

    # Enable the shuffle button during the start of every new round. Also disable the "beg"button:
    shuffle_button.grid()
    beg_button.grid_remove()

    # Clear the board for the next round of play:
    clear_board_for_next_round()

    # Create a new deck of cards:
    create_new_deck()
  
    # Deal the cards to all players:
    deal_cards()

    # Allow user to kick the Trump card:
    #messagebox.showinfo ("Trump Card", "Click to kick the Trump card!")

    # During the 1st turn, the computer is the dealer and gets to kick the trump card:
    kick_trump_card('COMPUTER')

    #####################################################custom_message_box()

    # Place cards in the frames:
    put_6_cards_in_frames()

    # Disable the shuffle button during the start of every new round. Also enable the beg button:
    shuffle_button.grid_remove()
    beg_button.grid()

    # Player gets 1st turn to play:
    play_turn ('PLAYER1')

######################################################################################################################################
# Main program:
######################################################################################################################################

# Create  "All Four"s game application:
create_application()

# Create frames to hold the cards:
create_frames_and_buttons()

# Hide cards 6 to 12:
hide_cards_6_to_12()

# Start application:
root.mainloop()


