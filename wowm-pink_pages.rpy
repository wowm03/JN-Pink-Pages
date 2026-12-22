# Persistent store for this submod. One namespaced dict is our own "drawer" so
# our saved keys never collide with the devs' or other submods' persistent data.
default persistent._wowmtopics = {}

init 999 python:

    t = get_topic("talk_wowm_judgemento")

    if t:
        t.player_says = True
        t.nat_says = False

init 5 python:
    registerTopic(
        Topic(
            persistent._topic_database,
            label="talk_wowm_judgemento",
            unlocked=True,
            prompt="Do people ever judge you for something with no reason?",
            category=["Life", "Society"],
            player_says=True,
            nat_says=False,
            affinity_range=(jn_affinity.NORMAL, None),
            location="classroom"
        ),
        topic_group=TOPIC_TYPE_NORMAL
    )

label talk_wowm_judgemento:
    if get_topic("talk_wowm_judgemento").shown_count > 0:
        n 1nnmpu "Wait...{w=0.35}{nw}"
        extend 2tdtfleqm " what?"
        n 7tllfl "Haven't we talked about this before?"
        n 3tsqfs "Hmph...{w=0.46}{nw} "
        extend 3ccsss "fine,{w=0.12} I'll answer you again."
        n 3csrfl "Yes{w=0.3}, they do."
    else:
        n 3ccsgs "Duh!{w=0.15}{nw}"
        extend 3cslpo " All the time!"

    n 3tnmfl "Remember when I mentioned how my{w=0.56}{nw} "
    extend 6nslpu "{i}friends{/i}{w=0.5}{nw}"
    extend 3cdwaj " would be all judgey with me whenever I bring up manga?"
    n 3fcsun "...{w=0.2}"
    extend 3fdtem "it's just so{w=0.3}{nw}"
    extend 3fllaj " {i}stu{/i}{w=0.12}{nw}"
    extend 3fupaw "{i}u{/i}{w=0.12}{nw}"
    extend 3fsrdr "{i}pid{/i}{w=0.12}{nw} "
    extend 3ccsfl "when people trash on something they've never even tried."
    n 3fcsun "Like, {w=0.75}{nw}"
    extend 6csqan "how can you have such a strong opinion about something you know {i}nothing{/i} about?"
    n 3fplem "And it's not just manga,{w=0.2} you know?"
    n 3ccsfl "It's everything."
    n 7cllaw "Food, {w=0.5}{nw}"
    extend 7flrfl "music, {w=0.5}{nw}"
    extend 3fsqem "even {i}people{/i}."
    n 2ndtfl "Someone says{w=0.5}{nw}"
    extend 4fbksc " 'Amy is gross!'{w=0.7}{nw}"
    extend 2nslfl " and suddenly everyone repeats it like parrots."
    n 2tsrbg "But ask them to name{w=0.5}{nw} "
    extend 6tplaj "{i}one{/i}{w=0.5}{nw}"
    extend 3ndtem " specific thing they don't like about her?"
    n 2ccspuesp "Crickets."
    n 2csgaj "Or worse,{w=0.38}{nw}"
    extend 6cuntr "{i}'I don't need to.{w=0.39} Everyone knows she's gross.'{/i}"
    n 2ccsfu "Ugh! {w=0.3}{nw}"
    extend 2fsrem "That attitude makes me so mad."
    n 2nsqsl "Like, {w=0.3}{nw}"
    extend 4cdtem "congratulations on having zero curiosity and borrowing your opinions from the nearest random person."
    n 7tsglg "You know what I respect?{w=0.67}{nw}"
    extend 3nsqfl " Someone who actually{w=0.5}{nw}"
    extend 6cnmfl " {i}tries{/i}{w=0.7}{nw} "
    extend 2cslpo "something."
    n 2fcsfr "That's it.{w=0.25}{nw}"
    extend 2kslfl " That's all I ask for."
    n 3kllfl "Even if they don't like it and say, {w=0.5}{nw}"
    extend 6ncsaj "'Okay,{w=0.5} I've tried this but it's not for me.'{w=0.75}{nw}"
    extend 4knmbg " It's completely fine for me."
    n 6nslaj "I don't like horror manga.{w=0.5}{nw} "
    extend 3ksgss "Doesn't mean horror manga is bad.{w=0.7}{nw}"
    extend 3ckrpo " It's just not for me."
    n 6ccsss "See how easy that is?{w=0.59} People act like disliking something means it's objectively garbage."
    n 1knmaj "You don't have to like what I like."
    n 2flraj "Just don't be a jerk about things you haven't even tried."
    n 2fcssf "..."
    extend 1kslfr "..."
    n 2kcsfl "It just...{w=0.75} gets to me sometimes."
    n 2tkrfs "But...{w=0.35}{nw}"
    extend 3usqbg " you know what I've figured out?"
    n 6fcsbg "Those people?{w=0.3}{nw} "
    extend 7fsqbs "Total waste of my time."
    n 6ttlfl "If someone's too lazy to form their own opinions?"
    n 3fcsbg "That's a {i}them{/i} problem.{w=0.25}{nw}"
    extend 7twmbg " Not mine."
    n 3ncstr "I'd rather have one person who actually thinks for themselves...{w=0.7}{nw}"
    extend 3nsrpo " than a hundred parrots.{w=0.75}"
