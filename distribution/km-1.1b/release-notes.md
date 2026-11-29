Knight Mod is an independent mod for **fheroes2** that gives the Knight faction a choice about how to use its Peasants.

## What does it add?

**Taxpayer.** Keep a Farm in a Knight town or castle and each Peasant stationed there earns **2 gold per day** by default. Peasants in the garrison and in a visiting hero's army both count.

**Peasant Conscription.** Convert the Farm into **Training Grounds** to turn Peasants into Archers, Pikemen and Swordsmen. The trained troops join the town's recruitment pools and are bought at their usual price. While the Training Grounds are active, the town gives up the Farm's Peasant growth bonus and tax income. You can convert them back into a Farm.

| The Peasant's Taxpayer ability | Training Grounds in a Knight town |
| --- | --- |
| ![Peasant information window showing the Taxpayer ability](https://raw.githubusercontent.com/Conglomera1/fheroes2/273a34d43b4db394c9db8087cfdf8b77ab33010d/distribution/screenshots/taxpayer-ability.png) | ![Training Grounds circled in the town of Woodhaven](https://raw.githubusercontent.com/Conglomera1/fheroes2/dfaae84dff81e8dca5c0905cbb275b67ffee9bd8/distribution/screenshots/training-grounds-town.png) |

With several Knight towns, you can keep Farms to fund your kingdom and train troops in towns closer to the front.

## What's new in 1.1b

- **Adjustable daily conscription.** Set a training order in each town's Training Grounds. The window previews the next day's recruits and cost. The order stays active until you change it, and setting it to zero pauses training in that town.
- **Training costs by tier.** Larger daily orders can cost more per Peasant. The pricing rules are configurable, and fixed daily quotas are still available.
- **A Windows launcher.** Adjust taxation, conscription and Training Grounds requirements before starting the game. You can save profiles to switch between balance setups.
- **AI improvements.** Computer players set their own training orders and budgets in adjustable mode and do a better job of keeping Peasants available for training.

| Daily conscription in-game | Knight Mod Launcher |
| --- | --- |
| ![Setting tomorrow’s training order in a Knight town](https://raw.githubusercontent.com/Conglomera1/fheroes2/614e4740cc08053702ea865057f0b83885b68ac5/distribution/km-1.1b/screenshots/daily-conscription.png) | <a href="https://raw.githubusercontent.com/Conglomera1/fheroes2/614e4740cc08053702ea865057f0b83885b68ac5/distribution/km-1.1b/screenshots/knight-mod-launcher.png"><img src="https://raw.githubusercontent.com/Conglomera1/fheroes2/614e4740cc08053702ea865057f0b83885b68ac5/distribution/km-1.1b/screenshots/knight-mod-launcher.png" alt="Knight Mod Launcher showing taxation and conscription settings" width="1920"></a> |

## Experimenting with balance

Finding the right balance is the main purpose of this beta. There are **37 settings** you can tweak through the **Knight Mod Launcher** or directly in **`knight_mod.ini`**. They cover taxation, the optional taxpayer cap per Farm, conversion costs, building requirements, conscription modes, tiered training fees, fixed daily quotas, training success rate and troop composition. If the game is already running, restart it to apply your changes.

The package includes **Readme files and PDF Testing and Balance Guides in English and French**. The guides have a clickable table of contents and a complete INI reference. They explain how the mechanics work and suggest what to look for in a test game when deciding whether it’s worth turning a Farm into Training Grounds. You can open the guide directly from the launcher.

## Windows downloads

The mod is based on **fheroes2 1.1.17**. You need a working fheroes2 installation with the original Heroes II data. Both downloads support Windows x86 and x64.

- **Setup:** Run `fheroes2_KM-1.1b_Windows_Setup.exe` and point it to the folder containing `fheroes2.exe`.
- **Manual ZIP:** Open `fheroes2_KM-1.1b_Windows.zip`, follow `Installation.txt` and choose the inner archive that matches your existing fheroes2 installation.

Launch `KnightModLauncher.exe` to adjust settings and start the mod, or use `fheroes2KM.exe` to launch it directly.

Knight Mod uses the same default save folder as fheroes2. Rename any autosaves and quicksaves you want to keep before playing. Saves created by Knight Mod require a compatible mod build.

This is a beta. Feedback on balance, training costs and AI behavior is welcome.

Designed and directed by Conglomera. Code and analysis developed with ChatGPT assistance. Thanks to the fheroes2 Resurrection team for keeping Heroes II alive.

### SHA-256

| Download | SHA-256 |
| --- | --- |
| `fheroes2_KM-1.1b_Windows.zip` | `1a71abc49bbec276ae60ed19638e3e8dd57e0e59594b3ee5ba2d49e2f3848ec6` |
| `fheroes2_KM-1.1b_Windows_Setup.exe` | `873d64297d5e60c6dbc358e3dcfb3df5947f00ef8ca897762351b6821561db7a` |
