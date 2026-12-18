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
mar={"id":"2027-03","y":2027,"m":2,"title":"The Road to the Cross","theme":"Jesus' Final Week",
"blurb":"Fifteen days walking with Jesus toward Jerusalem and the cross, ahead of Holy Week.",
"parts":[["Toward Jerusalem",[
 ["He set His face","Luke 9:51–62","Jesus resolutely sets out for Jerusalem, knowing what waits for Him there.","What is God asking you to walk toward instead of away from?",["John Piper","He Set His Face to Go to Jerusalem","https://www.desiringgod.org/messages/he-set-his-face-to-go-to-jerusalem"]],
 ["Who do you say I am?","Mark 8:27–38","Peter confesses Jesus as the Christ, and Jesus tells them the Christ must suffer.","If Jesus asked you today, \"Who do you say I am?\", what would your life answer?",["Alistair Begg","Who Do You Say I Am?","https://www.truthforlife.org/resources/sermon/who-do-you-say-i-am1/"]],
 ["Not to be served","Mark 10:32–45","The disciples argue about greatness; Jesus came to serve and give His life as a ransom.","Where are you angling to be first instead of to serve?",["David Platt","Servant of Sinners","https://radical.net/message/advent-servant-of-sinners/"]],
 ["The King on a donkey","Luke 19:28–44","The crowds shout \"Blessed is the King,\" and Jesus weeps over the city.","What would it look like to welcome Jesus as King, not just as a helper?",["R.C. Sproul","The Triumphal Entry","https://learn.ligonier.org/sermons/triumphal-entry-luke"]],
 ["A house of prayer","Mark 11:12–25","Jesus clears the temple: \"My house will be called a house of prayer for all the nations.\"","What needs clearing out so your life can be a house of prayer?",["Clay Scroggins at Bethlehem Church","Breakthrough: When Jesus Flips the Tables","https://bethlehemdiscoverlife.podbean.com/e/breakthrough-when-jesus-flips-the-tables-the-gospel-of-life/"]]]],
 ["The upper room",[
 ["Anointed for burial","Mark 14:1–11","A woman pours out costly perfume on Jesus, while Judas goes to betray Him.","Is your heart drifting toward Jesus or slowly away from Him?",[bc("Matt Piland"),"Judas: The Slow Drift to Betrayal","https://bethlehemdiscoverlife.podbean.com/e/judas-the-slow-drift-to-betrayal-everyday-disciple-week-3/"]],
 ["He washed their feet","John 13:1–17","Knowing the Father had given Him all things, Jesus takes a towel and washes His disciples' feet.","Whose feet is Jesus asking you to wash this week?",["Alistair Begg","Humble Servant","https://www.truthforlife.org/resources/sermon/humble-servant/"]],
 ["This is My body","Luke 22:7–23","At the Passover, Jesus gives the bread and the cup: \"Do this in remembrance of Me.\"","What does the Lord's Supper remind you of that you tend to forget?",["David Platt","The Lord's Supper: Celebration of the New Covenant","https://radical.net/podcasts/radical-podcast/the-lords-supper-celebration-of-the-new-covenant/"]],
 ["Peter's denial","Luke 22:31–34; 22:54–62","Jesus prays for Peter before he falls, and Peter denies Him three times.","Where do you need to believe that failure isn't final?",[bc("Jason Britt"),"Why Failure Doesn't Have to Be Final","https://bethlehemdiscoverlife.podbean.com/e/why-failure-doesn-t-have-to-be-final-everyday-disciple-week-1/"]],
 ["Not My will","Mark 14:32–42","In Gethsemane, Jesus prays \"Yet not what I will, but what You will,\" while His friends sleep.","What would it cost you to pray \"not my will, but Yours\" today?",["Francis Chan","The Cross (Pt. 1)","https://crazylove.podbean.com/e/the-cross-francis-chan"]]]],
 ["The cross",[
 ["Pierced for us","Isaiah 52:13–15; 53:1–12","Centuries ahead, Isaiah sees the Servant pierced for our transgressions and crushed for our iniquities.","Which line of Isaiah 53 is hardest for you to believe is about you?",["John Piper","Surely He Has Borne Our Griefs","https://www.desiringgod.org/messages/surely-he-has-borne-our-griefs"]],
 ["What is truth?","John 18:28–40; 19:1–16","Jesus stands silent before Pilate, the King on trial.","Where are you tempted, like Pilate, to choose what's easy over what's true?",["R.C. Sproul","Jesus & Pilate","https://learn.ligonier.org/sermons/jesus-pilate"]],
 ["Save yourself","Mark 15:16–39","Mocked and told to come down, Jesus stays on the cross, and a centurion confesses Him.","Why does it matter to you that Jesus stayed?",[bc("Matt Piland"),"The Wonderful Cross (Week 1)","https://bethlehemdiscoverlife.podbean.com/e/the-wonderful-cross-week-1/"]],
 ["It is finished","John 19:17–30","\"It is finished.\" Jesus completes the work the Father gave Him.","What are you still trying to finish that Jesus already finished?",["Tim Keller","The Thirst of Jesus","https://gospelinlife.com/sermon/the-thirst-of-jesus/"]],
 ["Darkness and waiting","Luke 23:44–56","Darkness, a torn curtain, and a body laid in a tomb. Then the women rest and wait.","How do you wait on God when it still looks like Friday?",[bc("Matt Piland"),"The Wonderful Cross (Week 2)","https://bethlehemdiscoverlife.podbean.com/e/the-wonderful-cross-week-2/"]]]]],
"library":[
 [bc("Matt Piland"),"The Wonderful Cross (Week 1)","Jesus' power was in staying on the cross, not leaving it.","https://bethlehemdiscoverlife.podbean.com/e/the-wonderful-cross-week-1/"],
 [bc("Jason Britt"),"Why Failure Doesn't Have to Be Final","Peter's denial, and grace that restores.","https://bethlehemdiscoverlife.podbean.com/e/why-failure-doesn-t-have-to-be-final-everyday-disciple-week-1/"],
 ["Francis Chan","The Cross (Pt. 1)","How far Jesus went, starting in Gethsemane.","https://crazylove.podbean.com/e/the-cross-francis-chan"],
 ["John Piper","Surely He Has Borne Our Griefs","Isaiah 53 and the substitute who died for us.","https://www.desiringgod.org/messages/surely-he-has-borne-our-griefs"],
 ["Tim Keller","The Thirst of Jesus","What the cross cost Jesus (John 19).","https://gospelinlife.com/sermon/the-thirst-of-jesus/"],
 ["Alistair Begg","The Burial of Jesus","Joseph of Arimathea steps out of hiding.","https://www.truthforlife.org/resources/sermon/the-burial-of-jesus/"]]}
