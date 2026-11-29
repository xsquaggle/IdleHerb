/**
 * The heads-up display. It never sits on the tower:
 *
 *  - on an upright phone (a "tall" view) a solid board across the top holds the player's level,
 *    the Coins and the Gems, with the quest and the Combo meter in strips under it;
 *  - on a wide view the same things stand in two columns beside the tower, Coins and the quest on
 *    the left, Combo and the Growth Spurt on the right, so the whole height goes to the floors.
 *
 * The bar of panels runs along the bottom on both. `band()` tells the tower which part of the
 * screen is its own.
 */
import { Container, Graphics, Rectangle, Sprite, type FederatedPointerEvent } from 'pixi.js';
import { comboMult, formatNum, Num, xpToNext } from '@sprout/core';
import { C } from '../engine/palette';
import { PixelText } from '../engine/font';
import { Bar, Button, F, box, chip, paper, plank, pop } from '../engine/ui';
import { tex } from '../engine/assets';
import { clock } from '../engine/tween';
import { session, BUY_MODES } from '../app/session';
import { content, txt, ui } from '../app/content';
import { sfx } from '../engine/audio';

/** The bottom bar's height. Its buttons are 36 tall, a fingertip with their touch padding. */
export const BOTTOM_H = 46;
const BTN_H = 36;
/** The top board of a tall view. */
const TOP_H = 40;
/** The Combo strip of a tall view. */
const COMBO_H = 34;
/** A wide view's columns stand this far from the tower and from the screen's top. */
const GAP = 6;

const stop = (e: FederatedPointerEvent) => e.stopPropagation();
const up8 = (n: number) => Math.ceil(n / 8) * 8;

export class Hud extends Container {
  /** Swallows presses on the solid parts of the HUD, so they are not taps on the tower behind. */
  private readonly block = new Container();
  private readonly topBg = new Graphics();
  private readonly coinChip = new Graphics();
  private readonly coinIcon = new Sprite(tex('ui/coin_16.png'));
  private readonly coins: PixelText;
  private readonly rate: PixelText;
  private readonly lvChip = new Graphics();
  private readonly lvText: PixelText;
  private readonly xpBar = new Bar(34, 5, C['lavender-4'], C['lavender-5']);
  private readonly gemChip = new Graphics();
  private readonly gemIcon = new Sprite(tex('ui/gem_16.png'));
  private readonly gems: PixelText;
  private readonly quest = new Container();
  private readonly questBg = new Graphics();
  private readonly questGlow = new Graphics();
  private readonly questIcon = new Sprite(tex('icons/ui/quest_scroll_16.png'));
  private readonly questLabel: PixelText;
  private readonly questText: PixelText;
  private readonly combo = new Container();
  private readonly comboBg = new Graphics();
  private readonly comboIcon = new Sprite(tex('icons/ui/triple_chevrons_16.png'));
  private readonly comboLabel: PixelText;
  private comboBar = new Bar(80, 10, C['gold-3'], C['gold-4']);
  private readonly comboTicks = new Graphics();
  private readonly comboText: PixelText;
  readonly spurt: Button;
  private spurtBar = new Bar(30, 5, C['sky-3'], C['sky-4']);
  private readonly bottom = new Container();
  private readonly bottomBg = new Graphics();
  readonly buyMode: Button;
  readonly chests: Button;
  readonly cards: Button;
  readonly replant: Button;
  readonly settings: Button;
  private readonly chestBadge = new Container();
  private readonly chestBadgeText: PixelText;
  private w = 0;
  private h = 0;
  private tall = true;
  /** The bottom edge of the top HUD on a tall view. */
  private topH = TOP_H;
  /** Where the columns' content ends on a wide view. */
  private rightEnd = GAP;
  private leftEnd = GAP;
  private shownCoins = Num.ZERO;
  private questId = '';
  private questH = 0;
  private wasUnlocked: Record<string, boolean> = {};
  private drawn: Record<string, string> = {};
  private badgeCount = -1;

