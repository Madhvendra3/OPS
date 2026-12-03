class myclass:
    __privateVar = 27;

    def _privmeth(self):
        print("I am inside myclass.")

    def hello(self):
            print("private variable value: ",myclass.__privateVar)
    myclass = _privmeth()
    myclass.hello()
    myclass.__privmeth        
