/**
 * The hand-built UI kit (style bible 16): panels, buttons, bars and chips drawn
 * as pixel rectangles from the palette, with a 1 pixel ink outline and a
 * 1 pixel bevel. Nothing here is a bitmap, so any size stays crisp.
 */
import { Container, Graphics, Rectangle, Sprite, Texture, type FederatedPointerEvent } from 'pixi.js';
import { C } from './palette';
import { PixelText, type PixelFont } from './font';
import { clock } from './tween';
import { sfx } from './audio';

/**
 * The fonts, set once at boot. `big` and `body` are the display face (capitals 10 pixels tall);
 * `mid` is the smallest text the game shows (capitals 7 pixels tall, style bible 18).
 */
export const F = {} as { big: PixelFont; body: PixelFont; mid: PixelFont };

/**
 * Draws a rectangle with its corners cut, the pixel-art rounded box. `cut` 1 takes one pixel off
 * each corner; `cut` 2 takes three (a stepped corner), which reads as a rounder button.
 */
export function box(g: Graphics, x: number, y: number, w: number, h: number, color: number, cut = 1): Graphics {
  if (w <= 0 || h <= 0) return g;
  if (cut <= 0 || w < 3 || h < 3) return g.rect(x, y, w, h).fill(color);
  if (cut === 1 || w < 6 || h < 6) {
    g.rect(x + 1, y, w - 2, h).fill(color);
    g.rect(x, y + 1, 1, h - 2).fill(color);
    g.rect(x + w - 1, y + 1, 1, h - 2).fill(color);
    return g;
  }
  g.rect(x + 2, y, w - 4, h).fill(color);
  g.rect(x + 1, y + 1, 1, h - 2).fill(color);
  g.rect(x + w - 2, y + 1, 1, h - 2).fill(color);
  g.rect(x, y + 2, 1, h - 4).fill(color);
  g.rect(x + w - 1, y + 2, 1, h - 4).fill(color);
  return g;
}

export interface Look {
  body: number;
  top: number;
  bottom: number;
  text: number;
}

export const LOOKS = {
  leaf: { body: C['leaf-3'], top: C['leaf-4'], bottom: C['leaf-2'], text: C.white },
  leafHi: { body: C['leaf-4'], top: C['leaf-5'], bottom: C['leaf-3'], text: C.white },
  wood: { body: C['wood-3'], top: C['wood-4'], bottom: C['wood-2'], text: C.white },
  woodHi: { body: C['wood-4'], top: C['wood-5'], bottom: C['wood-3'], text: C.white },
  gold: { body: C['gold-3'], top: C['gold-4'], bottom: C['gold-2'], text: C['ink-1'] },
  goldHi: { body: C['gold-4'], top: C['gold-5'], bottom: C['gold-3'], text: C['ink-1'] },
  lavender: { body: C['lavender-3'], top: C['lavender-4'], bottom: C['lavender-2'], text: C.white },
  lavenderHi: { body: C['lavender-4'], top: C['lavender-5'], bottom: C['lavender-3'], text: C.white },
  sky: { body: C['sky-2'], top: C['sky-3'], bottom: C['sky-1'], text: C.white },
  skyHi: { body: C['sky-3'], top: C['sky-4'], bottom: C['sky-2'], text: C.white },
  ash: { body: C['ash-2'], top: C['ash-2'], bottom: C['ash-1'], text: C['ash-4'] },
  /** A button that cannot be pressed yet. */
  locked: { body: C['stone-2'], top: C['stone-3'], bottom: C['stone-1'], text: C['stone-5'] },
  red: { body: C['red-2'], top: C['red-3'], bottom: C['red-1'], text: C.white },
  redHi: { body: C['red-3'], top: C['red-3'], bottom: C['red-2'], text: C.white },
} satisfies Record<string, Look>;
export type LookId = keyof typeof LOOKS;

/**
 * A bevelled slab: ink outline with stepped corners, a light edge up and left, a dark lip down and
 * right, and a soft gloss line across the top. `fill` (0 to 1) paints that share of the body in
 * `fillLook` from the left, which is how a locked button shows how close the player is.
 */
