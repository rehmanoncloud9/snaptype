; Inno Setup script — compile with ISCC.exe after `python build.py`
#define AppName "SnapType"
#define AppVersion "1.5.1"

[Setup]
AppId={{B4C1D2E0-5A7F-4E5B-9C10-5A3D7E21F001}
AppName={#AppName}
AppVersion={#AppVersion}
AppPublisher=Abdul Rehman
DefaultDirName={autopf}\{#AppName}
DefaultGroupName={#AppName}
PrivilegesRequired=lowest
AppMutex=Local\SnapType
CloseApplications=yes
RestartApplications=no
OutputDir=..\dist
OutputBaseFilename=SnapType-Setup-{#AppVersion}
Compression=lzma2
SolidCompression=yes
UninstallDisplayIcon={app}\SnapType.exe
WizardStyle=modern
SetupIconFile=..\build_assets\snaptype.ico
WizardImageFile=..\build_assets\wizard.bmp,..\build_assets\wizard@2x.bmp
WizardSmallImageFile=..\build_assets\wizard_small.bmp,..\build_assets\wizard_small@2x.bmp
LicenseFile=..\LICENSE
DisableProgramGroupPage=yes
ShowLanguageDialog=no

[Messages]
WelcomeLabel2=SnapType turns short abbreviations like "omw" into full phrases, in any app. It runs fully on your PC: no account, no cloud.%n%nClick Next to continue.
FinishedHeadingLabel=SnapType is installed
FinishedLabel=Launch SnapType and look for the bolt icon in your system tray. Type "omw" and a space in any app to try it.

[Files]
Source: "..\dist\SnapType.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\{#AppName}"; Filename: "{app}\SnapType.exe"
Name: "{autodesktop}\{#AppName}"; Filename: "{app}\SnapType.exe"; Tasks: desktopicon

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; Flags: unchecked

[Run]
Filename: "{app}\SnapType.exe"; Description: "Launch SnapType"; Flags: nowait postinstall skipifsilent
