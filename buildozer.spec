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

# API 34 e Android mínimo 7.0 (API 24), necessário para símbolos usados pelo Python no NDK.
android.permissions = INTERNET,RECORD_AUDIO
android.api = 34
android.minapi = 24
android.archs = arm64-v8a

# A branch develop contém a correção para o wheel Android do charset-normalizer no Python 3.14.
p4a.branch = develop

[buildozer]
log_level = 2
warn_on_root = 1