  constructor() {
    super();
    this.block.eventMode = 'static';
    this.block.on('pointerdown', stop);
    this.coins = new PixelText(F.big, '0', { color: C.white });
    this.rate = new PixelText(F.mid, '', { color: C['leaf-5'] });
    this.lvText = new PixelText(F.body, '', { align: 'center', color: C['gold-4'] });
    this.gems = new PixelText(F.body, '0', { color: C.white });
    this.addChild(this.block, this.topBg, this.coinChip, this.coinIcon, this.coins, this.rate, this.lvChip, this.lvText, this.xpBar, this.gemChip, this.gemIcon, this.gems);
    this.coinIcon.anchor.set(0.5);

    // Story quest.
    this.questLabel = new PixelText(F.mid, ui('quest'), { color: C['wood-3'] });
    this.questText = new PixelText(F.body, '', { color: C['ink-1'], maxWidth: 160, leading: -4 });
    this.questIcon.anchor.set(0.5);
    this.questGlow.eventMode = 'none';
    this.quest.addChild(this.questBg, this.questIcon, this.questLabel, this.questText, this.questGlow);
    this.quest.visible = false;
    this.addChild(this.quest);

    // Combo meter.
    this.comboLabel = new PixelText(F.mid, ui('combo'), { color: C['gold-4'] });
    this.comboText = new PixelText(F.big, 'x1.0', { color: C['gold-4'], align: 'right' });
    this.combo.addChild(this.comboBg, this.comboIcon, this.comboLabel, this.comboBar, this.comboTicks, this.comboText);
    this.combo.visible = false;
    this.addChild(this.combo);

    // Growth Spurt.
    this.spurt = new Button({ w: 60, h: 28, look: 'sky', label: ui('spurt'), icon: tex('icons/ui/lightning_24.png'), shine: true, announce: true });
    this.spurt.onTap = () => {
      if (session.game.dispatch({ type: 'startSpurt' })) sfx.spurt();
    };
    this.spurt.addChild(this.spurtBar);
    this.spurt.visible = false;
    this.addChild(this.spurt);

    // Bottom bar.
    this.bottomBg.eventMode = 'static';
    this.bottomBg.on('pointerdown', stop);
    this.buyMode = new Button({ w: 56, h: BTN_H, look: 'wood', label: 'x1', font: F.body });
    this.buyMode.onTap = () => {
      session.settings.buyMode = (session.settings.buyMode + 1) % BUY_MODES.length;
      session.saveSettings();
      this.buyMode.setText(BUY_MODES[session.settings.buyMode]!);
      this.buyMode.bump(0.2);
    };
    this.chests = new Button({ w: 64, h: BTN_H, look: 'wood', label: ui('chests'), icon: tex('ui/chest_16.png') });
    this.chests.onTap = () => session.hooks.openPanel('chests');
    this.cards = new Button({ w: 64, h: BTN_H, look: 'wood', label: ui('cards'), icon: tex('icons/ui/card_stack_16.png') });
    this.cards.onTap = () => session.hooks.openPanel('cards');
    this.replant = new Button({ w: 64, h: BTN_H, look: 'lavender', label: ui('replant'), icon: tex('ui/compost_16.png') });
    this.replant.onTap = () => session.hooks.openPanel('replant');
    this.settings = new Button({ w: BTN_H, h: BTN_H, look: 'wood', icon: tex('icons/ui/settings_gear_16.png') });
    this.settings.onTap = () => session.hooks.openPanel('settings');
    this.chestBadgeText = new PixelText(F.mid, '', { align: 'center', color: C.white });
    this.bottom.addChild(this.bottomBg, this.buyMode, this.chests, this.cards, this.replant, this.settings);
    this.chests.addChild(this.chestBadge);
    this.addChild(this.bottom);
    this.buyMode.setText(BUY_MODES[session.settings.buyMode] ?? 'x1');
    this.wasUnlocked = { ...Object.fromEntries(Object.keys(session.game.state.unlocked).map((k) => [k, true])) };
  }

  /** Draws `g` again only when its signature changes: chips are not redrawn every frame. */
  private redrawIf(key: string, sig: string, draw: () => void): void {
    if (this.drawn[key] === sig) return;
    this.drawn[key] = sig;
    draw();
  }

  layout(w: number, h: number, tall: boolean): void {
    this.w = w;
    this.h = h;
    this.tall = tall;
    this.drawn = {};
    this.questId = ''; // re-wrap the quest for the new width
    this.bottomBg.clear();
    plank(this.bottomBg, 0, h - BOTTOM_H, w, BOTTOM_H);
    this.bottomBg.rect(0, h - BOTTOM_H, w, 1).fill(C['ink-1']);
    this.bottomBg.rect(0, h - BOTTOM_H + 1, w, 1).fill(C['wood-5']);
    this.bottomBg.hitArea = new Rectangle(0, h - BOTTOM_H, w, BOTTOM_H);
    this.relayoutBottom();
    this.update(0);
  }

