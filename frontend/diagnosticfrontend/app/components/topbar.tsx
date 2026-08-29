"use client";

// GLOBAL NAVBAR COMPONENT
import { useState } from "react";
import TopbarUser from "./topbaruser";

export default function Topbar() {
    const [isMobileOpen, setIsMobileOpen] = useState(false);

    return (
        <header className="sticky top-0 z-40 mt-4 backdrop-blur-xl">
            <div className="flex w-full items-center justify-between px-3 py-3 sm:px-15">
                <div className="flex items-center gap-2.5">
                    <button
                        type="button"
                        className="inline-flex h-10 w-10 items-center justify-center rounded-xl border border-[#4a4a4a]/35 text-[#b8b8b8] transition hover:bg-[#ffffff]/6 lg:hidden"
                        aria-label="Toggle navigation"
                        aria-expanded={isMobileOpen}
                        onClick={() => setIsMobileOpen((open) => !open)}
                    >
                        <span className="flex flex-col gap-1.5">
                            <span className="h-0.5 w-4 rounded bg-current" />
                            <span className="h-0.5 w-4 rounded bg-current" />
                            <span className="h-0.5 w-4 rounded bg-current" />
                        </span>
                    </button>

                    <a href="#" className="flex items-center gap-3">
                        <span className="inline-flex h-9 w-9 items-center justify-center rounded-xl border border-[#454545]/40 bg-gradient-to-b from-[#1f1f1f] to-[#141414] text-xs font-semibold text-[#d2d2d2]">
                            X
                        </span>

                    </a>
                </div>


                <TopbarUser />
            </div>

            {isMobileOpen ? (
                <div className="border-t border-[#3e3e3e]/30 px-3 py-3 sm:px-4 lg:hidden">
                </div>
            ) : null}
        </header>
    );
}