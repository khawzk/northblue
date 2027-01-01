# Deck registry: short keys used on the lists page + automatic entries for any new leader.
# New leader -> key = studio name from data/leaders.json (e.g. 'KY Moria'), section id = slug.
import json,os,re
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LJ={k:v for k,v in json.load(open(os.path.join(ROOT,'data','leaders.json'),encoding='utf-8')).items() if not k.startswith('_')}
L2D={'OP09-042':'Buggy','OP17-039':'Rocks','OP15-058':'Enel','OP14-001':'Law','OP13-001':'RG Luffy','ST10-002':'RP Luffy','OP18-021':'Franky','OP18-079':'Spandam','OP12-061':'Rosinante','OP18-022':'G Luffy','OP01-003':'R Luffy','OP18-060':'Gunko','OP10-003':'Sugar','EB05-010':'Robin','OP17-020':'G Shanks','OP05-002':'Betty','OP17-058':'Kaido','OP16-022':'GB Luffy','OP16-079':'Yamato','OP18-041':'MAS','OP13-004':'Sabo','ST30-001':'Ace Luffy','OP18-001':'Karoo','OP13-079':'Imu','ST07-001':'Big Mom',
 'OP05-098':'Y Enel','OP14-041':'Hancock','OP11-022':'Shirahoshi','OP17-099':'Linlin','OP09-081':'Teach'}
DN={'Buggy':('B Buggy','OP09-042'),'Rocks':('B Rocks','OP17-039'),'Enel':('P Enel','OP15-058'),'Law':('R Law','OP14-001'),'RG Luffy':('RG Luffy','OP13-001'),'Gunko':('PK Gunko','OP18-060'),'RP Luffy':('RP Luffy','ST10-002'),'Franky':('GP Franky','OP18-021'),'Big Mom':('Y Big Mom','ST07-001'),'Spandam':('BY Spandam','OP18-079'),'Rosinante':('YP Rosinante','OP12-061'),'G Luffy':('G Luffy','OP18-022'),'Robin':('GY Robin','EB05-010'),'R Luffy':('R Luffy','OP01-003'),
 'G Shanks':('G Shanks','OP17-020'),'Sugar':('RP Sugar','OP10-003'),'Betty':('RY Betty','OP05-002'),'Kaido':('P Kaido','OP17-058'),'GB Luffy':('GB Luffy','OP16-022'),'Yamato':('K Yamato','OP16-079'),'MAS':('B Ms. All Sunday','OP18-041'),'Sabo':('RK Sabo','OP13-004'),'Ace Luffy':('RG Luffy & Ace','ST30-001'),'Karoo':('RU Karoo','OP18-001'),'Imu':('K Imu','OP13-079'),
 'Y Enel':('Y Enel','OP05-098'),'Linlin':('Y Linlin','OP17-099'),'Shirahoshi':('GY Shirahoshi','OP11-022'),'Hancock':('BY Hancock','OP14-041'),'Teach':('K Teach','OP09-081')}
AN={'Buggy':'buggy','Rocks':'rocks','Enel':'enel','Law':'law','RG Luffy':'rgluffy','Gunko':'gunko','RP Luffy':'rpluffy','Franky':'franky','Big Mom':'bigmom','Spandam':'spandam','Rosinante':'rosi','G Luffy':'gluffy','Robin':'robin','R Luffy':'rluffy','G Shanks':'gshanks','Sugar':'sugar','Betty':'betty','Kaido':'kaido','GB Luffy':'gbluffy','Yamato':'yamato','MAS':'mas','Sabo':'sabo','Ace Luffy':'aceluffy','Karoo':'karoo','Imu':'imu',
 'Y Enel':'yenel','Linlin':'linlin','Shirahoshi':'shirahoshi','Hancock':'hancock','Teach':'teach'}
COL={'G Shanks':'G','Sugar':'RP','Betty':'RY','Kaido':'P','GB Luffy':'GB','Yamato':'K','MAS':'B','Sabo':'RK','Ace Luffy':'RG','Karoo':'RB','Imu':'K','Buggy':'B','Rocks':'B','Enel':'P','Law':'R','RG Luffy':'RG','Gunko':'PK','RP Luffy':'RP','Franky':'GP','Big Mom':'Y','Spandam':'YK','Rosinante':'YP','G Luffy':'G','Robin':'GY','R Luffy':'R',
 'Y Enel':'Y','Linlin':'Y','Shirahoshi':'GY','Hancock':'BY','Teach':'K'}
def key(lid):
    """Deck key for a leader card ID; registers new leaders on the fly. None if the leader has no studio name yet."""
    if lid in L2D: return L2D[lid]
    nm=LJ.get(lid)
    if not nm or '(' in nm: return None
    k=nm; L2D[lid]=k; DN[k]=(nm,lid)
    AN[k]=re.sub(r'[^a-z]','',nm.lower())
    COL[k]=''.join({'U':'B'}.get(c,c) for c in nm.split()[0] if c in 'RGBUPYK') or 'K'
    return k
for lid in list(LJ): key(lid)
ID_RE=re.compile(r'\b((?:OP|EB|ST|PRB)\d\d-\d{3}|P-\d{3})\b')
KW=[('Y Enel',r'\bY\s*Enel|Yellow Enel'),('Enel',r'Enel'),('Ace Luffy',r'Ace'),('RG Luffy',r'RG\s*Luffy|R/G Luffy|GU Luffy'),('RP Luffy',r'RP\s*Luffy|R/P Luffy'),('G Luffy',r'\bG\s*Luffy'),
    ('Franky','Frank'),('Buggy','Buggy'),('Rocks','Rocks'),('Spandam','Spa[nm]dam'),('Gunko','Gunko'),('Law',r'\bLaw\b'),('Robin','Robin'),('Teach','Teach'),('Rosinante','Rosinante'),('Sabo','Sabo'),
    ('Linlin','Linlin'),('Sugar','Sugar'),('Hancock','Hancock'),('Imu',r'\bImu\b'),('Shirahoshi','Shirahoshi'),('Kaido','Kaido'),('MAS','All Sunday'),('Karoo','Karoo'),('Shanks','G Shanks'),('Yamato','Yamato')]
def norm(s):
    """Free-text deck name (sheet cell) → deck key, 'Other' if unknown."""
    m=ID_RE.search(s or '')
    if m:
        k=key(m.group(1))
        if k: return k
    for k,pat in KW:
        if re.search(pat,s or '',re.I): return k
    return 'Other'
def pnorm(p): return re.sub(r'[^0-9a-z぀-ヿ一-鿿]','',re.sub(r'[（(].*','',p or '').lower())
