/**
 * A modal window: a dim shade, a wood-framed parchment panel with a title and a
 * close button, and a body that scrolls when its content is taller than the
 * screen. The panel is as tall as its content needs, up to its limit, so a short
 * list is not one row on an empty sheet. Panels (chests, cards, Replant,
 * settings) build on it.
 */
import { Container, Graphics, Rectangle, type FederatedPointerEvent, type FederatedWheelEvent } from 'pixi.js';
import { PixelText } from '../engine/font';
import { Button, F, Shade, panel } from '../engine/ui';
import { C } from '../engine/palette';
import { tex } from '../engine/assets';
import { clock, ease } from '../engine/tween';

export abstract class Window extends Container {
  protected readonly shade: Shade;
  protected readonly frame = new Graphics();
  protected readonly titleText: PixelText;
  protected readonly closeBtn: Button;
  /** Scrolling content. Children are laid out from (0,0) at the body's width. */
  protected readonly body = new Container();
  private readonly clip = new Graphics();
  private readonly viewport = new Container();
  protected bw = 0;
  protected bh = 0;
  /** Screen size at the last layout. */
  protected sw = 0;
  protected sh = 0;
  private scrollY = 0;
  private contentH = 0;
  private drag: { y: number; s: number; moved: number } | null = null;
  onClosed: (() => void) | undefined;
  closed = false;

  constructor(
    title: string,
    protected readonly maxW = 340,
    protected readonly maxH = 420,
  ) {
    super();
    this.shade = new Shade(1, 1);
    this.shade.on('pointertap', () => this.close());
    this.titleText = new PixelText(F.big, title, { align: 'center', color: C.white, outline: true });
    this.closeBtn = new Button({ w: 26, h: 24, look: 'red', icon: tex('icons/ui/close_16.png'), pad: [8, 8, 12, 12] });
    this.closeBtn.onTap = () => this.close();
    this.viewport.addChild(this.body);
    this.viewport.mask = this.clip;
    this.frame.eventMode = 'static';
    this.addChild(this.shade, this.frame, this.clip, this.viewport, this.titleText, this.closeBtn);

    this.viewport.eventMode = 'static';
    this.viewport.on('pointerdown', (e: FederatedPointerEvent) => {
      this.drag = { y: e.global.y, s: this.scrollY, moved: 0 };
    });
    this.viewport.on('globalpointermove', (e: FederatedPointerEvent) => {
      if (!this.drag) return;
      const dy = e.global.y - this.drag.y;
      this.drag.moved = Math.max(this.drag.moved, Math.abs(dy));
      if (this.drag.moved > 4) this.setScroll(this.drag.s - dy);
    });
    const up = () => (this.drag = null);
    this.viewport.on('pointerup', up);
    this.viewport.on('pointerupoutside', up);
    this.viewport.on('wheel', (e: FederatedWheelEvent) => this.setScroll(this.scrollY + e.deltaY * 0.5));
  }

  /** Builds the body for the current width. Called on open and on resize. */
  protected abstract build(width: number): void;

  /** Called each frame while open. */
  update(_dt: number): void {}

  layout(sw: number, sh: number): void {
    this.sw = sw;
    this.sh = sh;
    this.shade.resize(sw, sh);
    this.bw = Math.min(this.maxW, sw - 12) - 22;
    this.rebuild();
  }

  /** Rebuilds the body content in place, keeping the scroll, and fits the frame to it. */
  rebuild(): void {
    for (const c of this.body.removeChildren()) c.destroy({ children: true });
    this.build(this.bw);
    this.contentH = this.body.height;
    this.place();
    this.setScroll(this.scrollY);
  }

  /** Draws the frame round the content: as tall as it needs, no taller than the screen allows. */
  private place(): void {
    const w = this.bw + 22;
    const h = Math.min(this.maxH, this.sh - 12, Math.max(90, this.contentH + 48));
    const x = Math.floor((this.sw - w) / 2);
    const y = Math.floor((this.sh - h) / 2);
    const f = this.frame;
    f.clear();
    // A soft shadow under the panel lifts it off the shade.
    f.rect(x + 3, y + h, w - 6, 2).fill({ color: C['ink-1'], alpha: 0.4 });
    panel(f, x, y, w, h);
    // Title board on the wood, with a brass line under it.
    f.rect(x + 5, y + 5, w - 10, 22).fill(C['wood-3']);
    f.rect(x + 5, y + 5, w - 10, 1).fill(C['wood-4']);
    f.rect(x + 5, y + 25, w - 10, 1).fill(C['wood-1']);
    f.rect(x + 5, y + 26, w - 10, 1).fill(C['gold-3']);
    f.rect(x + 5, y + 27, w - 10, 1).fill(C['wood-2']);
    // A thin ruled border on the parchment.
    f.rect(x + 7, y + 30, w - 14, 1).fill(C['cream-2']);
    f.rect(x + 7, y + h - 8, w - 14, 1).fill(C['cream-2']);
    f.rect(x + 7, y + 30, 1, h - 37).fill(C['cream-2']);
    f.rect(x + w - 8, y + 30, 1, h - 37).fill(C['cream-2']);
    this.titleText.position.set(x + Math.floor(w / 2), y + 16 - F.big.capTop - Math.ceil(F.big.cap / 2));
    this.closeBtn.position.set(x + w - 31, y + 3);
    this.bh = h - 42;
    this.viewport.position.set(x + 11, y + 34);
    this.viewport.hitArea = new Rectangle(0, 0, this.bw, this.bh);
    this.clip.clear();
    this.clip.rect(x + 8, y + 31, w - 16, h - 39).fill(0xffffff);
  }

  private setScroll(s: number): void {
    const max = Math.max(0, this.contentH - this.bh + 4);
    this.scrollY = Math.max(0, Math.min(max, s));
    this.body.y = -Math.round(this.scrollY);
  }

  openAnim(): void {
    this.frame.scale.set(1);
    this.alpha = 0;
    void clock.tween(this, { alpha: 1 }, 0.12);
  }

  close(): void {
    if (this.closed) return;
    this.closed = true;
    void clock.tween(this, { alpha: 0 }, 0.1, { ease: ease.inQuad }).then(() => {
      this.onClosed?.();
      this.destroy({ children: true });
    });
  }
}

/** Plain ink text on parchment. */
export function ink(text: string, opts: { font?: typeof F.body; maxWidth?: number; color?: number; align?: 'left' | 'center' | 'right' } = {}): PixelText {
  return new PixelText(opts.font ?? F.body, text, { color: opts.color ?? C['ink-1'], maxWidth: opts.maxWidth, align: opts.align });
}