export function slab(g: Graphics, x: number, y: number, w: number, h: number, look: Look, pressed = false, fill = 0, fillLook: Look = look): Graphics {
  const cut = w >= 14 && h >= 14 ? 2 : 1;
  box(g, x, y, w, h, C['ink-1'], cut);
  box(g, x + 1, y + 1, w - 2, h - 2, look.body, cut - 1);
  const px = Math.round(Math.max(0, Math.min(1, fill)) * (w - 2));
  if (px > 0) {
    g.rect(x + 1, y + cut, px, h - cut * 2).fill(fillLook.bottom);
    if (px > 2) g.rect(x + 1, y + cut, px - 1, 1).fill(fillLook.body);
    if (px < w - 2) g.rect(x + px, y + cut, 1, h - cut * 2).fill(fillLook.top);
  }
  if (pressed) {
    g.rect(x + cut, y + 1, w - cut * 2, 1).fill(look.bottom);
    g.rect(x + 1, y + cut, 1, h - cut * 2).fill(look.bottom);
    return g;
  }
  g.rect(x + cut, y + 1, w - cut * 2, 1).fill(look.top);
  g.rect(x + 1, y + cut, 1, h - cut * 2 - 2).fill(look.top);
  g.rect(x + cut, y + h - 3, w - cut * 2, 2).fill(look.bottom);
  g.rect(x + w - 2, y + cut, 1, h - cut * 2 - 1).fill(look.bottom);
  if (h >= 16 && w >= 16) g.rect(x + 3, y + 3, w - 6, 2).fill({ color: look.top, alpha: 0.35 });
  return g;
}

/** A length of wooden board: the HUD's bars. Light top edge, dark foot, seams between boards. */
export function plank(g: Graphics, x: number, y: number, w: number, h: number): Graphics {
  g.rect(x, y, w, h).fill(C['wood-2']);
  g.rect(x, y, w, 1).fill(C['wood-4']);
  g.rect(x, y + 1, w, 1).fill(C['wood-3']);
  for (let sx = x + 58; sx < x + w - 8; sx += 116) {
    g.rect(sx, y + 2, 1, h - 4).fill(C['wood-1']);
    g.rect(sx + 1, y + 2, 1, h - 4).fill(C['wood-3']);
  }
  // Two nails beside each seam.
  for (let sx = x + 58; sx < x + w - 8; sx += 116) {
    for (const ny of [y + 6, y + h - 8]) {
      g.rect(sx - 5, ny, 2, 2).fill(C['wood-1']);
      g.rect(sx - 5, ny, 1, 1).fill(C['wood-5']);
      g.rect(sx + 5, ny, 2, 2).fill(C['wood-1']);
      g.rect(sx + 5, ny, 1, 1).fill(C['wood-5']);
    }
  }
  g.rect(x, y + h - 2, w, 1).fill(C['wood-1']);
  g.rect(x, y + h - 1, w, 1).fill(C['ink-1']);
  return g;
}

/** A parchment card with an ink outline: quest notes and info cards. */
export function paper(g: Graphics, x: number, y: number, w: number, h: number): Graphics {
  box(g, x, y, w, h, C['ink-1'], 2);
  box(g, x + 1, y + 1, w - 2, h - 2, C['cream-3'], 1);
  g.rect(x + 2, y + 1, w - 4, 1).fill(C['cream-4']);
  g.rect(x + 2, y + h - 2, w - 4, 1).fill(C['cream-2']);
  return g;
}

