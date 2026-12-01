from PIL import Image, ImageDraw
import os

# Bobby and Sunny - 2D cartoon character asset generator.
# Preserves the filenames and folder structure required by video.py.

W, H = 600, 950

SKIN = "#E8AD82"
SKIN_LIGHT = "#F4C49F"
SKIN_SHADOW = "#C98560"
DARK = "#29202A"
WHITE = "#FFFFFF"
BLUE = "#2471A3"
BLUE_DARK = "#174D78"
BLUE_LIGHT = "#5AA4D0"
GREEN = "#279B62"
GREEN_DARK = "#176B45"
GREEN_LIGHT = "#65C58C"
PANTS = "#303B55"
PANTS_LIGHT = "#46516A"
SHOE = "#292D38"
SHOE_HIGHLIGHT = "#596071"
MOUTH = "#7B2525"


def new_layer():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))


def save_layer(image, folder, filename):
    os.makedirs(folder, exist_ok=True)
    image.save(os.path.join(folder, filename))


def draw_body(folder, shirt, older=False):
    img = new_layer()
    d = ImageDraw.Draw(img)

    # Trousers and legs
    d.rounded_rectangle((205, 600, 285, 850), radius=30,
                        fill=PANTS, outline="#202A40", width=5)
    d.rounded_rectangle((315, 600, 395, 850), radius=30,
                        fill=PANTS, outline="#202A40", width=5)
    d.line((235, 650, 235, 805), fill=PANTS_LIGHT, width=6)
    d.line((355, 650, 355, 805), fill=PANTS_LIGHT, width=6)

    # Shoes
    d.rounded_rectangle((178, 820, 300, 890), radius=27,
                        fill=SHOE, outline="#171B25", width=6)
    d.rounded_rectangle((300, 820, 422, 890), radius=27,
                        fill=SHOE, outline="#171B25", width=6)
    d.line((198, 852, 275, 852), fill=SHOE_HIGHLIGHT, width=5)
    d.line((320, 852, 397, 852), fill=SHOE_HIGHLIGHT, width=5)

    # Shirt silhouette
    shirt_outline = "#172B39" if shirt == BLUE else "#164B36"
    d.rounded_rectangle((135, 305, 465, 655), radius=72,
                        fill=shirt, outline=DARK, width=10)

    side_shadow = BLUE_DARK if shirt == BLUE else GREEN_DARK
    highlight = BLUE_LIGHT if shirt == BLUE else GREEN_LIGHT
    pocket_edge = "#B9D8E8" if shirt == BLUE else "#BDE8CE"

    d.rounded_rectangle((143, 355, 180, 610), radius=18, fill=side_shadow)
    d.rounded_rectangle((420, 355, 457, 610), radius=18, fill=side_shadow)
    d.rounded_rectangle((195, 345, 220, 585), radius=12, fill=highlight)
    d.rounded_rectangle((200, 350, 215, 580), radius=8, fill=shirt)

    # Shirt hem, collar and placket
    d.line((165, 625, 435, 625), fill=shirt_outline, width=4)
    d.polygon([(230, 310), (300, 385), (275, 420), (215, 330)],
              fill="#F8F3E8", outline=DARK)
    d.polygon([(370, 310), (300, 385), (325, 420), (385, 330)],
              fill="#F8F3E8", outline=DARK)
    d.line((300, 385, 300, 625), fill=DARK, width=5)

    for y in (430, 485, 540, 595):
        d.ellipse((292, y - 7, 308, y + 7),
                  fill="#F5E6C8", outline=DARK, width=2)

    # Chest pocket and pen
    d.rounded_rectangle((365, 420, 425, 495), radius=9,
                        fill=shirt, outline=pocket_edge, width=4)
    d.line((375, 432, 415, 432), fill=pocket_edge, width=3)
    d.line((405, 410, 405, 445), fill="#F2D36B", width=5)

    # Shoulder seam accents
    d.arc((125, 300, 255, 430), 5, 100, fill=pocket_edge, width=4)
    d.arc((345, 300, 475, 430), 80, 175, fill=pocket_edge, width=4)

    save_layer(img, folder, "body.png")