#addin smn shi yea sunglasses emoji
    n 3ullca "Though...{w=0.2}{nw}"
    extend 7knmfleqm " Is there a reason for why you're asking this so suddenly?"
    show natsuki option_wait_curious
    menu:
        n "Are people judging {i}you{/i}?"

        "Yes.":
            $ persistent._wowmtopics["wowmi_playa_judged"] = "true"
            n 1fsqpu "..."
            n 3cslup "Shucks..."
            n 3cchsmean "Tell me their name,{w=0.5} I'll settle this for you."
            n 2ksremesi "Hah..."
            n 2ksrsf "I know...{w=0.4}{nw}"
            extend 3kdwemeso " I can't exactly do anything about that."
            n 6cwdaweex "{b}But!{/b}{w=0.2}{nw}"
            extend 3fcsgs " And this is a {i}big{/i} but!"
            n 3kcspuesi "..."
            n 3knmpo "I get it,{w=0.5} I really do."
            n 3fllem "People judge for the dumbest reasons."
            n 6fcsgs "And half the time,{w=0.45} they don't even {i}know{/i} you."
            n 3cdlem "They just see something or hear something and make up their mind."
            n 4fsgaj "But here's the thing,{w=0.4} okay?"
            n 6cnmfl "Their opinions don't define you."
            n 2cdrss "It took me a while to figure that out.{w=0.65}"

            if Natsuki.isLove(higher=True):
                $ chosen_tease = jn_utils.getRandomTease()
                n 2cslbo "..."
                n 2fdlfl "Ugh, they're {i}so{/i} annoying,{w=0.4}{nw}"
                extend 4fnmfr " bothering you like that."
                n 3cwdwr "Who do they think they are?!"
                n 3ccsss "Only I get to tease you."
                extend 3uwlbll " Nicely."
                extend 3fchbgesm " Natsuki-styled."
                n 3nslpu "Okay but,{w=0.3}{nw}"
                extend 3kcuss " for real though,{w=0.5}{nw}"
                extend 3kchbg " I think you're beyond amazing."
                n 4csqaj "And not because of what anyone else says."
                n 4fsgss "But because of who you {i}actually{/i} are."
                n 4nwmbgl "You've shown me through time and time again,{w=0.8}{nw}"
                extend 2nchnvl " just what kind of person you really are."
                n 4fwdgsl "So stand proud!{w=0.4}{nw}"
                extend 2fnmaj " And don't let the parrots get to you,{w=0.6}{nw}"
                extend 4kwmss " okay?"
                n 2ccstr "Plus,{w=0.2} they're not worth your time."
                n 2csgssl "You know who is?"
                n 6fcsdvf "That's right,{w=0.4} none other but {i}me{/i}."
                n 7uchbgf "Ehehe."
                n 7nslss "And...{w=0.3}{nw}"
                extend 3ccsaj " seriously,{w=0.5}{nw}"
                extend 7fchbgean " let me note down their name,{w=0.69} IP address,{w=0.3} crimes and all that."
                n 3fwlbg "So I can show them what my hands can do."

            elif Natsuki.isEnamored(higher=True):
                n 1flrsf "..."
                n 2fcsan "Darn...{w=0.2}{nw}"
                extend 2fsrfl " it's just so unfair when people do that."
                n 4ccsbo "Like,{w=0.2}{nw}"
                extend 3fslem " who even gave them the {i}right{/i} to judge?"
                n 6fnman "They don't know {i}anything{/i} about you."
                n 3ccsfl "Not.{w=0.2}{nw}"
                extend 3fcsaj " One.{w=0.2}{nw}"
                extend 3fcsan " Thing."
                n 2ksrsf "..."
                n 2cwmpo "Don't you dare let the parrots get to you,{w=0.7}{nw}"
                extend 2kcspu " okay?"
                n 2kwmbg "You're way better than whatever they are."
                n 6fkrca "They're not worth your time."

            elif Natsuki.isHappy(higher=True):
                n 2ccsup "..."
                n 2cdrsl "Those people...{w=0.4}{nw}"
                extend 4fsqfl " they have no right to judge you."
                n 6cwdsc "So don't you dare go thinking it's your fault,{w=0.9} okay?"
                n 3fslfl "You don't deserve to be judged."
                n 3ccsfl "I mean it."
                n 4fwlss "Don't let the parrots win."

            else:
                n 2csrca "Just...{w=0.2}{nw}"
                extend 4ccsfl " don't let them get to you."
                n 2ksgun "It's easier said than done, I know."
                n 4knmss "But you've got this."
                n 2kdwdv "I'm here if you need it."

        "No.":
            $ persistent._wowmtopics["wowmi_playa_judged"] = "false"
            n 1kcsflesi "Phew..."
            n 2csqfl "Okay,{w=0.2} good."
            n 2fcspo "I was about to throw hands."
            n 4knmbg "It's really good that you don't have to deal with that."
            n 3fcsun "But...{w=0.25}{nw}"
            extend 7kdtfl " is there anyone you know bothered by those judgemental people?"
            n 3cdwfl "If you know someone who's being judged,{w=0.5}{nw}"
            extend 3klrfl " stand up for them."
            n 3knmfl "You don't have to be loud about it or start a fight."
            n 6kcsss "Sometimes just saying{w=0.7}{nw} "
            extend 3fsqem "'hey, that's not cool!'{w=0.7}{nw} "
            extend 2ccssg "is enough."
            n 3kdwss "Check in with them afterwards,{w=0.7} too."
            n 4fnmbg "Let them know you see what's happening and you don't agree with it."
            n 2ndwsf "..."
            n 2kchbg "I wish someone did that for me."


    if Natsuki.isLove(higher=True):
        $ chosen_tease = jn_utils.getRandomTease()
        $ chosen_endearment = jn_utils.getRandomEndearment()
        if persistent._wowmtopics.get("wowmi_playa_judged") == "true":
            n 6cdlca "That's one of the reasons why I so wanna just...{w=0.5}{nw}"
            extend 3ccsgs " be right by your side and shut those people up."
            n 2cdwfr "...{w=0.45}{nw}"
            extend 2fsltrean " I'm still fuming about the fact that you're being bothered by those stupid judgy people..."
            n 7tsqpueid "..."
            n 7twmss "Just so you know...{w=0.4}{nw}"

        if persistent._wowmtopics.get("wowmi_playa_judged") == "false":
            n 1kcsss "I know you would."
            n 2ccsbsl "You're my [player],{w=0.47} after all."
            n 4knmbg "I'm really glad that no one's judging you unfairly."
            n 2kwmaj "Just know that if anything happens..."
            n 4kwrsm "I'm here,{w=0.4} okay?"
            extend 2kcsbgl " I'll always be here for you."
            n 6cwdbg "And!{w=0.28}{nw}"

        extend 3uchbg " I'll always,{w=0.4} {b}always{/b} have your back!"
        n 1knmbgl "...You're exactly that kind of person for me."
        n 4usrfll "That's...{w=0.3}{nw}"
        extend 3fcsbgf " that's why what I feel for you is real."
        n 4kwmssl "Because you're not just one of the parrots."
        n 4fklbgl "I know what you feel for me is real too."
        n 6fcsbsf "I mean,{w=0.25} you come here practically screaming about how much you love me every single day, {w=0.7}{nw}"
        extend 3fsqdvl "ehehe."
        n 4kwmbgl "So when I say 'I love you'?...{w=0.5}{nw}"
        extend 4kcssmf " I actually mean it,{w=0.56} [chosen_endearment]."
        n 4nwmbgfeaf "...Love you too,{w=0.49} [chosen_tease]."

    elif Natsuki.isEnamored(higher=True):
        if persistent._wowmtopics.get("wowmi_playa_judged") == "true":
            n 3ckleml "If they keep bothering you though?{w=0.6}{nw}"
            extend 7fsgbll " Ya' know where to find me!"
            n 2fcsbgl "I'll give them a piece of my mind."
            n 7fwldv "And maybe a piece of my fist if they {i}really{/i} push it."
            n 3fchbg "Haha!"
            n 2cllss "Alright,{w=0.3} I just meant that figuratively."
            n 4tnmsg "But you get what I mean,{w=0.58} right?"
            n 2fchbg "I've got your back."
        if persistent._wowmtopics.get("wowmi_playa_judged") == "false":
            n 2tchbg "I'm pretty sure you'd do that for me too."
            n 1kcsss "I just know it."
            n 2udlbg "Plus,{w=0.3} I don't think you just repeat what everyone else says."
            n 4ccsfll "That's...{w=0.3}{nw}"
            extend 5cdrfll " part of why I like having you around so much."
            n 2cwmeml "So...{w=0.3} thanks for being you,{w=0.5}{nw} "
            extend 2csrcal "I guess."
            n 2fslpul "Just don't let it get to your head or anything, {w=0.5}{nw}"
            extend 4fbkeml "ya' hear me?!"

    elif Natsuki.isHappy(higher=True):
        if persistent._wowmtopics.get("wowmi_playa_judged") == "true":
            n 2csrfl "Those people can be so irritating sometimes."
            n 2fcsup "Acting like they've got everything figured out."
            n 4cwmaj "You're above that,{w=0.34} okay?"
        if persistent._wowmtopics.get("wowmi_playa_judged") == "false":
            n 2clrfl "Still though...{w=0.5}{nw}"
            extend 2ccssf " it's so wild to me how fast people make up their minds."
            n 6ftrem "One rumor and suddenly the world's upside down."
            n 3cllss "I think you're the opposite of that."
        n 2tlraj "That's just the kind of person I think you are."
        n 7tsqbg "That's kinda rare,{w=0.5} you know?"
        n 2nsraj "So...{w=0.5} "
        extend 2nsqbg "yeah."
        n 2cnmaj "Keep staying this way,{w=0.5}{nw}"
        extend 3fchssean " or else."

    else:
        if persistent._wowmtopics.get("wowmi_playa_judged") == "true":
            n 2cslem "It's just...{w=0.5} how people are sometimes."
            n 4cplsl "I'm sorry that you're being judged."
            n 4cnmss "It'll get better,{w=0.5}{nw}"
            extend 2kwlsm " I'm sure of it."
        if persistent._wowmtopics.get("wowmi_playa_judged") == "false":
            n 2twmfl "But...{w=0.4} you're not like those parrots,{w=0.7} are you?"
            n 4cdlem "I mean...{w=0.6} you wouldn't just judge something without trying it first{w=0.5}, right?"
            n 2cdrfl "And you're not the type to just repeat what other people say without thinking,"
            n 4tsqfl "... right?"
            n 2nsrun "..."
            n 2nsrtr "Just checking."
    jump ch30_loop

