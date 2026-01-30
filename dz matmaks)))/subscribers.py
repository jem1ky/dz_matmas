from abc import ABC, abstractmethod
import constants

class Subscriber(ABC):
    def __init__(self, name, interests=None):
        self.name = name
        self.interests = interests if interests else [constants.NEWS_TYPE_ALL]
    
    @abstractmethod
    def update(self, news_type, news):
        pass
    
    def is_interested_in(self, news_type):
        return constants.NEWS_TYPE_ALL in self.interests or news_type in self.interests

class EmailSubscriber(Subscriber):
    def __init__(self, name, interests=None):
        super().__init__(name, interests)
    
    def update(self, news_type, news):
        print(f"Email ({self.name}): Получена новость [{news_type}]: {news}")

class SMSSubscriber(Subscriber):
    def __init__(self, name, interests=None):
        super().__init__(name, interests)
    
    def update(self, news_type, news):
        print(f"SMS ({self.name}): Новое сообщение [{news_type}]: {news}")

class PushSubscriber(Subscriber):
    def __init__(self, name, interests=None):
        super().__init__(name, interests)
    
    def update(self, news_type, news):
        print(f"Push ({self.name}): Уведомление [{news_type}]: {news}")