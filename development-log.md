# \# Development Log

# 

# \## Milestone 1: Initial Setup

# 

# \### Date: 2 November 2026

# 

# \#### Work completed:

# Today I set up my repo, app, and tests folders, and my virtual environment. I installed packages into the venv and created requirements.txt with pinned versions. I also edited the README.

# 

# \#### Key decisions or problems:

# I was often in the wrong folder for the command I was trying to run and tried setting up the venv from the projects folder instead of inside the repo. While setting up the venv, I put a space between - and m and slipped into the Python prompt; Python alerted me when I tried to activate the environment. I used Claude to debug the terminal output.

# 

# I have a better grasp on file structure now and will check the folder name in the prompt before running commands.

# 

# It’s hard to prevent problems down the line by correctly implementing concepts I haven't really encountered yet. It’s difficult to understand how one deviation can affect my outcomes later.

# 

# I decided to put the repo on my personal account to start building my portfolio. Outside of that, I’ve mostly followed instructions from the teaching material; for example, Week 4’s lab uses PyJWT and pwdlib/Argon2.

# 

# \#### Commits:

# https://github.com/eua201/piazza-coursework/commit/f6068ab8df6157c0618425479131aa1bd350e175

# 

# \#### Sources and Assistance:

# 

# The teaching material for example class 1’s README has :

# “Open a new project folder in VS Code.

# Create a Python virtual environment.

# Create a requirements.txt file.

# Install fastapi and uvicorn.”

# (warestack/cc 2026 accessed 8:00am)

# 

# Up to this instructive point. Additionally, the assignment’s README has been instructive.

# 

# 02/11 - I’ve used Claude to create colourful slides to understand the brief and summarise where I could lose/gain marks, e.g., making sure the requirements had pinned versions to satisfy D1 and D2.  I’ve used it to explain (venv, requirements, Docker, GCP) and to check spelling and grammar in the log. No code was generated.

# 

# \## Milestone 2: Application development

# 

# \### 4 November 2026: Data model design

# 

# \#### Work completed:

# Today I decided on the tables and columns needed for the platform's database schema. I used Excel and followed best practice to identify nouns as entities, but that didn’t entirely work for me, so I re-read the brief, and every time it said "for each this, you need this," it indicated a table that needed attributes. It’s helped me understand the relational aspect more clearly— i.e., one-to-many relationships—so I can diagram it for my report.

# 

# \#### Key decisions or problems:

# I’m still unsure as to how to calculate the independent reaction types. I’m not entirely clear that the table is set up to allow that. I’m also not sure I can calculate when the post expires based on how I’ve stored the information in the table. I tried to link the post table directly to the topics table but had to create a junction table instead.

# 

# \#### Commits:

# No commit; the design was committed on the 15th.

# 

# \#### Sources and assistance:

# I refreshed my database knowledge with Ullman, J.D. (1988) Principles of Database and Knowledge-Base Systems, Volume I. Rockville, MD: Computer Science Press. I also used Claude to order my actions, review my proposed table, and understand how to continue my development log; no code was generated.

# 

# \### 15 November 2026: App Skeleton and health check

# 

# \#### Work completed:

# The app lives in app/main.py; it contains the app, its title, and the /health route that returns 200.

# 

# I checked it worked through my browser and through the uvicorn log.

# 

# \#### Key decisions or problems:

# I chose the files based on the classroom labs (e.g., Class 7, I was casting an eye to the Future) and to accommodate deployment.

# 

# It was difficult to pick where to start and which labs were most relevant.

# 

# \#### Commits:

# https://github.com/eua201/piazza-coursework/commit/f43a042

# 

# \#### Sources and assistance:

# I researched Stack Exchange to understand what the best app skeleton might look like, and I used the labs I referenced for the health-check code. I used Claude to understand where I left off and where to pick up, and for feedback/explanations on code, plus Git and terminal commands. I also used it for feedback on the sufficiency of the development log—no code generated.

# 

# \### 18 November 2026: SQLite database location

# 

# \#### Work completed:

# 

# I built database.py, which was the first time I had to research how to adapt the lab code for the coursework.

# 

# \#### Key decisions or problems:

# I wrote this log after the day, so I cannot remember what decisions I made or what problems I ran into.

# 

# \#### Commits:

# https://github.com/eua201/piazza-coursework/commit/2acdf5e

# 

# \#### Sources and assistance:

# I used week 4’s lab solution and an open Python article to understand how os.environ worked.

# I used Claude to understand existing functions from the codebase I was adapting and to debug my code, but it didn't generate any code.

# 

# 

# 

