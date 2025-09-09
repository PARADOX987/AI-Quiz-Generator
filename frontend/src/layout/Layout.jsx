import React from 'react'
import { SignedIn, SignedOut, UserButton } from '@clerk/clerk-react'
import { Outlet, Link, Navigate } from 'react-router-dom'

const Layout = () => {
  return (
    <div className='app-layout'>
      <header className='app-header'>
        <div className='header-content'>
          <h1>Code Challenge Generator</h1>
          <nav style={{ display: "flex", gap: "1rem", alignItems: "center" }}>
            <SignedIn>
              <Link to='/'>Generate Challenge</Link>
              <Link to='/history'>History</Link>

              {/* 👇 Clerk provides this by default */}
              <UserButton />
            </SignedIn>
          </nav>
        </div>
      </header>

      <main className='app-main'>
        <SignedOut>
          <Navigate to='/sign-in' />
        </SignedOut>
        <SignedIn>
          <Outlet />
        </SignedIn>
      </main>
    </div>
  )
}

export default Layout
