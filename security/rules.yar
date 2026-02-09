rule Screen_Sharing_Tools
{
    strings:
        $obs = "obs64.exe"
        $anydesk = "AnyDesk"
        $teamviewer = "TeamViewer"
        $zoom = "zoom.exe"

    condition:
        any of them
}

rule AI_Tools
{
    strings:
        $chatgpt = "chat.openai.com"
        $copilot = "copilot"
        $bard = "gemini"

    condition:
        any of them
}
