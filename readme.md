<picture>
  <source media="(prefers-color-scheme: dark)" srcset="/docs/images/TOTEM_logo_dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="/docs/images/TOTEM_logo_bright.svg">
  <img alt="TOTEM logo font" src="/docs/images/TOTEM_logo_bright.svg">
</picture>

# Meu TOTEM

Minha config [ZMK](https://zmk.dev/) (v0.3) para o [TOTEM](https://github.com/GEIGEIGEIST/totem), um teclado split de 38 teclas. Uso com um dongle USB, no Mac e no Linux.

![Layers e combos do meu keymap](/docs/images/keymap.svg)

## Onde fica cada coisa

| Arquivo | O que tem |
|---|---|
| [`config/totem.keymap`](config/totem.keymap) | Layers e mapa das posições das teclas |
| [`config/totem_combos.dtsi`](config/totem_combos.dtsi) | Combos |
| [`config/totem_behaviors.dtsi`](config/totem_behaviors.dtsi) | Home row mods, teclas de layer e macros |
| [`config/totem.conf`](config/totem.conf) | Opções do ZMK |
| [`config/boards/shields/totem`](config/boards/shields/totem) | Hardware: metades e dongle |
| [`build.yaml`](build.yaml) | Firmwares que o GitHub compila |

Mac e Linux usam a mesma layer `BASE`. Para jogar há duas, ligadas pelos polegares: `DOTA` (Esc + Del) e `TIRO` (Esc + Enter), esta para CS e ARC Raiders.

No KDE, a busca precisa do atalho Super+Espaço, e trocar de janela usa o Super+Tab de fábrica.

## Mudar o keymap

1. Uma vez por clone, ative o hook que refaz o diagrama: `git config core.hooksPath .githooks`
2. Edite os arquivos acima. Os códigos das teclas estão na [documentação do ZMK](https://zmk.dev/docs/keymaps/list-of-keycodes).
3. Faça commit e push. O GitHub compila em **Actions**, e o firmware fica no fim da página do build.

Para refazer o diagrama na mão: `python3 scripts/draw_keymap.py`.

## Gravar

Quase sempre basta o dongle, porque é nele que o keymap roda.

1. Aperte reset duas vezes no dongle. Ele aparece como um pendrive.
2. Copie `totem_dongle-seeeduino_xiao_ble-zmk.uf2` para dentro dele.

As metades (`totem_left` e `totem_right`) só precisam ser gravadas de novo quando muda a versão do ZMK ou algum arquivo delas em `config/boards/shields/totem`. O processo é o mesmo.

## Cuidados com o ZMK Studio

- O que é editado no Studio fica salvo no dongle e vale mais que o keymap gravado. Copie as mudanças para este repo.
- "Restore Stock Settings" apaga essas edições e volta ao keymap do firmware.
- Apagar ou reordenar layers muda a numeração delas. Depois de gravar uma mudança dessas, use "Restore Stock Settings".

## Créditos

Baseado no [zmk-config-totem](https://github.com/GEIGEIGEIST/zmk-config-totem) do GEIGEIGEIST.