  private relayoutBottom(): void {
    const w = this.w;
    const h = this.h;
    const unlocked = session.game.state.unlocked;
    const items: Button[] = [this.buyMode];
    this.chests.visible = unlocked['feature.managers'] !== undefined || Object.values(session.game.state.chests).some((n) => n > 0);
    this.cards.visible = unlocked['feature.managers'] !== undefined;
    this.replant.visible = unlocked['feature.replant'] !== undefined || session.game.state.worlds[0]!.replantsEver > 0;
    if (this.chests.visible) items.push(this.chests);
    if (this.cards.visible) items.push(this.cards);
    if (this.replant.visible) items.push(this.replant);
    items.push(this.settings);
    const maxW = Math.min(w, 520);
    const gap = 4;
    const fixed = BTN_H + 56;
    const flex = items.length - 2;
    const each = flex > 0 ? Math.min(96, Math.floor((maxW - 12 - fixed - gap * (items.length - 1)) / flex)) : 0;
    let x = Math.floor((w - (fixed + each * flex + gap * (items.length - 1))) / 2);
    for (const b of items) {
      const bw = b === this.settings ? BTN_H : b === this.buyMode ? 56 : each;
      b.resize(bw, BTN_H);
      // Neighbours share the gap between them, so no button steals its neighbour's edge.
      b.setPad([5, gap / 2, 5, gap / 2]);
      b.position.set(x, h - BOTTOM_H + 6);
      x += bw + gap;
    }
    // A narrow button drops its word and keeps its icon.
    for (const b of [this.chests, this.cards, this.replant]) {
      const want = b === this.chests ? ui('chests') : b === this.cards ? ui('cards') : ui('replant');
      const fits = F.body.measure(want) + 28 <= b.w;
      b.setText(fits ? want : '');
    }
    this.badgeCount = -1;
  }

  /** The part of the screen the tower is seen through: under the top HUD, above the bottom bar. */
  band(): { top: number; bottom: number } {
    return { top: this.tall ? this.topH : 0, bottom: this.h - BOTTOM_H };
  }

  /** Where banners hang: over the quest strip on a tall view, down the right column on a wide one. */
  toastSpot(): { x: number; y: number; maxW: number } {
    if (this.tall) return { x: Math.floor(this.w / 2), y: TOP_H + 2, maxW: this.w - 24 };
    const c = this.columns();
    return { x: c.rx + Math.floor(c.inner / 2), y: this.rightEnd + 2, maxW: c.inner };
  }

  /** Where Pip stands: bottom left, his bubble beside him on a tall view and above him in the column on a wide one. */
  pipSpot(): { x: number; bottom: number; room: number; above: boolean; top: number } {
    if (this.tall) return { x: 4, bottom: this.h - BOTTOM_H, room: this.w - 62, above: false, top: this.topH };
    const c = this.columns();
    return { x: c.lx, bottom: this.h - BOTTOM_H, room: c.inner, above: true, top: this.leftEnd };
  }

  /** The two columns of a wide view, both hugging the tower. */
  private columns(): { lx: number; rx: number; inner: number } {
    const col = Math.floor((this.w - 360) / 2);
    const inner = Math.max(104, Math.min(200, col - GAP * 2));
    return { lx: col - GAP - inner, rx: col + 360 + GAP, inner };
  }

  coinTarget(): { x: number; y: number } {
    return { x: this.coinIcon.x, y: this.coinIcon.y };
  }

  coinLanded(): void {
    pop(this.coinIcon, 0.35, 0.12);
  }

