import os
import shutil

# Base directory
base_dir = 'novaguard-website'
os.makedirs(base_dir, exist_ok=True)
os.makedirs(f'{base_dir}/src/components', exist_ok=True)
os.makedirs(f'{base_dir}/src/pages', exist_ok=True)
os.makedirs(f'{base_dir}/public/images', exist_ok=True)

# Files content
files_content = {
    # Config files
    'vite.config.js': '''import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
export default defineConfig({ plugins: [react()], base: "./" });''',

    'package.json': '''{
  "name": "novaguard-website",
  "version": "1.0.0",
  "scripts": {
    "dev": "vite",
    "build": "vite build",
    "preview": "vite preview"
  },
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "react-router-dom": "^6.14.0"
  },
  "devDependencies": {
    "vite": "^5.0.0",
    "tailwindcss": "^3.3.3",
    "postcss": "^8.4.26",
    "autoprefixer": "^10.4.14"
  }
}''',

    'tailwind.config.js': '''export default {
  content: ["./index.html","./src/**/*.{js,jsx,ts,tsx}"],
  theme: { extend:{} },
  plugins: [],
}''',

    'postcss.config.js': 'export default { plugins: { tailwindcss:{}, autoprefixer:{} } }',

    # CSS
    'src/index.css': '@tailwind base;\n@tailwind components;\n@tailwind utilities;',

    # Entry
    'src/index.jsx': '''import React from "react";
import ReactDOM from "react-dom/client";
import App from "./App";
import "./index.css";

ReactDOM.createRoot(document.getElementById("root")).render(
  <React.StrictMode><App /></React.StrictMode>
);''',

    # App.jsx
    'src/App.jsx': '''import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import Navbar from "./components/Navbar";
import Footer from "./components/Footer";
import Home from "./pages/Home";
import Product from "./pages/Product";
import Cart from "./pages/Cart";
import About from "./pages/About";
import Contact from "./pages/Contact";

function App() {
  return (
    <Router>
      <Navbar />
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/product" element={<Product />} />
        <Route path="/cart" element={<Cart />} />
        <Route path="/about" element={<About />} />
        <Route path="/contact" element={<Contact />} />
      </Routes>
      <Footer />
    </Router>
  );
}
export default App;''',

    # Navbar with cart count
    'src/components/Navbar.jsx': '''import { Link, useLocation } from "react-router-dom";
import { useEffect, useState } from "react";

export default function Navbar() {
  const [cartCount, setCartCount] = useState(0);
  const location = useLocation();

  useEffect(() => {
    const cart = JSON.parse(localStorage.getItem("cart") || "[]");
    const totalItems = cart.reduce((acc, item) => acc + item.quantity, 0);
    setCartCount(totalItems);
  }, [location]);

  return (
    <nav className="bg-gray-100 shadow p-4 flex justify-between items-center">
      <Link to="/" className="text-2xl font-bold text-gray-800">NovaGuard</Link>
      <div className="space-x-6 flex items-center">
        <Link to="/" className="hover:text-blue-600">Home</Link>
        <Link to="/product" className="hover:text-blue-600">Product</Link>
        <Link to="/about" className="hover:text-blue-600">About</Link>
        <Link to="/contact" className="hover:text-blue-600">Contact</Link>
        <Link to="/cart" className="hover:text-blue-600 flex items-center">
          Cart
          {cartCount > 0 && (
            <span className="ml-1 bg-blue-600 text-white rounded-full px-2 py-0.5 text-sm">{cartCount}</span>
          )}
        </Link>
      </div>
    </nav>
  );
}''',

    # Footer
    'src/components/Footer.jsx': '''import { Link } from "react-router-dom";

export default function Footer() {
  return (
    <footer className="bg-gray-100 mt-12 p-6 flex flex-col md:flex-row justify-between items-center">
      <div className="text-gray-700 mb-4 md:mb-0">
        &copy; {new Date().getFullYear()} NovaGuard. All rights reserved.
      </div>
      <div className="flex space-x-6">
        <Link to="/" className="hover:text-blue-600">Home</Link>
        <Link to="/product" className="hover:text-blue-600">Product</Link>
        <Link to="/about" className="hover:text-blue-600">About</Link>
        <Link to="/contact" className="hover:text-blue-600">Contact</Link>
        <Link to="/cart" className="hover:text-blue-600">Cart</Link>
      </div>
    </footer>
  );
}''',

    # Pages (Home, About, Contact)
    'src/pages/Home.jsx': '''export default function Home() {
  return (
    <div className="min-h-screen flex flex-col items-center justify-center bg-gray-50">
      <h1 className="text-4xl font-bold mb-6">Welcome to NovaGuard</h1>
      <p className="text-gray-700 max-w-xl text-center">
        Protect your home with our smart door security solution, DoorX.
      </p>
    </div>
  );
}''',

    'src/pages/About.jsx': '''export default function About(){
  return (
    <div className="min-h-screen flex flex-col items-center justify-center bg-gray-50">
      <h1 className="text-4xl font-bold mb-6">About NovaGuard</h1>
      <p className="text-gray-700 max-w-2xl text-center">
        NovaGuard is a next-generation home security startup focused on making your home safe, smart, and stylish. Our flagship product, DoorX, combines innovative technology and premium design.
      </p>
    </div>
  );
}''',

    'src/pages/Contact.jsx': '''export default function Contact(){
  return (
    <div className="min-h-screen flex flex-col items-center justify-center bg-gray-50">
      <h1 className="text-4xl font-bold mb-6">Contact Us</h1>
      <p className="text-gray-700 text-center mb-2">Email: support@novaguard.com</p>
      <p className="text-gray-700 text-center">Phone: +91-XXXXXXXXXX</p>
    </div>
  );
}''',

    # Product page
    'src/pages/Product.jsx': '''import { useState } from "react";
import { useNavigate } from "react-router-dom";

export default function Product() {
  const [quantity, setQuantity] = useState(1);
  const navigate = useNavigate();
  const pricePerUnit = 1000;
  const addonPrices = { alarm: 399, camera: 699 };
  const [selectedAddons, setSelectedAddons] = useState({ alarm: false, camera: false });

  const handleAddonChange = (addon) => setSelectedAddons({...selectedAddons, [addon]: !selectedAddons[addon]});
  const totalPrice = () => {
    let total = pricePerUnit * quantity;
    Object.keys(selectedAddons).forEach(a => { if(selectedAddons[a]) total += addonPrices[a] * quantity; });
    return total;
  };

  const handleAddToCart = () => {
    const cart = JSON.parse(localStorage.getItem("cart") || "[]");
    cart.push({ product: "DoorX", quantity, addons: selectedAddons, total: totalPrice() });
    localStorage.setItem("cart", JSON.stringify(cart));
    navigate("/cart");
  };

  return (
    <div className="min-h-screen flex flex-col items-center justify-center bg-gray-50 p-6">
      <h1 className="text-4xl font-bold mb-6">DoorX Product</h1>
      <img src="/images/doorx-3d.png" alt="DoorX 3D Render" className="w-1/3 mb-4"/>
      <p className="text-gray-700 text-center mb-4">Smart door security device for your home.</p>

      <div className="mb-4">
        <label className="mr-2">Quantity:</label>
        <input type="number" min="1" value={quantity} onChange={(e)=>setQuantity(parseInt(e.target.value))} className="border rounded px-2 py-1 w-20"/>
      </div>

      <div className="mb-4">
        <label className="mr-4"><input type="checkbox" checked={selectedAddons.alarm} onChange={()=>handleAddonChange("alarm")} /> Alarm (+₹399)</label>
        <label><input type="checkbox" checked={selectedAddons.camera} onChange={()=>handleAddonChange("camera")} /> Camera (+₹699)</label>
      </div>

      <div className="text-xl font-semibold mb-4">Total: ₹{totalPrice()}</div>
      <button onClick={handleAddToCart} className="bg-blue-600 text-white px-6 py-2 rounded hover:bg-blue-700">Add to Cart</button>
    </div>
  );
}''',

    # Cart page
    'src/pages/Cart.jsx': '''import { useState, useEffect } from "react";

export default function Cart() {
  const [cartItems, setCartItems] = useState([]);
  const [orderPlaced, setOrderPlaced] = useState(false);

  useEffect(() => {
    const cart = JSON.parse(localStorage.getItem("cart") || "[]");
    setCartItems(cart);
  }, []);

  const handleClearCart = () => {
    localStorage.removeItem("cart");
    setCartItems([]);
    setOrderPlaced(false);
  };

  const handleCheckout = () => {
    alert("Order placed successfully! Pay on Delivery selected.");
    setOrderPlaced(true);
    localStorage.removeItem("cart");
    setCartItems([]);
  };

  return (
    <div className="min-h-screen p-6 bg-gray-50">
      <h1 className="text-4xl font-bold mb-6">Your Cart</h1>

      {orderPlaced && (
        <div className="mb-4 p-4 bg-green-100 text-green-800 rounded">
          Thank you! Your order has been placed.
        </div>
      )}

      {cartItems.length === 0 ? (
        <p className="text-gray-700">Your cart is empty.</p>
      ) : (
        <div className="space-y-4">
          {cartItems.map((item, idx) => (
            <div key={idx} className="border p-4 rounded bg-white flex justify-between items-center">
              <div>
                <h2 className="font-bold">{item.product}</h2>
                <p>Quantity: {item.quantity}</p>
                <p>Addons: {Object.keys(item.addons).filter(a => item.addons[a]).join(", ") || "None"}</p>
              </div>
              <div className="text-lg font-semibold">₹{item.total}</div>
            </div>
          ))}

          <div className="flex space-x-4 mt-4">
            <button onClick={handleCheckout} className="bg-blue-600 text-white px-6 py-2 rounded hover:bg-blue-700">Pay on Delivery</button>
            <button onClick={handleClearCart} className="bg-red-600 text-white px-6 py-2 rounded hover:bg-red-700">Clear Cart</button>
          </div>
        </div>
      )}
    </div>
  );
}''',

    # Redirects for SPA routing
    'public/_redirects': '/*    /index.html   200\n'
}

# Write all files
for path, content in files_content.items():
    full_path = os.path.join(base_dir, path.replace('/', os.sep))
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, 'w', encoding='utf-8') as f:
        f.write(content)

# Placeholder images
with open(f'{base_dir}/public/images/doorx-hero.png', 'wb') as f: f.write(b'')
with open(f'{base_dir}/public/images/doorx-3d.png', 'wb') as f: f.write(b'')

# Create ZIP
shutil.make_archive('novaguard-website', 'zip', base_dir)
print("✅ NovaGuard deploy-ready website ZIP created as 'novaguard-website.zip'.")
