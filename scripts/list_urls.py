import sys, pathlib, importlib, os, django
BASE = pathlib.Path(__file__).resolve().parent.parent
sys.path.append(str(BASE))
os.environ.setdefault('DJANGO_SETTINGS_MODULE','Home.settings')
django.setup()
mod = importlib.import_module('Home.urls')
print('Home urlpatterns:')
for p in getattr(mod, 'urlpatterns', []):
    print('-', p)

mod2 = importlib.import_module('home_auth.urls')
print('\nhome_auth urlpatterns:')
for p in getattr(mod2, 'urlpatterns', []):
    print('-', p)
