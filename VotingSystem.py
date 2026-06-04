import sys 
def admin_login(): 
    username = input("Enter your login Username: ") 
    password = input("Enter your login Password: ") 
     
    if username == "ADMINO_OVS" and password == "ADMN_1234":    
        admin_menu() 
    else: 
        print("Invalid Admin Credentials....!")    
 
def admin_menu(): 
    while True: 
        print("\n<.>-----------<<<<<<<<<<<--- ADMIN MENU --->>>>>>>>>>>-----------<.>") 
        print("1. Add Candidate-") 
        print("2. View Candidates-")  
        print("3. Add new Voters-")  
        print("4. View Voterlist-") 
        print("5. View Results-") 
        print("6. Logout-")                            
        print("7. Can voters START Voting-")           
        choice = str(input("Enter choice: ")) 
        if choice =='1': 
              add_candidate()           
        elif choice == '2': 
              view_candidates() 
        elif choice == '3': 
              add_voters() 
        elif choice == '4': 
            view_voterlist()   
        elif choice == '5': 
            view_results()       
        elif choice == '6': 
            print(">-----LOGGING OUT-----<") 
            sys.exit() 
        elif choice == '7': 
            start_voting() 
        else: 
            print("Invalid Choice.....!")   
 
 
def add_candidate(): 
    print("You are ADMIN that means you know about Names of Candidate") 
    print("If there is Duplicate-Name then do some modifications over it") 
    name = input("Enter the Name of Candidate: ") 
    candidatelist = open("candidatelist.txt", "a") 
    candidatelist.write(" " +name + "\n")                                  
    candidatelist.close() 
    print("***---Candidate Added Successfully---***") 
 
def add_voters():  
    print("Please Enter Name in the form of \n Username123,Password123,0 \n note: ,0 is mandatory to write") 
    name = input("Enter the Name of Voter: ").strip() 
    username = name.split(",")[0] 
 
    try: 
        with open("voters.txt", "r") as f: 
            existing_users = [line.strip().split(",")[0] for line in f.readlines()] 
    except FileNotFoundError: 
        existing_users = [] 
 
    if username in existing_users: 
        print("This voter username already exists. Please enter another modified username.") 
    else: 
        with open("voters.txt", "a") as f: 
            f.write(name + "\n") 
        print("***---Voter Added Successfully---***") 
 
def view_voterlist(): 
    print("\n<<<<<|>--- VOTERS ---<|>>>>>") 
    voterlist= open("voters.txt", "r") 
    voters = voterlist.readlines() 
    voterlist.close()                                                  
    Sr_num = 1 
    for name in voters: 
        print(str(Sr_num) + "." + name.strip())                            
        Sr_num = Sr_num + 1 
 
def view_candidates(): 
    print("\n<<<<<|>--- CANDIDATES ---<|>>>>>") 
    candidatelist= open("candidatelist.txt", "r") 
    candidates = candidatelist.readlines() 
    candidatelist.close()                                                  
    Sr_num = 1 
    for name in candidates: 
        print(str(Sr_num) + "." + name.strip())                            
        Sr_num = Sr_num + 1         
 
def start_voting(): 
    print("-----*****-| VOTER LOGIN |-*****-----") 
    voter_login() 
     
def view_results(): 
    try: 
        with open("votes.txt", "r") as votes_file: 
            votes = [] 
            for line in votes_file: 
                fileparts = line.strip().split(",") 
                if len(fileparts) == 2: 
                    votes.append(fileparts[1]) 
 
        if not votes: 
            print("No Votes have been Cast yet.") 
            return 
 
        results = {} 
        for candidate in votes: 
            if candidate in results: 
                results[candidate] += 1 
            else: 
                results[candidate] = 1 
 
        print("\n<<<<<>--- Voting Results ---<>>>>>") 
        for candidate, count in results.items(): 
            print(f"{candidate}: {count} votes") 
 
        max_votes = max(results.values()) 
        winners = [candidate for candidate, count in results.items() if count == max_votes] 
 
        if len(winners) == 1: 
            print(f"\n|*|*|*|*|*| Winner: {winners[0]} with {max_votes} votes |*|*|*|*|*|") 
        else: 
            print("\n***** It's a tie between: *****") 
            for winner in winners: 
                print(f"- {winner} ({max_votes} votes)") 
 
    except FileNotFoundError: 
        print("No votes file found.") 
    except Exception as e: 
        print("An error occurred:", e) 
 
def vote(username): 
    print("\n<|><|><|><|><|>--- CANDIDATES ---<|><|><|><|><|>") 
    try: 
        candidate_file = open("candidatelist.txt", "r") 
        candidates = candidate_file.readlines() 
        candidate_file.close() 
 
        for cndts in range(len(candidates)): 
            print(str(cndts+1) + ". " + candidates[cndts].strip()) 
 
        choice = int(input("Enter Candidate number to Vote: ")) 
        if choice >= 1 and choice <= len(candidates): 
            selected = candidates[choice - 1].strip() 
            file = open("votes.txt", "a")                         
            file.write(username + "," + selected + "\n") 
            file.close() 
            print("Vote Submitted Successfully---***") 
        else: 
            print("Invalid number.....!") 
    except: 
        print("No candidates found...try again..") 
        
def voter_login(): 
    username = str(input("Enter your Username: ")) 
    password = str(input("Enter your Passwornd: ")) 
    found = False 
    voterlist = open("voters.txt", "r") 
    voters = voterlist.readlines() 
    voterlist.close() 
 
    indexnumber = 0 
    for voter in voters: 
        votersinfile = voter.strip().split(",") 
        user = votersinfile[0] 
        passs = votersinfile[1] 
        voted = votersinfile[2] 
        if user == username and passs == password:           
            found = True              
            if voted == "1": 
                print("{---You have Already Voted---}") 
                start_voting() 
            else: 
                vote(username) 
                voters[indexnumber] = user + "," + passs + ",1\n" 
                break 
        indexnumber = indexnumber + 1 
         
    if found: 
        voterlist = open("voters.txt", "w") 
        voterlist.writelines(voters) 
        voterlist.close() 
        start_voting() 
    else: 
        print("Invalid Credentials...!") 
        admin_login() 
 
def main_menu(): 
    while True: 
        print("\n-:<><><><><><><><><><><><><> ONLINE VOTING SYSTEM <><><><><><><><><><><><><>:-") 
        print("-----*****-| ADMIN LOGIN |-*****-----") 
        admin_login() 
 
main_menu()