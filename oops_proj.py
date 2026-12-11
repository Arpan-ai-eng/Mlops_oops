class chutbook:
  def __init__(self):
    self.username = ''
    self.password = ''
    self.loggedin = False
    self.menu() # automaticalluy call the constructor
    
  def menu(self):
    user_input = input("""Welcome to chutbook
                       1. press 1 to signup
                       2. press 2 to signin
                       3. press 3 to write a post
                       4. press 4 to message a friend
                       5. press any other key to exit
""")
    if user_input == '1':
      self.signup() # when we press 1 then signup opens
    elif user_input == '2':
      self.signin() # when we press 2 
    elif user_input == '3':
      self.post() # when we press 3 
    elif user_input == '4':
      self.sendmsg()
    else:
      exit()
      

  def signup(self):
    email = input("Enter your email here :")
    password = input("Set your password here :")
    self.username = email    
    self.password = password    
    print("Completed signed successfully")
    print("\n")
    self.menu() # again go to main menu
    
  def signin(self):
    if self.username == '' and self.password == '': # if we see that nothing is there so go back to signup menu
      print("Please signup first")
      print("Going to signup option for username and password")
      self.signup()
      return 
    uname = input("Enter username/email here :")
    pwd = input("Enter password here :")
    # if username and password is same so show that its successful
    if self.username == uname and self.password == pwd:
      print("You have successfully signed in")
      # make the logged in true
      self.loggedin = True
    else:
      print("Wrong credential please try again")
      self.signin()
      return
      # it ends there only
    self.menu() # if wrong then again go to main menu

  def post(self):
    if self.loggedin == True:
      txt = input("Enter your message here : ")
      print(f"following content has been posted {txt}")
      # if user is not signed in and still needs to post then
    else:
      print("Signin first")
      self.signin() # again try to signin
      return
    self.menu()
    
  def sendmsg(self):
    if self.loggedin == True:
      txt = input("Enter the message you want to send : ")
      frnd = input("Enter the name of the friend : ")
      print(f"Your message has been send to {frnd}")
    else:
      print("Signin first")
      self.signin() # again try to signin
      return
    self.menu()
 # obj = chutbook() 