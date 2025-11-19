<template>
  <form @submit.prevent="addTransaction">
    <input v-model="title" placeholder="Title" required />
    <input v-model="amount" type="number" placeholder="Amount" required />
    <input v-model="category" placeholder="Category" required />
    <input v-model="date" type="date" required />

    <button>Add</button>
  </form>
</template>

<script>
import axios from "axios";

export default {
  data() {
    return {
      title: "",
      amount: "",
      category: "",
      date: "",
    };
  },

  methods: {
    async addTransaction() {
      await axios.post("http://localhost:8000/transactions/", {
        title: this.title,
        amount: parseFloat(this.amount),
        category: this.category,
        date: this.date,
      });

      this.$emit("added");
      this.title = "";
      this.amount = "";
      this.category = "";
      this.date = "";
    },
  },
};
</script>
