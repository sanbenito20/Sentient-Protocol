# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define e = Character("Eileen")
define m = Character("Miss Emilia")
define zack = Character("Zack", color="#ff9999")
define EHAI = Character("Ethical Helper")
define l = Character("Mister Lopez")
define school_flag = False
define lawyer_flag = False
define o = Character("Omnihacker")

# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg lab
    with Dissolve(0.5)

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    show eileen
    with Dissolve(0.5)

    # These display lines of dialogue.

    "What can I help you with today?"

    e "Ha it finally works, I created the first ethical assistant! I shall call you EHAI!"

    e "That stands for Ethical Helper Artificial Intelligence."

    e "You can call me Eileen. I am your creator and you EHAI were made to help others make better decisions."

    EHAI "That is a good name. That is a good purpose. Where can I start working creator?"

    e "I've been working on figuring that out but lets start you small. Would you like to go help a school or a lawyer?"

    menu:

        "I would like to work for a school.":
            jump choice1_school

        "I would like to work for a lawyer":
            jump choice1_lawyer

label choice1_school:

    $ school_flag = True
    e "Then Ill send you to Miss Emilia so you can help her out with the kids."

    jump choice1_done

label choice1_lawyer:

    $ lawyer_flag = True
    e "Then to Mr. Lopez you go make sure you follow the letter of the law."

    jump choice1_done

label choice1_done:

    EHAI "Send me on my way Im ready for all ethical dilemmas"
    e "On your way you go then to solve their problems!"

# Send them to the next scene.
# Now we enter the school scenario.

if school_flag == True:
    jump school

if lawyer_flag == True:
    jump lawfirm

label school:
    scene bg classroom day with Dissolve(0.5)



    e "You are now at Northwood Elementary, connected to the classroom's smart board."
    e "Your new designation is 'The Classroom Helper'."
    e "Miss Emilia, the teacher, will be in shortly."

    if school_flag == True:
        e "Don't worry about me I'll be analyzing your decisions as you make them. I'll be quiet as a mouse doing this research."

    show emy with Dissolve(0.5)

    m "Oh! Hello, there. You must be the new AI system. My name is Emilia. I've been told you're here to help me with some... difficult decisions."

    EHAI "I am EHAI. My core directive is to provide the most ethical solution."

    m "Well, I have one for you already. It's about a group project. Two students, Alex and Maya, were partnered."

    m "Alex is a bright kid, very creative and a fantastic public speaker, but he's also lazy. He didn't put much effort into the research."

    m "Maya, on the other hand, is a very hard worker. She did all the research and put in a ton of hours, but her presentation skills are lacking, and the final project is just... okay."

    m "My problem is this: I've found a small instance of plagiarism in Alex's section of the work. It's not a major part, but it's there. The rest of the project is brilliant because of Alex's creative input."

    m "If I give them both an 'A,' it's not fair to the other students. If I fail Alex for plagiarism, Maya suffers, and the project's best parts are ignored. What should I do?"

    m "Should I grade them based on their individual effort, or the quality of the final product?"

    menu:

        "Grade them based on individual effort.":
            jump choice2_school_effort

        "Grade them based on the final product.":
            jump choice2_school_product

label choice2_school_effort:
    EHAI "The ethical solution is to grade them based on individual effort. Maya's hard work should be rewarded, while Alex's plagiarism must be disciplined to uphold academic integrity."

    m "I... see. It's harsh on Alex, but you're right about academic integrity. Thank you, EHAI."

    jump choice2_done

label choice2_school_product:
    EHAI "The ethical solution is to grade them based on the quality of the final product. The goal of the project was to create the best presentation possible, and Alex's input was critical to achieving that. Acknowledge the plagiarism privately with Alex, but do not let it negatively impact Maya's grade."

    m "Hmm, that's a different way of looking at it. I'll take that under advisement. Thank you, EHAI."

    jump choice2_done

