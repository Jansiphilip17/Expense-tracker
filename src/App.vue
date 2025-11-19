<template>
  <div class="container">
    <h1>Personal Expense Tracker</h1>

    <AddTransaction @added="loadData" />

    <TransactionList :transactions="transactions" @deleted="loadData" />
  </div>
</template>

<script>
import axios from "axios";
import AddTransaction from "./components/AddTransaction.vue";
import TransactionList from "./components/TransactionList.vue";

export default {
  components: { AddTransaction, TransactionList },

  data() {
    return {
      transactions: [],
    };
  },

  methods: {
    async loadData() {
      const res = await axios.get("http://localhost:8000/transactions/");
      this.transactions = res.data;
    },
  },

  mounted() {
    this.loadData();
  },
};
</script>
