@router.post("/")
def create_post(post: PostCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    new_post = Post(**post.dict(), user_id=user.id)
    db.add(new_post)
    db.commit()
    return new_post

@router.get("/")
def get_posts(location: str = None, page: int = 1, limit: int = 10, db: Session = Depends(get_db)):
    query = db.query(Post)

    if location:
        query = query.filter(Post.location == location)

    posts = query.offset((page - 1) * limit).limit(limit).all()
    return posts