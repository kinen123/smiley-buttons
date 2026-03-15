def on_button_pressed_a():
    music.play(music.string_playable("- - - - - - - - ", 120),
        music.PlaybackMode.UNTIL_DONE)
    CutebotPro.full_speed_ahead()
input.on_button_pressed(Button.A, on_button_pressed_a)
)