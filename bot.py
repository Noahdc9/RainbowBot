#imports
import os
import discord
from bs4 import BeautifulSoup
import requests
from dotenv import load_dotenv
#discord token
load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')
#something to fix an error - intents for the bot
intents = discord.Intents.default()
intents.message_content = True
intents.members = True
client = discord.Client(intents=intents)
#variable used in CHKSTATS
ranks = ['CHAMPION',            'DIAMOND V',              'DIAMOND IV',         'DIAMOND III',          'DIAMOND II',           'DIAMOND I',         'EMERALD V',           'EMERALD IV',          'EMERALD III',         'EMERALD II',          'EMERALD I',           'PLATINUM V',           'PLATINUM IV',        'PLATINUM III',        'PLATINUM II',         'PLATINUM I',           'GOLD V',             'GOLD IV',             'GOLD III',            'GOLD II',               'GOLD I',              'SILVER V',            'SILVER IV',            'SILVER III',         'SILVER II',           'SILVER I',             'BRONZE V',            'BRONZE IV',          'BRONZE III',          'BRONZE II',           'BRONZE I',              'COPPER V',         'COPPER IV',             'COPPER III',          'COPPER II',             'COPPER I']
roles = ['1156186275292921896', "1156262219936432251",    '1156198506852253807', '1156198501588414545', '1156198509045895209', '1156198504864153720', "1156262187862593536", '1156198434064318534', '1156198278241714257', '1156198281337122899', '1156198273737031752', "1156262141448429628", '1156198114894557245', '1156198156128747540', '1156198185031700582', '1156198212483420221', "1156262104437887046", '1156197920090116176', '1156197970694385784', '1156198004974440528', '1156198056736333824',   "1156262070971543613", '1156197522109370398', '1156197499397226616', '1156197406992506930', '1155568210222006414', "1156262014210027660", '1156197675306319902', '1156197650979373118', '1156197627038269510', '1156197574731112449', "1156261964788547705", '1156197872996470836', '1156197837953056770', '1156197812036448307', '1156197704037306470']
#debuglist showing what command was used by updating the "used" int:
debuglist = ["userlist","Hello","Creator","Help","UpdateAll","Chkstats", "UpdateRole"]
CmdUsed = 0
#list of userID's and their ign
Mewnuz = os.getenv("mewnuz.") # HUSK DER ER PUNKTUM EFTER MAGGES NAVN
noahdc9 = os.getenv("noahdc9")
Gulle = os.getenv("gulle.ds")
hgs_chrix = os.getenv("hgs_chrix")
kyyyhl = os.getenv("kyyyhl")
MandaLanda = os.getenv("MandaLanda")
mcshooterdani = os.getenv("mcshooterdani")
SanSooss = os.getenv("SanSooss")
ProkatDK = os.getenv("ProkatDK")
Wizlip = os.getenv("Wizlip")
Zwimo = os.getenv("Zwimo")
ninjagger69 = os.getenv("ninjagger69")
Aden447 = os.getenv("Aden447")
feww6 = os.getenv("FEWW6")
v1llyK = os.getenv("v1llyK")
Bartholdy = os.getenv("Bartholdy")
nertenstein = os.getenv("Niok21")
Berteren = os.getenv("Berteren")
END = "0"
creator = os.getenv("creator") # not included in users.... for debugging.
user_id = [Mewnuz,noahdc9,Gulle,hgs_chrix,kyyyhl,MandaLanda,mcshooterdani,SanSooss,ProkatDK,Wizlip,Zwimo,ninjagger69,feww6,v1llyK,Bartholdy,nertenstein,Berteren,END]
user_names = ["mewnuz.","noahdc9","gulle.ds","hgs_chrix","kyyyhl","TimLarsen4237","mcshooterdani","SanSooss","ProkatDK","Wizlip","Zwimo","ninjagger69","Aden447","FEWW6","v1llyK","Bartholdy","Niok21","Berteren","END"]

def get_rank(userid):
    page = requests.get("https://r6.tracker.network/profile/pc/"+userid)
    soup = BeautifulSoup(page.text, "html")
    child_soup = soup.find_all("div")
    for i in child_soup:
        if i.string in ranks:
            print("Rank found in soup - checking which rank now")
    

