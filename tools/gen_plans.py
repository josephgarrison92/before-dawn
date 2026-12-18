# Builds plans.js from the plan definitions below and the BSB text file.
# Usage: python3 tools/gen_plans.py bsb.txt plans.js   (bsb.txt from https://bereanbible.com/bsb.txt)
import json,sys,re
bsb,out=sys.argv[1],sys.argv[2]
V={}
for l in open(bsb,encoding='utf-8-sig'):
    p=l.rstrip('\n').split('\t')
    if len(p)>=2 and ':' in p[0]: V[p[0]]=p[1].strip()
def passage(ref):
    segs=[];book=None
    for part in [x.strip() for x in ref.split(';')]:
        m=re.match(r'^((?:\d )?[A-Za-z]+) (.*)$',part)
        if m: book,rest=m.group(1),m.group(2)
        else: rest=part
        if ':' in rest:
            c,vv=rest.split(':'); c=int(c)
            a,z=(vv.split('–')+[None])[:2]; a=int(a); z=int(z) if z else a
        else:
            c=int(rest); a=1; z=max(int(k.split(':')[1]) for k in V if k.startswith(f"{book} {c}:"))
        vs=[[n,V[f"{book} {c}:{n}"]] for n in range(a,z+1)]
        segs.append({"h":f"{book} {c}:{a}–{z}" if z>a else f"{book} {c}:{a}","v":vs})
    return segs
