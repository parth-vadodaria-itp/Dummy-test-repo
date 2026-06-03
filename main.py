function addTax(price) {
  return price + 10;
}

function applyDiscount(price) {
  return price - 5;
}

function calculateFinalPrice(price) {
  let taxedPrice = addTax(price);
  let finalPrice = applyDiscount(taxedPrice);
  return finalPrice;
}

console.log(calculateFinalPrice(100));