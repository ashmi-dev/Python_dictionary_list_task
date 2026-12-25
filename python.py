# student={
#     "ashmi":90,
#     "jaee":89,
#     "om":30,
#     "rohit":32,
#     "ayush":45,
#     "rani":55,
#     "piyush":88
# }

# def display_student_info():
#     for name,marks in student.items():
#         print(f"name is{name} has scores {marks}")
        
# display_student_info()        
        
            
#  #now categorise the student based on their marks
 
# def display_pass_or_fail():
#      for name,marks in student.items():
#          if marks>=50:
#              print(f"name is{name} has scored {marks}")
#          else:
#              print(f"name is {name} has scored {marks} and is fail")
             

# passed={}
# fail={}
# for name,marks in student.items():
#     if marks>=35:
#         passed[name]=marks
#     else:
#         fail[name]=marks
# print(f"the student who passed exam are:")
# print(passed)
# print(f"student who fail the exam are:")
# print(fail)


# student={"jaee":89,
#          "ashmi":80,
#          "ketan":90,
#          "om":44,
#          "siya":33,
#          "mahesh":55,
#          "rohit":32,
#          "lanke":31}

# def display_student_info():
#     for name,marks in student.items():
#         print(f"name is{name} has scored{marks}")
        
# display_student_info()
    
    

# def display_pass_or_fail():
#     for name,marks in student.items():
#         if marks >=50:
#             print(f"name is {name} has scored {marks} pass exam")
#         else:
#             print(f"name is {name}has scored {marks} fail exam")
            
# display_pass_or_fail()            
 
 
# pass={}
# fail={}
# for name,marks student.items():
#     if marks >= 35:
#         pass[name]=marks
#     else:
#         fail[name]=marks
# print(f"name od student who pass exam:")
# print(passed)
# print(f"name of student who fail exam:")
# print(fail)
        
    


#current affiar

# current={
#     "goverment":55,
#     "sports":33,
#     "agriculture":90,
#     "education":33,
#     "forest":90,
#     "river":55,
#     "ngos":88,
#     "technolgys":33,
#     "envorment":55,
#     "cybersecurity":99
# }

# def display_topics():
#     for name,score in current.items():
#         print(f"topic name is {name} and score are {score}")
        
# display_topics()        
    
#  # highest score
 
# highest = 0

# for marks in student.values():
#     if marks > highest:
#         highest = marks

# print("Highest score is:", highest)
    
# #lowest score

# lowest=100
# for marks in student.values():
#     if marks < lowest:
#         lowest = marks
# print("lowest score is:",lowest)

# #average 

# def display_average(score):
#     return sum(score) / len(score)

# score = [8, 6, 9, 7, 10]
# print(display_average(score))

# #6. Create a function to display topics having a score greater than 70.

# def greater_score():
#     for topic,score in current.items():
#         if score > 70:
#             print(topic,score)
            
# greater_score()         
           
# def main():
#     print("Complete Report")
    
#     print("Average Score:", display_average(list(current.values())))
    
#     print("Topics with score greater than 70:")
#     greater_score()


                        
#company 

# company={
#     "tcs":800000,
#     "infocys":700000,
#     "uber":400000,
#     "techno":500000,
#     "amazon":300000,
#     "google":700000,       
# }  

# def display_price():
#     for stock,price in company.items():
#         print(f"name is :{stock} and price :{price} ")
# display_price()  


# highest = 0

# for stock_price in company.values():
#     if stock_price > highest:
#         highest = stock_price

# print("Highest stock price:", highest)



# lowest = list(company.values())[0]

# for stock_price in company.values():
#     if stock_price < lowest:
#         lowest = stock_price

# print("Lowest stock price:", lowest)

# # def average_price(company):
# #     total=0
# #     for price in company.values():
# #         total=total+price
# return total/len(company)
        
# def average(company):
#     total = 0
#     for price in company.values():
#         total = total + price
# return total / len(company)       

# def display_classify():
#     for stock,price in company.items():
#         if price >=500000:
#             print(name,"high")
            
#         elif price>=300000:
#             print(name,"midium")
#         else:
#             print(name,"low")
            
