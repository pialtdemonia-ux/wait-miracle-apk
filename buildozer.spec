[app]

title = Wait Miracle
package.name = waitmiracle
package.domain = org.test

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json

version = 0.1
requirements = python3,kivy==2.2.1

orientation = portrait
fullscreen = 0

android.permissions = INTERNET
android.api = 33
android.minapi = 21
android.sdk = 33
аndroid.build_tools_versions = 33.0.2
android.ndk = 25b
android.ndk_api = 21
android.sdk_path = /home/runner/android-sdk
android.archs = arm64-v8a,armeabi-v7a
android.allow_backup = True
android.private_storage = True
android.accept_sdk_license = True

p4a.hook = p4a_hooks/patch_libffi.py

[buildozer]

log_level = 2
warn_on_root = 1
