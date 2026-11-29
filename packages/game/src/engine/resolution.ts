/**
 * The resolution manager (docs/tech/03, "Pixel grid and resolution").
 *
 * One art pixel is always a whole block of device pixels. The logical view grows
 * with the screen instead of stretching.
 *
 * - A screen held upright (a phone) needs at least 360x420 art pixels, so the 360-wide
 *   tower fills the width and the floors stack above it.
 * - A wide screen aims for a view 540 or more art pixels tall, so at least four floors show:
 *   1080p plays at 2x, 1440p at 2x, 4K at 4x. A window too short for that at 2x keeps 2x with
 *   a shorter view (720p shows 640x360), and only a window under 720 pixels tall drops to 1x.
 * - An art pixel is never smaller than one CSS pixel when a larger one fits, so a phone held
 *   sideways keeps its big pixels.
 */
export interface View {
  /** Logical size in art pixels. */
  w: number;
  h: number;
  /** Device pixels per art pixel. */
  scale: number;
  dpr: number;
  /** A narrow view: HUD top and bottom, tower full width. */
  tall: boolean;
}

/** The view height a wide screen aims for, in art pixels. */
const WIDE_H = 540;

export function computeView(cssW: number, cssH: number, dpr: number): View {
  const devW = Math.max(1, Math.round(cssW * dpr));
  const devH = Math.max(1, Math.round(cssH * dpr));
  const portrait = devH > devW;
  let scale: number;
  if (portrait) scale = Math.floor(Math.min(devW / 360, devH / 420));
  else {
    // The most the screen allows at the smallest wide layout, then fewer, larger steps until the
    // view is tall enough; never below 2x where 2x fits, nor below the screen's own pixel ratio.
    const most = Math.floor(Math.min(devW / 600, devH / 360));
    const tall = Math.floor(Math.min(devW / 600, devH / WIDE_H));
    const floor = Math.min(most, Math.max(2, Math.floor(dpr)));
    scale = Math.max(tall, floor);
  }
  scale = Math.max(1, scale);
  const w = Math.floor(devW / scale);
  const h = Math.floor(devH / scale);
  return { w, h, scale, dpr, tall: w < 600 };
}

/** Sizes and places the canvas so every art pixel lands on whole device pixels. */
export function applyView(canvas: HTMLCanvasElement, v: View, cssW: number, cssH: number): void {
  const cw = (v.w * v.scale) / v.dpr;
  const ch = (v.h * v.scale) / v.dpr;
  canvas.style.width = `${cw}px`;
  canvas.style.height = `${ch}px`;
  canvas.style.left = `${Math.floor((cssW - cw) / 2)}px`;
  canvas.style.top = `${Math.floor((cssH - ch) / 2)}px`;
}