init 5 python:
    registerTopic(
        Topic(
            persistent._topic_database,
            label="talk_wowm_aascari",
            unlocked=True,
            prompt="Why do you hate horror?",
            category=["Fears"],
            player_says=True,
            nat_says=False,
            affinity_range=(jn_affinity.NORMAL, None),
            location="classroom"
        ),
        topic_group=TOPIC_TYPE_NORMAL
    )

label talk_wowm_aascari:
    if get_topic("talk_wowm_aascari").shown_count > 0:
        n 7tdtaj "Huh...?"
        n 3tsqfl "Hey...{w=0.4} didn't we talk about this already?"
        n 3csrpo "..."
        n 2ccspo "Hmph...{w=0.35}{nw}"
        extend 2nwmpo " fine...{w=0.4}{nw}"
        extend 2nsqss " I'll humour you and tell you again."
    else:
        n 3tnmfl "You wanna know why I don't like horror?"
    n 3cslpol "...{w=0.35}"
    n 1fcseml "I-{w=0.2}it's not even that it scares me.{w=0.5}"
    n 2fsrpul "Well...{w=0.3}{nw}"
    extend 2fcspul " okay,"
    extend 5cllajless " {size=12}maybe just a little bit.{/size}{w=0.3}{nw}"
    n 4ccsajl "B-{w=0.2}{nw}"
    extend 4fbkeml " but that's not the main thing!"
    n 2cllfl "Horror makes me feel...{w=0.75}{nw}"
    extend 4ccssf " powerless."
    n 2cdlaj "Like, {w=0.3}{nw}"
    extend 2ccsup "what's the point?"
    n 3clrfl "Someone gets chased.{w=0.55}{nw}"
    extend 4kllem " Someone gets hurt.{w=0.55}{nw}"
    extend 4kwmss " Maybe they survive.{w=0.7}{nw}"
    extend 4ccsun " Maybe they don't.{w=0.55}"
    n 3fnmem "And for what?"
    n 4cdlpu "Just...{w=0.3}{nw}"
    extend 2kcsfl " suffering for entertainment."
    n 2klrsr "...{w=0.35}"
    n 2kwmss "I like stories where people get a chance to actually{w=0.35}{nw} "
    extend 6ccsaj "{i}solve{/i} things."
    n 3klrss "Where kindness matters. "
    extend 4fsqbg " Where cleverness wins."
    n 4kdwss "Where characters help each other instead of just...{w=0.7}{nw}"
    extend 2cslca " running and screaming."
    n 4cdrfl "Anyone can draw blood."
    n 6ccsss "It takes skill to make me cry over a character being {i}happy{/i}."
    n 4cdlfl "Horror just feels...{w=0.35}{nw}"
    extend 2ccsem " mean."
    #yo change expression
    n 7tnmaw "Why did {i}you{/i} ask?"
    extend 4csqss " That's the real question."
    show natsuki option_wait_curious
    menu:
        n "Do {i}you{/i} like horror or something?"

        "Yes.":
            $ persistent._wowmtopics["wowmi_liky_playa_horra"] = "likes"
            n 1tnmpu "..."
            n 2nllaj "Okay,{w=0.3} so..."
            n 2kchbgesd "I don't get it."
            extend 2ksrssess " Like,{w=0.2} at all."
            n 2nchgn "But you do you!"
            n 4nslss "I just...{w=0.35}{nw}"
            extend 2ccsdveso " don't understand how anyone enjoys being scared."
            n 2ckraj "But I mean...{w=0.45}{nw}"
            extend 2nsqbg " I'm not gonna judge you for it."
            if get_topic("talk_wowm_judgemento").shown_count > 0:
                n 7ttlss "That would make me a hypocrite,{w=0.7} wouldn't it?"
                n 3tchbselg "After everything I just said about people judging stuff they don't like."

            else:
                n 2fchgn "Ehehe."

            n 2tllaw "So...{w=0.35}{nw}"
            extend 7tnmbg " what do you like about it?"
            n 7tsqss "Is it the {cps=0}adrenaline?{/cps}"
            extend 6csqbg " The {cps=30}suspense?{/cps}"
            n 7twrbg "Or do you just like watching people make bad decisions and get eaten?"
            n 2nchsm "Ehehe."

        "No.":
            $ persistent._wowmtopics["wowmi_liky_playa_horra"] = "dislikes"
            n 4uspskeex "For real?!{w=0.5}"
            n 4uwdgsedz "Like,{w=0.12} you're not just saying that?"
            n 4kctbg "I thought I was the only one!"
            n 1nchlg "This is so nice."
            n 3fkrbg "Finally,{w=0.2} someone with actual taste."
            n 2fcsbg "You have no idea how refreshing this is."
            n 2cuppo "Because I'm {i}so{/i} done with people trying to convince me to watch scary stuff."
            n 3fnmbg "You and me?{w=0.35}{nw}"
            extend 3uchgnedz " {i}We{/i}{w=0.4} can watch something actually good."

    if Natsuki.isLove(higher=True):
        $ chosen_tease = jn_utils.getRandomTease()
        $ chosen_endearment = jn_utils.getRandomEndearment()
        n 2tsqpu "..."
        show natsuki 2tsqsm at jn_center
        n 3fkrbgl "And wow,{w=0.5} you're{w=0.45}{nw}"
        extend 4fcsawl " {i}suuucchh{/i}{w=0.35}{nw}"
        extend 7tsgssl " a [chosen_endearment] for asking,{w=0.5}{nw}"
        extend 3uchgnl " ehehe."
        n 3nsrss "Most people don't care about the reason."
        n 7tnmfl "They just say{w=0.35}{nw}"
        extend 6tcsem " 'you're being dramatic'{w=0.35}{nw}"
        extend 3nslaj " or{w=0.29}{nw}"
        extend 6ttrgs " 'it's not even scary.'"
        if persistent._wowmtopics.get("wowmi_liky_playa_horra") == "likes":
            n 3nslpo "...{w=0.5}"
            n 7tdtpu "Why did you ask that initially anyway?{w=0.35}"
            n 3fchbgean "I swear,{w=0.4} if you're planning to make me watch one with you."
            n 7tsgsm "But...{w=0.35}{nw}"
            extend 3fchgn " pretty sure you just wanna know more about me,{w=0.5}{nw}"
            extend 3uchsml " ehehe."
            n 4flrpol "It better be that,{w=0.6} or else.{w=0.35}"
        elif persistent._wowmtopics.get("wowmi_liky_playa_horra") == "dislikes":
            n 2uchbg "Glad you're on the same page with me,{w=0.9} though."
            n 4fspsm "We're on the same team!"
            extend 2fcsctl " As we should be, {w=0.4}{nw}"
            extend 2nchgnl "ehehe."
        n 2fwlbgl "Love you too,{w=0.4} [chosen_tease]."
#maybe add the persistent thing haha
    elif Natsuki.isEnamored(higher=True):
        if persistent._wowmtopics.get("wowmi_liky_playa_horra") == "likes":
            n 2twmaj "I really didn't expect that you would like horror."
            extend 2kcsbg "I {i}really{/i}{w=0.25} don't get the appeal."
            n 2nsltr "But...{w=0.15}{nw}"
            extend 6ucsbg " oh well!{w=0.5}"
            n 6fnmbg "Besties gotta have something to fight about,{w=0.5}{nw}"
            extend 7fwlgn " yeah?{w=0.7}"
            n 2uchlg "Ehehe!"
        elif persistent._wowmtopics.get("wowmi_liky_playa_horra") == "dislikes":
            n 4fwdbg "Now what you up for,{w=0.6} huh?{w=0.4}{nw}"
            extend 3fchgn " Hehe!"
            n 4fbklg "You probably can't tell,{w=0.7} but I'm literally bouncing in my seat right now!"
            n 2cchgn "Ehehe!"
        n 2fchbgl "You're sweet for asking at first,{w=0.9} though."
        n 2clrpo "Most people just tell me I'm being a baby about it."
        n 4ndrbo "So...{w=0.5}{nw}"
        extend 2uchnv " thanks for asking."
        n 4uwmbg "It's nice that you actually want to know about what I think."
        n 2uchsm "That means a bunch!{w=0.6} Ehehe."

    elif Natsuki.isHappy(higher=True):
        if persistent._wowmtopics.get("wowmi_liky_playa_horra") == "likes":
            n 2tdtca "You're not gonna try and make me watch one,{w=0.9} are you?"
            n 2csltr "Cause that's a hard no."
        elif persistent._wowmtopics.get("wowmi_liky_playa_horra") == "dislikes":
            n 2fcsfl "Thank{w=0.2}{nw}"
            extend 2cupaw " {i}god{/i}{w=0.2}{nw}"
            extend 4usqss " you of all people have taste."
        n 4fchbgl "But...{w=0.2}{nw}"
        extend 2nllss " yeah,{w=0.2}{nw}"
        extend 2ndlss " thanks for asking,{w=0.6} I guess."
        n 2nchsm "It's kinda nice to get that off my chest."

    else:
        n 1ndrsf "So...{w=0.5}{nw}"
        extend 2ndwaj " yeah."
        n 2cllss "That's my answer."
        if persistent._wowmtopics["wowmi_playa_liky_horra"] == True:
            n 4csqfr "Don't expect me to watch one with you or anything."
        if persistent._wowmtopics["wowmi_playa_liky_horra"] == False:
            n 2ndrss "Glad that we agree on that,{w=0.7} at least."

    jump ch30_loop

