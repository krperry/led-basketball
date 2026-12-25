; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.1.0"
#endif

[Setup]
AppId={{D4E7574D-63CE-5F61-9330-F2C997D112DB}
AppName=LED Basketball
AppVersion={#AppVersion}
AppVerName=LED Basketball {#AppVersion}
DefaultDirName={autopf}\LED Basketball
DefaultGroupName=LED Basketball
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDBasketballSetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDBasketball.exe
SetupIconFile=assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the &desktop"

[InstallDelete]
; Clear the old version's libraries when upgrading.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\LEDBasketball\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED Basketball"; Filename: "{app}\LEDBasketball.exe"
Name: "{autodesktop}\LED Basketball"; Filename: "{app}\LEDBasketball.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDBasketball.exe"; Description: "&Play LED Basketball now"; Flags: nowait postinstall skipifsilent
