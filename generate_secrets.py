import json

with open('service_account.json') as f:
    sa = json.load(f)

pk = sa['private_key']
pk = pk.replace('\\n', '\n')
sa['private_key'] = pk

out = ['[gcp_service_account]']
for k, v in sa.items():
    if k == 'private_key':
        out.append('private_key = """\n' + v + '"""')
    else:
        out.append(k + ' = "' + str(v) + '"')

with open('secrets_output.toml', 'w') as f:
    f.write('\n'.join(out))

print("Selesai")