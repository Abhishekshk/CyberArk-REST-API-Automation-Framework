; =============================================================================
; PSM Universal Connector for Oracle SQL Developer
; =============================================================================
; This script automates the login process for Oracle SQL Developer managed via CyberArk PSM.
; It retrieves credentials from the PSM dispatcher, launches the app, and injects the password.

#include "PSMGenericClientWrapper.au3"

; -----------------------------------------------------------------------------
; CONSTANTS & INITIALIZATION
; -----------------------------------------------------------------------------
Global $ConnectionClientPID = 0
Global $TargetUsername
Global $TargetPassword
Global $TargetAddress
Global $TargetDatabase
Global $CLIENT_EXECUTABLE = "C:\Program Files\Oracle\sqldeveloper\sqldeveloper.exe"
Global $WINDOW_TITLE = "Oracle SQL Developer"

; Setup PSM Wrapper
$PSMHandle = PSMGenericClient_GetHandle()

; -----------------------------------------------------------------------------
; MAIN EXECUTION FLOW
; -----------------------------------------------------------------------------
if (PSMGenericClient_GetSessionProperties($PSMHandle) <> $PSM_ERROR_SUCCESS) Then
    ErrorExit("Failed to retrieve session properties.")
EndIf

; Fetch Credentials
PSMGenericClient_GetSessionProperty($PSMHandle, "Username", $TargetUsername)
PSMGenericClient_GetSessionProperty($PSMHandle, "Password", $TargetPassword)
PSMGenericClient_GetSessionProperty($PSMHandle, "Address", $TargetAddress)
PSMGenericClient_GetSessionProperty($PSMHandle, "Database", $TargetDatabase)

; Launch Application
$ConnectionClientPID = Run($CLIENT_EXECUTABLE)
if ($ConnectionClientPID == 0) Then
    ErrorExit("Failed to launch application: " & $CLIENT_EXECUTABLE)
EndIf

; Wait for Login Window
; We use WinWaitActive with a timeout to prevent hanging indefinitely
if WinWaitActive("Oracle SQL Developer", "", 30) == 0 Then
   ErrorExit("Login window did not appear within timeout.")
EndIf

; -----------------------------------------------------------------------------
; CREDENTIAL INJECTION
; -----------------------------------------------------------------------------
LogWrite("Window detected. Starting credential injection...")

; Add connection logic (Ctrl+N or similar to open new connection)
Send("^n")
WinWaitActive("New / Select Database Connection")

; Input Fields
Send($TargetUsername)
Send("{TAB}")
Send($TargetPassword, 1) ; 1 = RAW mode (important for special chars)
Send("{TAB}")
Send($TargetAddress)
Send("{ENTER}")

; -----------------------------------------------------------------------------
; FINALIZE
; -----------------------------------------------------------------------------
PSMGenericClient_Term()
Exit($PSM_ERROR_SUCCESS)

; -----------------------------------------------------------------------------
; HELPER FUNCTIONS
; -----------------------------------------------------------------------------
Func ErrorExit($Message)
    MsgBox(16, "PSM Error", $Message)
    PSMGenericClient_Term()
    Exit($PSM_ERROR_GENERIC)
EndFunc

Func LogWrite($Message)
    ; In production, write to a log file or PSM Trace log
    ConsoleWrite($Message & @CRLF)
EndFunc