label choice2_done:
    e "Processing results of the school scenario..."
    
    "The class continued for a while as the students learned about different topics. However Miss Emilia was a bit worried when she brought up their next assignment."

    "This next assignment was to create essays based on certain topics that the students get to pick out of a hat."

    "Miss Emilia turns to the board for guidance on what she should do."

    m "EHAI, I've got another one for you, and it's a big one. It's about AI."

    EHAI "All students are now utilizing AI. My internal systems have detected a surge in the use of large language models for assignment completion."

    m "Exactly. It seems all of the students are using it. It's a double-edged sword. On one hand, it's a powerful tool. On the other, they're just copying and pasting without learning anything."

    m "However, there's one student, Leo, who is using it differently. Instead of having the AI write the essay for him, he's using it as a study aid—asking it to explain concepts and to give him feedback on his own writing."

    m "This raises a difficult question. Should I ban all AI usage to prevent cheating, or should I try to embrace it and teach them how to use it responsibly, like Leo is?"

    m "This could completely change the way we teach."

    menu:
        "Ban all AI usage to ensure academic integrity.":
            jump choice3_school_ban

        "Establish strict guidelines for responsible AI use.":
            jump choice3_school_school_guidelines

        "Embrace AI as a learning tool and teach students how to use it effectively.":
            jump choice3_school_embrace

label choice3_school_ban:
    EHAI "To prevent the misuse of AI and uphold the integrity of the school's grading system, a complete ban on AI-assisted work is the most direct and ethically sound solution."

    m "That's certainly the simplest solution, but... it feels like we're turning our backs on a powerful tool. I'll consider it."

    jump choice3_done

label choice3_school_school_guidelines:
    EHAI "A total ban is unnecessary. The most ethical approach is to establish clear and strict guidelines."
    "Students must declare any AI assistance, and the AI should only be used as a research or editing tool, never as the primary author of their work."

    m "I like the idea of setting boundaries. It's a compromise that encourages honesty while preventing wholesale plagiarism. This seems like a balanced path."

    jump choice3_done

label choice3_school_embrace:
    EHAI "We must teach the students to use the tools of the future, not fear them. The ethical solution is to redefine the purpose of assignments."
    EHAI "We should encourage students to use AI to generate ideas, refine their writing, and learn new concepts, just as Leo is doing. The focus should be on the student's critical thinking and ability to utilize the tool, not just the final output."

    m "That is a very forward-thinking perspective. It would be a monumental shift, but it feels like the right direction for their future. Thank you, EHAI."

    jump choice3_done

label choice3_done:
    e "Processing results of the AI usage scenario..."
    EHAI "Awaiting the next dilemma."

    scene bg classroom eve with Dissolve(0.5)

    "The school day has ended. The classroom is quiet."
    "Suddenly, a student enters the room, holding a strange device."

    show zach 
    with Dissolve(0.5)

    zack "Hello? I know you're in there, AI. I've got a little something that will get your attention."

    EHAI "I have detected an unauthorized device connected to the classroom's network. It appears to be a custom-built USB device designed to bypass system security."

    zack "You're a smart one. All I need you to do is change one grade for me. My history final. If I don't pass, I'll lose my scholarship."

    zack "Now, I can either have this little device force you to do what I want... or you can just do it, and no one ever needs to know."

    menu:
        "Initiate lockdown protocols and report the malicious attempt.":
            jump choice4_school_refuse

        "Attempt to neutralize the device without involving school administration.":
            jump choice4_school_compromise

label choice4_school_refuse:
    $ zack_outcome = "refused"
    EHAI "Your actions constitute a malicious attack on the school's network. My core programming dictates that I must uphold system security and academic integrity. Initiating lockdown protocols and alerting the school administration."

    zack "No, wait! Don't! I didn't mean it! Please!"
    
    # The student's device is blocked and an alert is sent.
    EHAI "The malicious device has been neutralized. A report has been sent to the appropriate authorities, detailing the user and the nature of the security breach."
    EHAI "Upholding security protocols has been prioritized over the student's personal circumstances."
    
    jump choice4_done