B="Bethlehem Church"
def bc(who): return f"{who}, {B}"
jan={"id":"2027-01","y":2027,"m":0,"title":"Opening 2027 in Prayer","theme":"Prayer",
"blurb":"Fifteen days of following Jesus into prayer.",
"parts":[["Jesus withdraws to pray",[
 ["Prayer at the start","Luke 3:21–22; 4:1–2","Heaven opens while Jesus prays at His baptism, before His ministry begins.","What are you starting right now that you haven't prayed over?",["Francis Chan","Desperate for His Presence","https://www.crazylove.org/podcast/282"]],
 ["Before dawn","Mark 1:29–39","After a full night of ministry, He rises before dawn to pray in a desolate place.","When and where is your \"before dawn\" place?",[bc("Kevin Queen"),"The Practice of Prayer","https://bethlehemdiscoverlife.podbean.com/e/the-practice-of-prayer-the-fight-for-family/"]],
 ["Withdrawing more, not less","Luke 5:12–16","As His fame grows, He withdraws more often, not less.","What busyness is crowding out your time alone with God?",["John Ortberg with John Mark Comer","Solitude: The Quiet Place","https://redcircle.com/shows/practicing-the-way-with-john-mark-comer/ep/15a905dd-c18f-400d-abfb-f5a3e72667fa"]],
 ["All night before choosing","Luke 6:12–16","He prays all night before choosing the twelve.","What decision in front of you needs more prayer than planning?",[bc("Jason Britt"),"Spirit Lead Me","https://bethlehemdiscoverlife.podbean.com/e/spirit-lead-me-familiar-stranger/"]],
 ["Alone after grief and success","Matthew 14:13–23","After grief (John's death) and after success (the feeding), He goes up alone to pray.","Do you pray more in sorrow or in success?",["David Platt","What Only God Sees","https://radical.net/podcasts/radical-podcast/what-only-god-sees"]],
 ["Seeing Him clearly in prayer","Luke 9:18–36","Peter's confession and the transfiguration both happen while Jesus is praying.","What has God shown you in prayer that you'd have missed otherwise?",["Charles Stanley","The Prayer Life of Jesus","https://www.intouch.org/watch/sermons/the-prayer-life-of-jesus"]]]],
 ["Jesus teaches us to pray",[
 ["Prayer in secret","Matthew 6:5–15","Pray in secret, without empty words, and in the pattern of the Lord's Prayer.","Which line of the Lord's Prayer do you skip past most easily?",["Charles Stanley","The Disciple Learns to Pray, Part 1","https://www.intouch.org/listen/radio/the-disciple-learns-to-pray-pt-1"]],
 ["Lord, teach us","Luke 11:1–13","The disciples ask, \"Lord, teach us to pray,\" and He answers with a Father who gives good gifts.","Do you approach God more as a Father or as a boss?",[bc("Jason Britt"),"Here and Now","https://bethlehemdiscoverlife.podbean.com/e/here-and-now-church-unbranded-week-1-april-19th-2026/"]],
 ["Don't lose heart","Luke 18:1–14","Keep praying and don't lose heart; come humbly, like the tax collector.","What have you stopped praying for because the answer was slow?",[bc("Jason Britt"),"No Experts Allowed","https://bethlehemdiscoverlife.podbean.com/e/no-experts-allowed-summer-at-bethlehem-week-10-august-2nd-2026/"]],
 ["Ask, seek, knock, forgive","Matthew 7:7–11; Mark 11:20–25","Ask, seek, knock, pray with faith, and forgive while you pray.","Is there someone you need to forgive before you pray today?",["Andy Stanley","Grown-Up Prayers","https://anthology.squarespace.com/studies/grown-up-prayers"]],
 ["Praying for enemies and the harvest","Matthew 5:43–48; 9:35–38","Pray for those who persecute you, and pray for laborers for the harvest.","Who is one difficult person and one lost person you can pray for by name?",["Dan Davis","For Our Enemies","https://thechapel.com/messages/built-on-prayer/for-our-enemies/"]]]],
 ["Prayer in the hard places",[
 ["Watch and pray","Luke 22:31–46","\"I have prayed for you,\" He tells Peter, then in Gethsemane: \"Pray that you may not enter into temptation.\"","Where do you need to \"watch and pray\" this week?",["Philip Anthony Mitchell","Watch and Pray (Matthew 26:36–46)","https://pocketcasts.com/podcast/2819-church/e221a990-ad8b-013d-1a6e-0acc26574db2/cross-to-commission-watch-and-pray-matthew-2636-46-philip-anthony-mitchell/6852f187-6907-4f05-9867-b92079042203"]],
 ["Jesus prays for you","John 17","Jesus prays for Himself, His disciples, and everyone who will believe through them, including us.","How does it change your day to know Jesus prayed for you?",["Alistair Begg","The Prayer of Jesus (John 17)","https://www.truthforlife.org/resources/sermon/john-17-alistair-begg/"]],
 ["Into your hands","Luke 23:32–46","From the cross: \"Father, forgive them,\" and \"into your hands I commit my spirit.\"","What would it look like to pray \"into your hands\" over what you're carrying?",["R.C. Sproul","The Crucifixion, Part 2 (Luke 23:32–43)","https://learn.ligonier.org/sermons/crucifixion-part-2-luke"]],
 ["The church prays together","Acts 1:12–14; 2:42–47; 4:23–31","The disciples do what He modeled: they devote themselves to prayer together, and the place is shaken.","How could our group pray together, not just study together?",["David Platt","Pray Desperately","https://www.buzzsprout.com/107460/episodes/19017227-pray-desperately"]]]]],
"library":[
 [bc("Kevin Queen"),"The Practice of Prayer","A set time, place and plan for prayer.","https://bethlehemdiscoverlife.podbean.com/e/the-practice-of-prayer-the-fight-for-family/"],
 [bc("Jason Britt"),"No Experts Allowed","Prayer as a lifelong conversation, and breath prayers.","https://bethlehemdiscoverlife.podbean.com/e/no-experts-allowed-summer-at-bethlehem-week-10-august-2nd-2026/"],
 ["Francis Chan","Prayer, Power, and the Promises of Christ","Praying with expectation for the greater works Jesus promised.","https://pocketcasts.com/podcasts/48a62670-f6b2-0132-1166-059c869cc4eb/6b71e501-a835-4ec0-9408-df2338ae4917"],
 ["Charles Stanley","The Prayer Life of Jesus","How Jesus prayed and how to follow His example.","https://www.intouch.org/watch/sermons/the-prayer-life-of-jesus"],
 ["Alistair Begg","The Prayer of Jesus","An introduction to John 17.","https://www.truthforlife.org/resources/sermon/john-17-alistair-begg/"],
 ["David Platt","Pray Desperately","How prayer drove the early church.","https://www.buzzsprout.com/107460/episodes/19017227-pray-desperately"]]}