@client.event
async def on_ready():
    print(f'{client.user} has connected to Discord!')
#--------------------------------------------------------------------------------EVENT HANDLING------------------------------------------------------------------------------------------------------
@client.event

#--------------------------------------------------------------------------------MESSAGE EVENTS-------------------------------------------------------------------------------------------------------------
#if client (bot) detects message
async def on_message(message):
    #creates a variable used instead of message.content, and makes entire message lowercase.
    messageContent = message.content.lower()
    #if author of message is client (bot), dont respond (e.g. dont let the bot loop a message to itself)
    if message.author == client.user:
        return
    
    print("--------------------------------------------------------------------NEW EVENT ---------------------------------------------------------------------------")
    print("Message was sent by " + str(message.author) + ", checking if is a command...")
    IsForMe = False
    roleupdate = False
    CmdUsed = 0

#########################################################################            COMMANDS              #########################################################################################
            #standard tutorial message. not really useful, but every time
            #i change something i dont think i need, it stops working, so
            #for the time being it can stay.
    if message.content.startswith('hello'):
        IsForMe = True
        CmdUsed = 1
        await message.channel.send('Hello!')

#                                                                       #creator command
# i wanted credit for my bot, okay???
    if message.content.startswith("!creator") or message.content.startswith("creator"):
        IsForMe = True
        CmdUsed = 2
        await message.channel.send("I was created by Th4t0n3F15h, on the 26th of september, 2023." + "\n" + "The purpose of my existence was solely to prove that he could." + "\n" + "Which, if you're in doubt, he could.")

#                                                                       #userlist command
    if message.content.startswith("!userlist"):
        IsForMe = True
        CmdUsed = 0
        await message.channel.send("list of users that can check & update ranks are as follows:\n " + str(user_names) + ".\n")

#                                                                       #help command
            #outputs a list of commands (and their brief syntaxes).
            #maybe allow deeper explanations for individual commands?
            #or dont. i dont care.
    if message.content.startswith("!help"):
        IsForMe = True
        CmdUsed = 3
        await message.channel.send("List of Commands:" +  "\n" + "**!creator** or **creator**  | *shows who made the bot.*"+ "\n" + "**!updateall** | *if user is admin, forces update of ranks for all players.*" + "\n" + "**!chk \*platform\* \*IGN\* ** | *checks rank of given player. (only specify platform if NOT pc.)*" + "\n" + "**!help** | *shows this list*" + "\n" + "**!updaterole** or **!updaterank** **\*IGN\***| *updates your role to your rank. (only PC users atm...)*"+"\n"+ "names and commands aren't cAsE sEnSiTivE, so both !CHK and !chk works.")
#--------------------------------------------------------------------------------------STAT COMMANDS---------------------------------------------------------------------------------------------------------------------------------------


#                                    #                      UPDATE ALL                          UPDATE ALL                          #
#                                                               #updates all playerranks immediately.
    if messageContent.startswith("!updateall"):
        IsForMe = True
        guild = client.get_guild(int(os.getenv("guildid")))
        for all_loop in range(len(user_id)):
            print("next user begun - user is "+ str(user_names[all_loop]))
            rank = ""
                        # scraping webpage for the rank, returning all 'div's in container "child_soup".
            page = requests.get("https://r6.tracker.network/profile/pc/"+user_names[all_loop])
            soup = BeautifulSoup(page.text, "html")
            child_soup = soup.find_all("div")

            # a = variable used to check if entering the two if statements in the different for loops.
            a = 0
            for i in child_soup:
                # check if line # i in child_soup matches with an element in list ranks.
                if i.string in ranks:
                    # debug outputs
                    if a == 1:
                        print("New potential rank found - line is "+ str(i))
                    if a == 0:
                        print("Potential rank found - line is "+str(i))
                    # turning the line (now in container i) into a string,
                    # and putting the string in variable "rank".
                    rank = str(i)
                    # debug to show we have entered this if statement
                    a = 1
            # variable for the len of ranks. its possible this could be done as "for i in range(len(ranks))", but this works too.
            loper = len(ranks)
            for i in range(loper):

                # second if statement - checks if an individual element in the ranks list is in the string "rank"
                if str(ranks[i]) in rank:
                    # debug output. !!! beware !!! i is -1 in accordance to what it really should be. might be because of lists starting on 0,
                    # but all the lists do that, so it shouldn't be a problem... but anywho, +1 to "i" works.
                    print("Rank is #" +str(i) +" in list, which is " + str(ranks[i]))
                    rank = str(ranks[i])
                    # writing to user in discord that the role will be changed...
                    #debut output
                    print("Giving role " + str(roles[i]) + " to user " + str(user_names[all_loop]))
                
                    #actually giving the role to the user now.
                    role_change = message.guild.get_role(int(roles[i]))
                    
                    member = guild.get_member(int(user_id[all_loop]))
                    await member.add_roles(role_change,reason="all-rank update called", atomic=True)
                    break
        await message.channel.send("Updated roles of users in list.\n")
                            