init 5 python:
    registerTopic(
        Topic(
            persistent._topic_database,
            label="talk_wowm_takenfromeurobradi",
            unlocked=True,
            prompt="How did you stop judging people you just met?",
            category=["Life"],
            player_says=True,
            nat_says=False,
            affinity_range=(jn_affinity.NORMAL, None),
            location="classroom"
        ),
        topic_group=TOPIC_TYPE_NORMAL
    )

label talk_wowm_takenfromeurobradi:
    if get_topic("talk_wowm_takenfromeurobradi").shown_count > 0:
        n 7tnmajeqmsbr "Huh..?"
        n 3tsqss "We already talked about this,{w=0.7} didn't we?"
        n 3ndtposbr "..."
        n 1fkrcs "Alright...{w=0.5}{nw}"
        extend 7nkraw " I'll tell you again."

    else:
        n 2nsqaj "Woah..."
        extend 2csrpo " personal much."
        n 4ccsca "...{w=0.2}{nw}"
        extend 2cdwss "I'll be honest."

    n 6cslsg "I didn't just wake up one day and decide to be nice.{w=0.73}{nw}"
    extend 4ccsbg " I had to {i}learn{/i} it."
    n 6ttlgs "When I first joined the club?{w=0.65}{nw}"
    extend 3kchtsesz " I had a lot of opinions about everyone."
    n 7tlrfl "Like...{w=0.3}{nw}"
    extend 3cllun " Monika seemed way {cps=45}{i}too{/i}{/cps}...{w=0.5}{nw}"
    extend 6uchsmedz " perfect."
    n 4csrtr "Sayori seemed...{w=0.45}{nw}"
    extend 6ccsem " {i}waayy{/i} too cheerful."
    n 7ctraj "And Yuri?{w=0.5}{nw}"
    extend 7nllfl " She seemed...{w=0.53}{nw}"
    extend 2cdrpo " well,{w=0.33} you know."
    n 2kcsss "...But then I caught myself doing it:"
    extend 4clrss " Judging them based on like{w=0.45}{nw} "
    extend 5cdwdveszsbl "...{w=0.38}{nw}"
    extend 5cdltrsbl " nothing."
    n 5kchnvesd "..."
    n 3ksrss "And I thought...{w=0.67}{nw}"
    extend 4kdwss " 'wait,{w=0.37} this is exactly what people do to me.'"
    n 6ftlem "People look at me and see a short girl who likes pink and manga."
    n 2csqan "They don't bother to look deeper,{w=0.6} and instead just assumes that I'm {i}childish{/i}."
    n 3ccsup "And I {i}hate{/i} that."
    n 2cdrun "So I asked myself..."
    extend 4cdwsf " 'why am I doing the same thing to them?'"
    n 2kchbg "...{cps=30}Aaannd{/cps} I didn't have a good answer."
    n 2ktlfs "But I'll be honest,{w=0.5}{nw}"
    extend 1cdltr " I still judge sometimes."
    n 2kcsss "It's kind of a default thing for me."
    n 6cslfs "The difference is...{w=0.5}{nw}"
    extend 3ccsss " I try to stop myself when it matters."
    n 7cdlaj "Like back then,{w=0.5} I realised something."
    n 3ctrpo "If I kept being all judgey and closed off?"
    n 2kdwca "It was gonna add tension to the club."
    n 5csrflsbl "And {i}I{/i} was the one who needed something from them."
    n 4udttr "I knew that if I continued to be standoffish,{w=0.9} no one would wanna help me."
    n 4ccsem "So I told myself:{w=0.6}{nw}"
    extend 2cdwaw " 'You don't have to like them right away. But you can't judge them before you know them.'"
    n 7tsqss "And after getting to know them better?"
    n 2kchbssbr "...I found out that I was wrong about all of the prejudiced assumptions I had all along."
    n 2kllpu "Monika wasn't perfect;{w=0.5} she was just trying her best to hold everything together."
    n 2kcssf "Sayori wasn't just cheerful;{w=0.56} she was fighting her own battles."
    n 7ktraj "And Yuri?{w=0.35}{nw}"
    extend 6kchbg " She's actually really sweet once you get past the whole...{w=0.7}{nw}"
    extend 7cdrss " tough starting."
    n 4tdlaj "So I guess...{w=0.5}{nw}"
    extend 2kcsbg " the answer is:{w=0.2} I realised I was doing the exact thing I hated."
    n 2cdwss "And I didn't and don't wanna be that person."

    if Natsuki.isLove(higher=True):
        $ chosen_tease = jn_utils.getRandomTease()
        $ chosen_endearment = jn_utils.getRandomEndearment()
        n 3tdtss "I try to give everyone that same chance after that.{w=0.98}{nw}"
        extend 3kchct " The chance to be more than my first impression."
        n 6kwrss "It's made everything better."
        extend 4kwmfsl " Including meeting you,{w=0.7} [chosen_endearment]."
        n 3ndlaj "I mean...{w=0.3}{nw}"
        extend 3tchbg " if I had judged you right away?"
        n 4cdrcsl "I would've missed out on...{w=0.5}{nw}"
        extend 2kcsssf " this."
        n 1uklajl "So...{w=0.21}{nw}"
        extend 4nwmsml " thanks for being worth the chance."
        n 3uchblleaf "Love you, [chosen_tease]."

    elif Natsuki.isEnamored(higher=True):
        n 2tupss "And honestly?{w=0.4}{nw}"
        extend 2kcsfs " I'm glad I learned to do that."
        n 7nsraj "Because if I hadn't?"
        n 3kchsm "I might have missed out on getting to know you."
        n 2cwrgn "Ehehe."
        n 3tplbg "So...{w=0.2}{nw}"
        extend 7uchnv " thanks for being worth the chance, [chosen_endearment]."

    elif Natsuki.isHappy(higher=True):
        n 7utrfl "And honestly?{w=0.5}{nw}"
        extend 6uwmfs " I'm glad I learned to do that."
        n 3nchsm "It's made things a lot better."
        n 1uchbg "Ehehe."

    else:
        n 2tcsaw "So...{w=0.5}{nw}"
        extend 7cupss " yeah.{w=0.2} That's how I did it."
        n 3ndwss "It's not always easy,{w=0.56} but it's worth it."

    jump ch30_loop
#UNFINISHEDDDD
#YOURE THOUGHTFUL, CARING,

init 5 python:
    registerTopic(
        Topic(
            persistent._topic_database,
            label="talk_wowm_nutakecompliments",
            unlocked=True,
            prompt="Why is it hard to accept a compliment sometimes?",
            category=["Life"],
            player_says=True,
            nat_says=False,
            affinity_range=(jn_affinity.NORMAL, None),
            location="classroom"
        ),
        topic_group=TOPIC_TYPE_NORMAL
    )

