[app]
title = Aurora
package.name = aurora
package.domain = org.aurora.ai
source.dir = .
source.include_exts = py,json,db,txt
version = 2.1
requirements = python3,kivy,pyjnius,requests
orientation = portrait
fullscreen = 0

# API 34 e Android mínimo 6.0.
android.permissions = INTERNET,RECORD_AUDIO
android.api = 34
android.minapi = 23
android.archs = arm64-v8a

# A linha master do python-for-android suporta Python até 3.12.
p4a.branch = master

[buildozer]
log_level = 2
warn_on_root = 1
