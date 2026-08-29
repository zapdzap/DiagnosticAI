"use client";

// COMPONENT FOR RIGHT SIDE OF NAVBAR,
// Not logged in -> show login button
// Logged in -> show user profile picture and dropdown menu
import { useState } from "react";

const isLoggedIn = true;

const user = {
    name: "Demitri Clark",
    role: "Lead Developer",
    initials: "DC",
};

const menuItems = ["Profile", "Settings", "Sign out"];

export default function TopbarUser() {
    const [isMenuOpen, setIsMenuOpen] = useState(false);

    if (!isLoggedIn) {
        return (
            <div className="flex items-center gap-2">
                <button
                    type="button"
                    className="rounded-full border border-[#484848]/40 bg-gradient-to-b from-[#1a1a1a] to-[#111111] px-10 py-2 text-sm text-[#c8c8c8] transition hover:bg-[#181818]"
                >
                    Log in
                </button>
                <button
                    type="button"
                    className="rounded-full border border-[#5d5d5d]/45 bg-gradient-to-r from-[#2a2a2a] to-[#1a1a1a] px-10 py-2 text-sm font-medium text-[#d4d4d4] transition hover:brightness-110"
                >
                    Sign up
                </button>
            </div>
        );
    }

    return (
        <div className="relative">
            <button
                type="button"
                className="flex items-center gap-2 rounded-full border border-[#4c4c4c]/35 bg-gradient-to-b from-[#191919] to-[#111111] px-2 py-1.5 text-[#c7c7c7] transition hover:bg-[#1b1b1b]"
                aria-expanded={isMenuOpen}
                aria-haspopup="menu"
                onClick={() => setIsMenuOpen((open) => !open)}
            >
                <span className="inline-flex h-8 w-8 items-center justify-center rounded-full border border-[#4f4f4f]/45 bg-gradient-to-b from-[#242424] to-[#171717] text-xs font-semibold text-[#d0d0d0]">
                    {user.initials}
                </span>
                <span className="hidden text-sm text-[#c3c3c3] sm:inline">{user.name}</span>
                <svg
                    className={`h-4 w-4 text-[#8f8f8f] transition ${isMenuOpen ? "rotate-180" : "rotate-0"}`}
                    viewBox="0 0 20 20"
                    fill="currentColor"
                    aria-hidden="true"
                >
                    <path
                        fillRule="evenodd"
                        d="M5.23 7.21a.75.75 0 0 1 1.06.02L10 11.17l3.71-3.94a.75.75 0 1 1 1.08 1.04l-4.25 4.5a.75.75 0 0 1-1.08 0l-4.25-4.5a.75.75 0 0 1 .02-1.06Z"
                        clipRule="evenodd"
                    />
                </svg>
            </button>

            {isMenuOpen ? (
                <div className="absolute right-0 mt-2 w-52 rounded-xl border border-[#484848]/35 bg-[#101010]/96 p-1.5 shadow-xl backdrop-blur">
                    <div className="border-b border-[#484848]/35 px-3 py-2">
                        <p className="text-sm font-medium text-[#c3c3c3]">{user.name}</p>
                        <p className="text-xs text-[#8f8f8f]">{user.role}</p>
                    </div>
                    <div className="pt-1">
                        {menuItems.map((item) => (
                            <button
                                key={item}
                                type="button"
                                className="block w-full rounded-lg px-3 py-2 text-left text-sm text-[#b3b3b3] transition hover:bg-[#2a2a2a]"
                                onClick={() => setIsMenuOpen(false)}
                            >
                                {item}
                            </button>
                        ))}
                    </div>
                </div>
            ) : null}
        </div>
    );
}

