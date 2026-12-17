// Orthographic section drawing. Local x/z axes lie on the keyboard plane.
// Project vertical travel separately, so the stem never leans as the view rotates.
type Context = CanvasRenderingContext2D
type Paint = string | CanvasGradient
type Material = { color: string, ru: string, en: string, wall: string[], top: string[] }

export const materials: Material[] = [
  { color: '#62e4b7', ru: 'Мята', en: 'Mint', wall: ['#1f766a', '#34b891', '#15524d', '#0b3736'], top: ['#cbfff3','#72edc3','#46bf9d','#9df5d9'] },
  { color: '#afa5ff', ru: 'Сирень', en: 'Lilac', wall: ['#594cac', '#8b79e8', '#493589','#281e53'], top: ['#efeaff','#b0a3ff','#8774df','#cbc5ff'] },
  { color: '#ff956b', ru: 'Мандарин', en: 'Tangerine', wall: ['#aa4434','#e26e43','#a4371a','#5b261f'], top: ['#fff2d3','#ff996c','#e36c46','#ffc495'] },
  { color: '#e4eceb', ru: 'Фарфор', en: 'Porcelain', wall: ['#8497a2','#bacacf','#596c7c','#364459'], top: ['#ffffff','#e6eef0','#bcccd5','#f6fbff'] },
]

function square(ctx: Context, radius: number, corner: number, color: Paint) {
  ctx.beginPath()
  ctx.roundRect(-radius, -radius, radius * 2, radius * 2, corner)
  ctx.fillStyle = color
  ctx.fill()
}

function gradient(ctx: Context, axis: [number,number,number,number], stops: [number,string][]) {
  const fill = ctx.createLinearGradient(...axis)
  for (const [at, color] of stops) fill.addColorStop(at, color)
  return fill
}

function badge(ctx: Context, lit: boolean, iris: boolean) {
  ctx.fillStyle = '#0d3438'
  ctx.fill(new Path2D('M-23 -16 H-11 L6 17 H-6 Z'))
  ctx.fillStyle = '#0a1922'
  ctx.fill(new Path2D('M11 -16 H23 L6 17 H-6 Z'))
  ctx.translate(11, -4)
  const thumb = iris ? '#59eabe' : '#a397ff'
  for (const [r, fill] of [[9.5, '#0a1922'], [6.6, lit ? thumb : '#455562'], [2.2, lit ? '#fff' : '#93a5ad']] as const) {
    ctx.beginPath()
    ctx.arc(0, 0, r, 0, Math.PI * 2)
    ctx.fillStyle = fill
    ctx.fill()
  }
}

function key(ctx: Context, material: Material, lit: boolean, travel: number, lift: number, cos: number, sin: number) {
  const [shadow, light, shade, dark] = material.wall
  const [rim, surface, inner, reflection] = material.top
  ctx.save()
  // Local axes are rotated. Cancel yaw for a vertical key press.
  const up = (distance: number) => ctx.translate(-sin * lift * distance, -cos * lift * distance)
  square(ctx, 48.5, 10, '#040a0c')
  up(1.5)
  square(ctx, 48.5, 10, lit ? material.color : '#1a2933')
  up(1.4)
  square(ctx, 48, 10, '#111e24')
  up(travel)
  square(ctx, 49.5, 10, dark)
  up(2)
  // The left wall faces the key light, the front rolls off into shadow.
  for (let i = 0; i < 36; i++) {
    up(.9)
    const radius = 50 - i * .24
    const side = gradient(ctx, [-radius,0,radius,0], [
      [0, light],[.032, surface],[.06, light],[.14, shadow],[.72, shade],[.98,dark],[1,shade]
    ])
    square(ctx, radius, 10.5, side)
    const bounce = lit ? (1 - i / 36) ** 4 : 0
    ctx.globalAlpha = .24 * bounce
    square(ctx, radius, 10.5, surface)
    ctx.globalAlpha = 1
  }
  const edge = gradient(ctx, [-28,-40,33,36], [[0,'#fff'],[.33,rim],[.66,surface],[1,shade]])
  for (let i = 0; i < 5; i++) {
    up(.86)
    square(ctx, 41.6 - i * i * .22, 10, edge)
  }
  square(ctx, 37.5, 9.8, gradient(ctx, [-23,-40,20,39], [[0,rim],[.35,surface],[1,reflection]]))
  square(ctx, 35.8, 8.8, gradient(ctx, [31,-35,0,35], [[0,inner],[.46,surface],[1,reflection]]))
  badge(ctx, lit, material === materials[1])
  ctx.restore()
}

export function drawKeys(canvas: HTMLCanvasElement, count: number, tint: number, lit: boolean, x: number, y: number, press: number, rise: number) {
  const ctx = canvas.getContext('2d')
  if (!ctx) return
  const { width, height } = canvas
  const material = materials[tint]
  const columns = count > 4 ? 3 : Math.min(count, 2)
  const rows = Math.ceil(count / columns)
  const pitch = .78 + y * .13
  const yaw = -.37 + x * .16
  const cos = Math.cos(yaw), sin = Math.sin(yaw), slope = Math.sin(pitch)
  const lift = Math.cos(pitch) / slope
  const unit = Math.min(width / (columns * 120 + 50), height / (rows === 1 ? (count === 1 ? 145 : 176) : 265))
  const points = Array.from({length: count}, (_, i) => {
    const row = Math.floor(i / columns)
    const dx = (i % columns - (Math.min(columns, count - row * columns) - 1) / 2) * 112
    const dz = (row - (rows - 1) / 2) * 112
    return { i, left: dx * cos - dz * sin, depth: (dx * sin + dz * cos) * slope }
  }).sort((a,b) => a.depth - b.depth)

  ctx.clearRect(0,0,width,height)
  ctx.save()
  ctx.translate(width / 2, height / 2 + 16 * unit)
  ctx.scale(unit, unit)
  for (const {left, depth} of points) {
    ctx.save()
    ctx.translate(left, depth + 4)
    ctx.scale(1, .64)
    const cast = ctx.createRadialGradient(0,0,20,0,0,92)
    cast.addColorStop(0, '#000')
    cast.addColorStop(.4, lit ? material.color + '58' : '#000b')
    cast.addColorStop(1, lit ? material.color + '00' : '#0000')
    ctx.fillStyle = cast
    ctx.fillRect(-96,-96,192,192)
    ctx.restore()
  }
  for (const {i, left, depth} of points) {
    ctx.save()
    ctx.transform(cos, sin * slope, -sin, cos * slope, left, depth)
    key(ctx, material, lit, 9 - press * 8 + (i === count - 1 ? rise : 0), lift, cos, sin)
    ctx.restore()
  }
  ctx.restore()
}
