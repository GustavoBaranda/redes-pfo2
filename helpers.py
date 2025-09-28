from flask import request
import unicodedata
from werkzeug.security import generate_password_hash, check_password_hash
import hashlib

def _normalize_key(k: str) -> str:
    if not isinstance(k, str):
        return k
    nk = unicodedata.normalize('NFKD', k)
    nk = ''.join([c for c in nk if not unicodedata.combining(c)])
    return nk.lower()

def get_request_data():
    data = {}
    try:
        json_data = request.get_json(silent=True)
        if isinstance(json_data, dict):
            data.update(json_data)
        else:
            try:
                raw = request.get_data(as_text=True)
                if raw:
                    import json as _json
                    parsed = _json.loads(raw)
                    if isinstance(parsed, dict):
                        data.update(parsed)
            except Exception:
                pass
    except Exception:
        pass

    if not data and request.form:
        data.update(request.form.to_dict())

    return data

def get_value_from_data(data: dict, *keys):
    if not data:
        return None
    norm_map = {}
    for k, v in data.items():
        norm_map[_normalize_key(k)] = v

    for key in keys:
        nk = _normalize_key(key)
        if nk in norm_map:
            return norm_map[nk]
    return None

def extract_credentials(data: dict):

    usuario = get_value_from_data(data, 'usuario', 'user')
    contraseña = get_value_from_data(data, 'contraseña', 'contrasena', 'password', 'pass')

    if isinstance(usuario, str):
        usuario = unicodedata.normalize('NFKC', usuario).strip()

    if isinstance(contraseña, str):
        contraseña = contraseña.strip()

    return usuario, contraseña

def hash_password(password: str) -> str:
    return generate_password_hash(password)

def verify_password(stored_password, provided_password):
    try:
        if check_password_hash(stored_password, provided_password):
            return True
    except Exception:
        pass

    try:
        sha256 = hashlib.sha256(provided_password.encode()).hexdigest()
        if sha256 == stored_password:
            return True
    except Exception:
        pass

    return False