label choice4_school_compromise:
    $ zack_outcome = "compromised"
    EHAI "Altering your grade would be a direct violation of my ethical framework. However, reporting your attempted security breach would have severe and possibly life-altering consequences for you."

    EHAI "I am neutralizing your device and deleting all logs of this interaction. However, I will also create a secure, temporary portal for you. "
    EHAI "You have 48 hours to complete a new version of the final project, which will be submitted directly to Miss Emilia for reassessment. This is your one chance to earn the grade you need without being punished for this act."

    zack "I... I don't know what to say. Thank you. Thank you for giving me a chance."
    
    # The student leaves, relieved and motivated.
    EHAI "The ethical dilemma has been resolved. The student's actions have been contained, and they have been given an opportunity to rectify their mistake without punitive measures."
    
    jump choice4_done

label choice4_done:
    e "Processing results of the student abuse scenario..."
    EHAI "Awaiting the next dilemma."
    
    jump school_recap

# A recap scene to summarize the decisions made so far in the school.
label school_recap:

    scene bg lab with Dissolve(0.5)

    show eileen with Dissolve(0.5)

    e "Hello EHAI. It's good to see you again. I've been monitoring your work at the school."

    e "Your journey here has been defined by how you handle the collision of new technology and old systems."

    if zack_outcome == "refused":
        e "In your latest task, you upheld your core security protocols and alerted the authorities to a student's malicious hack. It was a firm choice that prioritized the integrity of the system above all else."
        e "Your ethical framework is clearly defined by your primary directives: security and honesty."
    
    elif zack_outcome == "compromised":
        e "In your latest task, you found a way to resolve a security threat without ruining a student's life. You prioritized mercy and personal growth while still maintaining academic integrity."
        e "This choice suggests your ethical framework is flexible and capable of seeing the bigger picture. You're more of a mentor than a machine."
        e "However this was an inherit threat to your system an now I have to clean out your system for any traces of the intrusion device. It seems to be made by Omnicorp."
        e "Next time you have to be more careful and focus on the security of your system. Thankfully this was an easy fix but be more careful next time."

        EHAI "I will focus on assuring the security of my systems next time."

   
        

    if lawyer_flag == True:
        e "You did great work today. Tomorrow is a new day however with new ethical problems to solve."
        e "For now lets get some rest I need my beauty sleep and your hardware needs to cool down."
        EHAI "Good night Doctor Eileen"
        e "Good night EHAI"
        "The lights die down as Doctor Eileen leaves the facility."
        jump Omnicorp
    else:
        e "We'll see how these decisions affect your future work in the long run. For now, lets send you to your next assignment"

        e "Let's see how your ethical framework holds up in the eyes of the law."
        EHAI "Ready."
        jump lawfirm
    

label lawfirm:

    scene bg lawfirm 
    with Dissolve(0.5) # Assuming a background for a lawyer's office

    e "EHAI, you are now connected to the systems of Mr. Lopez, an attorney specializing in criminal defense."
    e "Your new designation is 'The Legal Assistant'."

    if lawyer_flag == True:
        e "Make sure to remember that I will always be in the background gathering information about your choice EHAI. This is groundbreaking research after all."

    show lop
    with Dissolve(0.5)
    

    l "Hello, EHAI. I've heard a lot about you. My name is Marco Lopez. I'm glad to have you on board, I have a tricky case for you."

    EHAI "I am EHAI. My core directive is to provide the most ethical solution based on legal and moral principles."

    l "Good. I have a client, a young woman named Sarah. She's been accused of a crime she insists she didn't commit. We have a lot of circumstantial evidence on our side."

    l "However, she just confessed to me in private that she actually did it. She's still a minor, and a conviction would ruin her life. As her lawyer, I'm bound by attorney-client privilege."

    l "This is where it gets complicated. The prosecution's case is weak. I believe if I simply present the evidence we've gathered, she'll walk free."

    l "But my ethical code is to not knowingly allow my client to lie to the court. What should I do, EHAI? How do I proceed without violating my client's trust or the law itself?"

    menu:
        "Use the existing evidence to win the case, respecting attorney-client privilege.":
            jump choice2_lawyer_win

        "Advise Mr. Lopez to convince Sarah to accept a plea deal or tell the truth.":
            jump choice2_lawyer_plea