def draw_arms(folder, direction="down"):
    img = new_layer()
    d = ImageDraw.Draw(img)

    def arm(points, width=48):
        d.line(points, fill=SKIN_SHADOW, width=width + 8, joint="curve")
        d.line(points, fill=SKIN, width=width, joint="curve")

    def hand(cx, cy, radius=25):
        d.ellipse((cx-radius, cy-radius, cx+radius, cy+radius),
                  fill=SKIN, outline=SKIN_SHADOW, width=3)
        d.arc((cx-radius+7, cy-radius+5, cx+radius-5, cy+radius-5),
              190, 285, fill=SKIN_LIGHT, width=3)

    if direction == "down":
        arm([(165, 375), (145, 470), (105, 590)])
        arm([(435, 375), (455, 470), (495, 590)])
        hand(105, 595)
        hand(495, 595)
    elif direction == "up":
        arm([(165, 375), (115, 290), (70, 210)])
        arm([(435, 375), (485, 290), (530, 210)])
        hand(70, 205)
        hand(530, 205)
    elif direction == "point":
        arm([(165, 375), (120, 435), (90, 485)])
        arm([(435, 375), (455, 470), (495, 590)])
        hand(90, 485, 23)
        hand(495, 590)
        d.line((82, 475, 28, 438), fill=SKIN_SHADOW, width=26)
        d.line((82, 475, 28, 438), fill=SKIN, width=18)
    elif direction == "hips":
        arm([(165, 375), (120, 470), (175, 535)], 44)
        arm([(435, 375), (480, 470), (425, 535)], 44)
        hand(175, 535)
        hand(425, 535)
    elif direction == "folded":
        arm([(165, 375), (230, 455), (390, 455)], 44)
        arm([(435, 375), (365, 510), (210, 495)], 44)
        hand(390, 455)
        hand(210, 495)
    elif direction == "one_hand":
        arm([(165, 375), (115, 315), (100, 260)])
        arm([(435, 375), (455, 470), (495, 590)])
        hand(100, 255)
        hand(495, 590)
    elif direction == "facepalm":
        arm([(435, 375), (485, 285), (405, 175)], 46)
        arm([(165, 375), (145, 470), (105, 590)])
        hand(405, 175)
        hand(105, 590)
    elif direction == "laugh":
        arm([(165, 375), (110, 315), (90, 255)])
        arm([(435, 375), (490, 315), (510, 255)])
        hand(90, 250)
        hand(510, 250)

    save_layer(img, folder, f"arms_{direction}.png")


def draw_head(folder, older=False, tilt="normal"):
    img = new_layer()
    d = ImageDraw.Draw(img)
    shift = {"normal": 0, "left": -12, "right": 12}[tilt]

    # Ears
    d.ellipse((130+shift, 125, 205+shift, 240),
              fill=SKIN_SHADOW, outline=DARK, width=6)
    d.ellipse((140+shift, 132, 198+shift, 230), fill=SKIN)
    d.ellipse((395+shift, 125, 470+shift, 240),
              fill=SKIN_SHADOW, outline=DARK, width=6)
    d.ellipse((402+shift, 132, 462+shift, 230), fill=SKIN)

    # Bobby has a fuller, round face; Sunny has a longer face.
    if older:
        d.rounded_rectangle((165+shift, 45, 435+shift, 405),
                            radius=125, fill=SKIN, outline=DARK, width=9)
        d.arc((190+shift, 230, 410+shift, 420),
              5, 175, fill=SKIN_SHADOW, width=4)
    else:
        d.ellipse((135+shift, 45, 465+shift, 390),
                  fill=SKIN, outline=DARK, width=9)

    # Cheeks, nose and subtle highlights
    d.ellipse((165+shift, 245, 230+shift, 292), fill="#E9968E")
    d.ellipse((370+shift, 245, 435+shift, 292), fill="#E9968E")
    d.ellipse((177+shift, 250, 205+shift, 270), fill="#F3B0A4")
    d.ellipse((390+shift, 250, 418+shift, 270), fill="#F3B0A4")
    d.ellipse((282+shift, 225, 318+shift, 263), fill=SKIN_SHADOW)
    d.ellipse((288+shift, 228, 302+shift, 240), fill=SKIN_LIGHT)
    d.arc((230+shift, 300, 370+shift, 390),
          15, 165, fill=SKIN_LIGHT, width=4)

    save_layer(img, folder, f"head_{tilt}.png")


def draw_hair(folder, older=False):
    img = new_layer()
    d = ImageDraw.Draw(img)

    if not older:
        # Bobby: tousled, energetic black hair.
        d.pieslice((125, 0, 475, 270), 180, 360, fill=DARK)
        d.polygon([
            (135, 145), (145, 75), (190, 105), (205, 20),
            (255, 82), (295, 5), (330, 82), (385, 22),
            (405, 105), (455, 75), (470, 165),
            (420, 135), (370, 150), (320, 125),
            (270, 155), (215, 130), (170, 160)
        ], fill=DARK)
        d.arc((165, 35, 300, 155), 205, 300, fill="#51404D", width=7)
        d.arc((300, 25, 425, 150), 205, 300, fill="#51404D", width=6)
    else:
        # Sunny: neat side-combed hair and subtle grey temples.
        d.pieslice((155, 5, 445, 250), 180, 360, fill=DARK)
        d.polygon([
            (165, 145), (180, 65), (235, 30),
            (320, 28), (410, 70), (435, 145),
            (390, 115), (345, 90), (280, 100), (225, 120)
        ], fill=DARK)
        d.arc((205, 25, 390, 150), 195, 300, fill="#51404D", width=7)
        d.line((165, 125, 180, 178), fill="#B9B9B9", width=9)
        d.line((435, 125, 420, 178), fill="#B9B9B9", width=9)
        d.line((174, 137, 185, 168), fill="#E0E0E0", width=3)

    save_layer(img, folder, "hair.png")


