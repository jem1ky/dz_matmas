from news_agency import NewsAgency
from subscribers import EmailSubscriber, SMSSubscriber, PushSubscriber
import constants
import strings

def main():
    agency = NewsAgency("Россия Сегодня")
    
    alice = EmailSubscriber("Алиса", [constants.NEWS_TYPE_WEATHER, constants.NEWS_TYPE_SPORTS])
    bob = SMSSubscriber("Боб", [constants.NEWS_TYPE_SPORTS])
    charlie = PushSubscriber("Чарли", [constants.NEWS_TYPE_ALL])
    
    print("\n" + "="*50)
    print("Демонстрация паттерна Observer")
    print("="*50)
    
    agency.add_subscriber(alice)
    agency.add_subscriber(bob)
    agency.add_subscriber(charlie)
    
    print("\n--- Публикация новости о погоде ---")
    agency.notify_subscribers(constants.NEWS_TYPE_WEATHER, "Сегодня солнечно! Температура +25°C")
    
    print("\n--- Публикация новости о спорте ---")
    agency.notify_subscribers(constants.NEWS_TYPE_SPORTS, "Наша сборная выиграла чемпионат!")
    
    print("\n--- Отписка Боба ---")
    agency.remove_subscriber(bob)
    
    print("\n--- Публикация политической новости ---")
    agency.notify_subscribers(constants.NEWS_TYPE_POLITICS, "Состоялись важные переговоры")
    
    print("\n--- Публикация общей новости ---")
    agency.notify_subscribers("general", "Сегодня праздничный день")

if __name__ == "__main__":
    main()