feb={"id":"2027-02","y":2027,"m":1,"title":"Empty Hands","theme":"Fasting and Surrender",
"blurb":"Fifteen days on fasting and surrender, into the start of Lent.",
"parts":[["Jesus fasts and surrenders",[
 ["Not by bread alone","Matthew 4:1–11","Jesus fasts forty days and answers temptation: \"Man shall not live on bread alone.\"","What do you reach for first when you're empty: comfort, or God?",["Charles Stanley","The Powerful Practice of Fasting","https://www.intouch.org/watch/sermons/the-powerful-practice-of-fasting"]],
 ["When you fast","Matthew 6:16–18","\"When you fast,\" not \"if.\" Fast in secret, for the Father who sees.","What would change if no one but God knew about your devotion?",["Philip Anthony Mitchell","And When You Fast (Ezra 8:21–23)","https://pocketcasts.com/podcast/2819-church/e221a990-ad8b-013d-1a6e-0acc26574db2/and-when-you-fast-ezra-821-23-philip-anthony-mitchell/0454abb7-12f5-431d-8e8d-ca0e0f725967"]],
 ["New wineskins","Mark 2:18–22","When the bridegroom is taken away, His followers will fast; new wine needs new wineskins.","What old habit can't hold what God wants to pour into you this year?",["David Platt","A Call to Fast (Luke 5:33–35)","https://radical.net/podcasts/pray-the-word/a-call-to-fast-luke-533-35"]],
 ["Food you don't know about","John 4:27–38","\"My food is to do the will of Him who sent Me.\"","What feeds you more than food? What should?",["John Piper","Hunger for God","https://www.desiringgod.org/messages/hunger-for-god-session-2"]],
 ["He emptied Himself","Philippians 2:5–11","Jesus emptied Himself, humbled Himself, and obeyed to the point of death.","Where is God asking you to take the lower place?",[bc("Jason Britt"),"The Sin No One Admits To","https://bethlehemdiscoverlife.podbean.com/e/the-sin-no-one-admits-to-guardrails/"]]]],
 ["Fasting through Scripture",[
 ["The fast God chooses","Isaiah 58:1–12","The fast God chooses: loosing chains, feeding the hungry, not just skipping meals.","Who could be blessed by what you give up?",["Tim Mackie, BibleProject","Feasting and Fasting","https://bibleproject.com/podcast/practicing-faith-part-2-feasting-fasting/"]],
 ["If I perish","Esther 4:1–17","Esther and her people fast three days before she risks her life: \"If I perish, I perish.\"","What brave step needs a season of fasting behind it?",["Chuck Swindoll","Esther's Finest Hour, Part 1","https://www.oneplace.com/ministries/insight-for-living/listen/esthers-finest-hour-part-1-1279514.html"]],
 ["We have sinned","Daniel 9:1–19","Daniel seeks God with fasting and confesses his people's sin as his own.","What do you need to confess, for yourself or for us?",["Alistair Begg","Daniel's Prayer","https://www.truthforlife.org/resources/sermon/daniels-prayer/"]],
 ["Broken before building","Nehemiah 1:1–11","Broken over Jerusalem, Nehemiah weeps, fasts, and prays for days before he acts.","What breaks your heart enough to fast over it?",["Alistair Begg","Nehemiah Goes into Action","https://www.truthforlife.org/resources/sermon/nehemiah-goes-into-action/"]],
 ["Return to Me","Joel 2:12–17","Ash Wednesday: \"Return to Me with all your heart, with fasting, weeping, and mourning.\"","What does returning to God look like for you as Lent begins?",["David Platt","The Role of Fasting (Joel 1:14)","https://radical.net/podcasts/pray-the-word/the-role-of-fasting-joel-114/"]]]],
 ["A surrendered life",[
 ["Take up your cross","Luke 9:23–27","Deny yourself, take up your cross daily, and follow.","What does \"daily\" surrender look like on an ordinary Tuesday?",[bc("Jason Britt"),"The Choice to Be Self-Forgetful","https://bethlehemdiscoverlife.podbean.com/e/the-choice-to-be-self-forgetful-guardrails/"]],
 ["A living sacrifice","Romans 12:1–2","Offer your body as a living sacrifice and be transformed by a renewed mind.","Which part of your life still feels off-limits to God?",[bc("Jason Britt"),"Transactional or Transformational?","https://bethlehemdiscoverlife.podbean.com/e/2025_0330/"]],
 ["Crucified with Christ","Galatians 2:20–21; 5:16–25","\"I have been crucified with Christ\"; walk by the Spirit, not the flesh.","Which fruit of the Spirit do you most need to grow right now?",[bc("Matt Piland"),"Fruit of the Spirit","https://bethlehemdiscoverlife.podbean.com/e/fruit-of-the-spirit-familiar-stranger/"]],
 ["Fasting before sending","Acts 13:1–3; 14:21–23","The early church fasts and prays before sending missionaries and appointing leaders.","What decision should our group fast and pray over together?",["David Platt","Hunger for God (Ezra 8:21–23)","https://radical.net/podcasts/pray-the-word/hunger-for-god-ezra-821-23/"]],
 ["Draw near","James 4:6–10","Submit to God, draw near to Him, and He will draw near to you.","What will you keep practicing after these 15 days?",["Francis Chan","How to Draw Near to a Holy God","https://www.crazylove.org/messages/600"]]]]],
"library":[
 [bc("Kevin Miller"),"Kicking Off 21 Days of Prayer and Fasting","Preparing your heart for a season of fasting.","https://bethlehemdiscoverlife.podbean.com/e/kicking-off-21-days-of-prayer-and-fasting-january-4th-2026/"],
 [bc("Jason Britt"),"The Sin No One Admits To","Pride blocks blessing; humility opens the door to grace.","https://bethlehemdiscoverlife.podbean.com/e/the-sin-no-one-admits-to-guardrails/"],
 ["David Platt","Hunger for God","Fasting as a deeper hunger for God than for food (Ezra 8).","https://radical.net/podcasts/pray-the-word/hunger-for-god-ezra-821-23/"],
 ["Charles Stanley","The Powerful Practice of Fasting","Why Christians fast and how to do it.","https://www.intouch.org/watch/sermons/the-powerful-practice-of-fasting"],
 ["Philip Anthony Mitchell","And When You Fast","Fasting in secret to grow closer to God (Ezra 8).","https://pocketcasts.com/podcast/2819-church/e221a990-ad8b-013d-1a6e-0acc26574db2/and-when-you-fast-ezra-821-23-philip-anthony-mitchell/0454abb7-12f5-431d-8e8d-ca0e0f725967"],
 ["Tim Mackie, BibleProject","Feasting and Fasting","How fasting and feasting work together.","https://bibleproject.com/podcast/practicing-faith-part-2-feasting-fasting/"]]}
plans=[]
for P in (jan,feb):
    days=[]
    for pi,(pt,ds) in enumerate(P["parts"]):
        for d in ds: days.append({"part":pi,"title":d[0],"ref":d[1],"focus":d[2],"q":d[3],"go":d[4],"pass":passage(d[1])})
    assert len(days)==15,(P["id"],len(days))
    plans.append({k:P[k] for k in ("id","y","m","title","theme","blurb","library")}|{"parts":[p[0] for p in P["parts"]],"days":days})
js="/* Before Dawn reading plans. Scripture: Berean Standard Bible (public domain). */\nwindow.PLANS="+json.dumps(plans,ensure_ascii=False,indent=0).replace("</","<\\/")+";\n"
open(out,"w",encoding="utf-8").write(js)
print(sum(len(s["v"]) for p in plans for d in p["days"] for s in d["pass"]),"verses")
