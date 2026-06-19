import pygame

class Animation:
    def __init__(self, frames, frame_duration, loop=True):
        self.frames = frames
        self.frame_duration = frame_duration
        self.loop = loop
        
        self.current_frame = 0
        self.timer = 0
        self.finished = False

    
    def update(self, delta):
        if self.finished:
            return
        
        self.timer += delta

        if self.timer >= self.frame_duration:
            self.timer = 0
            self.current_frame += 1

            if self.current_frame >= len(self.frames):
                if self.loop:
                    self.current_frame = 0
                else:
                    self.current_frame = len(self.frames) - 1
                    self.finished = True
    

    def get_frame(self):
        return self.frames[self.current_frame]


    def change_animation(self, animation_name):
        self.current_animation = animation_name
        self.animations[animation_name].reset()


    def reset(self):
        self.current_frame = 0
        self.timer = 0
        self.finished = False