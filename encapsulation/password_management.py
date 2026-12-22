class User:
    def __init__(self, username, email, password):
        self.username = username  # Public
        self._email = email  # Protected
        self.__password = password  # Private

    def check_pass(self, password):
        """ Public Method for checking password """
        return self.__password == password

    def __valid_pass(self, password):
        """ Private Method - for class"""
        return len(password) >= 8

    def change_pass(self, old_pass, new_pass):
        if self.__password == old_pass:
            if self.__valid_pass(new_pass):
                self.__password = new_pass
                return "Password Changed"
            return "Password is weak"
        return "Old password is uncorrected"


# Usage
user = User("mohammad", "mohammad@gmail.com", "QAZ123455")

print(user.username)
print(user._email)
# print(user_password)  # Error
print(user.check_pass("QAZ123455"))

print(user.change_pass("QAZ123455", "laf,vokfokdo"))