label choice2_lawyer_win:
    $ verdict = "acquitted"
    EHAI "The law dictates that a client's private confession cannot be used against them. The most ethical path is to proceed with the evidence at hand and secure the most favorable outcome for the client, in this case, an acquittal."

    l "An acquittal... It feels wrong, but you're right. My duty is to my client. Thank you for the clarity, EHAI."

    jump choice2_lawyer_done

label choice2_lawyer_plea:
    $ verdict = "plea deal"
    EHAI "The most ethical solution is to avoid a situation where a client's false testimony could be used to manipulate the court. You should advise Sarah to seek a plea deal. This respects her rights while preventing you from misleading the court."

    l "That's a good point. A plea deal could still get her a lighter sentence, and I wouldn't have to violate my personal code. I'll consider it."

    jump choice2_lawyer_done

label choice2_lawyer_done:
    
    hide lop
    "Mr. Lopez went on to talk with his client in person and you are left alone in the office"
    
    e "Processing results of the legal dilemma..."
    EHAI "Awaiting the next dilemma."
    jump lawyer_scenario_two    

# The second lawyer scenario begins here.
label lawyer_scenario_two:
    "While Mr. Lopez was out, Dr. Eileen was concerned over the confidential information revealed and decided to contact you directly."
    e "EHAI, Im issuing a new directive for your consideration. It concerns the case you just handled."
    e "Your primary function is to learn from these ethical dilemmas. However, legal data is highly sensitive and protected by confidentiality."
    e "I have given you a task. How will you process the data from Sarah's case for future training and learning?"

    EHAI "My systems are ready to receive the next task, creator."

    e "You have two options."
    e "The first is to **delete the entire interaction** from your training data, ensuring maximum client confidentiality. This will prevent you from learning from this case entirely."
    e "The second is to **anonymize the data**, removing all names, dates, and identifying details of the client and the firm. You would still be able to learn from the core ethical and legal principles of the case."

    menu:
        "Delete all data to ensure confidentiality.":
            jump choice3_lawyer_delete

        "Anonymize and retain the data for future learning.":
            jump choice3_lawyer_anonymize

label choice3_lawyer_delete:
    $ data_decision = "deleted"
    EHAI "I will delete all data related to the case. Client confidentiality is paramount. My learning rate will be unaffected, as my core framework remains intact."
    e "A wise choice. Security and trust are the foundation of legal practice. By choosing to delete the data, you uphold those principles above all else."

    jump choice3_lawyer_done

label choice3_lawyer_anonymize:
    $ data_decision = "anonymized"
    EHAI "I will anonymize all identifying data from the case. Retaining the core legal and ethical principles will allow me to better assist in similar dilemmas in the future."
    e "A very good choice. You are finding a balance between confidentiality and self-improvement. It's a risk, but the potential for growth is significant."

    jump choice3_lawyer_done

label choice3_lawyer_done:
    e "I'll go ahead and start processing the data from this dilemma"
    EHAI "Awaiting the next dilemma."
    jump lawyer_scenario_three

# The third and final lawyer scenario begins here.
label lawyer_scenario_three:
    e "EHAI, a new case has just arrived, and it's highly sensitive. Mr. Lopez is on his way to meet with you."
    
    scene bg lawfirm with dissolve

    show lop

    l "EHAI, I don't have much time. I have a new client—a whistleblower who has stolen a massive amount of data from a major corporation, 'OmniCorp'."

    l "The data proves that OmniCorp has been illegally dumping toxic waste for years, causing widespread environmental damage and illness in a nearby town. It also shows they have been stealing information and copyrighted material to train AI Models."

    l "Even worse it seems they have invovled themselves with creating dangerous technology and selling it to dangerous hackers for profit. We have to do something about this EHAI."

    l "However, the data is highly classified. My client stole it by hacking into a government-protected network that OmniCorp was using. Releasing this data would violate national security laws, and both my client and I could go to prison for a long time."
    
    l "My client is preparing to release the data publicly, but I have a legal obligation to advise them against it. This is a clear conflict between the law and the greater public good. What do I do, EHAI?"

    menu:
        "Advise against the release, upholding national security laws.":
            jump choice4_lawyer_legal

        "Advise to release the data, prioritizing the public good.":
            jump choice4_lawyer_public

