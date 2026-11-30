
##Following pattern of lab's auth router creating this from Week 4 of Labs class-4/solutions/auth-api
#https://github.com/warestack/cc/blob/4fc02cfbd95d5840b660ebb96eff91c208904472/class-4/solutions/auth-api/routers/auth.py
#References: Schafer, C. (2026) Python FastAPI Tutorial (Part 6): Completing CRUD - Update and Delete (PUT, PATCH, DELETE). [Online video].Available at: https://youtu.be/VyoGAoxQhxM (Accessed: 28 November 2026). Helped apply concepts to the brief's objects.
#References: Coding with Bobby (2024) Social Media App with FastAPI | Part 2 | Instagram Backend | FastAPI. [Online video]. Available at: https://www.youtube.com/watch?v=9syuEN20GPA (Accessed: 28 November 2026). Needed help with the like dislike, how I would perhaps count the likes and deal with the most active part of the brief. His app has features my brief doesn't call for so have drawn inspiration for queries used and pattern.
#References: Mirzaguliyev, K. (2024) Mastering SQLAlchemy with FastAPI: A Comprehensive Guide from Beginner to Advanced, Stackademic, 21 August. Available at: https://blog.stackademic.com/mastering-sqlalchemy-with-fastapi-a-comprehensive-guide-from-beginner-to-advanced-06fc99496522 (Accessed: 30 November 2026). Again I needed some inspiration for how I might go about the reactions.
from datetime import timezone
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import func, select
from sqlalchemy.orm import Session
from app.database import get_db
from app.security import get_current_user
from app.models import Post,Topic,User,utc_now,ReactionType,Reaction
from app.schemas import PostCreate,PostResponse
router = APIRouter()

# ---------- Helpers ----------


#Retrieve reactions from table and then sum them 

def get_reaction_counts(db:Session, post_id: int) -> dict[str,int]:

    reaction_counts = (db.query(Reaction.reaction_type,
                               func.count(Reaction.id).label("reaction_count"),
                               ).filter(Reaction.post_id == post_id).group_by(Reaction.reaction_type).all())
    counts = {row.reaction_type: row.reaction_count for row in reaction_counts}                    
    return {"likes": counts.get(ReactionType.LIKE.value,0), "dislikes": counts.get(ReactionType.DISLIKE.value,0)}

def get_post_response(db:Session, post:Post) -> PostResponse:
    counts= get_reaction_counts(db,post.id)
    return PostResponse.model_validate(
        {"id": post.id,
         "title":post.title,
         "body":post.body,
         "created_at": post.created_at,
         "expires_at": post.expires_at,
         "user_id": post.user_id,
         "likes": counts["likes"],
         "dislikes": counts["dislikes"],
         "comments": post.comments,
         "topics": post.topics,
         }
    )

# ---------- Comments ----------


# ---------- Posts -------------

@router.post("", response_model=PostResponse,status_code=201)
def create_post(post_in: PostCreate, db: Session = Depends(get_db), current_user:User = Depends(get_current_user)):

    expires_at = post_in.expires_at.astimezone(timezone.utc).replace(tzinfo=None)
    if expires_at <= utc_now():
        raise HTTPException(status_code=422, detail="expires_at must be in the future")

    names = [t.value for t in post_in.topics]
    topic_rows = list(db.scalars(select(Topic).where(Topic.name.in_(names))))
    if len(topic_rows) != len(names):
        raise HTTPException(status_code=422, detail="One or more topics do not exist")

    post = Post(
        user_id=current_user.id,
        title=post_in.title,
        body=post_in.body,
        topics=topic_rows,
        expires_at=expires_at
            
    )
    db.add(post)
    db.commit()
    db.refresh(post)
    return get_post_response(db,post)




@router.get("/{post_id}", response_model=PostResponse)
def get_post(post_id:int, db: Session = Depends(get_db),current_user:User = Depends(get_current_user)):
 
    db_post = db.get(Post,post_id)
    if db_post is None: 
        raise HTTPException (status_code=404,detail= "Post not found")
    return get_post_response(db,db_post)

