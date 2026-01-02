; JAESOO : VIRAL RESONANCE PRO - Inno Setup Script

[Setup]
AppId={{D8412DD4-718F-4D25-99E0-1634CA02D3DF}
AppName=JAESOO VIRAL RESONANCE PRO
AppVersion=1.0
AppPublisher=Jaesoo Studio
DefaultDirName={autopf}\JAESOO_Resonance
DefaultGroupName=JAESOO_Resonance
AllowNoIcons=yes
OutputDir=installer_output
OutputBaseFilename=JAESOO_PRO_Setup
SetupIconFile=assets\icon.ico
Compression=lzma
SolidCompression=yes
WizardStyle=modern

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"
Name: "korean"; MessagesFile: "compiler:Languages\Korean.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked

[Files]
Source: "dist\JAESOO_Maestro.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "assets\*"; DestDir: "{app}\assets"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "README.md"; DestDir: "{app}"; Flags: ignoreversion
Source: "MANUAL.md"; DestDir: "{app}"; Flags: ignoreversion
Source: ".env"; DestDir: "{app}"; Flags: ignoreversion onlyifdoesntexist

[Icons]
Name: "{group}\JAESOO Maestro"; Filename: "{app}\JAESOO_Maestro.exe"
Name: "{autodesktop}\JAESOO Maestro"; Filename: "{app}\JAESOO_Maestro.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\JAESOO_Maestro.exe"; Description: "{cm:LaunchProgram,JAESOO Maestro}"; Flags: nowait postinstall skipifsilent

[Code]
var
  APIKeyPage: TInputQueryWizardPage;

procedure InitializeWizard;
begin
  // Gemini API 키 입력을 위한 커스텀 페이지 추가
  APIKeyPage := CreateInputQueryPage(wpReady,
    'Gemini API Key 설정', 'Google Gemini API 키를 입력해주세요.',
    '키를 입력하면 설정 파일(.env)에 자동으로 저장됩니다. (공백으로 두면 나중에 앱에서 설정 가능)');
  APIKeyPage.Add('API Key:', False);
end;

procedure CurStepChanged(CurStep: TSetupStep);
var
  APIKey: String;
  EnvPath: String;
begin
  if CurStep = ssPostInstall then
  begin
    APIKey := APIKeyPage.Values[0];
    if APIKey <> '' then
    begin
      EnvPath := ExpandConstant('{app}\.env');
      SaveStringToFile(EnvPath, 'GEMINI_API_KEY=' + APIKey + #13#10, False);
    end;
  end;
end;