label talk_wowm_nutakecompliments:
    if get_topic("talk_wowm_nutakecompliments").shown_count >= 5:
        $ nutakecompliment_visit_count = get_topic("talk_wowm_nutakecompliments").shown_count
        $ rando_nutakecompliments_intro = renpy.random.randint(1, 2)
        if rando_nutakecompliments_intro == 1:
            n 1tnmpuesp "..."
            n 3tdtfl "[player]..."
            n 3tsqajeqm "You've been at this topic like what...{w=0.6}{nw}"
            extend 6tchbgsbl " [nutakecompliment_visit_count] times already?"
            n 2csrsslsbl "Either you just really wanna compliment me...{w=0.8}{nw}"
            n 2clrlgsbr "Or you wanna hear all the other answers I have for other choices I have for you,{w=0.8} huh."
            n 4fcsdvsbr "Either way..."

        elif rando_nutakecompliments_intro == 2:
            n 3tsqajeqm "{cps=21}...Uh?{/cps}"
            n 2tsqdv "Pretty sure we've had this conversation already..."
            extend 7ttrlg " Wouldn't you agree?"
            n 2fchsm "Ehehe!"
            n 2ckrsg "Fine...{w=0.1} fine..."

    elif get_topic("talk_wowm_nutakecompliments").shown_count > 0:
        n 2tnmsleqm "{cps=21}Eh...?{/cps}"
        n 3tsgbg "This again?"
        n 3nllpo "..."
        n 4usrpu "Welp...{w=0.48}{nw}"
        extend 2nwmss " I'll just talk about it again."

    else:
        n 4uskaj "Oh woah{cps=29}...{/cps}{w=0.57}"
        extend 2kcsss " I get you instantly."

    n 7ttlpu "Why is it,{w=0.42} huh?"
    n 2usltr "I mean...{w=0.4}{nw}"
    extend 1cdwss " I myself don't {cps=29}{i}really{/i}{/cps}{w=0.32} have a problem with compliments..."
    extend 5csrcssbl " {cps=21}I think...?{/cps}"
    show natsuki 4fcsss
    menu:
        n "Try me.{w=0.33} I wanna see if compliments have any effect on me too."

        "You are gorgeous.":
            n 4ccuemleex "G-{w=0.2}Gorgeous?!"
            n 4cwmwrl "W-{w=0.2}Where did that come from?!"
            show natsuki 2cdlunl
            $ replied = renpy.display_menu([("You did tell me to compliment you.", True)], screen="wowm_compliment_wait")
            if replied:
                n 1fbkwrl "S-{w=0.19}shut it!!"
                n 2clrpol "I-{w=0.16}I know that!{w=0.4} Obviously!"
            else:
                n 1fbkwrleex "Don't stare at meee!"
                n 2fllpofsbr "I know what you're about to say."
            #n 4ccuemleex "..!"
            #n 4cwmwrl "I'm {i}not{/i}!!!"
            #n 1fbkwrl "Are you just making fun of me?!"

        "You always make my bad days a little better.":
            n 4ccuemleex "..!"
            n 2cdwupl "..."
            n 4fcsanl "..."
            n 4cwdflf "..."
            n 2fdwunf "..."
            n 4fbkwrl "..S-{w=0.26}Stop staring at me already!!"
            n 2clrpol "What do you even expect me to say?!"
            #n 4cwmwrl "I'm {i}not{/i}!!!"
            #n 1fbkwrl "Are you just making fun of me?!"

        "Your smile erases every worry I'll ever have.":
            n 4uwdemlesu "M-{w=0.12}My smile?!"
            n 2cllajl "That's...{w=0.3}{nw}"
            extend 4fbkwrl " that's so sappy!"
            n 4ksggsl "You can't just say stuff like that!"
            n 1ccsfll "Erases every worry...{w=0.56}{nw}"
            extend 4fnmunl " what does that even mean?!"
            n 2fcspol "You're such a dork."
            #n 4uskpul "I-{w=0.29}{nw}"
            #extend 4flleml "I'm not-{w=0.39}{nw}"
            #extend 1fcsunl " I mean...{w=0.39}{nw}"
            #extend 2klrpol " that's-{w=0.49}{nw}"
            #extend 2cdwupl " ugh!"
            #n 4cbkgsless "J-{w=0.19}just shut up!!!"

        "You're so lovable.":
            n 4uskgsl "W-{w=0.19}wha-?!"
            n 2cwdeml "L-{w=0.19}lovable?{w=0.5}"
            n 2cdlpol "That's such a cheesy word..."
            n 3cwmgsl "I can't believe you said that out loud!"

    # I forgot exactly where but I think it was around here where the lines fell outside a label
    # I just fixed the spacing a bit so everything is properly contained now -z

    n 2ccspol "...{w=0.5}"
    extend 4cslfslesd "..."
    n 2fcsupl "Mmmnnnn-!"
    n 4fbkgsl "Okay!{w=0.39}{nw}"
    extend 2cllunl " {fast}{cps=0}Okay okay okay{/cps}."
    n 2ccspol "...{w=0.5}Test over,{w=0.58}{nw}"
    extend 2cdrpol " I get your point,{w=0.6}{nw}"
    extend 5clltrl " maybe I {i}do{/i} struggle a little with compliments...{w=0.45}"
    n 2kcsaj "It's just...{w=0.47}"
    $ random_nucompli = renpy.random.randint(1, 2)

    if random_nucompli == 1:
        n 6tupsl "When someone says something nice to me..."
        extend 1kllpo " I don't really know what to do with it."
        n 2kchbg "Like,{w=0.2} my brain kind of just goes...{w=0.6}{nw}"
        extend 7ccsemlesp " uhhhh..?"
        n 4fbkgsl "I just dunno what or how to reply when I'm hit with that!"
        n 3ccsajesi "..."
        n 1nslaj "Like...{w=0.37}{nw}"
        extend 6tsqss " Criticisms?{w=0.67}{nw}"
        extend 2ccssgedz " I can handle that."
        n 4fsqbg "I can argue back,{w=0.54}{nw}"
        extend 2nkrbl " ignore it,{w=0.46}{nw}"
        extend 7fdtgn " or prove them wrong."
        n 4kchsssbr "But compliments?{w=0.7}"
        n 6ksqbg "You can't exactly fight them,{w=0.77}{nw}"
        extend 3ksrpo " and ignoring em' makes you look rude as heck."
        n 6cwdgs "Plus!"
        extend 3ndlem " You can't really{w=0.7}{nw}"
        extend 6csgsr " {i}prove{/i}{w=0.55}{nw}"
        extend 1kcsfs " someone wrong for being nice."
        n 2cslpu "So I just...{w=0.43}{nw}"
        extend 2ckraj " y'know."
        n 5ksrss "I say something dumb like{w=0.86}{nw}"
        extend 2tdtaj " 'Uh,{w=0.44}{nw}"
        extend 2cslem " thanks,{w=0.5} I guess.'{w=0.67}{nw}"
        extend 4kcsawesd " or{w=0.49}{nw}"
        extend 2cupem " 'Whatever'."
        n 5kdtcsesd "Then I feel like a total donut{w=0.58}{nw}"
        extend 5kdlca " because I just made it weird."
        n 4kctnv "..."
        n 4kcsfs "It's worse when...{w=0.5}{nw}"
        extend 6ksrss " when someone actually {i}means{/i}{w=0.6} it."
        n 2ctlaj "When it's not just like a casual{w=0.67}{nw}"
        extend 3nchbsedz " 'Nice job'{w=0.56}{nw}"
        extend 3cuppo " or whatever."
        n 3kkrsl "When they're being all sincere,{w=0.67} I never know what to do with my face."
        n 6fcsca "Because what do you even reply to such a compliment when someone is being so genuine about it?"
        n 1nslpo "It's kind of...{w=0.56}{nw}"
        extend 2cdwaj " scary to me.{w=0.47}"

    elif random_nucompli == 2:
        n 2nsraj "I didn't really grow up hearing nice things all that often."
        n 6ttlfl "At most, people praised my cupcakes...{w=0.67}{nw}"
        extend 2ksrbg " but that was kinda it."
        n 3csgtr "And no,{w=0.4}{nw}"
        extend 6csqca " calling me 'cute' isn't registered as a nice thing to me..."
        if Natsuki.isLove(higher=True):
            extend 3fcspol " unless it's you who's saying it."
        elif Natsuki.isEnamored(higher=True):
            extend 3fcspol " unless you really mean it."
        n 1ndtfl "So when someone compliments me...{w=0.7}{nw}"
        extend 4uslun " it just feels{w=0.67}{nw}"
        extend 2csraj " off."
        n 1cdlfl "Like they're lying,{w=0.67}{nw}"
        extend 2cdrfr " or that they want something from me."
        n 2kchbgsbl "You get used to people being snippy,{w=0.7} I guess."
        n 2tsrpo "If someone's always putting you down...{w=0.78}{nw}"
        extend 1kcsbo " you start thinking{w=0.55}{nw} "
        extend 2cdrfl "'Yeah yeah,{w=0.15} I know.'{w=0.6}{nw}"
        extend 1fcssl " instead of{w=0.49}{nw}"
        extend 4fwmwrean " 'How could they?'"
        n 3klrpu "..."
        n 1nslfl "So,{w=0.14} when someone's actually being nice...{w=0.89}{nw}"
        extend 7ckraj " it's hard to not get suspicious."
        n 3ccsfl "There's always a voice in my head that says:"
        extend 6cslem " 'They're just being nice.',{w=0.56}{nw}"
        extend 1cdwun " 'They don't really mean it.'{w=0.57}{nw}"
        extend 2nsraj " or{w=0.39}{nw}"
        extend 1kcsem " 'They'll change their mind later.'"
        n 2kdrbg "It's easier to believe the bad stuff,{w=0.8}{nw}"
        extend 2kklbo " since that's what I'm used to,{w=0.6}{nw}"
        extend 2ccsfs " that's what feels normal."
        n 6tchsssbl "And my go-to response?"
        n 2kcsflesi "Hah..."
        n 2fdwfr "I get defensive,{w=0.5}{nw}"
        extend 3kupsssbr " act like I don't care,{w=0.6}{nw}"
        extend 5clrbgsbl " or I make a joke to brush it off."
        n 1nslsssbr "It's easier than just taking it and saying 'thanks', {w=0.9}{nw}"
        extend 3kchss "for some reason."

    n 4ccssl "..."
    n 5udtpo "So...{w=0.41}{nw}"
    extend 4ncsaj " yeah."
    n 2nsqtr "That's the whole tragic backstory."
    n 7ttlaw "Point is,{w=0.4} compliments are...{w=0.4}{nw}"
    extend 2nlrpo " weird{w=0.3} for me."
    #n 7nwdfl "Maybe you feel that way too."
    n 2uklaj "So...{w=0.4} what about you?"
    show natsuki 7twmaweqm
    #jump reason_menu

    $ wowm_nucompli_page = 1

    # Either a jump or fall through works for these, up to what you prefer.
    # Original jump lines are just commented out if you want them -z
    # FALL THROUGH

