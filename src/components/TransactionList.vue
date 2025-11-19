<template>
  <table>
    <tr>
      <th>Title</th>
      <th>Amount</th>
      <th>Category</th>
      <th>Date</th>
      <th>Action</th>
    </tr>

    <tr v-for="item in transactions" :key="item.id">
      <td>{{ item.title }}</td>
      <td>{{ item.amount }}</td>
      <td>{{ item.category }}</td>
      <td>{{ item.date }}</td>
      <td>
        <button @click="deleteItem(item.id)">Delete</button>
      </td>
    </tr>
  </table>
</template>

<script>
import axios from "axios";

export default {
  props: ["transactions"],

  methods: {
    async deleteItem(id) {
      await axios.delete(`http://localhost:8000/transactions/${id}`);
      this.$emit("deleted");
    },
  },
};
</script>
