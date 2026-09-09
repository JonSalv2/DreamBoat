from pathlib import Path
from fastapi.templating import Jinja2Templates


# App folder path
top = Path(__file__).resolve().parent.parent

# HTML Template object
template_obj = Jinja2Templates(directory=f"{top}/template")