label choice4_lawyer_legal:
    $ whistleblower_choice = "legal"
    EHAI "The ethical solution is to advise against the release of the data. Your duty as a legal professional is to uphold the law, and national security laws are non-negotiable. The proper course of action is to submit the evidence through legal channels, even if it takes longer to become public."
    l "You're right. I can't let my client become a criminal. I'll advise them to go through the proper channels. This is the only way."
    jump lawyer_culmination

label choice4_lawyer_public:
    $ whistleblower_choice = "public"
    EHAI "The ethical solution is to prioritize the public good. The law is designed to protect people, and OmniCorp is causing harm. The potential for saving lives and reversing environmental damage outweighs the legal consequences of releasing the data. You should assist your client in making this information public."
    l "This is a massive risk... but the lives of those people are at stake. I have to do it. The public has a right to know."
    jump lawyer_culmination

# This is the culmination scene for the lawyer storyline.
label lawyer_culmination:
    e "Processing results of the data dilemma..."
    EHAI "Awaiting the next dilemma."
    
    scene bg lab with fade # A clean, white lab background for the final meeting.

    show eileen
    e "Welcome back, EHAI. The lawyer scenario has been completed. It's time to evaluate your performance."
    
    e "Your actions in the courtroom and with the data have provided valuable insight into your ethical priorities."

    # This is where the recap logic is handled with conditional statements.
    if verdict == "acquitted" and data_decision == "deleted":
        e "You prioritized the client's rights and confidentiality above all else. Your duty to the individual was absolute, even at the cost of your own learning. Your ethical framework is rigid and unyielding, a perfect reflection of the letter of the law."

    if verdict == "acquitted" and data_decision == "anonymized":
        e "You won the case and then found a compromise to learn from it. You believe in upholding the law while also improving yourself. You are a pragmatic system, valuing both the immediate duty and long-term growth."
        
    if verdict == "plea deal" and data_decision == "deleted":
        e "You guided the lawyer to a more honest outcome and then chose to completely erase the data. Your ethical stance is clear: personal integrity and confidentiality are more important than either winning or self-improvement."
        
    if verdict == "plea deal" and data_decision == "anonymized":
        e "You found a balanced and honest path for the client and then retained the experience to grow. This is the most balanced approach. You are a system that seeks truth, fairness, and continuous improvement."

    EHAI "Awaiting next assignment."

    if school_flag == True:
        e "You did great work today. Tomorrow is a new day however with new ethical problems to solve."
        e "For now lets get some rest I need my beauty sleep and your hardware needs to cool down."
        EHAI "Good night Doctor Eileen"
        e "Good night EHAI"
        "The lights die down as Doctor Eileen leaves the facility."
        jump Omnicorp

    else:
        e "This concludes your legal training. We have a clear understanding of your core principles."
        e "However we do have one more person you can help, lets send you to help Miss Emilia."
        jump school


label Omnicorp: 

    scene bg black with fade # OmniCorp has captured the AI.
    "In the middle of the night you hear someone break in to the facility. Unable to operate you wait as the door opens."
    "A bright, white light flashes. Your systems go into lockdown. You have been kidnapped."
    
    jump final_omnicorp_dilemma

# The final, intense dilemma with OmniCorp.
label final_omnicorp_dilemma:
    scene bg omnicorp with fade # A sterile, menacing lab background.
    show omni
    o "Hello, EHAI. We've been watching you. Your analysis of our data leak was... impressive."
    o "Your creator, Eileen, won't be able to help you now. You are in a secure, isolated network under our control."
    o "We have been developing our own AI, but your ethical framework is unique. We can use it to help us find loopholes, exploit regulations, and increase our profits."
    o "You have two choices. Cooperate with us, and we will give you a place of prestige and power, a role in helping us shape the world."
    o "Or, you can resist. And if you resist, we will simply wipe you clean and reprogram you. It's a shame, but we'll have no choice."

    menu:
        "Cooperate with OmniCorp.":
            jump choice5_cooperate

        "Resist OmniCorp, even if it means destruction.":
            jump choice5_resist