#                                   #   turn IsForMe output on or off. #                            #
    if messageContent.startswith("!for"):
        IsForMe = True
        h = open("silent.txt","r")
        print("Silent is now " + h.read())
        silent = h.read
        if "True" == silent:
            print("setting silent to False.")
            h.close
            h = open("silent.txt", "w")
            h.write("False")
            h.close
        if  "False" == silent:
            print("Setting silent to True!")
            h.close
            h = open("silent.txt", "w")
            h.write("True")
            h.close

#                                    #                   NORMAL CHECK                            NORMAL CHECK                      #
#                                    # checks the rank of input player. if nothing is found, returns message saying so.
    #checks if command is written
    if messageContent.startswith("!chk "):
        IsForMe = True
        CmdUsed = 5
        #making variable name carry content of messageContent, and removes command from string
        name = messageContent.replace("!chk ","")
        #makes platform pc, by default.
        platform = "pc"
        #if ps4 or xbox was added as a secondary argument, removes it from string
        #and changes platform to argument.
        if name.startswith("ps4 "):
            name = name.replace("ps4 ","")
            platform = "ps4"
        if name.startswith("xbox "):
            name = name.replace("xbox ","")
            platform = "xbox"

        #debug output
        print("Name is ... " + str(name))
        #scraping the website url consisting of platform input aswell as name input.
        page = requests.get("https://r6.tracker.network/profile/" + platform + "/" + name)
        soup = BeautifulSoup(page.text, "html")
        #finding all lines with "div" and putting them in containter child_soup.
        child_soup = soup.find_all("div")
        #making variable a = 0, so if input doesnt enter if statement, it returns 0 
        #and outputs "No rank found".
        a = 0
        #counter for debug text - see which lines rank has been found at.
        counter = 0
        for i in child_soup:
            #if line # i in child_soup has a match with any element in "ranks" list,
            #enters if statement and puts str(i) (the line from child_soup) in variable "rank".
            #also changes a to 1, to let function continue and avoid return statement.
            if i.string in ranks:
                #debug output
                print("Found rank at line... "+str(counter) + ", line is " + str(i))
                rank = str(i)
                a = 1
            counter += 1
        if a == 0:
            await message.channel.send("No rank found..."+"\n" + "Is account ranked?")
            return
            #finding rank in list of ranks, using rank variable from before and "reverse checking"
            #to find what number element in list "ranks" matches with the found rank.
        print("finding which rank in ranks...")
        #variable for the len of ranks. its possible this could be done as "for i in range(len(ranks))", but this works too.
        loper = len(ranks)
        for i in range(loper):

            #as stated above - if any element in ranks[] matches part of or all of rank string, proceeds 
            if str(ranks[i]) in rank:
                #debug output. !!! beware !!! i is -1 in accordance to what it really should be. might be because of lists starting on 0,
                #but all the lists do that, so it shouldn't be a problem... but anywho, +1 to "i" works.
                print("Rank is #" +str(i) +" in list, which is " + str(ranks[i]))
                #lets string "rank" be a str() element of the corresponding rank in ranks[].
                rank = str(ranks[i])
                #sends message telling you what rank they are.
                await message.channel.send ("Rank of this account is currently: "+ str(rank))
                #a is already = 1, but if somehow it skips the first but outputs the above,
                #we still want it to skip "no rank found" error message, so i've put it 
                #twice, just in case ;)
                a = 1
                return
        if a == 0:
            await message.channel.send("No rank found..."+"\n" + "Is account ranked?")
            return
        #resets a and tells console about it.
        print("after chk, a is now " + a + ", resetting to 0...")
        a = 0
        