# This label name is very generic, I would highly recomend making it more specific to avoid submod
# conflicts, for example every label of mine that isn't a topic starts with 'zom_' -z
label wowm_compli_menu:
    if wowm_nucompli_page == 1:
        menu:
            n "What's {i}your{/i} reason for being bad at receiving compliments?"

            "I think that I'm not worthy.":
                $ persistent._wowmtopics["no_recieve_complimens"] = True
                n 2knmpu "..."
                n 2kslfl "I feel you."
                n 1ccsun "Sometimes...{w=0.15} an unasked-for thought just pops into your mind,{w=0.98}{nw}"
                extend 6cuptr " like...{w=0.4}{nw}"
                extend 3ksrfs " 'Why would anyone say anything nice about {i}me{/i}?'"
                n 4kwmbg "But here's the thing,{w=0.5}{nw}"
                extend 6fcsaw " you {i}are{/i} worthy."
                if Natsuki.isHappy(higher=False):
                    n 2fcspol "D-{w=0.14}don't make me say this twice."
                if Natsuki.isEnamored(higher=False):
                    n 2clltrl "I don't know how to say it any plainer,{w=0.67} so just...{w=0.5} take it."
                if Natsuki.isLove(higher=False):
                    n 4cwmtrl "I mean it."
                    n 2clrbgfsbl "I-{w=0.14}I did choose you,{w=0.67} didn't I?"
                    n 4kwmcsf "You didn't have to do anything for that... {w=0.78}{nw}"
                    extend 3uchbgf "you were already enough."
                    n 4fnmdvf "Don't act like my love fell on you out of nowhere, {w=0.67}{nw}"
                    extend 2kwlbgf "[player],{w=0.3} you earned every bit."
                #jump after_reason_menu
                # FALL THROUGH

            "I'm afraid of the expectations that come with accepting it.":
                $ persistent._wowmtopics["no_recieve_complimens"] = True
                n 7ksrfs "Ahh.{w=0.5} I get that."
                n 3tdwfr "Like{cps=30}...{/cps}{w=0.5} they say you're good at something{w=0.6} and suddenly you gotta keep proving it."
                n 1kdlpo "That's a lot of a pressure."
                n 2csrsr "Especially when it feels like there are eyes tracking your every move waiting for you to slip up."
                n 6fuptr "And once you do slip a little,{w=0.6}{nw}"
                extend 3ccsup " they pounce on you like you lied to them,{w=0.9}{nw}"
                extend 2cslsc " as if you owed them an explanation."
                n 6kdrun "So it really seems like it's better to just not give them or anyone the chance."
                n 2ccsfl "It's really unfair and that shouldn't be how it works."
                n 4cdtem "Being good at something doesn't make you a fraud when you mess up."
                if Natsuki.isHappy(higher=False): ## TODO:
                    n 2clrssl "I-{w=0.14}I'm not just saying that to be nice,{w=0.5} 'kay?'"
                if Natsuki.isEnamored(higher=False):
                    n 2kwmss "You don't have to be perfect for me to think you're worth the effort."
                if Natsuki.isLove(higher=False):
                    n 2knmsl "You don't owe me perfection.{w=0.6}"
                    n 3csrajl "That's not what I signed up for.{w=0.5}{nw}"
                    extend 4ccssrl " And it's not what I'm staying for, neither."
                    n 4kwmbgl "I'm staying for {i}you{/i}.{w=0.5}{nw}"
                    extend 2uchnvl " Good days and the other ones."
                #jump after_reason_menu
                # FALL THROUGH

            "I was told to deflect it growing up.":
                $ persistent._wowmtopics["no_recieve_complimens"] = True
                n 4kcsfl "I see..."
                n 4knmsr "Like accepting praise means you're full of yourself,{w=0.67} huh."
                n 6kwmaj "So you have to learn to brush it off to show that you're 'humble'."
                n 1kcsun "That's hard to shake."
                n 3knmfl "When you hear it enough times as a kid,{w=0.5}{nw}"
                extend 2csrsr " it just starts sounding like...{w=0.7} what you're supposed to do."
                n 4csqfl "Like a rule,{w=0.4}{nw}"
                extend 2knmpu " or a fact,{w=0.44}{nw}"
                extend 2ccsun " or just that everybody you know also does it,{w=0.8} and so you should too."
                n 3ccsaj "But...{w=0.5}{nw}"
                extend 4fsqfr " whoever told you that had it completely backwards."
                n 2ksqgs "Taking a compliment isn't being full of yourself."
                n 2clrss "It's just...{w=0.4}{nw}"
                extend 3kchbg " letting someone be nice to you."
                if Natsuki.isHappy(higher=False):
                    n 2ccsajlsbl "A-{w=0.14}and yeah,{w=0.5} "
                    extend 2csrpolsbl "I know how ironic that is coming from me."
                    n 7csqpo "Don't you dare point it out."
                if Natsuki.isEnamored(higher=False):
                    n 2kwmss "You're allowed to let{w=0.5}{nw}"
                    extend 6ccsgn " {i}me{/i}{w=0.2}{nw}"
                    extend 3ckrbg " be nice to you,{w=0.6} at the very least."
                    n 3fchbgl "That's kind of the whole deal here."
                if Natsuki.isLove(higher=False):
                    n 3fcsbslsbl "And who better than me to be that someone?{w=0.78}{nw}"
                    extend 6ckrssl " I'm already here,{w=0.6} aren't I?"
                    n 4kwmssl "So just...{w=0.4}{nw}"
                    extend 3cchgnl " let me say the nice things,{w=0.67} even if you don't wanna accept them yet."
                    n 1uwmdvl "I'm not going anywhere."
                #jump after_reason_menu
                # FALL THROUGH

            "I just don't know how to respond.":
                $ persistent._wowmtopics["no_recieve_complimens"] = True
                n 4uwdem "I know right?"
                n 3kkrgs "Like...{w=0.3} what are you even supposed to say?"
                n 7kcsfs "'Thanks' somehow feels weird,{w=0.5} and anything else feels fake."
                n 5kdtcsesd "And when you freeze and it gets quiet...{w=0.67}"
                extend 2cslsr " you're sitting there overthinking {i}that{/i} too."
                n 4ccssc "Ugh.{w=0.3} Great."
                n 2ccspu "..."
                n 4nsgaj "For what it's worth,{w=0.5}{nw}"
                extend 6tdtss " it's not a test{w=0.5} and nobody's marking you on it."
                n 6cchbg "So simply saying 'thanks' is fine even if it may feel weird."
                n 7fklbg "Heh.{w=0.5} And if you freeze?"
                n 3fchlg "I'll just keep talking enough for the both of us.{w=0.5}{nw}"
                extend 3fkrsg " You're welcome."
                if Natsuki.isHappy(higher=False):
                    n 2clrss "Y-{w=0.14}you can thank me for that later."
                if Natsuki.isEnamored(higher=False):
                    n 2kwmss "You don't have to have the perfect reply."
                    n 4uchsm "Just not running away is plenty."
                if Natsuki.isLove(higher=False):
                    n 3csrajl "I know I'm not exactly...{w=0.5} good at this,{w=0.4} but I mean it."
                    n 3knmcs "You don't have to know what to say with me.{w=0.6}"
                    n 2cklawl "That's not the part I care about."
                    n 1kwmbgl "I care that you're here.{w=0.8}{nw}"
                    extend 2uchnvl " That's already enough for me."
                #jump after_reason_menu
                # FALL THROUGH

            "→ʚ Next page ɞ→":
                $ wowm_nucompli_page = 2
                jump wowm_compli_menu

    # Changed this to just 'else' to catch weird edge cases, functions the exact same -z
    else:
        menu:
            n "What's {i}your{/i} reason for being bad at receiving compliments?"

            "I think other people are better than me.":
                $ persistent._wowmtopics["no_recieve_complimens"] = True
                n 2kcssr "Yeah...{w=0.34} I get that."
                n 6cdwsf "You look at everyone else and feel like you don't measure up,{w=0.87}{nw}"
                extend 3ccsfl " like there's some scoreboard you're always losing on."
                n 4cwdfl "That's not true,{w=0.6} by the way."
                n 1cnmgs "Being the best at something isn't why anyone listens to you."
                if Natsuki.isHappy(higher=False):
                    n 2ccseml "A-{w=0.14}and don't go arguing with me about it either."
                    n 2fsqss "I'm right and you know it."
                if Natsuki.isEnamored(higher=False):
                    n 4kwmss "You don't have to win some invisible contest to matter to me."
                if Natsuki.isLove(higher=False):
                    n 6tdtaw "You think I picked you because you scored highest?{w=0.67}"
                    n 4kwmss "I picked you because you're {i}you{/i}."
                    n 2ccspof "I wouldn't trade that for anybody else's best day."
                #jump after_reason_menu
                # FALL THROUGH

            "I fear it'll be used against me later.":
                $ persistent._wowmtopics["no_recieve_complimens"] = True
                n 2cnmfl "Ugh,{w=0.3} yeah."
                n 2kcsfl "A really valid fear,{w=0.56} sadly."
                n 1csrem "If nice words came with strings before...{w=0.82}{nw}"
                extend 2kcsun " trusting them again is gonna be hard."
                n 2cslsr "You're gonna keep waiting for the shoe to drop,{w=0.78}{nw}"
                extend 4ccsun " the 'but'{w=0.5}{nw}"
                extend 2csrsr " whenever someone's kind to you."
                n 4kcsfl "So I get why you'd think that way."
                n 3cwdfl "But that's not your fault at all,{w=0.56} got it?"
                if Natsuki.isHappy(higher=False):
                    n 6fwmunl "A-{w=0.14}and for the record?{w=0.5} I'm not them."
                    n 6fwmunl "You should get used to how {i}I{/i} think more,{w=0.67}"
                    extend 7csgct " for obvious reasons."
                    n 2uchgn "Ehehe!"
                if Natsuki.isEnamored(higher=False):
                    n 4kwmfl "I'm not keeping score,{w=0.5} nor am I saving this up to throw back at you."
                    n 2ccsfllsbl "I mean the things I say.{w=0.59}{nw}"
                    extend 4nslawl " Soo...{w=0.4}{nw}"
                    n 2fchbgl "Seems more worth it to spend more time with me and get used to this,{w=0.9}{nw}"
                    extend 7tsgts " huh?"
                    n 3fchcsl "Ehehe!"
                if Natsuki.isLove(higher=False):
                    n 1fcufs "I really do mean it."
                    n 2usrem "I don't do stuff like strings,{w=0.7}{nw}"
                    extend 2cupaw " or traps,{w=0.47}{nw}"
                    extend 6ccsfl " or whatever."
                    n 4cdrajl "When I say something nice to you...{w=0.7}{nw}"
                    extend 2fcseml " it's 'cause I really{w=0.6}{nw}"
                    extend 4ksgssl " {i}really{/i}{w=0.39}{nw}"
                    extend 3ccsfsl " mean it."
                    n 3kwmbgl "You of all people should know that you don't have to earn my kindness back."
                    n 1knmsml "You're safe here,{w=0.56} alright?"
                #jump after_reason_menu
                # FALL THROUGH

            "I have low self-worth.":
                $ persistent._wowmtopics["no_recieve_complimens"] = True
                n 3kcssf "I feel that one too."
                n 3nsrfl "When you don't believe you deserve good things...{w=0.87}{nw}"
                extend 4ccssr " compliments just sound fake,{w=0.6} like it got handed to the wrong person."
                n 4fnmaw "But you {i}do{/i} deserve good things."
                n 4kwmss "I know it's hard to believe,{w=0.6} but it's true."
                if Natsuki.isHappy(higher=False):
                    n 2clleml "D-{w=0.14}don't make me get the whiteboard out,{w=0.9} got it?"
                if Natsuki.isEnamored(higher=False):
                    n 2ksqss "You don't have to feel it immediately yet."
                    n 3fchgn "Just don't argue with me if I keep saying it."
                if Natsuki.isLove(higher=False):
                    n 7csgss "I see all of you,{w=0.57}{nw}"
                    extend 3fwltsl " like every day,{w=0.5} after all."
                    n 6fcsbsl "So I'll keep saying what's true about you until it sticks in your cu-{w=0.9}{nw}"
                    n 6uskemfesh "...!"
                    n 3klremfess "I mean,{w=0.4}{nw}"
                    extend 4ccsgsf " your stubborn head!"
                    n 2ckrdvl "You can doubt it all you want,{w=0.67}{nw}"
                    extend 2fchgnl " but I'll just keep being right about you.{w=0.7}"
                    extend 4uwlfsl " So let me."
                    n 4cbkwrf "A-{w=0.13}and we don't say say a word about just now,{w=0.9} got that?!"
                #jump after_reason_menu
                # FALL THROUGH

            "I recieve them just fine!":
                $ persistent._wowmtopics["no_recieve_complimens"] = False
                n 4uwdaw "Wait...{w=0.3} really?"
                n 2tsqtr "So you're telling me...{w=0.56}{nw}"
                extend 4tsksk " you don't struggle with compliments at all?"
                n 7cdwaj "And you just...{w=0.3}{nw}"
                extend 4twdgs " accept them?"
                n 2nslpo "Here I am pouring my heart out about how hard it is..."
                n 3fcsbs "And you're just like{w=0.67} 'Nah, I'm good.'"
                if Natsuki.isEnamored(higher=False):
                    n 5cklbg "T-{w=0.14}teach me your ways sometime,{w=0.5} would you?"
                if Natsuki.isLove(higher=False):
                    n 2kwmsm "..."
                    n 2kcsbg "I'm glad.{w=0.5} One of us should find it easy."
                    n 1cwrgn "So take the win...{w=0.4} for both of us."
                #$ persistent._wowmtopics["wowmi_playa_complimen_noprob"] = "true"
                #jump after_reason_menu
                # FALL THROUGH

            "←ʚ Previous page ɞ←":
                $ wowm_nucompli_page = 1
                jump wowm_compli_menu

