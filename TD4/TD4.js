// Exercice 3 : Mettre à « expiré » un panier inactif
db.carts.find({
  state: "active",
  modifiedOn: { $lt: new Date(Date.now() - 30 * 60 * 1000) }
}).forEach(function(cart) {
  db.inventories.find({
    "reservations.cartId": cart._id
  }).forEach(function(inventory) {
    const restoredQuantity = inventory.reservations
      .filter(function(reservation) {
        return reservation.cartId === cart._id;
      })
      .reduce(function(total, reservation) {
        return total + reservation.qte;
      }, 0);

    db.inventories.updateOne(
      { _id: inventory._id },
      {
        $inc: { quantity: restoredQuantity },
        $pull: {
          reservations: { cartId: cart._id }
        }
      }
    );
  });

  db.carts.updateOne(
    { _id: cart._id },
    { $set: { state: "expired" } }
  );
});
