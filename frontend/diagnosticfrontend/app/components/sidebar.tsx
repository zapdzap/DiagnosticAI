"use client";

import { useState } from "react";

const isLoggedIn = true;

const mockChats = [
	"Brake sensor warning analysis",
	"Battery drain diagnosis",
	"Firmware update compatibility",
	"Intermittent CAN bus error",
	"Post-repair validation checklist",
];

export default function Sidebar() {
	const [isMinimized, setIsMinimized] = useState(false);

	return (
		<aside
			className={`fixed left-0 top-0 z-[70] flex h-screen shrink-0 flex-col border-r border-[#2f2f2f] bg-[#0d0d0d]/96 p-3 backdrop-blur-xl transition-[width] duration-300 ease-in-out ${
				isMinimized ? "w-16" : "w-[280px]"
			}`}
		>
			<div className="mb-3 flex items-center justify-between">
				<p
					className={`overflow-hidden whitespace-nowrap text-sm font-medium text-[#c7c7c7] transition-all duration-200 ${
						isMinimized ? "max-w-0 opacity-0" : "max-w-[120px] opacity-100"
					}`}
				>
					Chats
				</p>
				<button
					type="button"
					className="inline-flex h-9 w-9 items-center justify-center rounded-lg border border-[#454545] bg-[#151515] text-[#bfbfbf] transition hover:bg-[#1b1b1b]"
					onClick={() => setIsMinimized((prev) => !prev)}
					aria-label={isMinimized ? "Expand sidebar" : "Minimize sidebar"}
					title={isMinimized ? "Expand" : "Minimize"}
				>
					<svg
						className={`h-4 w-4 transition-transform duration-300 ${isMinimized ? "rotate-180" : "rotate-0"}`}
						viewBox="0 0 20 20"
						fill="currentColor"
						aria-hidden="true"
					>
						<path d="M13.78 4.22a.75.75 0 0 1 0 1.06L9.06 10l4.72 4.72a.75.75 0 1 1-1.06 1.06l-5.25-5.25a.75.75 0 0 1 0-1.06l5.25-5.25a.75.75 0 0 1 1.06 0Z" />
					</svg>
				</button>
			</div>

			<div className="mb-3 flex items-center gap-2">
				<button
					type="button"
					className={`rounded-xl border border-[#484848]/40 bg-gradient-to-b from-[#1a1a1a] to-[#111111] px-3 py-2 text-sm text-[#cecece] transition hover:bg-[#181818] ${
						isMinimized ? "w-0 overflow-hidden p-0 opacity-0" : "w-full opacity-100"
					}`}
				>
					New Chat
				</button>
			</div>

			{isLoggedIn ? (
				<div
					className={`min-h-0 flex-1 space-y-1 overflow-y-auto pr-1 transition-opacity duration-200 ${
						isMinimized ? "pointer-events-none opacity-0" : "opacity-100"
					}`}
				>
					{mockChats.map((chat) => (
						<button
							key={chat}
							type="button"
							className="w-full rounded-lg border border-transparent px-3 py-2 text-left text-sm text-[#a9a9a9] transition hover:border-[#3d3d3d] hover:bg-[#171717] hover:text-[#d2d2d2]"
						>
							{chat}
						</button>
					))}
				</div>
			) : (
				<div
					className={`rounded-xl border border-[#3c3c3c] bg-[#121212] p-4 text-sm text-[#a7a7a7] transition-opacity duration-200 ${
						isMinimized ? "pointer-events-none opacity-0" : "opacity-100"
					}`}
				>
					<p>Please sign up or log in to save and view chats.</p>
				</div>
			)}

			<div className={`mt-3 ${isMinimized ? "flex justify-center" : ""}`}>
				<button
					type="button"
					className={`inline-flex items-center justify-center rounded-xl border border-[#454545] bg-[#151515] text-[#bfbfbf] transition hover:bg-[#1b1b1b] ${
						isMinimized ? "h-10 w-10" : "h-10 w-full gap-2"
					}`}
					aria-label="Settings"
					title="Settings"
				>
					<svg className="h-5 w-5" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true">
						<path
							fillRule="evenodd"
							d="M7.84 2.48a1.75 1.75 0 0 1 3.32 0l.22.68c.14.43.55.72 1 .72h.71a1.75 1.75 0 0 1 1.57 2.53l-.34.66a1.06 1.06 0 0 0 .23 1.26l.5.5a1.75 1.75 0 0 1 0 2.48l-.5.5a1.06 1.06 0 0 0-.23 1.26l.34.66a1.75 1.75 0 0 1-1.57 2.53h-.71c-.45 0-.86.29-1 .72l-.22.68a1.75 1.75 0 0 1-3.32 0l-.22-.68a1.06 1.06 0 0 0-1-.72H6.9a1.75 1.75 0 0 1-1.57-2.53l.34-.66a1.06 1.06 0 0 0-.23-1.26l-.5-.5a1.75 1.75 0 0 1 0-2.48l.5-.5a1.06 1.06 0 0 0 .23-1.26l-.34-.66A1.75 1.75 0 0 1 6.9 3.88h.71c.45 0 .86-.29 1-.72l.22-.68ZM10 7.25a2.75 2.75 0 1 0 0 5.5 2.75 2.75 0 0 0 0-5.5Z"
							clipRule="evenodd"
						/>
					</svg>
					{isMinimized ? null : <span className="text-sm">Settings</span>}
				</button>
			</div>
		</aside>
	);
}