# def classify(company):
#     for name, price in company.items():
#         if price >= 500000:
#             print(name, "- High")
#         elif price >= 300000:
#             print(name, "- Medium")
#         else:
#             print(name, "- Low")   

# player={
#     "rahul":22,
#     "ishan":33,
#     "abhishek":90,
#     "shubnam":60,
#     "dhoni":34,
#     "sai":44,
#     "sachin":90,
#     "kl":33,
#     "rohit":45,
#     "krunal":88,
    
    
# }   

# def display_score():
#     for name, score in player.items():
#         print(f"name is {name} score:{score}")     
# display_score()        


# def highest_score():
#     name=max(player,key=player.get)
#     print(f"highest score {name} scored {player[name] }runs")

# #highest_score()
  
             
# highest = 0

# for score in player.values():
#     if score > highest:
#         highest = score

# print("Highest score:", highest)


# lowest = list(player.values())[0]

# for score in player.values():
#     if score < lowest:
#         lowest=score
# print("lower score:",lowest)  


# def average():
#     average=sum(player.values())/len(player)
#     print(f"average:{average}")
    
# average()    
 

# def above_avg():
#     average = sum(player.values()) / len(player)

#     for name, score in player.items():
#         if score > average:
#             print(f"{name}: {score}")
# above_avg()
    
    
# def main():
#     average()
#     above_avg()
# main()   

# cities_temp = {
#     "Mumbai": 32,
#     "Delhi": 36,
#     "Bengaluru": 26,
#     "Chennai": 34,
#     "Kolkata": 33,
#     "Hyderabad": 31,
#     "Pune": 28,
#     "Ahmedabad": 38,
#     "Jaipur": 35,
#     "Lucknow": 30
# }

# print(cities_temp)
    
# def average():
#     average=sum(cities_temp.values())/len(cities_temp)
#     print(f"average:{average}")
# average()    
    
    
# def hottest():
#    name=max(cities_temp,key=cities_temp.get)
#    print(f"highest temp:{name}")
# hottest()
   
# def coolest():
#     name=min(cities_temp,key=cities_temp.get)
#     print(f"coolest tempreture:{name}")
# coolest()

# def temp():
#     name=max(cities_temp,key=cities_temp.get)
#     print(f"maximum temp:{cities_temp[name]}")
#     name=min(cities_temp,key=cities_temp.get)
#     print(f"minimum temp:{cities_temp[name]}")
# temp()    

# def main():
#     print("whether data analyzer")
#     average()
#     hottest()
#     coolest()
#     temp()
# main()

# votes = {
#     "Narendra Modi": 420,
#     "Rahul Gandhi": 355,
#     "Mamata Banerjee": 215,
#     "Arvind Kejriwal": 190,
#     "M. K. Stalin": 165
# }

# # print(survey_votes)

# def total():
#     return sum(votes.values())
# total()

# def percentage():
#     total = sum(votes.values())
#     for name in votes:
#         print(name, ":", votes[name] * 100 / total)

# percentage()     
    

# def highest():
#     name=max(votes,key=votes.get)
#     print(f"maximum votes:{votes[name]}")
# highest()

# def lowest():
#     name=min(votes,key=votes.get)
#     print(f"minimum votes:{votes[name]}")
# lowest()    

# def rank_candidates():
#     result = sorted(votes, key=votes.get, reverse=True)

#     rank = 1
#     for name in result:
#         print(rank, name,votes[name], "votes")
#         rank += 1

# rank_candidates()

# emp = {
#     "Maharashtra": 4.5,
#     "Gujarat": 3.2,
#     "Rajasthan": 5.8,
#     "Kerala": 6.1,
#     "Punjab": 7.0
# }

# def display():
#     for name,rate in unemployment.items():
#         print(f"name :{name} state {rate}")
# display()        

# def average():
#     average=sum(emp.values())/len(emp)
#     print(f"average:{average}")
# average()

# def highest():
#     name=max(emp,key=emp.get)
#     print(f"highest value:{name}")   
# highest()   

# def lowest():
#     name=min(emp,key=emp.get)
#     print(f"lowest :{name}") 
# lowest()  