apr={"id":"2027-04","y":2027,"m":3,"title":"Alive","theme":"Resurrection Life",
"blurb":"Fifteen days in the empty tomb, the risen Jesus, and what it means to live as resurrection people.",
"parts":[["The empty tomb",[
 ["He is not here","Luke 24:1–12","The women find the stone rolled away: \"Why do you look for the living among the dead?\"","Where are you still looking for life among dead things?",[bc("Jason Britt"),"The Questions the Resurrection Answers","https://bethlehemdiscoverlife.podbean.com/e/easter-2026/"]],
 ["Called by name","John 20:1–18","Mary weeps at the tomb until the risen Jesus speaks her name.","What would change if you heard Jesus say your name today?",["Alistair Begg","Why Are You Weeping?","https://www.truthforlife.org/resources/sermon/easter-sunday-april-2025/"]],
 ["The road to Emmaus","Luke 24:13–35","Jesus walks with two discouraged disciples and opens the Scriptures, and their hearts burn.","Where has Jesus been walking with you that you didn't recognize Him?",["Tim Keller","He Walked Along With Them","https://gospelinlife.com/sermon/he-walked-along-with-them/"]],
 ["Peace be with you","Luke 24:36–49","Jesus stands among the frightened disciples, shows His hands and feet, and eats with them.","What fear do you need to bring to the risen Jesus?",["R.C. Sproul","Jesus Appears","https://learn.ligonier.org/sermons/jesus-appears-luke"]],
 ["My Lord and my God","John 20:24–31","Thomas wants proof; Jesus meets him, and Thomas worships.","What doubt would you be willing to bring honestly to Jesus?",[bc("Jason Britt"),"Why Doubt Isn't the Opposite of Faith","https://bethlehemdiscoverlife.podbean.com/e/why-doubt-isnt-the-opposite-of-faith-everyday-disciple/"]]]],
 ["He is risen indeed",[
 ["Do you love Me?","John 21:1–19","Over breakfast on the shore, Jesus restores Peter three times.","Where do you need Jesus to restore you, not just forgive you?",["Alistair Begg","Simon, Do You Love Me?","https://www.truthforlife.org/resources/sermon/simon-do-you-love-me/"]],
 ["Go and make disciples","Matthew 28:1–20","All authority is His, so go and make disciples, and He is with you always.","Who is one person you could help follow Jesus this year?",["David Platt","A Christ-Directed Mission","https://radical.net/message/a-christ-directed-mission/"]],
 ["Taken up","Acts 1:1–11","Jesus promises the Spirit, sends His followers as witnesses, and ascends.","Where is God sending you to be a witness: home, work, or farther?",["David Platt","You Will Be My Witnesses (Acts 1:8)","https://www.buzzsprout.com/112848/episodes/548883-1-you-will-be-my-witnesses-acts-1-8"]],
 ["Of first importance","1 Corinthians 15:1–11","Christ died for our sins, was buried, was raised, and appeared to hundreds.","If someone asked you why you believe Jesus rose, what would you say?",[bc("Jason Britt"),"The Center of Our Faith","https://bethlehemdiscoverlife.podbean.com/e/the-center-of-our-faith-coming-home/"]],
 ["If Christ is not raised","1 Corinthians 15:12–28","Without the resurrection our faith is futile; but Christ has been raised, the firstfruits.","How does the resurrection change the way you face your hardest thing?",["David Platt","The Cross and Christian Resurrection","https://radical.net/message/the-cross-and-christian-resurrection/"]]]],
 ["Living as resurrection people",[
 ["Where is your sting?","1 Corinthians 15:50–58","Death is swallowed up in victory, so stand firm; your labor in the Lord is not in vain.","What work feels pointless that the resurrection says isn't?",["Alistair Begg","The Good News of the Resurrection","https://www.truthforlife.org/resources/sermon/the-good-news-of-the-resurrection/"]],
 ["Dead to sin, alive to God","Romans 6:1–14","Buried with Christ in baptism and raised to walk in newness of life.","What old habit acts like it still owns you?",[bc("Jason Britt"),"Dead or Alive","https://bethlehemdiscoverlife.podbean.com/e/dead-or-alive-essentials-20/"]],
 ["Set your minds above","Colossians 3:1–17","Raised with Christ, set your minds on things above and put on love.","What fills your mind most days, and what would \"things above\" look like instead?",["Francis Chan","What's Your Final Destination?","https://crazylove.podbean.com/e/what-s-your-final-destination-francis-chan"]],
 ["The power of His resurrection","Philippians 3:7–14","Paul counts everything loss to know Christ and the power of His resurrection.","What are you holding onto that looks like loss next to knowing Christ?",["John Piper","That We Might Gain Christ","https://www.desiringgod.org/messages/that-we-might-gain-christ"]],
 ["A living hope","1 Peter 1:3–9","Born again to a living hope through the resurrection, to an inheritance that can never fade.","Where do you need living hope this week?",["John Piper","Born Again to a Living Hope","https://www.desiringgod.org/messages/born-again-to-a-living-hope"]]]]],
"library":[
 [bc("Jason Britt"),"The Questions the Resurrection Answers","Easter 2026: living the resurrection, not just remembering it.","https://bethlehemdiscoverlife.podbean.com/e/easter-2026/"],
 [bc("Jason Britt"),"Why Doubt Isn't the Opposite of Faith","Thomas, honest doubt, and deep roots.","https://bethlehemdiscoverlife.podbean.com/e/why-doubt-isnt-the-opposite-of-faith-everyday-disciple/"],
 ["Tim Keller","He Walked Along With Them","Jesus on the Emmaus road (Luke 24).","https://gospelinlife.com/sermon/he-walked-along-with-them/"],
 ["Alistair Begg","The Good News of the Resurrection","Why the resurrection is at the center of the gospel (1 Cor 15).","https://www.truthforlife.org/resources/sermon/the-good-news-of-the-resurrection/"],
 ["David Platt","The Cross and Christian Resurrection","Living boldly because the resurrection is real.","https://radical.net/message/the-cross-and-christian-resurrection/"],
 ["John Piper","Born Again to a Living Hope","The inheritance the resurrection secures (1 Peter 1).","https://www.desiringgod.org/messages/born-again-to-a-living-hope"]]}
