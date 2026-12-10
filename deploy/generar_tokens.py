import json,secrets,os
from pathlib import Path
# No sobrescribe credenciales existentes.
p=Path('tokens.json')
fd=os.open(p,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
with os.fdopen(fd,'w') as f:json.dump({f'SIGMA-{i:02}':secrets.token_hex(32) for i in range(1,11)},f,indent=2)