  update(_dt: number): void {
    if (this.w === 0) return;
    const g = session.game;
    const s = g.state;
    const ws = s.worlds[0]!;

    // Coins roll toward the real value so big gains count up.
    const real = ws.coins;
    if (real.lt(this.shownCoins) || this.shownCoins.lte(0)) this.shownCoins = real;
    else this.shownCoins = this.shownCoins.add(real.sub(this.shownCoins).mul(0.25));
    if (real.sub(this.shownCoins).lt(real.mul(0.001).max(1))) this.shownCoins = real;
    this.coins.text = formatNum(this.shownCoins);
    const ips = g.worldIps(0);
    this.rate.text = ips.gt(0) ? `+${formatNum(ips)}${ui('per_sec')}` : '';
    this.rate.visible = ips.gt(0);
    this.lvText.text = `${ui('level')} ${s.level}`;
    this.xpBar.value = s.xp / Math.max(1, xpToNext(s.level, g.t));
    this.gems.text = formatNum(s.gems);

    // The quest's words; its place depends on the view.
    const step = content.story[s.storyIndex];
    const qid = step?.id ?? '';
    const questChanged = qid !== this.questId;
    if (questChanged) {
      const first = this.questId === '';
      this.questId = qid;
      const c = this.columns();
      this.questText.setMaxWidth(this.tall ? this.w - 36 : c.inner - 14);
      this.questText.text = step ? txt('story', qid) : '';
      this.quest.visible = !!step;
      this.drawn.quest = '';
      if (step && !first) {
        // A new quest: the scroll hops and the note flashes gold for a moment.
        pop(this.questIcon, 0.5, 0.25);
        this.questGlow.alpha = 0.9;
        void clock.tween(this.questGlow, { alpha: 0 }, 0.6);
      } else this.questGlow.alpha = 0;
    }

    const tapBonus = s.unlocked['feature.tap_bonus'] !== undefined;
    const spurtOn = s.unlocked['feature.spurt'] !== undefined;
    this.combo.visible = tapBonus;
    this.spurt.visible = spurtOn;
    if (tapBonus) {
      const cap = g.derived.worlds[0]!.comboCap;
      this.comboBar.value = s.combo / Math.max(1, cap);
      this.comboText.text = `x${comboMult(s.combo, g.t).toFixed(1)}`;
    }
    if (this.tall) this.placeTall(tapBonus, spurtOn);
    else this.placeWide(tapBonus, spurtOn);

    if (spurtOn) {
      const active = g.spurtActive(0);
      const need = g.derived.worlds[0]!.spurtTaps;
      this.spurtBar.value = active ? active.remaining / g.derived.worlds[0]!.spurtDuration : s.spurtMeter / Math.max(1, need);
      this.spurt.enabled = g.spurtReady() || !!active;
      this.spurt.look = active ? 'gold' : 'sky';
      if (g.spurtReady()) this.spurt.y += Math.round(Math.sin(clock.time * 8));
    }

    // Chest count badge.
    const chestCount = this.chests.visible ? Object.values(s.chests).reduce((a, b) => a + b, 0) : 0;
    if (chestCount !== this.badgeCount) {
      this.badgeCount = chestCount;
      for (const c of this.chestBadge.removeChildren()) if (c !== this.chestBadgeText) c.destroy();
      if (chestCount > 0) {
        const gg = new Graphics();
        const label = String(chestCount);
        const bw = Math.max(13, F.mid.measure(label) + 6);
        box(gg, 0, 0, bw, 13, C['ink-1'], 1);
        gg.rect(1, 1, bw - 2, 11).fill(C['red-3']);
        this.chestBadge.addChild(gg);
        this.chestBadgeText.text = label;
        this.chestBadgeText.position.set(Math.floor(bw / 2), 3 - F.mid.capTop);
        this.chestBadge.addChild(this.chestBadgeText);
        this.chestBadge.position.set(this.chests.w - bw + 3, -5);
      }
    }

    // Newly unlocked buttons pop in.
    let changed = false;
    for (const k of Object.keys(s.unlocked)) {
      if (!this.wasUnlocked[k]) {
        this.wasUnlocked[k] = true;
        changed = true;
      }
    }
    if (changed) this.relayoutBottom();
  }

  /** Puts a line of text so its capital letters start at `y`. */
  private cap(t: PixelText, x: number, y: number): void {
    t.position.set(x, y - t.font.capTop);
  }

