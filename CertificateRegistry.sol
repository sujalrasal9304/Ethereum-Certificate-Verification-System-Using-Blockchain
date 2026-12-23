// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract CertificateRegistry {
    struct Certificate {
        string studentName;
        string courseName;
        string issueDate;
        bool exists;
    }

    address public admin;
    mapping(bytes32 => Certificate) public certificates;

    event CertificateIssued(bytes32 indexed certHash, string studentName, string courseName);

    modifier onlyAdmin() {
        require(msg.sender == admin, "Only admin can issue certificates");
        _;
    }

    constructor() {
        admin = msg.sender;
    }

    function issueCertificate(
        bytes32 certHash,
        string memory studentName,
        string memory courseName,
        string memory issueDate
    ) public onlyAdmin {
        require(!certificates[certHash].exists, "Certificate already exists");
        certificates[certHash] = Certificate(studentName, courseName, issueDate, true);
        emit CertificateIssued(certHash, studentName, courseName);
    }

    function verifyCertificate(bytes32 certHash)
        public
        view
        returns (bool exists, string memory studentName, string memory courseName, string memory issueDate)
    {
        Certificate memory cert = certificates[certHash];
        return (cert.exists, cert.studentName, cert.courseName, cert.issueDate);
    }
}