/** A window: wood frame with brass corners and parchment inside (style bible 16). */
export function panel(g: Graphics, x: number, y: number, w: number, h: number, inside = C['cream-3']): Graphics {
  box(g, x, y, w, h, C['ink-1'], 2);
  box(g, x + 1, y + 1, w - 2, h - 2, C['wood-3'], 1);
  g.rect(x + 2, y + 1, w - 4, 1).fill(C['wood-5']);
  g.rect(x + 1, y + 2, 1, h - 4).fill(C['wood-4']);
  g.rect(x + 2, y + h - 3, w - 4, 2).fill(C['wood-2']);
  g.rect(x + w - 2, y + 2, 1, h - 4).fill(C['wood-2']);
  box(g, x + 4, y + 4, w - 8, h - 8, C['wood-1'], 1);
  g.rect(x + 5, y + 5, w - 10, h - 10).fill(inside);
  g.rect(x + 5, y + 5, w - 10, 1).fill(C['cream-4']);
  // Brass corner plates, each with a rivet.
  for (const [cx, sx] of [[x + 1, 1], [x + w - 2, -1]] as const) {
    for (const [cy, sy] of [[y + 1, 1], [y + h - 2, -1]] as const) {
      for (let i = 0; i < 3; i++) {
        const len = 9 - i * 2;
        const px = sx > 0 ? cx : cx - len + 1;
        const py = sy > 0 ? cy : cy - len + 1;
        g.rect(px, cy + i * sy, len, 1).fill(i === 0 ? C['gold-4'] : C['gold-3']);
        g.rect(cx + i * sx, py, 1, len).fill(i === 0 ? C['gold-4'] : C['gold-3']);
      }
      g.rect(cx + sx, cy + sy, 1, 1).fill(C['gold-5']);
      g.rect(cx + sx * 3, cy + sy * 3, 1, 1).fill(C['gold-2']);
    }
  }
  return g;
}

/** A dark enamel chip for the HUD: sage body with brass trim. */
export function chip(g: Graphics, x: number, y: number, w: number, h: number): Graphics {
  box(g, x, y, w, h, C['ink-1'], 2);
  box(g, x + 1, y + 1, w - 2, h - 2, C['gold-2'], 1);
  g.rect(x + 2, y + 1, w - 4, 1).fill(C['gold-4']);
  box(g, x + 2, y + 2, w - 4, h - 4, C['leaf-1'], 1);
  g.rect(x + 3, y + 2, w - 6, 1).fill(C['sage-1']);
  return g;
}

export interface ButtonOpts {
  w: number;
  h: number;
  look?: LookId;
  label?: string;
  font?: PixelFont;
  icon?: Texture;
  /** A small line over the label, e.g. "+10 Levels" over the price. */
  head?: string;
  onTap?: () => void;
  /** Holding the button repeats the tap. */
  repeat?: boolean;
  sound?: boolean;
  /**
   * Extra art pixels of touch area round the button: one number, or [top, right, bottom, left].
   * Left out, a button smaller than MIN_HIT is padded evenly up to it, so a finger can press it.
   */
  pad?: number | [number, number, number, number];
  /** A glint crosses the button now and then while it can be pressed: "this is worth pressing". */
  shine?: boolean;
  /** The button hops when it becomes pressable. */
  announce?: boolean;
}

/**
 * The smallest touch area of a button, in art pixels. On a phone one art pixel is about one
 * point, and a fingertip needs about 44 points.
 */
export const MIN_HIT = 44;

/** A button with the four states of the style bible: normal, hover, pressed, disabled. */
export class Button extends Container {
  /** Everything drawn, pivoted on the button's middle so a hop grows from the centre. */
  private readonly inner = new Container();
  private readonly g = new Graphics();
  private readonly content = new Container();
  private readonly glint = new Graphics();
  caption: PixelText | null = null;
  sub: PixelText | null = null;
  head: PixelText | null = null;
  icon: Sprite | null = null;
  private hover = false;
  private down = false;
  private _enabled = true;
  private _look: LookId;
  private _progress = 0;
  private repeatJob: { kill(): void } | null = null;
  w: number;
  h: number;
  onTap: (() => void) | undefined;
  /** Shown when pressed while disabled. */
  onDenied: (() => void) | undefined;

