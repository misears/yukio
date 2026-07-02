[Setup]
AppName=Yukio
AppVersion=1.0.0
DefaultDirName={localappdata}\Yukio
DefaultGroupName=Yukio
OutputBaseFilename=YukioInstaller
Compression=lzma
SolidCompression=yes
PrivilegesRequired=lowest
WizardStyle=modern

[Files]
Source: "C:\Users\misea\OneDrive\Documents\AI Project Folders\yukio\dist\Yukio\Yukio.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\Yukio"; Filename: "{app}\Yukio.exe"
Name: "{commondesktop}\Yukio"; Filename: "{app}\Yukio.exe"; Tasks: desktopicon

[Tasks]
Name: "desktopicon"; Description: "Create a desktop icon"; Flags: unchecked

[Run]
Filename: "{app}\Yukio.exe"; Description: "Launch Yukio"; Flags: nowait postinstall skipifsilent