# \### 23 November 2026: Add SQLAlchemy models for users, posts, topics, etc…

# 

# \#### Work completed:

# 

# I completed models.py, adapting it from the labs and adding classes for Users, Posts, Topics, etc. This was relatively straightforward but slightly tedious as I had to make sure it matched the relational diagram I had created.

# 

# I also had to add created\_at and expires\_at, which meant learning how to store dates and times and perform calculations with them.

# 

# \#### Key decisions or problems:

# While trying to fix indentation in VS Code, I clicked Fix and somehow used a predictive index feature that extrapolated the other classes I wanted. It happened around the 21st and extrapolated from the User class in models.py I took from the laps. I switched off this feature to stay in line with the academic integrity agreement, and thankfully the classes weren't accurate, so I rebuilt them to match my own ER diagram.

# Understanding how to create a unique constraint to ensure there was one reaction per user per post. I arrived at an outcome mostly through trial and error.

# 

# \#### Commits:

# https://github.com/eua201/piazza-coursework/commit/160cc9d

# 

# \#### Sources and assistance:

# Python’s date time docs and SQLAlchemy’s DateTime docs. Claude to understand existing functions from the codebase I was adapting, to debug my code but no code generated.

# 

# 

# \### 25 November 2026: Add user registration and JWT login with hashed passwords.

# 

# \#### Work completed:

# 

# Adapted labs to create security.py, schemas.py, routers/auth.py and update main.py.

# Tested this and it worked.

# 

# \#### Key decisions or problems:

# I largely kept the lab structure to save time, as it didn’t contradict the brief's requirements.

# I updated column names and imports, of course.

# 

# \#### Commits:

# https://github.com/eua201/piazza-coursework/commit/c19197e

# 

# \#### Sources and assistance:

# Labs week 4

# Claude to understand existing functions from the codebase I was adapting, to debug my code but no code generated.

# 

# 

# 

# \### 28 November 2026: Models, Schemas, topic seeding and start-up

# 

# \#### Work completed:

# 

# Added an enum for TopicName to seed my topics at startup.Created a computed status using utc\_now and created comment and reaction schemas (value, ReactionCounts). I also drafted two endpoints.

# 

# \#### Key decisions or problems:

# One thing I’m struggling with is that I made decisions early in the project without fully understanding their implications. Changing some of those decisions (e.g., changes to existing models) is feasible; otherwise, it would require me to restructure my entire solution. By opting for a topics table, I had to create this whole lookup to find the topics, which I hadn’t considered when I was first designing my solution. In hindsight, I wouldn't have a table; topics would rely entirely on the schema’s Enum for validation. I had in mind the app formerly known as Twitter, where you can aggregate by topics, so I thought they needed to be in a table.

# 

# While implementing this seeding, I made a commit that broke the GitHub version because main.py imported a router I hadn't finished; I deleted it and recommitted main.py.

# 

# \#### Commits:

# Adding topic and reaction enums, post relationships -https://github.com/eua201/piazza-coursework/commit/abd38d1

# 

# Seeding the four topics at startup without duplicates-https://github.com/eua201/piazza-coursework/commit/7dc5dbb

# 

# Correcting the error I made in trying to seed the topics in the prior commit:https://github.com/eua201/piazza-coursework/commit/78f4982

# 

# \#### Sources and assistance:

# Schafer C.'s series on building FastAPI on YouTube has been invaluable. Also viz learn for understanding certain operations. Claude explained concepts, reminded me of the mark scheme, the brief, and what was left to do; no code was generated.

# 

# 

# 

# \### 30 November 2026: Reaction Counts and resuming after break.

# 

# \#### Work completed:

# 

# Working on the helper code for the routes, e.g. the get\_reaction\_counts query. Switched the base class to SQLAlchemy 2.0 DeclarativeBase after watching Schafer, C. (2026) Python FastAPI Tutorial (Part 7): Sync vs Async - Converting Your App to Asynchronous. \[Online video]. Available at: https://www.youtube.com/watch?v=2JPDt-Jp6fM (Accessed: 28 November 2026). is where I learned the SQLAlchemy 2.0 DeclarativeBase style.

# 

# \#### Key decisions or problems:

# I had to stop working on this project to submit another assignment, completely lost the context, and found it hard to get back into it. I had to step back and remind myself of the brief requirements, the decisions I had already locked myself into, and my plan when I set off. I lost a lot of time to this. Perhaps I should have added more comments in the code as I went, so it would be easier for me to pick up the thread. I’ve never used SQLAlchemy, so the reaction counts were extremely challenging, and I did lots of research, but there are very few examples of similar work out there. The SQLAlchemy ORM page said there was a new style 2.0, but all the examples I saw were in the old style, so I used the old style since I understood it better. (Since changed some Declarative Base 2.0 style)

