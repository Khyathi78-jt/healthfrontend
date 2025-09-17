import React, {useState, useEffect} from 'react'
import { register, login, fetchRecords } from './api'

export default function App(){
  const [user, setUser] = useState(null)
  const [records, setRecords] = useState([])

  useEffect(()=>{ async function f(){
    try{ const rs = await fetchRecords(); setRecords(rs) }catch(e){}
  } f() }, [])

  async function doRegister(){ await register('alice','password') }
  async function doLogin(){ await login('alice','password'); setUser('alice'); const rs = await fetchRecords(); setRecords(rs) }

  return (
    <div className="container">
      <h1>Health Records System — Demo</h1>
      <div>
        <button onClick={doRegister}>Quick Register (alice)</button>
        <button onClick={doLogin}>Quick Login (alice)</button>
      </div>
      <h2>Records</h2>
      <ul>
        {records?.map(r => <li key={r.id}>{r.title} — {r.filename || r.content}</li>)}
      </ul>
    </div>
  )
}
