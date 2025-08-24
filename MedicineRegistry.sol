// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "@openzeppelin/contracts/access/AccessControl.sol";

contract MedicineRegistry is AccessControl {
    bytes32 public constant MANUFACTURER_ROLE = keccak256("MANUFACTURER_ROLE");
    bytes32 public constant DISTRIBUTOR_ROLE = keccak256("DISTRIBUTOR_ROLE");
    bytes32 public constant REGULATOR_ROLE = keccak256("REGULATOR_ROLE");

    struct Batch {
        string productName;
        uint256 expiryDate; // Unix timestamp
        address owner;
        bool recalled;
    }

    mapping(string => Batch) private batches;

    constructor() {
        _setupRole(DEFAULT_ADMIN_ROLE, msg.sender);
        // Optionally assign the deployer roles here
    }

    function registerBatch(string memory batchNo, string memory productName, uint256 expiryDate) public onlyRole(MANUFACTURER_ROLE) {
        require(batches[batchNo].owner == address(0), "Batch already registered");
        batches[batchNo] = Batch(productName, expiryDate, msg.sender, false);
    }

    function transferOwnership(string memory batchNo, address newOwner) public onlyRole(DISTRIBUTOR_ROLE) {
        require(batches[batchNo].owner == msg.sender, "Caller not owner");
        batches[batchNo].owner = newOwner;
    }

    function recallBatch(string memory batchNo) public onlyRole(REGULATOR_ROLE) {
        require(batches[batchNo].owner != address(0), "Batch does not exist");
        batches[batchNo].recalled = true;
    }

    function getBatchInfo(string memory batchNo) public view returns (string memory, uint256, address, bool) {
        Batch memory b = batches[batchNo];
        require(b.owner != address(0), "Batch does not exist");
        return (b.productName, b.expiryDate, b.owner, b.recalled);
    }
}
