class SmartPhone:
    def __init__(self,owner_name):
        self.owner = owner_name
        self.battery = 100
        print(f"Phone created for owner : {self.owner}")

    def use_app_name(self,app_name):
        self.battery = self.battery - 10
        print(f'{self.owner} phone has used the app {app_name} and percentage of battery remaining is {self.battery}')

anand_sp = SmartPhone("Anand")
exp_sp = SmartPhone("expert")

anand_sp.use_app_name("Perf")