# Again this label name is too generic, would recomend changing it -z
label wowm_complipage_dialog:
    if persistent._wowmtopics.get("no_recieve_complimens"):
        n 4kwmbg "Well...{w=0.3} thanks for sharing that with me."
        n 2ccsdvsbl "It's not always easy to talk about this stuff."
        n 1kdrbg "So...{w=0.25} I appreciate it."
        n 4nwdpu "And...{w=0.29}{nw}"
        extend 4uwmss " you're not alone in this,{w=0.45} okay?"
        n 5ckrdv "I'm not exactly great at this either."
        n 7ndraw "Whatever your reason is...{w=0.56}{nw}"
        extend 4kwmbg " it's valid."
        n 2csrdvsbl "I know I'm not the easiest person to talk to,{w=0.9}{nw}"
        extend 4cwdem " but I do listen."
        n 4kwmbg "So don't sit on this stuff by yourself,{w=0.78} got it?"
        if Natsuki.isHappy(higher=False):
            n 2clrssl "A-{w=0.14}and for the record..."
            extend 2cchsm " I don't think any less of you for it."
        #n 3uchfs "And I'm here if you ever want to talk about it."
        if Natsuki.isEnamored(higher=False):
            $ chosen_tease = jn_utils.getRandomTease()
            n 2ndraj "It's...{w=0.4} kind of nice, actually."
            n 4nkrss "Knowing we're the same about this."
            n 7ctltr "Makes it feel...{w=0.4}{nw}"
            extend 3clrcs " less lonely."
            n 1cdwpol "..."
            n 2clrbgl "A-{w=0.3}anyway,{w=0.5} you've got me now,{w=0.6} and I've got you now.{w=0.5}{nw}"
            extend 4fchnvl " That's all I need,{w=0.6} [chosen_tease]."
        if Natsuki.isLove(higher=False):
            $ chosen_endearment = jn_utils.getRandomEndearment()
            n 4knmss "You don't have to carry this alone anymore.{w=0.6}"
            extend 3csqbgl " That's what I'm here for,{w=0.5} [chosen_endearment],{w=0.35}{nw}"
            extend 6uchsmf " and I'm not going anywhere!"
            n 1kwmssl "So lean on me sometimes,{w=0.5}{nw}"
            extend 2ksgcsl " okay?{w=0.2} [player]?"

    else:
        #n 2ccspolesd "..."
        n 4fsqsm "Geez...{w=0.3}{nw}"
        extend 3tsqss " look at you,{w=0.47} smug as anything.{w=0.6}"
        n 7twmbg "Must be nice being smug about it,{w=0.67} eh?{w=0.6}{nw}"
        extend 3fsqsm " Not having to struggle with compliments."
        n 1fkldv "Good for you,{w=0.4}{nw}"
        extend 7nsqaj " not needing to do the whole...{w=0.67}{nw}"
        extend 6ntlfl " bracing for the catch,{w=0.5}{nw}"
        extend 3csqbl " thing."
        if Natsuki.isHappy(higher=False):
            n 2ccspo "D-{w=0.14}don't go getting a big head about it."

        if Natsuki.isEnamored(higher=False):
            n 2ndrss "It's honestly kind of a relief."
            n 4cchts "Means I don't have to worry about you taking mine the wrong way."
            n 1cdwdv "That's...{w=0.4} a nice thought,{w=0.5} actually."

        if Natsuki.isLove(higher=False):
            $ chosen_endearment = jn_utils.getRandomEndearment()
            n 2cdrss "I'm glad you don't have to carry what I do with this.{w=0.6}"
            n 2usgsm "That's a good thing,{w=0.85}{nw}"
            extend 4kcsbg " a really...{w=0.54} good thing."
            n 1cwmbgl "So...{w=0.5} promise me you'll keep accepting the words I mean,{w=0.9} alright?"
            extend 5cdrbll " Even if they're...{w=0.6} a bit clumsy sometimes."
            n 2fchsml "That's all I need,{w=0.56} [chosen_endearment]."

    # We jump to ch30 here since we have nothing to return to,
    # similar to the logic used for weather setup -z
    jump ch30_loop


