import { createApp, h } from 'vue';
import { en, ru } from '@nuxt/ui/locale';
import { UApp } from './ui';
import CartItem from './CartItem.vue';
import './demo.css';

const isRussian = document.documentElement.lang.toLowerCase().split('-')[0] === 'ru';

createApp({
  name: 'VueTweakPlayground',
  render: () => h(
    UApp,
    { locale: isRussian ? ru : en, toaster: null, portal: '#playground', tooltip: { delayDuration: 200 } },
    () => h(CartItem, { ru: isRussian }),
  ),
}).mount('#playground');