may={"id":"2027-05","y":2027,"m":4,"title":"Wind and Fire","theme":"The Holy Spirit",
"blurb":"Fifteen days on the Holy Spirit, leading up to Pentecost on May 16.",
"parts":[["Promised",[
 ["Another Advocate","John 14:15–27","Jesus promises another Advocate (Helper), the Spirit of truth, who will be with us forever.","Do you think of the Holy Spirit as a Person who helps you, or as a force?",[bc("Jason Britt"),"Help, I Need Somebody","https://bethlehemdiscoverlife.podbean.com/e/help-i-need-somebody-familiar-stranger/"]],
 ["Better that I go","John 16:5–15","It is for our good that Jesus goes, so the Spirit can come to convict and guide into truth.","Where do you need the Spirit to guide you into truth right now?",["Alistair Begg","The Work of the Holy Spirit","https://www.truthforlife.org/resources/sermon/work-holy-spirit-john/"]],
 ["Breath on dry bones","Ezekiel 37:1–14","God breathes His Spirit into a valley of dry bones, and they live.","What feels like dry bones in your life that only God's breath can raise?",["Tim Mackie, BibleProject","The Spirit, Breath, and Wind Behind Everything","https://bibleproject.com/podcasts/the-spirit-breath-and-wind-behind-everything/"]],
 ["On all people","Joel 2:21–32","God promises to pour out His Spirit on sons and daughters, young and old.","Who in your life do you need to believe God can pour His Spirit on?",["David Platt","Outpouring of the Spirit (Acts 2:5–11)","https://www.buzzsprout.com/112848/episodes/13227089-outpouring-of-the-spirit-acts-2-5-11"]],
 ["Not by might","Zechariah 4:1–10","\"Not by might nor by power, but by My Spirit,\" says the LORD.","What are you trying to do by your own might that needs His Spirit?",["Francis Chan","A Person, Not a Power","https://crazylove.podbean.com/e/a-person-not-a-power-the-holy-spirit-series-pt-4-francis-chan"]]]],
 ["Poured out",[
 ["Wind and fire","Acts 2:1–13","At Pentecost, wind and tongues of fire, and the Spirit fills them all.","What would it look like for the Spirit to fill an ordinary day of yours?",[bc("Jason Britt"),"Spirit-Filled People","https://bethlehemdiscoverlife.podbean.com/e/spirit-filled-people-familiar-stranger/"]],
 ["Cut to the heart","Acts 2:14–41","Peter preaches Jesus, the crowd is cut to the heart, and three thousand are baptized.","When was the last time God's Word cut you to the heart?",["David Platt","The Church: A World-Changing Movement","https://radical.net/podcasts/radical-podcast/the-church-a-world-changing-movement/"]],
 ["Devoted together","Acts 2:42–47","The first believers devote themselves to teaching, fellowship, the breaking of bread, and prayer.","Which of these four does your life most need right now?",["Tim Keller","The First Church","https://gospelinlife.com/sermon/the-first-church/"]],
 ["Grant us boldness","Acts 4:23–31","Threatened, the church prays for boldness, the place is shaken, and they are filled with the Spirit.","Where do you need to pray for boldness instead of safety?",["Alistair Begg","A Timely Prayer","https://www.truthforlife.org/resources/sermon/timely-prayer/"]],
 ["For everyone","Acts 10:34–48","God shows no favoritism: the Spirit falls on Gentiles as Peter preaches.","Who have you quietly assumed is outside God's reach?",["R.C. Sproul","The Holy Spirit to the Gentiles","https://learn.ligonier.org/sermons/holy-spirit-gentiles"]]]],
 ["Life in the Spirit",[
 ["No condemnation","Romans 8:1–17","No condemnation in Christ; the Spirit gives life and cries \"Abba, Father\" in us.","Do you live more like an adopted child or a nervous servant?",[bc("Jason Britt"),"Till You Know","https://bethlehemdiscoverlife.podbean.com/e/till-you-know-familiar-stranger/"]],
 ["Help in our weakness","Romans 8:18–30","When we don't know what to pray, the Spirit intercedes for us with groans too deep for words.","What do you not know how to pray about? Bring it anyway.",["John Piper","The Spirit Helps Us in Our Weakness, Part 1","https://www.desiringgod.org/messages/the-spirit-helps-us-in-our-weakness-part-1"]],
 ["One body, many gifts","1 Corinthians 12:4–27","The same Spirit gives different gifts for the common good of one body.","What gift has God given you for others, and are you using it?",["Charles Stanley","The Holy Spirit: The Giver of Gifts","https://www.intouch.org/watch/sermons/the-holy-spirit-the-giver-of-gifts"]],
 ["Test the spirits","1 John 4:1–13","Not every spirit is from God; the Spirit of truth confesses Jesus and leads us to love.","What voice in your life needs testing against Jesus?",[bc("Jason Britt"),"Living in a World With More Than One Spirit","https://bethlehemdiscoverlife.podbean.com/e/living-in-a-world-with-more-than-one-spirit-familiar-stranger/"]],
 ["Be filled","Ephesians 4:29–32; 5:15–21","Do not grieve the Spirit; be filled with the Spirit, singing and giving thanks.","What grieves the Spirit in you that you could lay down this week?",["Charles Stanley","The Holy Spirit: Filling the Believer","https://www.intouch.org/listen/radio/the-holy-spirit-filling-the-believer"]]]]],
"library":[
 [bc("Jason Britt"),"We Got It Good","The Spirit isn't optional: stop rowing and catch the wind.","https://bethlehemdiscoverlife.podbean.com/e/we-got-it-good-familiar-stranger/"],
 [bc("Jason Britt"),"A \"Lack\" of Power","The Spirit heals our hurts so we can help heal others.","https://bethlehemdiscoverlife.podbean.com/e/a-lack-of-power-familiar-stranger/"],
 ["Tim Mackie, BibleProject","The Spirit, Breath, and Wind Behind Everything","Spirit as God's breath and wind, from Genesis on.","https://bibleproject.com/podcasts/the-spirit-breath-and-wind-behind-everything/"],
 ["Francis Chan","A Person, Not a Power","The Spirit is God to surrender to, not a force to use.","https://crazylove.podbean.com/e/a-person-not-a-power-the-holy-spirit-series-pt-4-francis-chan"],
 ["John Piper","The Spirit Helps Us in Our Weakness, Part 1","The Spirit prays for us when we don't know how.","https://www.desiringgod.org/messages/the-spirit-helps-us-in-our-weakness-part-1"],
 ["Charles Stanley","The Holy Spirit: Filling the Believer","Being filled is ongoing surrender, not a one-time event.","https://www.intouch.org/listen/radio/the-holy-spirit-filling-the-believer"]]}
