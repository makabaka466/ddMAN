import { createRouter, createWebHistory } from "vue-router";

import HomePage from "../pages/HomePage.vue";
import SystemStatusPage from "../pages/SystemStatusPage.vue";

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: "/",
      name: "home",
      component: HomePage
    },
    {
      path: "/system",
      name: "system-status",
      component: SystemStatusPage
    }
  ]
});

export default router;
