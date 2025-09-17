const API = import.meta.env.VITE_API_URL || 'http://localhost:8000'

export async function register(username, password, role='patient'){
  const res = await fetch(`${API}/register`,{
    method:'POST', headers:{'Content-Type':'application/json'},
    body: JSON.stringify({username,password,role})
  })
  return res.json()
}

export async function login(username,password){
  const form = new URLSearchParams();
  form.set('username', username); form.set('password', password);
  const res = await fetch(`${API}/token`, {method:'POST', body: form})
  const data = await res.json();
  if(data.access_token) localStorage.setItem('token', data.access_token);
  return data
}

export async function fetchRecords(){
  const token = localStorage.getItem('token');
  const res = await fetch(`${API}/records`, {headers:{'Authorization': `Bearer ${token}`}})
  return res.json()
}
