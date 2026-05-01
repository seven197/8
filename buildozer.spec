[app]
title = Roguelike Survival
package.name = roguelikesurvival
package.domain = org.game
source.dir = .
source.include_exts = py
requirements = python3,kivy==2.3.0
orientation = landscape
fullscreen = 1

[buildozer]
log_level = 2
warn_on_root = 1

[app:android]
android.api = 33
android.minapi = 21
android.archs = arm64-v8a, armeabi-v7a
android.ndk = 25b
android.sdk = 33
android.build_mode = debug
android.permissions = INTERNET