  // The upright phone: one board across the top, the quest and Combo in strips under it.
  private placeTall(tapBonus: boolean, spurtOn: boolean): void {
    const w = this.w;
    this.redrawIf('top', `t${w}`, () => {
      this.topBg.clear();
      plank(this.topBg, 0, 0, w, TOP_H);
    });

    // Player level and XP, left.
    const lvW = 46;
    this.redrawIf('lv', `t`, () => {
      this.lvChip.clear();
      chip(this.lvChip, 4, 4, lvW, 32);
    });
    this.cap(this.lvText, 4 + lvW / 2, 10);
    this.xpBar.position.set(10, 25);

    // Gems, right.
    const gw = up8(Math.max(48, 7 + 16 + 4 + this.gems.textWidth + 8));
    const gx = w - 4 - gw;
    this.redrawIf('gem', `t${gx},${gw}`, () => {
      this.gemChip.clear();
      chip(this.gemChip, gx, 4, gw, 32);
    });
    this.gemIcon.position.set(gx + 7, 12);
    this.cap(this.gems, gx + 27, 20 - Math.ceil(F.body.cap / 2));

    // Coins fill the middle: the number, with what the tower earns each second under it.
    const cx = 4 + lvW + 4;
    const cw = gx - 4 - cx;
    this.redrawIf('coin', `t${cx},${cw}`, () => {
      this.coinChip.clear();
      chip(this.coinChip, cx, 4, cw, 32);
    });
    const textW = up8(Math.max(this.coins.textWidth, this.rate.visible ? this.rate.textWidth : 0));
    const left = cx + Math.max(8, Math.floor((cw - (16 + 6 + textW)) / 2));
    this.coinIcon.position.set(left + 8, 20);
    this.cap(this.coins, left + 22, this.rate.visible ? 9 : 15);
    this.cap(this.rate, left + 22, 23);

    // The quest strip.
    let y = TOP_H;
    if (this.quest.visible) {
      const qh = 14 + F.body.cap + (this.questText.lineCount - 1) * (F.body.lineHeight - 4);
      this.redrawIf('quest', `t${w},${qh}`, () => {
        const q = this.questBg;
        q.clear();
        q.rect(0, 0, w, qh).fill(C['cream-3']);
        q.rect(0, 0, w, 1).fill(C['cream-4']);
        q.rect(0, qh - 2, w, 1).fill(C['cream-2']);
        q.rect(0, qh - 1, w, 1).fill(C['ink-1']);
        this.questGlow.clear();
        this.questGlow.rect(0, 0, w, qh - 1).fill(C['gold-5']);
      });
      this.questH = qh;
      this.quest.position.set(0, y);
      this.questLabel.visible = false;
      this.questIcon.position.set(15, Math.floor(qh / 2));
      this.questText.position.set(28, 7 - F.body.capTop);
      y += qh;
    }

    // The Combo strip, with the Growth Spurt at its right end.
    if (tapBonus) {
      const spurtW = spurtOn ? 54 : 0;
      const barW = w - 28 - 46 - spurtW - 6;
      this.redrawIf('combo', `t${w},${spurtW}`, () => {
        const c = this.comboBg;
        c.clear();
        c.rect(0, 0, w, COMBO_H).fill(C['ink-2']);
        c.rect(0, 0, w, 1).fill(C['stone-2']);
        c.rect(0, COMBO_H - 2, w, 1).fill(C['gold-2']);
        c.rect(0, COMBO_H - 1, w, 1).fill(C['ink-1']);
        this.setComboBar(barW, 12);
      });
      this.combo.position.set(0, y);
      this.comboLabel.visible = false;
      this.comboIcon.position.set(6, 9);
      this.comboBar.position.set(28, 11);
      this.comboTicks.position.set(28, 11);
      this.cap(this.comboText, 28 + barW + 42, 12);
      if (spurtOn) this.placeSpurtTall(w - 52, y + 3);
      y += COMBO_H;
    } else if (spurtOn) this.placeSpurtTall(w - 52, y + 4);
    if (y !== this.topH || !this.block.hitArea) {
      this.topH = y;
      this.block.hitArea = new Rectangle(0, 0, w, y);
    }
  }