  constructor(readonly opts: ButtonOpts) {
    super();
    this.w = opts.w;
    this.h = opts.h;
    this._look = opts.look ?? 'leaf';
    this.onTap = opts.onTap;
    this.glint.visible = false;
    this.inner.addChild(this.g, this.content, this.glint);
    this.addChild(this.inner);
    if (opts.icon) {
      this.icon = new Sprite(opts.icon);
      this.content.addChild(this.icon);
    }
    if (opts.label !== undefined) {
      this.caption = new PixelText(opts.font ?? F.body, opts.label, { align: 'center', color: LOOKS[this._look].text });
      this.content.addChild(this.caption);
    }
    if (opts.head !== undefined) {
      this.head = new PixelText(F.mid, opts.head, { align: 'center', color: LOOKS[this._look].text });
      this.content.addChild(this.head);
    }
    this.eventMode = 'static';
    this.cursor = 'pointer';
    this.applySize();
    this.on('pointerover', () => {
      this.hover = true;
      this.redraw();
    });
    this.on('pointerout', () => {
      this.hover = false;
      this.redraw();
    });
    this.on('pointerdown', (e: FederatedPointerEvent) => {
      e.stopPropagation();
      this.down = true;
      this.redraw();
      if (this.opts.repeat && this._enabled) {
        let t = 0;
        let next = 0.45;
        this.repeatJob?.kill();
        this.repeatJob = clock.every((dt) => {
          if (!this.down || this.destroyed) return false;
          t += dt;
          if (t >= next) {
            next += 0.11;
            if (this._enabled) this.fire();
          }
          return true;
        });
      }
    });
    const up = () => {
      this.down = false;
      this.repeatJob?.kill();
      this.repeatJob = null;
      this.redraw();
    };
    this.on('pointerup', up);
    this.on('pointerupoutside', up);
    this.on('pointercancel', up);
    this.on('pointertap', (e: FederatedPointerEvent) => {
      e.stopPropagation();
      if (this._enabled) this.fire();
      else {
        sfx.deny();
        this.onDenied?.();
        this.wiggle();
      }
    });
    if (opts.shine) {
      let t = Math.random() * 2.6;
      clock.every((dt) => {
        if (this.destroyed) return false;
        t += dt;
        const k = (t % 2.6) / 0.38;
        const on = this._enabled && !this.down && k < 1 && this.w >= 24;
        this.glint.visible = on;
        if (on) this.glint.x = Math.round(3 + (this.w - 14) * k);
        return true;
      });
    }
    this.layout();
    this.redraw();
  }

  private fire(): void {
    if (this.opts.sound !== false) sfx.click();
    this.onTap?.();
  }

  wiggle(): void {
    const x0 = 0;
    let t = 0;
    clock.killOwner(this.content);
    clock.every((dt) => {
      if (this.destroyed) return false;
      t += dt;
      this.content.x = x0 + Math.round(Math.sin(t * 60) * 2 * (1 - t / 0.25));
      if (t >= 0.25) {
        this.content.x = x0;
        return false;
      }
      return true;
    }, this.content);
  }

  /** A quick squash and stretch about the button's middle. */
  bump(amount = 0.12, dur = 0.14): void {
    pop(this.inner, amount, dur);
  }

  get enabled(): boolean {
    return this._enabled;
  }

  set enabled(v: boolean) {
    if (v === this._enabled) return;
    this._enabled = v;
    this.cursor = v ? 'pointer' : 'default';
    this.redraw();
    if (v && this.opts.announce && this.visible) this.bump(0.14, 0.18);
  }

  /** While disabled: how close the player is to being able to press it, 0 to 1. Painted as a fill. */
  set progress(v: number) {
    const p = Math.max(0, Math.min(1, v));
    const px = Math.round(p * (this.w - 2));
    const old = Math.round(this._progress * (this.w - 2));
    this._progress = p;
    if (px !== old && !this._enabled) this.redraw();
  }

  get progress(): number {
    return this._progress;
  }

  set look(l: LookId) {
    if (l === this._look) return;
    this._look = l;
    this.redraw();
  }

  get look(): LookId {
    return this._look;
  }

  setText(text: string, sub?: string): void {
    if (this.caption) this.caption.text = text;
    if (sub !== undefined) {
      if (!this.sub) {
        this.sub = new PixelText(F.mid, sub, { align: 'center' });
        this.content.addChild(this.sub);
      } else this.sub.text = sub;
    }
    this.layout();
    this.redraw();
  }

  /** Changes the small line over the label. */
  setHead(text: string): void {
    if (!this.head || this.head.text === text) return;
    this.head.text = text;
    this.layout();
  }

