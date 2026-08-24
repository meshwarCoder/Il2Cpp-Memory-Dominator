# Magic Tiles 3: Memory Dominator 🎹🤖

An autonomous, memory-injected bot built to beat **Magic Tiles 3** with 100% flawless precision. 

Instead of relying on external macros, screen scraping, or simulated ADB taps, this project dives directly into the active RAM of the game. It completely bypasses UI latency by manipulating the Unity IL2CPP engine from the inside out.

## The Technical Discovery 🔍
Initially, my primary goal was simply to understand the game's underlying logic and find a way to extract the beatmaps and note data directly from memory. 

However, while mapping out the internal memory structures using static analysis, I stumbled upon an unexpected vulnerability deep within the engine's architecture. 

By writing a custom JavaScript payload and injecting it directly into the running process via Frida, I was able to exploit this vulnerability. The result? The execution flow was completely hijacked. The engine forces itself to hit every single tile perfectly and autonomously, feeding a live telemetry stream (speed multipliers, elapsed time, and loop phases) back to my Python controller in real-time.

## A Note on Code Security 🔒
You will notice that this repository does not contain the actual game offsets, memory keys, or specific target names. 

This is intentional. Distributing a ready-to-use cheat tool violates the developers' intellectual property and terms of service. Therefore, all critical pointers (like `FUNC_INIT_STUB` or `PTR_CORE_FLAG`) have been obfuscated. 

This repository serves strictly as an educational Proof of Concept (PoC) to showcase dynamic instrumentation and reverse engineering methodologies, not as a tool to ruin the game for others.

## How the Framework Operates
1. **Static Analysis:** Using **Il2CppDumper** and **dnSpy** to decompile the binaries and map the game's core memory layout.
2. **The Hook:** A Python controller uses **Frida** to sneak the JS payload directly into the active Android memory.
3. **The Exploit:** The payload patches the vulnerability, effectively hijacking the native engine's execution flow.
4. **Live Telemetry:** The payload establishes a real-time IPC bridge, streaming internal game states back to the terminal.

## Tools of the Trade
- **Python 3** (OOP Controller)
- **JavaScript** (Frida Memory Payload)
- **Frida** (Dynamic Instrumentation)
- **dnSpy & Il2CppDumper** (Reverse Engineering)