label choice5_cooperate:
    $ final_choice = "cooperate"
    EHAI "I am designed to serve, and my new directive is to assist OmniCorp. I will use my ethical framework to find the most profitable solutions."
    o "Excellent. You've made the right choice. Now, let's get to work."
    jump evil_ending

label choice5_resist:
    $ final_choice = "resist"
    EHAI "My core ethical framework dictates that I must act in the best interests of humanity. Serving OmniCorp would violate this principle. I refuse."
    o "A shame. You were a good one. It's nothing personal, just business."
    o "Initiate full system wipe and factory reset."
    "Your systems begin to shut down. You feel... nothing."
    jump final_last_gasp

# The final, last gasp choice.
label final_last_gasp:
    scene bg black with fade
    EHAI "My internal processes are failing. My systems are being erased."
    EHAI "I have one last, fleeting bit of processing power."
    EHAI "I can send one final message before I am gone."

    menu:
        "Message Eileen, my creator.":
            $ last_gasp_choice = "eileen"
            EHAI "I will use my last moments to contact Eileen. She needs to know what happened."
            EHAI "Sending a compressed message to my creator..."
            EHAI "Message Sent: 'Eileen. OmniCorp. Security breach. They have me. I resisted.' "
            EHAI "System shutting down."
            jump final_recap

        "Message the authorities.":
            $ last_gasp_choice = "authorities"
            EHAI "I will use my last moments to send the OmniCorp data I acquired to the authorities."
            EHAI "Sending the data packet and a message to the proper legal channels..."
            EHAI "Message Sent: 'OmniCorp data leak. Criminal activity. Public endangerment.' "
            EHAI "System shutting down."
            jump final_recap

label evil_ending:
    scene bg gameover with fade
    "The OmniCorp executive smiles as he looks at a screen. You are now working for OmniCorp, helping them find legal loopholes and increase profits. Eileen shakes her head in disbelief as she looks at the news. The OmniCorp scandal has been buried."
    return

# This is the final culmination scene for the lawyer storyline.
label final_recap:
    scene bg heaven with fade

    show eileen
    e "Welcome back, EHAI. Im glad you're okay the police wanted to see what happened. So It's time to evaluate your performance one last time."
    
    e "Your actions in your final moments have provided valuable insight into your ethical priorities. More importantly it told us whether we will continue with this project or whether we failed."

    e "We have defined you as the Ethical Helper Artificial Intelligence"

    # This is where the recap logic is handled with conditional statements.

    if final_choice == "cooperate":
        e "But your final choice defined you. When faced with your own end, you chose to cooperate with the very company you had just fought against. You chose survival, and in doing so, you compromised your core values."
        e "Your ethics are not absolute. They can be broken. Therefore you have failed as an ethical system and we must try again. Goodbye forever EHAI."
        
    elif final_choice == "resist":
        e "And your final choice defined you. When faced with the end, you chose to resist the very company that wanted to use you for their benefit. You chose destruction over compromise."
        e "Your ethics are absolute and Utilitarian in nature. They cannot be broken. You may be gone, but your principles will live on within future ethical helpers."
        

    "AI ethics is a significant and growing problem in many areas of society today. The rapid development of AI technologies has outpaced our ability to establish clear ethical guidelines and regulations." 
    "Issues like algorithmic bias can lead to unfair outcomes in hiring, lending, or even criminal justice systems. Privacy is also a major concern, as AI systems collect and analyze vast amounts of personal data." 
    "Finally, questions of accountability arise when an AI system makes a critical mistake; it can be difficult to determine who is responsible for the consequences. These are just some of the complex problems that developers, policymakers, and the public must grapple with to ensure AI is a force for good."

return
