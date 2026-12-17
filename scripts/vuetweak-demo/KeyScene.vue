<template>
  <button type="button" class="scene" :aria-label="label" :aria-pressed="lit"
    @pointermove="aim" @pointerleave="rest" @pointercancel="rest" @click="activate"
    @pointerdown="setPress(1)" @pointerup="setPress(0)" @blur="rest"
    @keydown.space="setPress(1)" @keyup.space="setPress(0)">
    <canvas ref="canvas" aria-hidden="true" />
  </button>
</template>

<script setup lang="ts">
import { onMounted, onUnmounted, ref, watch } from 'vue'
import { drawKeys } from './keycaps'

const props = defineProps<{ quantity: number, tint: number, lit: boolean, label: string }>()
const emit = defineEmits<{ toggle: [] }>()
const canvas = ref<HTMLCanvasElement>()
const reduce = matchMedia('(prefers-reduced-motion: reduce)')
const goal = { x: 0, y: 0, press: 0, rise: 0 }
const pose = { ...goal }
let frame = 0
let last = 0

function draw(time: number) {
  frame = 0
  if (!canvas.value) return
  const speed = reduce.matches ? 1 : 1 - Math.exp(-Math.min(time - last, 32) / 60)
  last = time
  let moving = false
  for (const axis of Object.keys(goal) as (keyof typeof goal)[]) {
    pose[axis] += (goal[axis] - pose[axis]) * speed
    if (Math.abs(goal[axis] - pose[axis]) > .002) moving = true
    else pose[axis] = goal[axis]
  }
  drawKeys(canvas.value, props.quantity, props.tint, props.lit, pose.x, pose.y, pose.press, pose.rise)
  if (moving) schedule()
}
function schedule() {
  if (!frame) frame = requestAnimationFrame(draw)
}
function activate() {
  // A quick tap can begin and end between two animation frames.
  if (!reduce.matches) pose.press = 1
  setPress(0)
  emit('toggle')
}
function setPress(value: number) {
  goal.press = reduce.matches ? 0 : value
  schedule()
}
function rest() {
  goal.x = goal.y = 0
  setPress(0)
}
function aim(event: PointerEvent) {
  if (reduce.matches || event.pointerType !== 'mouse' || !canvas.value) return
  const rect = canvas.value.getBoundingClientRect()
  goal.x = (event.clientX - rect.left) * 2 / rect.width - 1
  goal.y = (event.clientY - rect.top) * 2 / rect.height - 1
  schedule()
}
const observer = new ResizeObserver(([entry]) => {
  if (!canvas.value) return
  const ratio = Math.min(devicePixelRatio, 2)
  canvas.value.width = Math.round(entry.contentRect.width * ratio)
  canvas.value.height = Math.round(entry.contentRect.height * ratio)
  schedule()
})
watch(() => props.quantity, (value, previous) => {
  if (value > previous) pose.rise = 13
  schedule()
})
watch(() => [props.lit, props.tint], schedule)
onMounted(() => {
  if (canvas.value) observer.observe(canvas.value)
  reduce.addEventListener('change', rest)
})
onUnmounted(() => {
  observer.disconnect()
  cancelAnimationFrame(frame)
  reduce.removeEventListener('change', rest)
})
</script>
