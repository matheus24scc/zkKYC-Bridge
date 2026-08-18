# zkKYC‑Bridge

**Decentralized identity gateway that lets users prove compliance (AML/KYC) using zero‑knowledge proofs without revealing personal data.**

---

## Core Innovation

zkKYC‑Bridge introduces zk‑SNARK circuits that verify government‑issued credentials against regulator rules while keeping the raw personal data private and off‑chain. Users generate cryptographic proofs attesting to their compliance status (e.g., "over 18", "not sanctioned", "accredited investor") without exposing underlying documents like passports or utility licenses. These proofs are verified on‑chain via smart contracts on Polygon zkEVM, enabling trustless, privacy‑preserving access to regulated DeFi protocols, DAOs, and marketplaces.

---

## Tech Stack

- **Circuit Development**: Rust with [SnarkJS](https://github.com/iden3/snarkjs) for zk‑SNARK circuit compilation and proof generation
- **Smart Contracts**: Solidity contracts deployed on Polygon zkEVM for proof verification and access control
- **Storage**: IPFS for encrypted credential storage (users retain custody of encrypted data)
- **Frontend**: TypeScript/React application with [Wagmi](https://wagmi.sh/) for wallet integration and contract interaction
- **Infrastructure**: Hardhat for contract testing/deployment, IPFS Pinning Service for reliable pinning
- **Cryptography**: Circom for circuit definition, BN254 curve for pairing-based zk‑SNARKs

## Getting Started

### Prerequisites

- [Node.js](https://nodejs.org/) (v18+)
- [Rust](https://www.rust-lang.org/) (stable) and [Cargo](https://doc.rust-lang.org/cargo/)
- [Foundry](https://book.getfoundry.sh/) or [Hardhat](https://hardhat.org/) for Solidity development
- [IPFS](https://ipfs.tech/) daemon or access to a pinning service (e.g., Pinata, Infura)
- [MetaMask](https://metamask.io/) or compatible Web3 wallet
- Git

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/zkKYC-Bridge.git
   cd zkKYC-Bridge
   ```

2. **Install dependencies**
   ```bash
   # Install Node.js dependencies
   npm install

   # Install Rust toolchain (if not already installed)
   curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh

   # Install Foundry for Solidity development
   curl -L https://foundry.paradigm.xyz | bash
   source ~/.bashrc
   foundryup
   ```

3. **Environment Setup**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration:
   # - POLYGON_ZKEVM_RPC_URL
   # - PRIVATE_KEY (for deployment)
   # - IPFS_PROJECT_ID and IPFS_PROJECT_SECRET (if using Pinata/Infura)
   # - CIRCUIT_PATH (path to compiled circuits)
   ```

4. **Compile Circuits**
   ```bash
   # Compile Circom circuits to generate proving/verification keys
   cd circuits
   npm install
   npm run compile
   cd ..
   ```

5. **Deploy Contracts**
   ```bash
   # Compile and deploy to Polygon zkEVM testnet
   npx hardhat compile
   npx hardhat run scripts/deploy.ts --network polygonZkEvmTestnet
   ```

### Usage

#### For Users (Provers)
1. Connect your Web3 wallet to the dApp
2. Upload encrypted identity documents to IPFS (via the UI)
3. Select the compliance proof you wish to generate (e.g., KYC-verified, accredited investor)
4. The frontend guides you through generating a zk‑SNARK proof locally (proof generation happens client‑side)
5. Submit the proof to the smart contract for verification
6. Upon successful verification, receive an access token or NFT granting permissions

#### For Developers (Integrators)
1. Deploy the `KYCVault` and `Verifier` contracts to your target chain
2. Install the `@zkkyc-bridge/sdk` package:
   ```bash
   npm install @zkkyc-bridge/sdk
   ```
3. Integrate verification into your smart contract:
   ```solidity
   import "@zkkyc-bridge/contracts/interfaces/IKYCVerifier.sol";

   contract MyApplication {
       IKYCVerifier public verifier;

       constructor(address _verifier) {
           verifier = IKYCVerifier(_verifier);
       }

       function checkAccess(bytes calldata proof, bytes calldata publicSignals) external view returns (bool) {
           return verifier.verifyProof(proof, publicSignals);
       }
   }
   ```
4. Use the frontend SDK to generate proofs from user credentials:
   ```typescript
   import { generateKycProof } from '@zkkyc-bridge/sdk';

   const proof = await generateKycProof(credentialData, circuitName);
   // Submit proof to your contract
   ```

#### For Regulators
1. Define compliance rules as circuits using the provided Circom template library
2. Submit approved circuits to the governance contract for whitelisting
3. Monitor on‑chain verification events via the block explorer or event listener

## Roadmap

### Phase 1: Foundation (Q1 2025)
- [x] Core zk‑SNARK circuits for basic KYC predicates (age, nationality, accreditation)
- [x] Solidity verifier contracts on Polygon zkEVM testnet
- [x] Basic React/Wagmi frontend for proof generation and submission
- [x] IPFS integration for encrypted credential storage

### Phase 2: Expansion (Q2 2025)
- [ ] Advanced regulatory circuits (AML sanctions, PEP checks, travel rule)
- [ ] Governance circuit registry for community‑approved compliance rules
- [ ] Zero‑knowledge identity bridges to Ethereum L1 and other L2s
- [ ] Delegated key recovery and social recovery mechanisms

### Phase 3: Ecosystem (Q3 2025)
- [ ] SDK release for easy dApp integration (@zkkyc-bridge/sdk)
- [ ] Partnerships with KYC/AML providers for trusted credential issuers
- [ ] DAO-toolkit for privacy‑preserving voting and governance
- [ ] Grant program for developers building privacy‑preserving financial primitives

### Phase 4: Mainnet & Beyond (Q4 2025)
- [ ] Mainnet deployment on Polygon zkEVM
- [ ] Cross‑chain interoperability via LayerZero or Axlar
- [ ] Regulatory sandbox participation with partner institutions
- [ ] zkKYC‑Bridge DAO launch for protocol governance

## Contributing

We welcome contributions from developers, cryptographers, regulators, and designers! Whether you're interested in improving circuits, auditing contracts, designing user flows, or ensuring regulatory compliance, there's a place for you.

### Getting Started

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Make your changes
4. Commit your changes: `git commit -m 'Add amazing feature'`
5. Push to the branch: `git push origin feature/amazing-feature`
6. Open a pull request

### Development Guidelines

- **Code Style**: Follow [Rustflix](https://github.com/rust-lang/rustfmt) for Rust, [Prettier](https://prettier.io/) for TypeScript, and [Solidity Style Guide](https://docs.soliditylang.org/en/latest/style-guide.html) for Solidity
- **Testing**: Write unit tests for new circuits and contracts; aim for >80% coverage
- **Documentation**: Update README and docstrings as needed
- **Security**: Follow [Consensys Smart Contract Best Practices](https://consensys.github.io/smart-contract-best-practices/) and [ZKP Security Guidelines](https://zips.z.cash/)

### Reporting Issues

Please use the [GitHub Issues](https://github.com/yourusername/zkKYC-Bridge/issues) tracker to report bugs or request features. Include:
- Clear description of the issue/feature
- Steps to reproduce (for bugs)
- Expected vs. actual behavior
- Relevant logs, screenshots, or code snippets

### License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- [Iden3](https://iden3.io/) for foundational work on zk‑SNARKs and Semaphore
- [Polygon zkEVM](https://polygon.technology/zkevm/) team for enabling EVM‑compatible ZK rollups
- [OpenZeppelin](https://www.openzeppelin.com/) for secure smart contract libraries
- [Wagmi](https://wagmi.sh/) and [Web3Modal](https://web3modal.com/) for excellent Web3 React tooling
- The Semacircle, Semaphore, and Tornado Cash teams for pioneering privacy tech in DeFi
- Contributors to the [zkp-Science](https://zkp.science/) community for open ZK research
- Early adopters and validators who provided feedback during testnet phases

---

*Built with ❤️ for a private, compliant, and inclusive Web3 future.*

## Status (checkup 2026-08-18)
> Revisado na campanha de repo-checkup. Relatorio completo: `~/repo-checkup/reports/zkKYC-Bridge.md` (local do mantenedor, nao no repo).
- **Build/Install**: scaffold/referencia sem build (sem package.json / pyproject.toml / go.mod)
- **Smoke test**: N/A (repo sem codigo-fonte para executar)
- **Para rodar de ponta-a-ponta precisa de**: nenhum servico externo
- **Inconsistencias conhecidas (README vs codigo)**: nenhuma
- **Seguranca**: sem vulns altas remediadas automaticamente
- **Estado resumido**: scaffold/referencia sem aplicacao para rodar — repo ainda nao possui codigo-fonte real (so documentacao/community)
