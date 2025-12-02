class Kompyuter :
    def __init__(self,nomi,rangi):
        self.nomi=nomi
        self.rangi=rangi
    def __str__(self):
        return f"{self.nomi} {self.rangi}  shu rangda"

kompyuter1=Kompyuter("hp","oq")
print(kompyuter1)

class Planshet(Kompyuter) :
    def __init__(self, nomi, rangi):
        super().__init__(nomi, rangi)
Planshet1=Planshet("iphone", "oq")
class Noutbook(Kompyuter) :
    def __init__(self, nomi, rangi):
        super().__init__(nomi, rangi)
    
noutbook1=Noutbook("Acer", "qora")
print(noutbook1)
class Xodim :
    def __init__(self,kasbi,fee):
        self.kasbi=kasbi
        self.fee=fee
    def __str__(self):
        return f"{self.kasbi} {self.fee} shuncha oylik oladi"
xodim1=Xodim("ish boshqaruvchi", 7999)
print(xodim1)

class Menejer(Xodim) :
    def __init__(self, kasbi, fee):
        super().__init__(kasbi, fee)

menejer1=Menejer("menejer", 95555) 


class Dasturchi(Xodim) :
    def __init__(self, kasbi, fee):
        super().__init__(kasbi, fee)
dasturchi1=Dasturchi("Dasturchi",9999)
print(dasturchi1)


class Transport :
    def __init__(self,tezligi,seats,narxi):
        self.tezligi=tezligi
        self.seats=seats
        self.narx=narxi
    def __str__(self):
        return f'{self.tezligi} tezligi shuncha {self.seats}  joylar soni shuncha {self.narx} narxi shuncha'
    
class Avtobus(Transport) :
    def __init__(self, tezligi, seats, narxi):
        return super().__init__(tezligi, seats, narxi)
    def __str__(self):
        return super().__str__()
avtobus1=Avtobus(120,30,1700)
print(avtobus1)

class Samalyot(Transport) :
    def __init__(self, tezligi, seats, narxi):
        return super().__init__(tezligi, seats, narxi)
    def __str__(self):
        return super().__str__()
samalyot1=Samalyot(900,660,250000)
print(samalyot1)

class Football_team :
    def __init__(self,players,price,league):
        self.players=players
        self.price=price
        self.league=league
    def __str__(self):
        return f"oyinchilar soni {self.players} nafar,umumiy narxi {self.price},ligasi: {self.league}"
football=Football_team(26,"5 mlrd $", "La liga")
print(football)

class Club(Football_team):
    def __init__(self, players, price, league):
        super().__init__(players, price, league)
    def __str__(self):
        return super().__str__()
club1=Club(26,"4 mlrd $", "premier league")
print(club1)
    
class Coach(Football_team):
    def __init__(self, players, price, league,coach):
        super().__init__(players, price, league)
        self.coach=coach

    def __str__(self):
        return f"{super().__str__()} murabiyi {self.coach} "
coach1=Coach(26,"2mlrd $", "seria a","Luciano Spalletti")
print(coach1)