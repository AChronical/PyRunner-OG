import pygame
import random

pygame.init()

#-------------------------------------------------------------------------------
# Application:	PyRunner
#
# Author:		Veisi.N
#
# Description:  PyRunner is a “top down endless runner”. meaning, there is no end goal to the game,
#               and you play as long as you are able to survive. The main objective is to collect
#               pies and avoid crashing into the obstacles!
#
# Version:      1.2
#
# Last updated:	Wednesday, January 25, 2023
#------------------------------------------------------------------------------


# Set the width and height of the screen [width, height]
size = (800, 700)
screen = pygame.display.set_mode(size)

pygame.display.set_caption("PyRunner 1.2")


# Defining colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

color_road = (34,39,62)
color_gameover = (194, 1, 2)
color_highscore = (245, 239, 66)

# Images

legacy = pygame.image.load("Assets/images/legacy/placeholder_guy.png")
legacy = pygame.transform.scale(legacy, (65,179))


    # --Player Running
running1 = pygame.image.load("Assets/images/PyGuy/Running1.png")
running2 = pygame.image.load("Assets/images/PyGuy/Running2.png")
running3 = pygame.image.load("Assets/images/PyGuy/Running3.png")
running4 = pygame.image.load("Assets/images/PyGuy/Running4.png")

running1 = pygame.transform.scale(running1, (65,179))
running2 = pygame.transform.scale(running2, (65,179))
running3 = pygame.transform.scale(running3, (65,179))
running4 = pygame.transform.scale(running4, (65,179))

runnings = [running1, running2, running3, running4]

    # --Player Sliding
sliding3 = pygame.image.load("Assets/images/PyGuy/Sliding3.png")
sliding4 = pygame.image.load("Assets/images/PyGuy/Sliding4.png")
sliding5 = pygame.image.load("Assets/images/PyGuy/Sliding5.png")
sliding6 = pygame.image.load("Assets/images/PyGuy/Sliding6.png")

sliding3 = pygame.transform.scale(sliding3, (65,179))
sliding4 = pygame.transform.scale(sliding4, (65,179))
sliding5 = pygame.transform.scale(sliding5, (65,179))
sliding6 = pygame.transform.scale(sliding6, (65,179))

slidings = [sliding3, sliding4, sliding5, sliding6]

    # --Menu and GUI

mouse = pygame.image.load("Assets/images/GUI/cursor.png")
mouse = pygame.transform.scale(mouse, (25,25))

title = pygame.image.load("Assets/images/title.png")
title = pygame.transform.scale(title, (500,294))

menu = pygame.image.load("Assets/images/menu.png")

play = pygame.image.load("Assets/images/GUI/Play.png")
guide = pygame.image.load("Assets/images/GUI/Guide.png")
quit = pygame.image.load("Assets/images/GUI/Quit.png")
restart = pygame.image.load("Assets/images/GUI/Restart.png")

play = pygame.transform.scale(play, (230,101))
guide = pygame.transform.scale(guide, (230,101))
quit = pygame.transform.scale(quit, (230,101))
restart = pygame.transform.scale(restart, (230,101))

play_hover = pygame.image.load("Assets/images/GUI/Play_hover.png")
guide_hover = pygame.image.load("Assets/images/GUI/Guide_hover.png")
quit_hover = pygame.image.load("Assets/images/GUI/Quit_hover.png")
restart_hover = pygame.image.load("Assets/images/GUI/Restart_hover.png")

play_hover = pygame.transform.scale(play_hover, (230,101))
guide_hover = pygame.transform.scale(guide_hover, (230,101))
quit_hover = pygame.transform.scale(quit_hover, (230,101))
restart_hover = pygame.transform.scale(restart_hover, (230,101))

play_button = play
guide_button = guide
quit_button = quit
restart_button = restart

guide_pic = pygame.image.load("Assets/images/guide_pic.png")

spilled_pie = pygame.image.load("Assets/images/spilled.png")
spilled_pie = pygame.transform.scale(spilled_pie, (340,340))


    # --Objects