  // The wide view: two columns beside the tower.
  private placeWide(tapBonus: boolean, spurtOn: boolean): void {
    const { lx, rx, inner } = this.columns();
    this.redrawIf('top', 'w', () => {
      this.topBg.clear();
      this.block.hitArea = new Rectangle(0, 0, 0, 0);
    });

    // Coins: the number, with what the tower earns each second under it.
    let y = GAP;
    this.redrawIf('coin', `w${lx},${inner}`, () => {
      this.coinChip.clear();
      chip(this.coinChip, lx, y, inner, 38);
    });
    this.coinIcon.position.set(lx + 16, y + 19);
    this.cap(this.coins, lx + 30, y + (this.rate.visible ? 6 : 14));
    this.cap(this.rate, lx + 30, y + 22);
    y += 38 + 4;

    // Player level and Gems, side by side.
    const lvW = 50;
    this.redrawIf('lv', `w${lx},${y}`, () => {
      this.lvChip.clear();
      chip(this.lvChip, lx, y, lvW, 30);
    });
    this.cap(this.lvText, lx + lvW / 2, y + 5);
    this.xpBar.position.set(lx + 8, y + 19);
    const gx = lx + lvW + 4;
    const gw = inner - lvW - 4;
    this.redrawIf('gem', `w${gx},${gw},${y}`, () => {
      this.gemChip.clear();
      chip(this.gemChip, gx, y, gw, 30);
    });
    this.gemIcon.position.set(gx + 6, y + 7);
    this.cap(this.gems, gx + 25, y + 15 - Math.ceil(F.body.cap / 2));
    y += 30 + 4;

    // The quest note.
    if (this.quest.visible) {
      const qh = 25 + F.body.cap + 8 + (this.questText.lineCount - 1) * (F.body.lineHeight - 4);
      this.redrawIf('quest', `w${inner},${qh}`, () => {
        this.questBg.clear();
        paper(this.questBg, 0, 0, inner, qh);
        this.questBg.rect(2, 19, inner - 4, 1).fill(C['cream-2']);
        this.questGlow.clear();
        box(this.questGlow, 1, 1, inner - 2, qh - 2, C['gold-5'], 1);
      });
      this.questH = qh;
      this.quest.position.set(lx, y);
      this.questLabel.visible = true;
      this.questIcon.position.set(13, 10);
      this.cap(this.questLabel, 24, 7);
      this.questText.position.set(7, 25 - F.body.capTop);
      y += qh + 4;
    }
    this.leftEnd = y;

    // Right column: Combo, then the Growth Spurt.
    let ry = GAP;
    if (tapBonus) {
      this.redrawIf('combo', `w${inner}`, () => {
        this.comboBg.clear();
        chip(this.comboBg, 0, 0, inner, 42);
        this.setComboBar(inner - 14, 10);
      });
      this.combo.position.set(rx, ry);
      this.comboIcon.position.set(6, 5);
      this.comboLabel.visible = inner >= 120;
      this.cap(this.comboLabel, 25, 10);
      this.cap(this.comboText, inner - 8, 8);
      this.comboBar.position.set(7, 26);
      this.comboTicks.position.set(7, 26);
      ry += 42 + 4;
    }
    if (spurtOn) {
      this.spurt.resize(inner, 40);
      this.spurt.setPad(2);
      if (this.spurt.caption!.text !== ui('spurt')) this.spurt.setText(ui('spurt'));
      this.spurt.position.set(rx, ry);
      this.placeSpurtBar();
      ry += 40 + 4;
    }
    this.rightEnd = ry;
  }

  /** On a phone the Spurt button is its lightning bolt alone, at the end of the Combo strip. */
  private placeSpurtTall(x: number, y: number): void {
    this.spurt.resize(48, 28);
    this.spurt.setPad([10, 4, 6, 6]);
    if (this.spurt.caption!.text !== '') this.spurt.setText('');
    this.spurt.position.set(x, y);
    this.placeSpurtBar();
  }

  /** The Combo bar at a new size, with a notch at each tenth. */
  private setComboBar(w: number, h: number): void {
    const old = this.comboBar;
    if (old.w !== w || old.h !== h) {
      const at = this.combo.getChildIndex(old);
      this.comboBar = new Bar(w, h, C['gold-3'], C['gold-4']);
      this.combo.addChildAt(this.comboBar, at);
      old.destroy();
    }
    const t = this.comboTicks;
    t.clear();
    for (let i = 1; i < 10; i++) t.rect(Math.round((w - 2) * (i / 10)), 1, 1, h - 2).fill({ color: C['ink-1'], alpha: 0.35 });
  }

  /** The Spurt meter runs along the foot of its button. */
  private placeSpurtBar(): void {
    const w = this.spurt.w - 10;
    if (this.spurtBar.w !== w) {
      const old = this.spurtBar;
      this.spurtBar = new Bar(w, 5, C['sky-3'], C['sky-4']);
      this.spurt.addChild(this.spurtBar);
      old.destroy();
    }
    this.spurtBar.position.set(5, this.spurt.h - 9);
  }
}