  resize(w: number, h: number): void {
    if (w === this.w && h === this.h) return;
    this.w = w;
    this.h = h;
    this.applySize();
    this.layout();
    this.redraw();
  }

  /** Changes the touch padding (see ButtonOpts.pad). */
  setPad(pad: number | [number, number, number, number]): void {
    this.opts.pad = pad;
    this.applySize();
  }

  private applySize(): void {
    const p = this.opts.pad;
    let t: number;
    let r: number;
    let b: number;
    let l: number;
    if (p === undefined) {
      t = b = Math.max(0, Math.ceil((MIN_HIT - this.h) / 2));
      l = r = Math.max(0, Math.ceil((MIN_HIT - this.w) / 2));
    } else if (typeof p === 'number') t = r = b = l = p;
    else [t, r, b, l] = p;
    this.hitArea = new Rectangle(-l, -t, this.w + l + r, this.h + t + b);
    const cx = Math.floor(this.w / 2);
    const cy = Math.floor(this.h / 2);
    this.inner.pivot.set(cx, cy);
    this.inner.position.set(cx, cy);
    // The glint: a slanted bar of light, two pixels of it brighter.
    const gh = Math.max(2, this.h - 6);
    const half = Math.floor(gh / 2);
    this.glint.clear();
    this.glint.rect(2, 2, 3, half).fill({ color: C.white, alpha: 0.42 });
    this.glint.rect(5, 2, 2, half).fill({ color: C.white, alpha: 0.18 });
    this.glint.rect(0, 2 + half, 3, gh - half).fill({ color: C.white, alpha: 0.42 });
    this.glint.rect(3, 2 + half, 2, gh - half).fill({ color: C.white, alpha: 0.18 });
  }

  /** Places icon and label(s) centred in the button. */
  layout(): void {
    const iw = this.icon ? this.icon.texture.width : 0;
    const lw = this.caption ? this.caption.textWidth : 0;
    const sw = this.sub ? this.sub.textWidth : 0;
    const textW = Math.max(lw, sw);
    const gap = this.icon && (this.caption?.text || this.sub?.text) ? 3 : 0;
    const total = iw + gap + textW;
    let x = Math.floor((this.w - total) / 2);
    const bodyH = this.h - 2;
    if (this.head && this.head.text) {
      // Headline on top, then the icon and label on one row under it.
      const hc = this.head.font.cap;
      const ih = this.icon ? this.icon.texture.height : 0;
      const rowH = Math.max(ih, this.caption ? this.caption.font.cap : 0);
      const top = Math.max(3, Math.floor((bodyH - (hc + 3 + rowH)) / 2));
      this.head.position.set(Math.floor(this.w / 2), top - this.head.font.capTop);
      const rowTop = top + hc + 3;
      if (this.icon) {
        this.icon.position.set(x, rowTop + Math.floor((rowH - ih) / 2));
        x += iw + gap;
      }
      if (this.caption) this.caption.position.set(x + Math.floor(lw / 2), rowTop + Math.floor((rowH - this.caption.font.cap) / 2) - this.caption.font.capTop);
      return;
    }
    if (this.icon) {
      this.icon.position.set(x, Math.floor((bodyH - this.icon.texture.height) / 2));
      x += iw + gap;
    }
    const cx = x + Math.floor(textW / 2);
    if (this.caption && this.sub && this.sub.text) {
      const lc = this.caption.font.cap;
      const sc = this.sub.font.cap;
      const gapY = 3;
      const top = Math.floor((bodyH - (lc + gapY + sc)) / 2);
      this.caption.position.set(cx, top - this.caption.font.capTop);
      this.sub.position.set(cx, top + lc + gapY - this.sub.font.capTop);
    } else if (this.caption) {
      this.caption.position.set(cx, Math.floor((bodyH - this.caption.font.cap) / 2) - this.caption.font.capTop);
    }
  }

