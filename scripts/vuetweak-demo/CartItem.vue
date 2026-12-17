<template>
  <div class="preview">
    <div class="frame-trail"><span>iframe</span> Checkout <i>›</i> <span>iframe</span> CartItem <strong>Vue 3</strong></div>
    <KeyScene :quantity="units" :tint="tint" :lit="backlight" :label="t('Нажать клавиши и переключить подсветку', 'Press keys to toggle backlight')" @toggle="change('backlight', !backlight)" />
    <div class="bill">
      <div>
        <strong>{{ t('Клавиши V', 'V keycaps') }}</strong>
        <span><output id="units">{{ units }}</output> × $12</span>
      </div>
      <output id="total" :aria-label="t('Сумма', 'Subtotal')"><b :key="units">${{ units * 12 }}</b></output>
    </div>
  </div>
  <div class="panel">
    <div class="panel-bar">
      <img :src="ru ? '../mark.svg' : './mark.svg'" width="32" height="32" alt="">
      <strong>VueTweak</strong>
      <span> / CartItem</span>
      <UButton id="undo" :disabled="!history.length" @click="undo">
        <svg aria-hidden="true" viewBox="0 0 24 24"><path d="M9 5 3 11l6 6M4 11h10a7 7 0 0 1 7 7"/></svg>
        {{ t('Отменить','Undo') }}
      </UButton>
    </div>
    <div class="row" :class="{changed: active === 'quantity'}">
      <code>setup.<b>quantity</b></code>
      <div class="stepper">
        <UButton id="subtract" :disabled="units <= 1" :aria-label="t('Уменьшить количество','Decrease quantity')" @click="change('quantity', units - 1)">−</UButton>
        <output id="quantity" aria-label="quantity">{{ units }}</output>
        <UButton id="add" :disabled="units >= 6" :aria-label="t('Увеличить количество','Increase quantity')" @click="change('quantity', units + 1)">+</UButton>
      </div>
    </div>
    <div class="row" :class="{changed: active === 'color'}">
      <code>setup.<b>color</b></code>
      <div class="swatches" role="group" :aria-label="t('Цвет клавиш', 'Keycap color')">
        <UButton v-for="(material, index) in materials" :key="material.en" :aria-label="t(material.ru, material.en)"
          :aria-pressed="tint === index" :style="{ '--swatch': material.color }" @click="change('color', material.en.toLowerCase())">
          <span></span>
        </UButton>
      </div>
    </div>
    <div class="row" :class="{changed: active === 'backlight'}">
      <code>setup.<b>backlight</b></code>
      <label for="light">{{ backlight }}</label>
      <USwitch id="light" :model-value="backlight" :aria-label="t('Подсветка', 'Backlight')" @update:model-value="change('backlight', $event)" />
    </div>
  </div>
</template>

<script lang="ts">
import { computed, defineComponent, ref } from 'vue'
import { UButton, USwitch } from './ui'
import KeyScene from './KeyScene.vue'
import { materials } from './keycaps'

// Explicit setup bindings keep the three fields available in the production inspector.
// An inlined render closure would hide them inside the compiled template.
export default defineComponent({
  name: 'CartItem',
  components: { KeyScene, UButton, USwitch },
  props: { ru: Boolean },
  setup(props) {
    const t = (ru: string, en: string) => props.ru ? ru : en

    const quantity = ref(2)
    const color = ref('mint')
    const backlight = ref(true)
    const fields = { quantity, color, backlight }
    const units = computed(() => Math.max(1, Math.min(6, Math.round(Number(quantity.value)) || 1)))
    const tint = computed(() => Math.max(0, materials.findIndex(m => m.en.toLowerCase() === color.value)))
    type Key = keyof typeof fields
    type Edit = { key: Key, previous: number | string | boolean }
    const history = ref<Edit[]>([])
    const active = computed(() => history.value.at(-1)?.key)

    function change<K extends Key>(key: K, value: typeof fields[K]['value']) {
      const field = fields[key]
      if (field.value === value) return
      history.value.push({ key, previous: field.value })
      if (history.value.length > 100) history.value.shift()
      field.value = value
    }
    function undo() {
      const edit = history.value.pop()
      if (edit) fields[edit.key].value = edit.previous
    }
    return { quantity, color, backlight, units, tint, materials, history, active, change, undo, t }
  },
})
</script>