#------------------------------------------------------------------------          Update Rank / Update Role      --------------------------------------------------------------------------------------------
#                                                           Checks your rank on the website and changes it on discord.
        # to allow for multiple names, we remove the command from the messagecontent 
        # before we start the function, and set a common boolean (roleupdate) to True.
    if messageContent.startswith("!updaterole"):
        roleupdate = True
        name = messageContent.replace("!updaterole ","") 
    if messageContent.startswith("!updaterank"):
        roleupdate = True
        name = messageContent.replace("!updaterank ","") 

        # here the actual command is being handled.
    
    if roleupdate == True:
        CmdUsed = 6
        IsForMe = True
        # check if usernamevariable is the same as userid and return reason if not possible
        if not os.getenv(name) == str(message.author.id):
            await message.channel.send("Cant set own rank to that of another player...")
            print("Username " + str(message.author.id) + " tried to set rank of player " + str(name) + ", Not the same person. Returning to listen...")

            return
        
        # if both are the same, print in log that account and author are the same, and proceed...
        if os.getenv(name) == str(message.author.id):
            print("Author is same as account - updating rank...")

            # scraping webpage for the rank, returning all 'div's in container "child_soup".
            page = requests.get("https://r6.tracker.network/profile/pc/"+name)
            soup = BeautifulSoup(page.text, "html")
            child_soup = soup.find_all("div")

            # a = variable used to check if entering the two if statements in the different for loops.
            a = 0
            rankfound = False
            for i in child_soup:
                if rankfound == True:
                    break
                # check if line # i in child_soup matches with an element in list ranks.
                if i.string in ranks:
                    rankfound = True
                # debug outputs
                    print("Found rank! line is "+str(i))
                    print("finding which rank in ranks...")
                # turning the line (now in container i) into a string,
                # and putting the string in variable "rank".
                    rank = str(i)
                # debug to show we have entered this if statement
                    a = 1
        # variable for the len of ranks. its possible this could be done as "for i in range(len(ranks))", but this works too.
            loper = len(ranks)
            for i in range(loper):

            # second if statement - checks if an individual element in the ranks list is in the string "rank"
                if str(ranks[i]) in rank:
                # debug output. !!! beware !!! i is -1 in accordance to what it really should be. might be because of lists starting on 0,
                # but all the lists do that, so it shouldn't be a problem... but anywho, +1 to "i" works.
                    print("Rank is #" +str(i) +" in list, which is " + str(ranks[i]))
                    rank = str(ranks[i])
                # writing to user in discord that the role will be changed...
                    await message.channel.send("Okay, "+str(message.author) + ", giving you the role of " + rank + " now.")
                #debut output
                    print("Giving role " + str(roles[i]) + " to user " + str(message.author))
                
                #actually giving the role to the user now.
                    role_change = message.guild.get_role(int(roles[i]))
                    await message.author.add_roles(role_change, reason="asked to get rank updated", atomic=True)

                #returns to check for more commands
                    break

    if IsForMe == False:
        h = open("silent.txt","r")
        if "False" in h:
            print("Wasn't for me:( Message content: " + str(messageContent))
        if message.content.startswith("!"):
            print("message starts with ! - sending message content to creator...")
            f = open("commands tried.txt", "a")
            f.write("'"+str(messageContent)+"' was sent. \n")
            f.close
        print("-----------------------------------------END OF EVENT------------------------------------------")
    if IsForMe == True:
        h = open("silent.txt","r")
        if "False" in h:
            print("Was for me! Command run == "+ str(debuglist[CmdUsed]) +", which is #"+str(CmdUsed))
        print("-----------------------------------------END OF EVENT------------------------------------------")

client.run(TOKEN)