jun={"id":"2027-06","y":2027,"m":5,"title":"Wait on the Lord","theme":"Patience in the Old Testament",
"blurb":"Fifteen days in Genesis with people who waited on God: Noah, Abraham and Sarah, Jacob, and Joseph.",
"parts":[["Noah and Abraham",[
 ["Building before the rain","Genesis 6:9–22","Noah walks with God and builds an ark long before a drop of rain falls.","What is God asking you to keep building before you can see why?",["David Platt","Obeying All that God Commands (Genesis 7:5)","https://radical.net/podcasts/pray-the-word/obeying-all-that-god-commands-genesis-75/"]],
 ["God remembered Noah","Genesis 8:1–22","After months on the water, God remembers Noah, and Noah waits for the dove before he steps out.","Do you feel forgotten in a waiting season? What does \"God remembered\" mean for you?",["Charles Stanley","When God Says Wait","https://intouch.org/watch/sermons/when-god-says-wait-2"]],
 ["Go to the land I will show you","Genesis 12:1–9","Abram leaves home at 75 with a promise and no map.","What step of obedience are you waiting to take until you see more?",["Alistair Begg","Pitching Tents and Building Altars","https://www.truthforlife.org/resources/sermon/pitching-tents-building-altars/"]],
 ["Count the stars","Genesis 15:1–6","Still childless, Abram believes God's promise, and it is credited to him as righteousness.","What promise of God are you finding hard to keep believing?",["David Platt","Our Shield and Our Reward (Genesis 15:1)","https://www.buzzsprout.com/112848/episodes/16317930-our-shield-our-reward-genesis-15-1"]],
 ["Running ahead of God","Genesis 16:1–16","Tired of waiting, Sarai and Abram take matters into their own hands, and God still sees Hagar.","Where are you tempted to force an answer instead of waiting for God's?",["Charles Stanley","How Should We Wait?","https://www.intouch.org/watch/sermons/how-should-we-wait"]]]],
 ["The promise kept",[
 ["Is anything too hard?","Genesis 18:1–15","Sarah laughs at the promise of a son, and God asks, \"Is anything too difficult for the LORD?\"","What have you quietly decided is too hard for God?",["John Piper","Is Anything Too Hard for God?","https://www.desiringgod.org/messages/is-anything-too-hard-for-god"]],
 ["At the very time God promised","Genesis 21:1–7","Twenty-five years after the promise, Isaac is born \"at the very time God had promised,\" and Sarah laughs for joy.","What has God done right on His timing in your life that you can thank Him for?",[bc("Matt Piland"),"Waiting on the Lord","https://bethlehemdiscoverlife.podbean.com/e/waiting-on-the-lord-summer-at-bethlehem-a-series-in-psalms/"]],
 ["The LORD will provide","Genesis 22:1–14","God tests Abraham, and on the mountain He provides the ram.","What are you holding so tightly that you'd struggle to lay it before God?",["Alistair Begg","Faith Put to the Test, Part Two","https://www.truthforlife.org/resources/sermon/faith-put-to-the-test-pt-2/"]],
 ["Seven years like a few days","Genesis 29:15–35","Jacob works seven years for Rachel, is deceived, and works seven more, while unloved Leah learns to praise.","What are you hoping a person or a goal will give you that only God can?",["Tim Keller","The Struggle for Love","https://gospelinlife.com/sermon/the-struggle-for-love/"]],
 ["Wrestling until dawn","Genesis 32:22–32","Jacob wrestles with God through the night and won't let go until He blesses him.","What are you wrestling with God about? Will you hold on until dawn?",["Tim Keller","A Con Artist's Struggle","https://gospelinlife.com/sermon/a-con-artists-struggle/"]]]],
 ["Joseph",[
 ["Sold","Genesis 37:12–36","Joseph's brothers throw him in a pit and sell him into slavery.","Where has someone else's choice put you somewhere you never wanted to be?",[bc("Jason Britt"),"Nobody/Somebody","https://bethlehemdiscoverlife.podbean.com/e/nobodysomebody-same-god/"]],
 ["The LORD was with Joseph","Genesis 39:1–23","Slave, falsely accused, and imprisoned, but four times we read that the LORD was with Joseph.","How might God be with you in a place that feels like a prison?",[bc("Kevin Miller"),"Trust in the Lord","https://bethlehemdiscoverlife.podbean.com/e/trust-in-the-lord-summer-at-bethlehem-week-6-july-5th-2026/"]],
 ["Forgotten","Genesis 40:1–23","Joseph helps the cupbearer, who promptly forgets him.","How do you keep serving when no one seems to remember you?",["Alistair Begg","Lessons from the Dungeon, Part One","https://www.truthforlife.org/resources/sermon/lessons-from-the-dungeon-pt-1/"]],
 ["Two full years","Genesis 41:1–16; 41:37–41","After two more years, Joseph is called from prison to Pharaoh, and gives God the credit.","If your answer came tomorrow, would you be ready to give God the credit?",["Charles Stanley","The Rewards of Waiting","https://www.intouch.org/listen/radio/the-rewards-of-waiting"]],
 ["God meant it for good","Genesis 50:15–21; Isaiah 40:28–31","\"What you intended against me for evil, God intended for good.\" Those who wait upon the LORD will renew their strength.","Where do you need to trust that God is working your hard thing for good?",["Clay Scroggins at Bethlehem Church","When the Strong Get Tired","https://bethlehemdiscoverlife.podbean.com/e/when-the-strong-get-tired-summer-at-bethlehem-week-4-june-21st-2026/"]]]]],
"library":[
 [bc("Matt Piland"),"Waiting on the Lord","Stillness is about being, not doing.","https://bethlehemdiscoverlife.podbean.com/e/waiting-on-the-lord-summer-at-bethlehem-a-series-in-psalms/"],
 [bc("Kevin Miller"),"Trust in the Lord","Trusting God one step at a time, with Joseph as an example.","https://bethlehemdiscoverlife.podbean.com/e/trust-in-the-lord-summer-at-bethlehem-week-6-july-5th-2026/"],
 [bc("Jason Britt"),"Nobody/Somebody","God wants to use your story for His glory.","https://bethlehemdiscoverlife.podbean.com/e/nobodysomebody-same-god/"],
 ["Tim Keller","A Con Artist's Struggle","Jacob wrestles God until dawn and wins by losing.","https://gospelinlife.com/sermon/a-con-artists-struggle/"],
 ["Alistair Begg","Pitching Tents and Building Altars","Holding loosely to everything but God (Genesis 12).","https://www.truthforlife.org/resources/sermon/pitching-tents-building-altars/"],
 ["Charles Stanley","When God Says Wait","What waiting on God's timing requires.","https://intouch.org/watch/sermons/when-god-says-wait-2"]]}
plans=[]
for P in (jan,feb,mar,apr,may,jun):
    days=[]
    for pi,(pt,ds) in enumerate(P["parts"]):
        for d in ds: days.append({"part":pi,"title":d[0],"ref":d[1],"focus":d[2],"q":d[3],"go":d[4],"pass":passage(d[1])})
    assert len(days)==15,(P["id"],len(days))
    plans.append({k:P[k] for k in ("id","y","m","title","theme","blurb","library")}|{"parts":[p[0] for p in P["parts"]],"days":days})
js="/* Before Dawn reading plans. Scripture: Berean Standard Bible (public domain). */\nwindow.PLANS="+json.dumps(plans,ensure_ascii=False,indent=0).replace("</","<\\/")+";\n"
open(out,"w",encoding="utf-8").write(js)
print(sum(len(s["v"]) for p in plans for d in p["days"] for s in d["pass"]),"verses")