  private redraw(): void {
    const base = LOOKS[this._look];
    const look = !this._enabled ? LOOKS.locked : this.hover && !this.down ? LOOKS[`${this._look}Hi` as LookId] ?? base : base;
    this.g.clear();
    const lift = this._enabled && this.hover && !this.down ? -1 : 0;
    const press = this.down && this._enabled ? 1 : 0;
    // A soft shadow under the button gives it height; it goes when the button is pressed in.
    if (!press && this.h >= 14) this.g.rect(2, this.h, this.w - 4, 1).fill({ color: C['ink-1'], alpha: 0.35 });
    slab(this.g, 0, lift + press, this.w, this.h - Math.abs(lift), look, press > 0, this._enabled ? 0 : this._progress, base);
    this.content.y = lift + press;
    if (this.caption) this.caption.color = look.text;
    if (this.sub) this.sub.color = look.text;
    if (this.head) this.head.color = look.text;
    if (this.icon) this.icon.alpha = this._enabled ? 1 : 0.6;
  }
}

/** A progress bar: `ink-2` track with a fill and a light top line (style bible 16). */
export class Bar extends Container {
  private readonly g = new Graphics();
  private _v = -1;
  constructor(
    public w: number,
    public h: number,
    public fill = C['leaf-4'],
    public top = C['leaf-5'],
    public track = C['ink-2'],
  ) {
    super();
    this.addChild(this.g);
    this.value = 0;
  }

  get value(): number {
    return this._v;
  }

  set value(v: number) {
    const px = Math.round(Math.max(0, Math.min(1, v)) * (this.w - 2));
    const old = Math.round(Math.max(0, Math.min(1, this._v)) * (this.w - 2));
    if (px === old && this._v >= 0) {
      this._v = v;
      return;
    }
    this._v = v;
    this.redraw(px);
  }

  recolor(fill: number, top: number): void {
    this.fill = fill;
    this.top = top;
    this._v = -1;
  }

  private redraw(px: number): void {
    const g = this.g;
    g.clear();
    box(g, 0, 0, this.w, this.h, C['ink-1'], 1);
    g.rect(1, 1, this.w - 2, this.h - 2).fill(this.track);
    if (px > 0) {
      g.rect(1, 1, px, this.h - 2).fill(this.fill);
      g.rect(1, 1, px, 1).fill(this.top);
    }
  }
}

/** A dim full-screen layer that swallows taps behind a window. */
export class Shade extends Graphics {
  constructor(w: number, h: number, alpha = 0.55) {
    super();
    this.resize(w, h, alpha);
    this.eventMode = 'static';
  }

  resize(w: number, h: number, alpha = 0.55): void {
    this.clear();
    this.rect(0, 0, w, h).fill({ color: C['ink-1'], alpha });
    this.hitArea = new Rectangle(0, 0, w, h);
  }
}

/** A small sprite icon. */
export function icon(t: Texture, x = 0, y = 0): Sprite {
  const s = new Sprite(t);
  s.position.set(x, y);
  return s;
}

/** Squash-and-pop on any display object, about 120 ms (style bible 19). */
/** The scale a target rests at while a pop plays on it, and which pop owns it now. */
const popRest = new WeakMap<Container, { x: number; y: number; run: number }>();

/**
 * Squash and stretch once. A pop that starts while another is playing begins
 * from the target's resting scale, not from the scale the last pop left it at:
 * coins land many times a second, and taking the mid-pop scale as the new base
 * made the counter grow wider and flatter with every coin. Only the newest pop
 * of a target may move it or forget its resting scale.
 */
export function pop(target: Container, amount = 0.15, dur = 0.14): void {
  let rest = popRest.get(target);
  if (!rest) {
    rest = { x: target.scale.x, y: target.scale.y, run: 0 };
    popRest.set(target, rest);
  }
  const mine = ++rest.run;
  const { x: sx, y: sy } = rest;
  clock.killOwner(target.scale);
  let t = 0;
  clock.every((dt) => {
    const now = popRest.get(target);
    if (!now || now.run !== mine) return false;
    t += dt;
    const k = Math.min(1, t / dur);
    const s = Math.sin(k * Math.PI);
    target.scale.set(sx * (1 + amount * s), sy * (1 - amount * 0.6 * s));
    if (k >= 1) {
      target.scale.set(sx, sy);
      popRest.delete(target);
      return false;
    }
    return true;
  }, target.scale);
}