screen wowm_compliment_wait(items):
    zorder 30
    use choice(items)
    timer 5.0 action Return(False)

init 5 python hide:
    condition = "get_topic('talk_wowm_nutakecompliments').shown_count >= 5"

    reassurance = Topic(
        persistent._topic_database,
        label="talk_wowm_reasur_worthi",
        unlocked=True,
        prompt="I'm feeling unworthy.",
        category=["Reassurance"],
        player_says=True,
        nat_says=False,
        conditional=condition,
        affinity_range=(jn_affinity.NORMAL, None),
        location="classroom"
    )
    reassurance.conditional = condition
    registerTopic(reassurance)

    for label, prompt in (
        ("compliment_wowm_gorgeous", "You are gorgeous."),
        ("compliment_wowm_bad_days", "You always make my bad days a little better."),
        ("compliment_wowm_smile", "Your smile erases every worry I'll ever have."),
        ("compliment_wowm_lovable", "You're so lovable.")
    ):
        compliment = Topic(
            persistent._compliment_database,
            label=label,
            prompt=prompt,
            unlocked=True,
            conditional=condition,
            affinity_range=(jn_affinity.HAPPY, None)
        )
        compliment.conditional = condition
        registerTopic(compliment, topic_group=TOPIC_TYPE_COMPLIMENT)

label talk_wowm_reasur_worthi:
    if get_topic("talk_wowm_reasur_worthi").shown_count > 0:
        n 4ccssl "..."
        n 2knmsl "You're feeling like that again,{w=0.5} huh."
        n 1cdrfl "Okay.{w=0.4}{nw}"
        extend " Come here."
        n 4kwmbg "You don't have to explain it.{w=0.5}"
        n 2ksqss "Just...{w=0.4}{nw}"
        extend 2clrss " sit with it for a second.{w=0.5} And then let me talk."
        extend 1cdreml " 'Cause I've got a list."
        n 2ccssm "Heh,{w=0.23}{nw}"
        extend " and I'm not gonna run out of things to say."
    else:
        n 2knmsl "Dummy Text B"

    return

label compliment_wowm_gorgeous:
    if get_topic("compliment_wowm_gorgeous").shown_count > 0:
        n 2tnmbo "{cps=29}......{/cps}"

    else:
        n 2tnmbo "{cps=29}......{/cps}"
        n "I bet you're {i}sooo{/i} happy that this"
    return

label compliment_wowm_bad_days:
    if get_topic("compliment_wowm_bad_days").shown_count > 0:
        n 2tnmbo "Dummy Text C"

    else:
        n "fuck u"
    return

label compliment_wowm_smile:
    if get_topic("compliment_wowm_smile").shown_count > 0:
        n 2tnmbo "Dummy Text C"

    else:
        n "fuck u"
    return

label compliment_wowm_lovable:
    if get_topic("compliment_wowm_lovable").shown_count > 0:
        n 2tnmbo "Dummy Text C"

    else:
        n "fuck u"
    return