obstacle_static = pygame.image.load("Assets/images/Objects/TrafficCone.png")
obstacle_sliding = pygame.image.load("Assets/images/Objects/HighBarricade.png")

obstacle_static = pygame.transform.scale(obstacle_static, (100,100))
obstacle_sliding = pygame.transform.scale(obstacle_sliding, (120,160))

pie1 = pygame.image.load("Assets/images/Objects/Pie1.png")
pie2 = pygame.image.load("Assets/images/Objects/Pie2.png")
pie3 = pygame.image.load("Assets/images/Objects/Pie3.png")
pie4 = pygame.image.load("Assets/images/Objects/Pie4.png")

pie1 = pygame.transform.scale(pie1, (100,100))
pie2 = pygame.transform.scale(pie2, (100,100))
pie3 = pygame.transform.scale(pie3, (100,100))
pie4 = pygame.transform.scale(pie4, (100,100))

pies = [pie1, pie2, pie3, pie4]

    # --Road and misc
sidewalk = pygame.image.load("Assets/images/sidewalk.png")
road = pygame.image.load("Assets/images/road.png")


# Fonts
font_title = pygame.font.Font("Assets/fonts/Lilian.ttf", 70)
text_gameover = font_title.render("OH CRASHED!", True, color_gameover)
font_score = pygame.font.Font("Assets/fonts/Lilian.ttf", 45)

# Sounds
music_game = pygame.mixer.Sound("Assets/sounds/Surfin.wav")
music_menu = pygame.mixer.Sound("Assets/sounds/Living Room.wav")
music_death = pygame.mixer.Sound("Assets/sounds/GigaChad.wav")

sound_crash = pygame.mixer.Sound("Assets/sounds/crash04.wav")
sound_pie = pygame.mixer.Sound("Assets/sounds/point02.wav")


# Variables
save_file = open("save.txt","r+")
highscore = save_file.readline()
global_state = "Menu"
music_playing = False

global_speed = 5

next_road = True

secs_passed = 0
mins_passed = 0
tick_counter = 0
score = 0

player_x = 500
player_y = 50
player_x_speed = 0
player_y_speed = 0
player_running_speed = 3
player_sliding = False

timer_action = 0
timer_cool_down = 40
timer_object = 0

object_types = [obstacle_static, obstacle_sliding, pies]
object_list = []
road_list = [50]

i_run = 0
i_pie = 0
i_s = 0

guide_page = False
guide_scroll = 0
guide_scroll_speed = 0

egg1 = 0

# Functions
    # Spawn Obstacles (generate coordinates)
def Spawn_obstacles():
    o_x = random.randint(1,6)*100 
    o_y = random.randint(9,14)*100
    o_type = random.randint(0,len(object_types)-1)
    o_list = [o_x,o_y,o_type]
    return o_list



#Loop until the user clicks the close button.
done = False

# Used to manage how fast the screen updates
clock = pygame.time.Clock()

while not done:
      # Cursor Properties
    cursor_pos_og = pygame.mouse.get_pos()
    cursor_pos = [cursor_pos_og[0] , cursor_pos_og[1]]
    cursor_pos[0] -= 45
    cursor_pos[1] -= 80
