import os
import shutil

wallpaperFolder = 'C:/Users/theod/AppData/Local/Packages/Microsoft.BingWallpaper_8wekyb3d8bbwe/LocalState/images/Bing'
picFolder = 'Z:/Users/theod/Pictures/bing'

def copyWallpapers(wdir):
    if not os.path.exists(picFolder):
        os.makedirs(picFolder)
    for entry in os.listdir(wdir):
        if('bing.jpg' in entry):
            try:
                fileLoc = wdir + '/' + entry
                dest = picFolder + '/' + entry
                print(dest)
                shutil.copy2(fileLoc, dest)
            except shutil.SameFileError:
                print('samefile')
            except PermissionError:
                print('permission issue')
            except FileNotFoundError:
                print('filenotfound')
            except Exception as e:
                print('idk exception')

copyWallpapers(wallpaperFolder)

