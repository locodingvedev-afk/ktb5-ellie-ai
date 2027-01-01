from prompt_toolkit import prompt
from prompt_toolkit.completion import WordCompleter
from pygments.lexers.sql import SqlLexer
from prompt_toolkit.lexers import PygmentsLexer
from prompt_toolkit import PromptSession
from rich.console import Console
from rich.padding import Padding

completer = WordCompleter(["select", "update", "delete", "insert", "from"])

def start_cli(host:str, port:int) -> None :
    console = Console()
    console.print(Padding(f"Connected to EL_DB ({host}:{port}. Type 'help' or 'exit')", (1,2)))

    session = PromptSession(
       lexer=PygmentsLexer(SqlLexer), completer=completer)

    while True:
       try:
           text = session.prompt('el_db> ')
       except KeyboardInterrupt:
           break
       except EOFError:
           break
       else:
            if text.strip().lower() in ('exit', 'quit'):
                break
            if text.strip().lower() == 'help':
                console.print(Padding(f"본 기능은 아직 준비중입니다. 종료를 원하실 경우 exit 를 기입해 주세요.", (1,2)))
                continue
            # print('entered:', text)
    
    console.print(Padding("Starting shutdown...", (1,0,0,0)))
    console.print("EL_DB shutdown completed...")
    console.print("GoodBye!")