# def classify():
#     for state in emp:
#         if emp[state]<4:
#             print(state,"low")
#         elif emp[state]<=6:
#             print(state,"medium")
#         else:
#             print(state,"high")
        
# classify()        
     
# people = {
#     "Maharashtra": 12.5,
#     "Uttar Pradesh": 20.0,
#     "Bihar": 12.8,
#     "West Bengal": 10.0,
#     "Madhya Pradesh": 8.5,
#     "Tamil Nadu": 7.6,
#     "Rajasthan": 8.1,
#     "Gujarat": 6.9,
#     "Karnataka": 6.7,
#     "Kerala": 3.5
# }

# print(population)


# def total():
#     total=sum(population.values())
#     print(f"total population:",total) 
# total()

# def average():
#     average=sum(population.values())/len(population)  
#     print(f"total population:{average}") 
    
# average()        

# def highest():
#     name=max(population,key=population.get)
#     print(f"highest:{name}")
# highest()

# def lowest():
#     name=min(population,key=population.get)
#     print(f"lowest:{name}")
# lowest()        


# def limit():
#     for state in population:
#         if population[state] >= 10:
#             print(state)
# limit()  

# def sort():
#     for state in sorted(population,key=population.key):
#         print(state,population[state]) 
 
# sort()    

# revenue = {
#     "Tata": 150000,
#     "Reliance": 200000,
#     "Infosys": 80000,
#     "Wipro": 60000,
#     "HDFC": 90000
# }

# print(revenue)
 
# def total():
#     total=sum(revenue.values())
#     print("total revenew:",total)
# total()   

# def average():
#     average=sum(revenue.values())/len(revenue)
#     print(f"average:,{average}")
# average()    

# def highest():
#     name=max(revenue,key=revenue.get)
#     print(f"highest revenew:{name}")
# highest()    

# def lowest():
#     name=min(revenue,key=revenue.get)
#     print(f"lowest revenue:{name}")
# lowest()   


# def classify():
#     for name in revenue:
#         if revenue [name]<20000:
#             print(name,"low")
#         elif revenue[name]<50000:
#             print(name,"medium")
#         else:
#             print(name,"high")    
# classify()

# prices = {
#     "Bitcoin": 118000,
#     "Ethereum": 3800,
#     "Binance Coin": 750,
#     "Solana": 190,
#     "Cardano": 0.85,
#     "Ripple": 2.50,
#     "Dogecoin": 0.25
# }

# print(prices)

# def display():
#     for name,price in prices.items():
#         print(f"name :{name} anmd price: {price}")
# display()  

# def highest():
#     name=max(prices,key=prices.get)
#     print(f"maximum price:{name}")
# highest()    

# def lowest():
#     name=min(prices,key=prices.get) 
#     print(f"minimum price:{name}") 
# lowest()

# def average():
#     average=sum(prices.values())/len(prices)
#     print(f"average:{average}")  
# average()


# def main():
#     display()
#     highest()
#     lowest()
#     average()
# main()


# marks = {
#     "Alice": 92,
#     "Bob": 85,
#     "Charlie": 78,
#     "David": 88,
#     "Emma": 95
# }

# print(marks)

# def total():
#     total=sum(marks.values())
#     print(f"total:{total}")
# total()

# def average():
#     average=sum(marks.values())/len(marks)
#     print(f"average:{average}") 
# average()


# def topper():
#     name=max(marks,key=marks.get)
#     print(f"topper:{name}") 
# topper()


# def lowest():
#     name=min(marks,key=marks.get)
#     print(f"lowest:{name}")
# lowest()

# def grade():
#     for name in marks:
#         if marks[name]>=90:
#             print(name,"A")
#         elif marks[name]>=70:
#             print(name,"B")
#         else:
#             print(name,"C")    
# grade()
 
