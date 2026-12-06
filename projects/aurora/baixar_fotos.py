from pathlib import Path
from urllib.request import urlretrieve
root=Path(__file__).resolve().parent
folder=root/'assets/images'
folder.mkdir(parents=True,exist_ok=True)
photos=[('capuccino', 'https://images.unsplash.com/photo-1572442388796-11668a67e53d?w=700&q=85'), ('croissant', 'https://images.unsplash.com/photo-1555507036-ab1f4038808a?w=700&q=85'), ('bolo', 'https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=700&q=85'), ('cafeteria', 'https://images.unsplash.com/photo-1501339847302-ac426a4a7cbb?w=1000&q=85'), ('banner', 'https://images.unsplash.com/photo-1509042239860-f550ce710b93?w=1800&q=85')]
for name,url in photos:
    urlretrieve(url,folder/(name+'.jpg'))
for filename in ('index.html','style.css'):
    p=root/filename
    text=p.read_text(encoding='utf-8')
    for name,url in photos:
        text=text.replace(url.replace('&','&amp;'),'assets/images/'+name+'.jpg').replace(url,'assets/images/'+name+'.jpg')
    p.write_text(text,encoding='utf-8')
print('Fotos locais configuradas.')
