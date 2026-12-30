class MyListener:
    def __init__(self, name):
        self.name = name

    def __call__(self, cls):
        cls.listener_name = self.name
        return cls


@MyListener(name="Ridwan")
class MyService:
    def __init__(self):
        print(self.listener_name)

service = MyService()