# 

# \#### Commits:

# 

# Reaction Counts - https://github.com/eua201/piazza-coursework/commit/635cb6812f497a6bd9a01b7f769680feff1b00da

# 

# Read Me - https://github.com/eua201/piazza-coursework/commit/e666d83

# 

# \#### Sources and assistance:

# Medium articles and SQLAlchemy ORM documentation to understand how to count likes in Python. Claude explained concepts, reminded me of the mark scheme, the brief, and what was left to do; no code was generated.

# 

# \### 1 December 2026: Continued Milestone 2

# 

# \#### Work completed:

# Added GET /posts endpoint with topic and status filters, then added reactions and comments.  Added swappable reactions and I handled the 404, 409 and 403 cases. Comments handle the 404 and 409 cases. 

# 

# \#### Key decisions or problems:

# Reaction counts are calculated from the reactions table rather than stored. I had several problems. I mixed up the Post class and a post instance, and I forgot some db.commit() calls.

# 

# \#### Commits:

# reactions (also contains GET /posts with filters)

# https://github.com/eua201/piazza-coursework/commit/585418879a226ba128dc26b42b2e17eb6c95481a

# 

# \#### Sources and assistance:

# My sources were the FastAPI query parameter docs, Grinberg (2023) and the SQLAlchemy ORM internals documentation. Used Claude for conceptual guidance and debugging.

# 

# 

# 

# \### 2 December 2026: Completed Milestone 2 and begun testing

# 

# \#### Work completed:

# 

# I added the most-active endpoint and the /topics router, then set up pytest. That covered a temporary database, a clock fixture, an authentication helper and markers. I also wrote the TC01-TC20 scenario test. For the most-active ranking I used a best-so-far loop with a strict >. Posts are ordered newest first, then by lowest id, which settles ties.

# 

# \#### Key decisions or problems:

# 

# My decisions were mostly driven by chance; what patterns and solutions was I able to find that were easily readable for me and perhaps any other person looking?

# 

# \#### Commits:

# 

# Comments

# https://github.com/eua201/piazza-coursework/commit/f0226c7fe57338e5d826f622a96a1aee9735d841

# 

# M2, most-active (all endpoints complete)

# https://github.com/eua201/piazza-coursework/commit/b47940b04afa9278c9f4d58746ac3eea8bec13b5

# 

# pytest setup, TC01–TC07

# https://github.com/eua201/piazza-coursework/commit/de81ee7d4a0e5b0265ed5f927f28d7491f8c3d12

# 

# test results file

# https://github.com/eua201/piazza-coursework/commit/dd68b76550776c94f614a3dac07a62ca7c586733

# 

# M3, TC08–TC20

# https://github.com/eua201/piazza-coursework/commit/5270ec36ad3a4b9c4b739e0dc64744589df5bc57

# 

# \#### Sources and assistance:

# 

# My sources were the AI Flowchart, the FastAPI testing docs, the pytest markers and monkeypatch articles, and compilenrun. Also used Claude for debugging guidance e.g .isoformat(). 

# 

# 

# \### 3 December 2026: Milestone 4, READ ME and Development log

# 

# \#### Work completed:

# 

# I adapted the lab auth tests, giving 13 tests (1unit and 12 API), and all passed. I wrote the Dockerfile and .dockerignore, and added README sections on testing, Docker and Kubernetes.

# 

# \#### Key decisions or problems:

# I couldn't set up WSL in time, so I didn't build the image. DATABASE\_PATH default set to /data so the database can sit on a volume.

# 

# \#### Commits:

# Auth and unit tests (13 passing)-

# https://github.com/eua201/piazza-coursework/commit/61eeb21aaca7951c1c13c27b9e3af96287d8ba0e

# 

# M4, Dockerfile and .dockerignore

# https://github.com/eua201/piazza-coursework/commit/60d01347ee7b24c21a112f480208f58df535b3c9

# 

# README test and Docker notes

# https://github.com/eua201/piazza-coursework/commit/93c0006cc9dc08a73434357aa9ba8e7f0e6a6fd6

# 

# \#### Sources and assistance:

# 

# I used the lab’s class-7 Dockerfile and class-6 docker run as sources. Claude provided the .dockerignore entries and the corrected COPY line, which I added to the files. 





# \### 3 December 2026: Milestone 5

kUBERNETTES WAs not completed. Manifestst not written and nothing deployed due to time. Docker full set up also not finished.

