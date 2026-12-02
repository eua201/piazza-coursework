# - AI Flowchart (n.d.) Track the best so far: one-pass max/min pattern. Available at: https://aiflowchart.io/patterns/track-best (Accessed: 2 December 2026). Used for the best logic of most active
from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.database import get_db
from app.security import get_current_user
from app.models import Post,Topic,User,utc_now,TopicName
from app.schemas import PostResponse
from app.routers.posts import get_post_response, get_reaction_counts
router = APIRouter()


@router.get("/{topic}/most-active", response_model=list[PostResponse])
def most_active(topic: TopicName, db: Session = Depends(get_db),current_user:User =Depends(get_current_user),):
      
    stmt = select(Post).order_by(Post.created_at.desc(),Post.id.asc())
    
    stmt = stmt.where(Post.topics.any(Topic.name == topic.value))
    
    stmt = stmt.where(Post.expires_at > utc_now())
    
    posts = db.scalars(stmt).all()

    if not posts:
        return []

# Best-so-far loop with strict > so ties keep the earlier
# (newer, then lower id) post. Pattern from AI Flowchart (n.d.)

    best = None 
    best_score =-1

    for post in posts:
        counts = get_reaction_counts(db,post.id)
        score = counts ["likes"] + counts ["dislikes"]
        if score > best_score: 
            best = post
            best_score =score

      

    return [get_post_response(db,best)]