def draw_eyes(folder, expression="normal", older=False):
    img = new_layer()
    d = ImageDraw.Draw(img)

    if expression == "closed":
        d.arc((192, 175, 272, 225), 190, 350, fill=DARK, width=9)
        d.arc((328, 175, 408, 225), 190, 350, fill=DARK, width=9)
        d.line((205, 207, 215, 211), fill=DARK, width=3)
        d.line((385, 211, 395, 207), fill=DARK, width=3)
    else:
        heights = {
            "surprised": 78, "narrow": 36, "angry": 48,
            "worried": 55, "normal": 52 if older else 58
        }
        height = heights.get(expression, 58)
        d.ellipse((192, 160, 272, 160+height),
                  fill=WHITE, outline=DARK, width=5)
        d.ellipse((328, 160, 408, 160+height),
                  fill=WHITE, outline=DARK, width=5)
        pupil_y = 180 if expression == "surprised" else 177
        pupil_h = 34 if older else 38
        d.ellipse((220, pupil_y, 253, pupil_y+pupil_h), fill=DARK)
        d.ellipse((356, pupil_y, 389, pupil_y+pupil_h), fill=DARK)
        d.ellipse((228, pupil_y+5, 240, pupil_y+17), fill=WHITE)
        d.ellipse((364, pupil_y+5, 376, pupil_y+17), fill=WHITE)

    if expression == "surprised":
        d.arc((185, 105, 280, 155), 190, 350, fill=DARK, width=13)
        d.arc((320, 105, 415, 155), 190, 350, fill=DARK, width=13)
    elif expression == "angry":
        d.line((190, 130, 270, 155), fill=DARK, width=14)
        d.line((330, 155, 410, 130), fill=DARK, width=14)
    elif expression == "worried":
        d.line((190, 145, 270, 120), fill=DARK, width=12)
        d.line((330, 120, 410, 145), fill=DARK, width=12)
    elif older:
        d.line((190, 140, 270, 132), fill=DARK, width=11)
        d.line((330, 132, 410, 140), fill=DARK, width=11)
    else:
        d.line((190, 137, 270, 145), fill=DARK, width=12)
        d.line((330, 145, 410, 137), fill=DARK, width=12)

    save_layer(img, folder, f"eyes_{expression}.png")


def draw_mouth(folder, expression):
    img = new_layer()
    d = ImageDraw.Draw(img)

    if expression == "closed":
        d.arc((245, 260, 355, 325), 5, 175, fill=MOUTH, width=9)
        d.arc((250, 262, 350, 320), 10, 165, fill="#C56C69", width=3)
    elif expression == "open":
        d.ellipse((258, 260, 342, 350), fill=MOUTH, outline=DARK, width=4)
        d.arc((268, 265, 332, 310), 180, 350, fill=WHITE, width=6)
        d.arc((270, 310, 330, 345), 5, 175, fill="#D66B73", width=5)
    elif expression == "smile":
        d.arc((235, 245, 365, 340), 5, 175, fill=MOUTH, width=10)
        d.arc((245, 250, 355, 330), 10, 170, fill="#D97878", width=3)
    elif expression == "surprise":
        d.ellipse((275, 260, 325, 345), fill=MOUTH, outline=DARK, width=4)
        d.ellipse((287, 270, 313, 290), fill="#D97878")
    elif expression == "laugh":
        d.ellipse((240, 250, 360, 355), fill=MOUTH, outline=DARK, width=5)
        d.rounded_rectangle((260, 255, 340, 290), radius=8, fill=WHITE)
        d.arc((250, 285, 350, 350), 5, 175, fill="#E07880", width=8)

    save_layer(img, folder, f"mouth_{expression}.png")


def create_character(name, shirt, older=False):
    folder = os.path.join("characters", name.lower())
    os.makedirs(folder, exist_ok=True)

    draw_body(folder, shirt, older=older)

    # Keep every pose name compatible with video.py.
    for pose in (
        "down", "up", "point", "hips",
        "folded", "one_hand", "facepalm", "laugh"
    ):
        draw_arms(folder, pose)

    for tilt in ("normal", "left", "right"):
        draw_head(folder, older=older, tilt=tilt)

    draw_hair(folder, older=older)

    for expression in (
        "normal", "closed", "surprised",
        "narrow", "angry", "worried"
    ):
        draw_eyes(folder, expression, older=older)

    for expression in ("closed", "open", "smile", "surprise", "laugh"):
        draw_mouth(folder, expression)

    print(f"{name} character assets created in {folder}/")


if __name__ == "__main__":
    create_character("Bobby", BLUE, older=False)
    create_character("Sunny", GREEN, older=True)
    print("All character animation assets created successfully!")
