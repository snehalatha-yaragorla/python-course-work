from abc import ABC,abstractmethod               # social media
class social_media:
    @ abstractmethod                             # abstactmethods
    def msg(self):                               #  msgs, calls, status, settings 
        pass                                     # unique
    @ abstractmethod                             # whatsapp - contacts, payment, communities
    def calls(self):                             # instagram - reels, posts, followers 
        pass
    @ abstractmethod
    def status(self):
        pass
    @ abstractmethod
    def settings(self):
        pass
class whatsapp(social_media):
    def msg(self):
        print("whats app message")
    def calls(self):
        print("whats app call")
    def status(self):
        print("whats app status")
    def settings(self):
        print("whats app settings")
    def contacts(self):
        print("whats app contacts")
    def payment(self):
        print("whats app payments here")
    def communities(self):
        print("whats app community")
class instagram(social_media):
    def msg(slef):
        print("msg from insta")
    def calls(self):
        print("call from insta")
    def status(self):
        print("insta story")
    def settings(self):
        print("instagram settings")
    def reels(self):
        print("new reel is posted")
    def post(self):
        print("new post is updared")
    def followers(self):
        print("you have a new follower")
user1 = whatsapp()
user1.settings()
user1.msg()
user1.calls()
user1.status()
user1.communities()
user1.payment()

user2 = instagram()
user2.followers()
user2.reels()
user2.status()
user2.msg()

# classes -  product,customer,order,payment,cart
# library
# online shopping
# hospital management system
# vehicle rental
# movie ticket booking

# restaurent 
# attributes :- restaurent_name,address,menu(key:value),timmings
# methods :- take_oreder(),assigning_order_to_delivery_agent(),get_payments(),prepare_food()
# customer 
# attributes :- customer_name,mobile_no,location,orders(key:value)
# methods :- place_order(),pay(),recieve_order()
# orders 
# inheritance - (customer,restaurent,payments)
# attributes :- oredr_id,count
# methods :- list_of_orders()
# delivery 
# inheritance - (restaurent,customer)
# attributes :- da_name,
# methods :- delivery(),pick_item()
# payments - 
# attributes :- payment_id,payment_date_time,payment_mode,invoaice_id
# methods :- 