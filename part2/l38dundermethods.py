# => Dunder Methods  

from typing import Self

class Article: 
    def __init__(self,title:str,rating:int) -> None: # Dunder Methods  
        self.title = title 
        self.rating = rating 

    def __len__(self) -> int:   # Dunder Methods  
        return self.rating

    def __add__(self,other:Self) -> Self :
        combineedtitle:str = f'{self.title} & {other.title}'
        combinedrating: int = self.rating + other.rating
        return Article(combineedtitle,combinedrating)


def main() -> None:                                             # function , outside of the class
    sport: Article = Article("This is sport article",3) 
    news : Article = Article("This is news article",5)

    print(sport.title)
    print(len(sport)) # 3

    print(news.title)
    print(len(news)) # 5
    # print(news.__len__()) # 5 , not recommended

    mixarticles : Article = sport + news 
    print(mixarticles)
    print(mixarticles.title) # This is sport article & This is news article
    print(mixarticles.rating) # 8


if __name__ == "__main__":
    main()


# => __eq__ 

from typing import Self 

class Mobile:
    def __init__(self,brand:str,price:int,color:str) -> None:
        self.brand = brand 
        self.price = price 
        self.color = color 

    def __eq__(self,other:Self) -> bool : 
        print("Current = ",self.__dict__)
        print("Other = ",other.__dict__)
        return self.__dict__ == other.__dict__ 


def main() -> None:                                             # function , outside of the class
    mob1: Mobile = Mobile("Oppo",300,"blue") 
    mob2 : Mobile = Mobile("Oppo",300,"blue")

    print(mob1)
    print(mob2)
    print(mob1 == mob2)


if __name__ == "__main__":
    main()

