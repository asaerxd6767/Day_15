class Email_Check:
    @staticmethod
    def is_valid(name): # will return bool
        return "@" in name and name.endswith(".com")    # Two Conditions