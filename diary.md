# day 1

## why am i doing this

I like reading novels, a lot. But the sites that I read it on keeps having annoying ads that pop up or I am going overseas. As an Australian, it is typical for flights to take over 8 hours where-ever we want to go
so I would like to have novels to read. BUT they almost never let me download the txt file. They used to, but not anymore so I wanted to make something that gets the txt file for you when you give it a website.
Basically a scraper.

Extra features I want in the future, either you upload a txt page or maybe just a website that hosts reading, no ads tho because the current website I'm using, has ads - don't get me wrong I dont hate ads but
the ads change, so the width and lines also change. Highly disturbing to my reading when the lines suddenly spaze out. 

### progress
I wanted to use bash then I realised I also want the user to input their website and do the extra features above, so I thought python would be easier!
I thought I'd be able to just quickly get a script out to scrape all the html into a txt page, just request then while loop until no more pages get returned.
But things got more complicated, oh boy was I wrong.

**Cloudflare anti bot**
WHY! I'm not a bot, just a human with a bot(?). Everytime I try with requests, I get the page with html "just wait a moment...Enable JavaScript and cookies to continue". I thought, weird, after researching, its a cloudflare anti bot who thinks I'm a bot! How rude! 

So i tried using cloudscraper. No luck.

OK, time to lock in 🔒🔒.
I'll use playwright, which runs a real browser?

DID NOT WORK!@!!!!
What is happening? I tried using user-agent headers, pretending like I'm accessing from a browser- which didn't work either.

.

..

...

Maybe I'm going to the page too fast? I set a wait timer of 5 seconds for playwright .. ... ... still just a moment enable js and cookies....

Time to get the experts in.

increase timeouts

fakes real browser 

retires in headful mode if headless mode fails. (what does that mean? well...)


headless mode (i just found out too..) its a web browser without a graphuical interface, accessable via the command line

ofc that didnt work.

headful mode, is used to simulate a real user so it avoids you getting flagged as a bot hahahahah.

That finally worked. Only now I don't even understand the code...
I'll have to come back tomorrow.

I'll probably try to scrap the whole novel and clean up the html with beautiful soup or something. And then the txt part will be done. Let us hope it'll be that simple....