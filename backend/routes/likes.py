@router.post("/{post_id}/like")
def like_post(post_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    like = Like(user_id=user.id, post_id=post_id)
    db.add(like)
    db.commit()
    return {"msg": "Liked"}

@router.delete("/{post_id}/like")
def unlike_post(post_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    db.query(Like).filter(
        Like.user_id == user.id,
        Like.post_id == post_id
    ).delete()
    db.commit()
    return {"msg": "Unliked"}