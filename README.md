<picture><source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="./assets/mobile.jpg"><source media="(prefers-reduced-motion: reduce)" srcset="./assets/cover.jpg"><source media="(max-width: 600px)" srcset="./assets/mobile.webp"><img width="100%" src="./assets/cover.webp" alt="Alexandre Blanchard · DXT Research"></picture>

# Alexandre Blanchard

I build Windows utilities and AI tools at **DXT Research**. The question I keep coming back to is simple. **How do I know a change actually helped?**

I use coding agents to build software, then check their work against logs, tests and real sessions. Two of my projects grew directly out of that habit.

[Featured tools](#featured-tools) · [Applications](#applications) · [Research notes](#research-notes)

## Featured tools

### [DrDXT](https://github.com/ablanchard-dev/drdxt)

A setting that helps on one gaming PC can hurt on another. I built DrDXT to compare performance across matches on the machine you actually play on. It rolls back changes that make things worse, and you can undo any adjustment.

<sub>Windows · C# · .NET · GPL-3.0</sub>

<a href="https://github.com/ablanchard-dev/drdxt"><picture><source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="./assets/drdxt-mobile.jpg"><source media="(prefers-reduced-motion: reduce)" srcset="./assets/drdxt.jpg"><source media="(max-width: 600px)" srcset="./assets/drdxt-mobile.webp"><img width="100%" src="./assets/drdxt.webp" alt="DrDXT"></picture></a>

### [ClaimCheck](https://github.com/ablanchard-dev/claimcheck)

An agent says **170 tests passed**. The log shows **162**. Where did the other eight come from?

ClaimCheck compares the agent’s final message with tool output from the same turn. It can block a contradictory report without rerunning the tests. The eight empty slots below show the discrepancy in this example.

<sub>Python · Claude Code Stop hook</sub>

<a href="https://github.com/ablanchard-dev/claimcheck"><picture><source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="./assets/claimcheck-mobile.jpg"><source media="(prefers-reduced-motion: reduce)" srcset="./assets/claimcheck.jpg"><source media="(max-width: 600px)" srcset="./assets/claimcheck-mobile.webp"><img width="100%" src="./assets/claimcheck.webp" alt="ClaimCheck"></picture></a>

## Applications

Sometimes the hard part is deciding what to show a person. A moderator needs the evidence behind a finding. A video editor needs the moment a player reacted. Someone facing a difficult conversation might need help finding the first sentence.

### [DexCheck](https://github.com/ablanchard-dev/dexcheck)

During a screen share, the player runs DexCheck while a moderator reviews the findings. It reads local Windows traces, writes its own report and makes no network requests.

<sub>Windows · Call of Duty · Supervised review</sub>

<a href="https://github.com/ablanchard-dev/dexcheck"><picture><source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="./assets/dexcheck-mobile.jpg"><source media="(prefers-reduced-motion: reduce)" srcset="./assets/dexcheck.jpg"><source media="(max-width: 600px)" srcset="./assets/dexcheck-mobile.webp"><img width="100%" src="./assets/dexcheck.webp" alt="DexCheck"></picture></a>

### [Warzone AI Montage](https://github.com/ablanchard-dev/warzone-ai-montage)

**Work in progress.** I’m combining kill banners, audio cues and speech transcripts to find highlights in gameplay footage. FFmpeg assembles the selected clips into a montage.

<sub>Python · OpenCV · Whisper · FFmpeg</sub>

<a href="https://github.com/ablanchard-dev/warzone-ai-montage"><picture><source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="./assets/warzone-ai-montage-mobile.jpg"><source media="(prefers-reduced-motion: reduce)" srcset="./assets/warzone-ai-montage.jpg"><source media="(max-width: 600px)" srcset="./assets/warzone-ai-montage-mobile.webp"><img width="100%" src="./assets/warzone-ai-montage.webp" alt="Warzone AI Montage"></picture></a>

### [Lumenia](https://github.com/ablanchard-dev/lumenia)

I built Lumenia for neurodivergent people who want to break down a task, put a recurring thought into words or rehearse a conversation. I kept the interface simple and the language direct.

<sub>FastAPI · SQLite · Conversational AI</sub>

<a href="https://github.com/ablanchard-dev/lumenia"><picture><source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="./assets/lumenia-mobile.jpg"><source media="(prefers-reduced-motion: reduce)" srcset="./assets/lumenia.jpg"><source media="(max-width: 600px)" srcset="./assets/lumenia-mobile.webp"><img width="100%" src="./assets/lumenia.webp" alt="Lumenia"></picture></a>

## Research notes

I also keep a public record of ideas that failed. In **Edge Factory**, I recorded **66 verdicts** and found no robust trading edge. The most useful part of that work was learning which assumptions fell apart when I included costs or tested on unseen data.

<details>
<summary>Explore four quantitative research projects</summary>

### [Edge Factory](https://github.com/ablanchard-dev/edge-factory)

I built a pipeline to generate candidate strategies, account for trading costs and challenge the results with statistical tests. Each block below represents one recorded verdict.

<sub>Strategy evaluation · Backtesting</sub>

<a href="https://github.com/ablanchard-dev/edge-factory"><picture><source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="./assets/edge-factory-mobile.jpg"><source media="(prefers-reduced-motion: reduce)" srcset="./assets/edge-factory.jpg"><source media="(max-width: 600px)" srcset="./assets/edge-factory-mobile.webp"><img width="100%" src="./assets/edge-factory.webp" alt="Edge Factory"></picture></a>

### [Polyoracle](https://github.com/ablanchard-dev/polyoracle)

Can a prediction-market wallet’s track record hold up on new data? Polyoracle checks that question on a separate sample and simulates copying the signals that survive.

<sub>Python · FastAPI · Next.js</sub>

<a href="https://github.com/ablanchard-dev/polyoracle"><picture><source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="./assets/polyoracle-mobile.jpg"><source media="(prefers-reduced-motion: reduce)" srcset="./assets/polyoracle.jpg"><source media="(max-width: 600px)" srcset="./assets/polyoracle-mobile.webp"><img width="100%" src="./assets/polyoracle.webp" alt="Polyoracle"></picture></a>

### [DexterioBOT](https://github.com/ablanchard-dev/dexterio)

I backtested roughly twenty families of strategies. None passed the statistical checks. I kept the experiments so others can examine how each idea failed.

<sub>US index futures · ETFs</sub>

<a href="https://github.com/ablanchard-dev/dexterio"><picture><source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="./assets/dexterio-mobile.jpg"><source media="(prefers-reduced-motion: reduce)" srcset="./assets/dexterio.jpg"><source media="(max-width: 600px)" srcset="./assets/dexterio-mobile.webp"><img width="100%" src="./assets/dexterio.webp" alt="DexterioBOT"></picture></a>

### [HyperDex](https://github.com/ablanchard-dev/hyperdex)

HyperDex separates strategy evaluation from order simulation. The two paths below represent a source account and its simulated copy.

<sub>Hyperliquid · Paper trading</sub>

<a href="https://github.com/ablanchard-dev/hyperdex"><picture><source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="./assets/hyperdex-mobile.jpg"><source media="(prefers-reduced-motion: reduce)" srcset="./assets/hyperdex.jpg"><source media="(max-width: 600px)" srcset="./assets/hyperdex-mobile.webp"><img width="100%" src="./assets/hyperdex.webp" alt="HyperDex"></picture></a>

</details>

<sub>The animations illustrate the projects. They contain no live telemetry, personal records or market feeds.</sub>

<!-- activity --><a href="https://github.com/ablanchard-dev?tab=repositories">All public repositories</a><!-- /activity -->
