"""
FIND UNREVIEWED PHOTOS:

Write the find_unreviewed_photos function. 

It takes two lists of photo names: uploaded and reviewed. 

Either list may contain duplicates, and reviewed may include names that aren't in uploaded.

Convert both lists to sets to remove duplicates, then use set subtraction to find the names 
that appear in uploaded but not in reviewed. 

Return those names as a set. If every uploaded photo has been reviewed, return an empty set.

For example, given uploaded = ["fern", "moss", "fern", "oak"] and reviewed = ["moss", "pine"], 
return {"fern", "oak"}. The order doesn't matter.

"""

def find_unreviewed_photos(uploaded, reviewed):
    # turned both lists into sets
    upload = set(uploaded)
    review = set(reviewed)

    # used set subtraction to find the names that appear
    # in upload but not review
    return upload - review