/** Short banners at the top of the screen: "New floor!", "Level 3!", quest done. */
import { Container, Graphics } from 'pixi.js';
import { PixelText } from '../engine/font';
import { F, box } from '../engine/ui';
import { C } from '../engine/palette';
import { clock, ease } from '../engine/tween';

export class Toasts extends Container {
  private queue: { text: string; color: number }[] = [];
  private busy = false;
  private current = '';
  private spot: () => { x: number; y: number; maxW: number } = () => ({ x: 180, y: 40, maxW: 300 });
  /** True while something owns the screen (a reveal): banners wait for it. */
  hold: () => boolean = () => false;

  constructor() {
    super();
    this.eventMode = 'none';
  }

  /** `spot` gives where banners hang (their top middle) and how wide they may be. */
  layout(spot: () => { x: number; y: number; maxW: number }): void {
    this.spot = spot;
  }

  show(text: string, color = C['gold-4']): void {
    // Drop repeats of the banner showing now or already waiting.
    if (text === this.current || this.queue.some((q) => q.text === text)) return;
    this.queue.push({ text, color });
    if (!this.busy) void this.next();
  }

  private async next(): Promise<void> {
    const item = this.queue.shift();
    if (!item) {
      this.busy = false;
      this.current = '';
      return;
    }
    this.busy = true;
    this.current = item.text;
    while (this.hold()) await clock.wait(0.25);
    const spot = this.spot();
    const c = new Container();
    const t = new PixelText(F.body, item.text, { align: 'center', color: item.color, maxWidth: Math.min(300, spot.maxW - 20), leading: -4 });
    const bw = t.textWidth + 20;
    const bh = 7 + t.font.cap + (t.lineCount - 1) * (t.font.lineHeight - 4) + 8;
    const g = new Graphics();
    box(g, -Math.floor(bw / 2), 0, bw, bh, C['ink-1'], 2);
    box(g, -Math.floor(bw / 2) + 1, 1, bw - 2, bh - 2, C['ink-2'], 1);
    g.rect(-Math.floor(bw / 2) + 2, 1, bw - 4, 1).fill(C['lavender-2']);
    t.position.set(0, 7 - t.font.capTop);
    c.addChild(g, t);
    const y0 = spot.y;
    c.position.set(spot.x, y0 - 6);
    c.alpha = 0;
    this.addChild(c);
    void clock.tween(c, { alpha: 1 }, 0.1);
    await clock.tween(c, { y: y0 }, 0.22, { ease: ease.outBack });
    await clock.wait(this.queue.length > 0 ? 0.9 : 1.6);
    await clock.tween(c, { alpha: 0, y: y0 - 6 }, 0.18, { ease: ease.inQuad });
    c.destroy({ children: true });
    void this.next();
  }
}
