"use client";
import { useEffect, useState } from "react";
import CoverMessage from "./covermessage";
import CoverBar from "./coverbar";

const COVER_GLOW_COLOR = "#ffffff75";

export default function CoverHome() {
    const [show, setShow] = useState(false);

    useEffect(() => {
        const timer = window.setTimeout(() => setShow(true), 80);
        return () => window.clearTimeout(timer);
    }, []);

    return (
        <section className="relative mx-auto flex min-h-[72vh] w-full max-w-5xl flex-col items-center justify-center overflow-hidden px-6 pb-16 pt-10 sm:px-8">
            <div
                className={`pointer-events-none absolute left-1/2 top-[42%] h-[340px] w-[680px] -translate-x-1/2 -translate-y-1/2 rounded-full blur-3xl transition-opacity duration-1000 ${show ? "opacity-18" : "opacity-0"}`}
                style={{
                    background: `radial-gradient(circle, ${COVER_GLOW_COLOR} 0%, transparent 70%)`,
                }}
                aria-hidden="true"
            />

            <div
                className={`relative z-10 w-full transition-all duration-700 ease-out ${show ? "translate-y-0 opacity-100" : "translate-y-2 opacity-0"}`}
            >
                <CoverMessage />
            </div>

            <div
                className={`relative z-10 w-full transition-all delay-150 duration-700 ease-out ${show ? "translate-y-0 opacity-100" : "translate-y-2 opacity-0"}`}
            >
                <CoverBar />
            </div>
        </section>
    );
}

