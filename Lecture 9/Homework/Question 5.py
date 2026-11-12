class Camera:
    def __init__(self,megapixels):
        self.megapixels = megapixels
        self.photos_taken = 0

    def take_photo(self):
        self.photos_taken = self.photos_taken + 1
        print(f"Photo {self.photos_taken} taken at {self.megapixels} MP")

class Phone:
    def __init__(self,number):
        self.number = number

    def call_contact(self,name):
        print(f"Calling {name} from {self.number}")

class CameraPhone(Camera,Phone):
    def __init__(self,model,megapixels,number,photo_limit):
        Camera.__init__(self,megapixels)
        Phone.__init__(self,number)
        self.model = model
        self.photo_limit = photo_limit

    def shoot(self):
        if self.photos_taken < self.photo_limit:
            Camera.take_photo(self)
        else:
            print("Storage full")

cameraphone1 = CameraPhone("iPhone",50,1928374650,4)
cameraphone1.shoot()
cameraphone1.shoot()
cameraphone1.shoot()
cameraphone1.shoot()
cameraphone1.shoot()
cameraphone1.call_contact("Bhuvaan")
print(f"{cameraphone1.model} saved {cameraphone1.photos_taken} photos")
