# Windows command names typed in a terminal (notepad, regedit, control...)
# open the Slate app that does the job. Last on the PATH, so a real program
# of the same name always wins.
case ":$PATH:" in
    *:/usr/lib/slate/windows/commands:*) ;;
    *) PATH="${PATH:+$PATH:}/usr/lib/slate/windows/commands" ;;
esac
