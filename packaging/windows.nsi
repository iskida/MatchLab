; Setup of Iskida MatchLab for Windows: installs for the current user only,
; so it never asks for the administrator password.
;   /S       no questions        /D=folder   another folder (last argument)
;   /TEST    only the files, no shortcuts and no registry (to try the setup)
Unicode true
!include "MUI2.nsh"
!include "FileFunc.nsh"
!define APP "Iskida MatchLab"
!define EXE "iskida_matchlab.exe"
!define UNKEY "Software\Microsoft\Windows\CurrentVersion\Uninstall\IskidaMatchLab"

Name "${APP}"
OutFile "${OUT}"
InstallDir "$LOCALAPPDATA\Programs\Iskida MatchLab"
InstallDirRegKey HKCU "${UNKEY}" "InstallLocation"
RequestExecutionLevel user
SetCompressor /SOLID lzma
VIProductVersion "${VERSION}.0"
VIAddVersionKey "ProductName" "${APP}"
VIAddVersionKey "FileDescription" "${APP} Setup"
VIAddVersionKey "FileVersion" "${VERSION}"
VIAddVersionKey "LegalCopyright" ""

!define MUI_ICON "icon.ico"
!define MUI_UNICON "icon.ico"
!define MUI_ABORTWARNING
!insertmacro MUI_PAGE_WELCOME
!insertmacro MUI_PAGE_DIRECTORY
!insertmacro MUI_PAGE_INSTFILES
!define MUI_FINISHPAGE_RUN "$INSTDIR\${EXE}"
!insertmacro MUI_PAGE_FINISH
!insertmacro MUI_UNPAGE_CONFIRM
!insertmacro MUI_UNPAGE_INSTFILES

; the first is used when Windows speaks none of the others
!insertmacro MUI_LANGUAGE "English"
!insertmacro MUI_LANGUAGE "Italian"
!insertmacro MUI_LANGUAGE "German"
!insertmacro MUI_LANGUAGE "Spanish"
!insertmacro MUI_LANGUAGE "Polish"
!insertmacro MUI_LANGUAGE "French"

LangString RUNNING ${LANG_ENGLISH} "Iskida MatchLab is open: close it and press Retry."
LangString RUNNING ${LANG_ITALIAN} "Iskida MatchLab è aperto: chiudilo e premi Riprova."
LangString RUNNING ${LANG_GERMAN} "Iskida MatchLab ist geöffnet: schließen und Wiederholen drücken."
LangString RUNNING ${LANG_SPANISH} "Iskida MatchLab está abierto: ciérralo y pulsa Reintentar."
LangString RUNNING ${LANG_POLISH} "Iskida MatchLab jest otwarty: zamknij go i naciśnij Ponów próbę."
LangString RUNNING ${LANG_FRENCH} "Iskida MatchLab est ouvert : fermez-le et appuyez sur Réessayer."

Var Test

!macro ReadTest
  StrCpy $Test 0
  ${GetParameters} $1
  ClearErrors
  ${GetOptions} $1 "/TEST" $2
  IfErrors +2
    StrCpy $Test 1
!macroend

Function .onInit
  !insertmacro ReadTest
FunctionEnd

Function un.onInit
  !insertmacro ReadTest
FunctionEnd

; a running program cannot be replaced: ask to close it
!macro CheckClosed
  IfFileExists "$INSTDIR\${EXE}" 0 closed
  again:
    ClearErrors
    FileOpen $0 "$INSTDIR\${EXE}" a
    IfErrors 0 free
    MessageBox MB_RETRYCANCEL|MB_ICONEXCLAMATION "$(RUNNING)" /SD IDCANCEL IDRETRY again
    SetErrorLevel 1
    Quit
  free:
    FileClose $0
  closed:
!macroend

Section
  !insertmacro CheckClosed
  SetOutPath "$INSTDIR"
  File "/oname=${EXE}" "${SRC}"
  WriteUninstaller "$INSTDIR\uninstall.exe"
  StrCmp $Test 1 done
  CreateShortCut "$SMPROGRAMS\${APP}.lnk" "$INSTDIR\${EXE}"
  CreateShortCut "$DESKTOP\${APP}.lnk" "$INSTDIR\${EXE}"
  WriteRegStr HKCU "${UNKEY}" "DisplayName" "${APP}"
  WriteRegStr HKCU "${UNKEY}" "DisplayVersion" "${VERSION}"
  WriteRegStr HKCU "${UNKEY}" "Publisher" "Iskida"
  WriteRegStr HKCU "${UNKEY}" "DisplayIcon" "$INSTDIR\${EXE}"
  WriteRegStr HKCU "${UNKEY}" "InstallLocation" "$INSTDIR"
  WriteRegStr HKCU "${UNKEY}" "UninstallString" '"$INSTDIR\uninstall.exe"'
  WriteRegStr HKCU "${UNKEY}" "QuietUninstallString" '"$INSTDIR\uninstall.exe" /S'
  WriteRegDWORD HKCU "${UNKEY}" "NoModify" 1
  WriteRegDWORD HKCU "${UNKEY}" "NoRepair" 1
  SectionGetSize 0 $0
  WriteRegDWORD HKCU "${UNKEY}" "EstimatedSize" $0
  done:
SectionEnd

; takes away only what the setup put there: matches and settings stay in
; %APPDATA%\IskidaMatchLab
Section "Uninstall"
  !insertmacro CheckClosed
  Delete "$INSTDIR\${EXE}"
  Delete "$INSTDIR\uninstall.exe"
  RMDir "$INSTDIR"
  StrCmp $Test 1 undone
  Delete "$SMPROGRAMS\${APP}.lnk"
  Delete "$DESKTOP\${APP}.lnk"
  DeleteRegKey HKCU "${UNKEY}"
  undone:
SectionEnd