# --------  Menu -----------
    if global_state == "Menu":
        # Play the music once at the start
      if not music_playing:
          music_menu.play()
          music_playing = True
  
      # --- Main event loop
      # User did something
      for event in pygame.event.get():
        # If user clicked close
        if event.type == pygame.QUIT:
          done = True
      # If user hover over Play button
      if cursor_pos[0] >= 284 and cursor_pos[0] <= 514 and cursor_pos[1] >= 228 and cursor_pos[1] <= 329:
        play_button = play_hover
        guide_button = guide
        quit_button = quit
        # If user click the Play button
        if event.type == pygame.MOUSEBUTTONDOWN and not guide_page:
            pygame.mixer.Sound.stop(music_menu)
            music_playing = False
            global_state = "Game"

      # If user hover over Guide button
      elif cursor_pos[0] >= 284 and cursor_pos[0] <= 514 and cursor_pos[1] >= 371 and cursor_pos[1] <= 472:
          play_button = play
          guide_button = guide_hover
          quit_button = quit
          # If user click Guide button
          if event.type == pygame.MOUSEBUTTONDOWN and not guide_page:
              guide_page = True

      # If user hover over Quit button
      elif cursor_pos[0] >= 284 and cursor_pos[0] <= 514 and cursor_pos[1] >= 524 and cursor_pos[1] <= 625:
          play_button = play
          guide_button = guide
          quit_button = quit_hover
          # If user click Quit button
          if event.type == pygame.MOUSEBUTTONDOWN and not guide_page:
              done = True
  
        # If you don't hover over any button 
      else:
          play_button = play
          guide_button = guide
          quit_button = quit

        # If user pressed escape in the guide page
      if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_ESCAPE and guide_page:
            guide_page = False
        # If user presses up / down arrows in the guide page
        if event.key == pygame.K_DOWN and guide_page:
            guide_scroll_speed = -15
        if event.key == pygame.K_UP and guide_page:
            guide_scroll_speed = 15
        # If user releases up / down arrows in the guide page
      if event.type == pygame.KEYUP:
         if event.key == pygame.K_DOWN and guide_page:
            guide_scroll_speed = 0
         if event.key == pygame.K_UP and guide_page:
            guide_scroll_speed = 0

      # Guide page scrolling
      guide_scroll += guide_scroll_speed
      if guide_scroll > 0:
          guide_scroll = 0
        # Scrolling limit
      if guide_scroll < -1330:
          guide_scroll = -1330

      # --- Drawing code should go here
      screen.fill(BLACK)
      screen.blit(menu, [0,0])

        # Drawing main menu buttons
      if not guide_page:
          screen.blit(title, [20,20])

          screen.blit(play_button, [284,228])
          screen.blit(guide_button, [284,371])
          screen.blit(quit_button, [284,524])
        # Drawing Guide page
      if guide_page:
          screen.blit(guide_pic, [0,guide_scroll])

      pygame.mouse.set_visible(False)
      screen.blit(mouse, [cursor_pos[0],cursor_pos[1]])


      pygame.display.flip()
      clock.tick(24)



    # -------- Game Loop -----------
    if global_state == "Game":
  
      # --- Main event loop
      # User did something
      for event in pygame.event.get():
        # If user clicked close
        if event.type == pygame.QUIT:
          done = True

        if event.type == pygame.KEYDOWN:
            # If user pressed Spacebar
            if event.key == pygame.K_SPACE and player_sliding == False and timer_cool_down < 0:
                player_sliding= True
   
        # Legacy Easter egg
            if event.key == pygame.K_p and egg1 < 5:
                egg1 += 1
                sound_pie.play()
            if egg1 >= 5:
                runnings = [legacy, legacy, legacy, legacy]
                slidings = [legacy, legacy, legacy, legacy]
                obstacle_sliding = pygame.image.load("Assets/images/legacy/obstacle_test2.png")
                obstacle_static = pygame.image.load("Assets/images/legacy/obstacle_test.png")
                obstacle_static = pygame.transform.scale(obstacle_static, (100,100))
                obstacle_sliding = pygame.transform.scale(obstacle_sliding, (120,160))
                object_types = [obstacle_static, obstacle_sliding, pies]

        # If user moved the mouse
      if player_x < cursor_pos[0] -5:
          player_x_speed = 1
      elif player_x > cursor_pos[0] +5:
          player_x_speed = -1
      else:
          player_x_speed = 0

      if player_y < cursor_pos[1] -4:
          player_y_speed = 1
      elif player_y > cursor_pos[1] +4:
          player_y_speed = -1
      else:
          player_y_speed = 0



      # --- Game logic should go here
      # i.e calculations for positions, variable updates
      if not music_playing:
        music_game.play()
        music_playing = True


        # Timer Growth
      if tick_counter % 24 == 0:
          secs_passed +=1
          if secs_passed > 59:
              secs_passed = 0
              mins_passed += 1

      tick_counter += 1

      if 50 - (global_speed // 3) > 1 and not player_sliding:
        global_speed = (tick_counter // 100) + 5
  
        # Road moving
      for i in range(len(road_list)):
        road_list[i] -= global_speed
      if next_road and road_list[0] < 50:
        next_road = False
        road_list.append(800)
      if not next_road and road_list[0] < -800:
        road_list = road_list[1:]
        next_road = True

        # Spawning Obstacles
      timer_object += 1

      if timer_object > 50 - (global_speed):
       for i in range(int(global_speed // 5)):
          obj = Spawn_obstacles()
          timer_object = 0
          object_list.append(obj)
       print(object_list)

         # Object Movement
      for object in object_list:
        if object != False:
            object[1] -= global_speed

         # Player Movement
      player_x += 9*player_x_speed
      player_y += 6*player_y_speed

  
          # Border Collison
      if player_x < 98:
          player_x = 97
      elif player_x > 620:
          player_x = 619

      if player_y < -1:
          player_y = 0
      elif player_y > 550:
          player_y = 549

          # Collison Detection (65,179)
      for i in range(len(object_list)):
        if object_list[i] != False:
            if object_list[i][0]-35 < player_x and object_list[i][0]+135 > player_x+70 and object_list[i][1]+30 > player_y and object_list[i][1]+120 < player_y+170:
                if object_list[i][2] == 2: # If the object is pie
                    score += 1
                    sound_pie.play()
                    object_list[i] = False
                if object_list[i] != False: # If the object is removed (collected pies)
                    if object_list[i][2] == 1 and player_sliding == False or object_list[i][2] == 0: # If you crash with a obstacle
                        global_state = "Lose"
                        pygame.mixer.Sound.stop(music_game)
                        sound_crash.play()
                        music_playing = False
                        pygame.time.delay(1000)
                        if score > int(highscore): # Saving highscore
                            save_file.seek(0)
                            save_file.write(str(score))
                            highscore = score


          # Sliding timer
      timer_cool_down -= 1
      if player_sliding != False:
       player_x_speed += 0.3
       player_y_speed += 0.3
       timer_action += 1
       if timer_action > 25:
          player_sliding = False
          timer_cool_down = 40
          timer_action = 0


      # --- Drawing code should go here
          # Road and Sidewalk
      screen.fill(color_road)
      for roads in road_list:
        screen.blit(road, [100,roads])
        screen.blit(sidewalk, [0,roads])
        screen.blit(sidewalk, [700,roads])

        # Player Drawing
      player_running_speed = 4 - tick_counter // 950 # '4 -' since we have 4 frames to loop within. divison of the tick_counter to make the animation faster as the game goes on

      if player_running_speed != 0: # Debug
          if i_run // player_running_speed >= 4:
            i_run = 0 # set the frame back to 0 if it reached 4 (4th frame = index 3)
            player_running_speed = 4 - tick_counter // 950

      if player_running_speed <= 1:
        player_running_speed = 1

      if not player_sliding: # If player is not sliding loop through the running animation
        screen.blit(runnings[i_run // player_running_speed], [player_x , player_y])
        i_run += 1
      if player_sliding: # If player is sliding loop through the sliding animation
        screen.blit(slidings[i_run // player_running_speed], [player_x , player_y])
        i_run += 1

        # Obstacle Drawing (and player when in front)
      for object in object_list:
        if object != False:
            if object[2] == 2: # If the object is a pie
                screen.blit( pies[i_pie//6] , [object[0] , object[1]]) # Looping through pie frames
                i_pie += 1
                if i_pie >= 24:
                    i_pie = 0
            else: # If object is not a pie (no looping animation)
                screen.blit( object_types[object[2]] , [object[0] , object[1]])
    
            if object[1] <= player_y + 20 and not player_sliding: # If player is in front of an object while running (draw the player in front)
               if i_run // player_running_speed < len(runnings):
                screen.blit(runnings[(i_run-1) // player_running_speed], [player_x , player_y])

            if object[1] <= player_y + 20 and player_sliding:
                if i_run // player_running_speed < len(runnings): # If player is in front of an object while sliding (draw the player in front)
                  screen.blit(slidings[(i_run-1) // player_running_speed], [player_x , player_y])

            if object[1] < - 500: # If an object is way offscreen
                object_list = object_list[1:] # Remove the first item of the list


        # Score and Timer Drawing
      screen.blit(font_score.render("Score: " + str(score), True, WHITE), [110,20])
      screen.blit(font_score.render(str(mins_passed) + " : " + str(secs_passed), True, WHITE), [570,20])


        # Cooldown Drawing
      if timer_cool_down > 1:
          pygame.draw.rect(screen, WHITE, [player_x, player_y + 120, timer_cool_down*1.5, 8])


      pygame.mouse.set_visible(False)
      screen.blit(mouse, [cursor_pos_og[0],cursor_pos_og[1]])

      # --- update the screen with what we've drawn.
      pygame.display.flip()
  
      # --- Limit to certain frames per second
      clock.tick(24)


    # --------  Game Over -----------
    if global_state == "Lose":
          # Cursor Properties
      cursor_pos = pygame.mouse.get_pos()
      if not music_playing:
        music_death.play()
        music_playing = True
      # --- Main event loop
      # User did something
      for event in pygame.event.get():
        # If user clicked close
        if event.type == pygame.QUIT:
          done = True

            # If user hover over Quit button
        if cursor_pos[0] >= 130 and cursor_pos[0] <= 360 and cursor_pos[1] >= 565 and cursor_pos[1] <= 665:
          quit_button = quit_hover
          # If user click Quit button
          if event.type == pygame.MOUSEBUTTONDOWN:
              done = True
            # If user hover over Restart button
        elif cursor_pos[0] >= 430 and cursor_pos[0] <= 660 and cursor_pos[1] >= 565 and cursor_pos[1] <= 665:
          restart_button = restart_hover
          # If user click Restart button
          if event.type == pygame.MOUSEBUTTONDOWN:
            global_speed = 5
            next_road = True
            secs_passed = 0
            mins_passed = 0
            tick_counter = 0
            score = 0
            player_x = 500
            player_y = 50
            player_x_speed = 0
            player_y_speed = 0
            player_running_speed = 3
            player_sliding = False
            timer_action = 0
            timer_cool_down = 40
            timer_object = 0
            object_types = [obstacle_static, obstacle_sliding, pies]
            object_list = []
            road_list = [50]
            i_run = 0
            i_pie = 0
            i_s = 0
            guide_page = False
            guide_scroll = 0
            guide_scroll_speed = 0

            pygame.mixer.Sound.stop(music_death)
            music_playing = False
            global_state = "Game"
        # If user is not hovering over anything
        else:
          quit_button = quit
          restart_button = restart


      # --- Drawing code should go here

        # Death screen drawings
      screen.fill(BLACK)
      screen.blit(menu, [0,0])

      # Draw graphics
      screen.blit(text_gameover, [200,50])
      screen.blit(spilled_pie, [220,70])

      # Draw score and highscore
      screen.blit(font_score.render("Your score: " + str(score), True, WHITE), [250,400])
      screen.blit(font_score.render("Highscore: " + str(highscore), True, WHITE), [260,450])
      if score == highscore:
        screen.blit(font_score.render("New highscore!", True, color_highscore), [230,500])
      
      # Draw GUI (Quit and Restart button)
      screen.blit(quit_button, [130,565])
      screen.blit(restart_button, [430,565])

      pygame.mouse.set_visible(False)
      screen.blit(mouse, [cursor_pos[0],cursor_pos[1]])

      pygame.display.flip()
      clock.tick(24)


# Close the window and quit.
# If you forget this line, the program will 'hang'
# on exit if running from IDLE.
print("L")
pygame.quit()
save_file.close()
