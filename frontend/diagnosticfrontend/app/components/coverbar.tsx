"use client";

import { useState } from "react";


export default function CoverBar  () {
    const [query, setQuery] = useState("");

    return (
        <div className="mx-auto w-full max-w-3xl">
            <form
                className="rounded-3xl border border-[#323232] bg-gradient-to-b from-[#151515] to-[#101010] p-2 shadow-[0_0_0_1px_rgba(255,255,255,0.02),0_14px_36px_rgba(0,0,0,0.35)] transition focus-within:border-[#4a4a4a]"
                onSubmit={(event) => event.preventDefault()}
            >
                <div className="flex items-center gap-2">
                    <span className="pl-3 text-[#8a8a8a]" aria-hidden="true">
                        <svg
                            className="h-5 w-5"
                            viewBox="0 0 24 24"
                            fill="none"
                            stroke="currentColor"
                            strokeWidth="1.8"
                        >
                            <circle cx="11" cy="11" r="7" />
                            <path d="m20 20-3.5-3.5" />
                        </svg>
                    </span>

                    <input
                        type="text"
                        value={query}
                        onChange={(event) => setQuery(event.target.value)}
                        placeholder="Ask Dynosis"
                        className="h-12 w-full bg-transparent text-base text-[#d0d0d0] placeholder:text-[#777777] outline-none"
                        aria-label="DiagnosticAI prompt"
                    />

                    <button
                        type="submit"
                        className="mr-1 inline-flex h-10 w-10 items-center justify-center rounded-2xl border border-[#4a4a4a] bg-gradient-to-b from-[#212121] to-[#161616] text-[#d0d0d0] transition hover:border-[#5a5a5a] hover:bg-[#202020]"
                        aria-label="Submit prompt"
                    >
                        <svg
                            className="h-4 w-4"
                            viewBox="0 0 20 20"
                            fill="none"
                            stroke="currentColor"
                            strokeWidth="2"
                        >
                            <path d="m4 10 4 4 8-8" strokeLinecap="round" strokeLinejoin="round" />
                        </svg>
                    </button>
                </div>
            </form>
        </div>
    );
}

