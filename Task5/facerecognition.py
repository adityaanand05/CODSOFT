from deepface import DeepFace

img1_path = input("Enter the path of the first image: ")
img2_path = input("Enter the path of the second image: ") 

result = DeepFace.verify(
    img1_path,
    img2_path,
    model_name="ArcFace"
)

print("Are the two faces of the same person?: ", result["verified"])