# quiz = {
#     "What is the capital of India?": "New Delhi",
#     "Who is known as the Father of the Nation in India?": "Mahatma Gandhi",
#     "Which planet is called the Red Planet?": "Mars",
#     "What is the largest ocean in the world?": "Pacific Ocean",
#     "How many continents are there on Earth?": "7",
#     "What is the national animal of India?": "Tiger",
#     "Who wrote the Indian National Anthem?": "Rabindranath Tagore",
#     "Which is the largest mammal in the world?": "Blue Whale",
#     "What is the chemical symbol of water?": "H2O",
#     "How many days are there in a leap year?": "366"
# }

# print(quiz)

# def display():
#     for question,answer in quiz.items():
#         print(f"qustion :{question}")
# display()

# economy = {
#     "GDP Growth (%)": 6.8,
#     "Inflation (%)": 5.2,
#     "Unemployment (%)": 7.8,
#     "Exports (Billion USD)": 450,
#     "Imports (Billion USD)": 720,
#     "Industrial Growth (%)": 4.5
# }


# def display():
#     for indicator,value in economy.items():
#         print(f"indicator:{indicator}and value{value}")
# display()        


# def average():
#     average=sum(economy.values())/len(economy)
#     print(f"average:{average}")  
# average()  

# def highest():
#     name=max(economy,key=economy.get) 
#     print(f"highest:{name}and value{economy[name]}") 
# highest()  

# def lowest():
#     name= min(economy,key=economy.get)
#     print(f"lowest:(name)and value{economy[name]}")
# lowest()    
    
# def classify():
#     for name in economy:
#         if economy [name]<5:
#             print(name,"low")
#         elif economy[name]<7:
#             print(name,"medium")
#         else:
#             print(name,"high")    
# classify()

        
# movies = {
#     "Pushpa 2": {
#         "OTT": "Netflix",
#         "Rating": 8.2,
#         "Language": "Telugu"
#     },
#     "Jawan": {
#         "OTT": "Netflix",
#         "Rating": 7.8,
#         "Language": "Hindi"
#     },
#     "RRR": {
#         "OTT": "Disney+ Hotstar",
#         "Rating": 8.8,
#         "Language": "Telugu"
#     },
#     "KGF Chapter 2": {
#         "OTT": "Amazon Prime Video",
#         "Rating": 8.4,
#         "Language": "Kannada"
#     },
#     "12th Fail": {
#         "OTT": "Disney+ Hotstar",
#         "Rating": 9.0,
#         "Language": "Hindi"
#     }
# }


# print("Movie and OTT Data\n")

# for movie, details in movies.items():
#     print("Movie:", movie)
#     print("OTT:", details["OTT"])
#     print("Rating:", details["Rating"])
#     print("Language:", details["Language"])
#     print()

# def highest():
#     name=max(movies,key=movies.get)
#     print(f"highest rated:{name}")
# highest()

# def lowest():
#     name=min(movies,key=movies.get)
#     print(f"lowest rate movies:{name}")
# lowest()

# def highest():
#     name = max(movies, key=movies.get)
#     print(f"highest rated:{name}")
# highest()

# def lowest():
#     name = min(movies, key=movies.get)
# lowest()
    

# jobs = {
#     "Data Analyst": 60000,
#     "Data Scientist": 12000,
#     "Machine Learning Engineer": 15000,
#     "Data Engineer": 14000,
#     "AI Engineer": 18000,
#     "Business Analyst": 80000
# }

# def display():
#     for roles,salary in jobs.items():
#         print(f"roles:{roles} jobs:{salary}")
# display()        


# def average():
#     name=sum(jobs.values())/len(jobs)
#     print(f"average:{name}")
# average()    
    
 
                 
# def highest():
#        name=max(jobs,key=jobs.get)
#        print(f"highest:{name}") 
# highest() 

# def lowest():
#     name=min(jobs,key=jobs.get)
#     print(f"lowest:{name}")  
# lowest()   
          
# def find_range():
#     highest = max(jobs.values())
#     lowest = min(jobs.values())
#     return highest - lowest

# print("Range:", find_range())          

# student={"ravi":90,
#         "rohit":89,
#         "om":90,
#         "ayush":80
    
# }
# def highest():
#      name=max(student,key=student.get)
#      print(f"highest score:{name} and score:{student[name]}")
# highest()    

# def high():
            