# PharmaChain: Counterfeit Medicine Prevention System (Blockchain PoC)

## Concept & Overview

PharmaChain is a proof-of-concept decentralized application designed to combat the global challenge of counterfeit medicines by leveraging blockchain technology. It integrates multiple stakeholders — Manufacturers, Distributors, Regulators, and Consumers — forming a trusted supply chain where medicine batches can be registered, tracked, recalled, and authenticated securely and transparently.

---

## Planning & Features

### Stakeholders & Dashboards
- **Manufacturer:** Registers medicine batches by recording unique batch numbers, product names, and expiry dates on the blockchain.
- **Distributor / Pharmacy:** Transfers medicine batches to new owners along the supply chain, updating ownership records immutably.
- **Regulator:** Monitors batches and issues recalls on suspicious or harmful products, setting flags on the blockchain.
- **Consumer:** Verifies authenticity by scanning or entering batch codes to ensure medicines are genuine, not expired, and not recalled.

### Workflow
- Manufacturer enters new batches, marking them as authentic.
- Distributors transfer ownership as medicines move through the supply chain.
- Regulators may recall batches; this information is visible to all stakeholders.
- Consumers validate products through the blockchain, avoiding dangerous fake or expired medicines.

### Technical Stack
- Backend built with **Python Flask**, handling authentication, role-based routing, and blockchain API endpoints.
- Frontend built with **Bootstrap 5**, vanilla **JavaScript**, and responsive design principles.
- Blockchain logic simulated with Python dictionaries as a PoC, showcasing transparent immutable record-keeping.
- Secure session management and password hashing provide user authentication.

---

## Execution & Project Structure

- The application is a single Flask project with templated HTML pages serving dashboards tailored to each stakeholder role.
- Interactive JavaScript calls backend REST API endpoints to register batches, transfer ownership, recall products, and verify authenticity.
- Responsive green and white thematic UI promotes clarity and trust, with modern headers, footers, and UI elements built for usability.

### Folder Structure

pharmachain/
├── backend.py # Flask backend including user auth, APIs, blockchain logic
├── requirements.txt # Python dependencies (Flask, Werkzeug, etc.)
├── templates/ # HTML dashboard and login templates
│ ├── login.html
│ ├── manufacturer_dashboard.html
│ ├── distributor_dashboard.html
│ ├── regulator_dashboard.html
│ └── consumer_dashboard.html
├── static/
│ ├── css/
│ │ └── style.css # Shared styles with futuristic green/white design
│ ├── js/
│ │ ├── common.js # Shared JS utilities for API calls and UI updates
│ │ ├── manufacturer.js # Manufacturer dashboard interaction handlers
│ │ ├── distributor.js # Distributor dashboard interaction handlers
│ │ ├── regulator.js # Regulator dashboard handlers
│ │ └── consumer.js # Consumer authenticity check handlers
├── README.md # This documentation file

text

---

## Future Improvements & Gaps

- **Real Blockchain Integration:** Currently, the blockchain is a Python dictionary simulating ledger immutability. Future work can integrate real blockchain clients like Ethereum with Web3.py or Ethers.js and a smart contract for true decentralized immutability.
- **Enhanced Security:** Add features like 2FA, secure HTTPS, and improved session management.
- **User Management:** Expand roles with admin controls and comprehensive permission policies.
- **Scalability:** Introduce a real database (e.g., PostgreSQL) and caching layers for production readiness.
- **Batch Tracking with IoT:** Integrate IoT sensors for physical tracking of medicine in the supply chain.
- **Mobile App Integration:** Provide a consumer mobile application supporting QR code scanning for batch verification.
- **Audit & Analytics:** Add dashboards for regulators and manufacturers analyzing supply chain trends and fraud detection.

---

## Setup & Running Locally

1. Clone the repo and navigate to project folder.
2. Create a virtual environment:

python -m venv venv
source venv/bin/activate # macOS/Linux
.\venv\Scripts\activate # Windows PowerShell

text

3. Install dependencies:

pip install -r requirements.txt

text

4. Run the Flask app:

python backend.py

text

5. Open http://127.0.0.1:5000 in a browser and log in with provided demo users (see backend.py users dict).

---

## Contributions & Feedback

Contributions are welcome! Please fork, improve, and submit pull requests to enhance features, security, or UI.

For feedback or questions, open an issue or contact the maintainer.

---

## License

This project is distributed under the MIT License.

---

Thank you for exploring PharmaChain — building a safe, trustworthy medicine supply chain powered by blockchain innovation.
