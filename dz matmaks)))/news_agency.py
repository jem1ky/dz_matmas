class NewsAgency:
    def __init__(self, name):
        self.name = name
        self._subscribers = []
        print(f"Новостное агентство '{name}' создано.")
    
    def add_subscriber(self, subscriber):
        if subscriber not in self._subscribers:
            self._subscribers.append(subscriber)
            print(f"Подписчик {subscriber.name} успешно добавлен.")
    
    def remove_subscriber(self, subscriber):
        if subscriber in self._subscribers:
            self._subscribers.remove(subscriber)
            print(f"Подписчик {subscriber.name} успешно удален.")
        else:
            print("Подписчик не найден.")
    
    def notify_subscribers(self, news_type, news):
        if not self._subscribers:
            print("Нет активных подписчиков.")
            return
        
        print(f"Рассылка новости типа '{news_type}': {news}")
        interested_count = 0
        
        for subscriber in self._subscribers:
            if subscriber.is_interested_in(news_type):
                subscriber.update(news_type, news)
                interested_count += 1
        
        if interested_count == 0:
            print("Ни один подписчик не интересуется этим типом новостей.")