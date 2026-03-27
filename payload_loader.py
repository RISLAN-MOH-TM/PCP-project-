#!/usr/bin/env python3
"""
PayloadsAllTheThings Integration
Loads vulnerability payloads and methodologies for AI-assisted testing
"""

import os
import glob
from typing import Dict, List, Optional

PAYLOADS_DIR = os.environ.get(
    "PAYLOADS_PATH",
    r"C:\Users\User\User\Desktop\mcp\PayloadsAllTheThings-OWASP"
)

class PayloadLibrary:
    """Access PayloadsAllTheThings content for AI-assisted testing"""
    
    def __init__(self, base_path: str = PAYLOADS_DIR):
        self.base_path = base_path
        self._cache = {}
    
    def get_vulnerability_guide(self, vuln_type: str) -> Optional[str]:
        """
        Get methodology guide for a specific vulnerability type.
        
        Args:
            vuln_type: e.g., "SQL Injection", "XSS Injection", "Command Injection"
        
        Returns:
            Content of README.md for that vulnerability type
        """
        vuln_path = os.path.join(self.base_path, vuln_type, "README.md")
        
        if os.path.exists(vuln_path):
            with open(vuln_path, 'r', encoding='utf-8', errors='ignore') as f:
                return f.read()
        return None
    
    def list_available_vulnerabilities(self) -> List[str]:
        """List all available vulnerability types"""
        vulns = []
        for item in os.listdir(self.base_path):
            path = os.path.join(self.base_path, item)
            if os.path.isdir(path) and not item.startswith('_'):
                vulns.append(item)
        return sorted(vulns)
    
    def get_payload_list(self, vuln_type: str, payload_file: str = None) -> Optional[str]:
        """
        Get payload list for fuzzing/testing.
        
        Args:
            vuln_type: Vulnerability directory name
            payload_file: Specific payload file (optional)
        
        Returns:
            Payload content
        """
        vuln_dir = os.path.join(self.base_path, vuln_type)
        
        if payload_file:
            payload_path = os.path.join(vuln_dir, payload_file)
            if os.path.exists(payload_path):
                with open(payload_path, 'r', encoding='utf-8', errors='ignore') as f:
                    return f.read()
        else:
            # Find Intruder directory with payloads
            intruder_dir = os.path.join(vuln_dir, "Intruder")
            if os.path.exists(intruder_dir):
                files = os.listdir(intruder_dir)
                if files:
                    with open(os.path.join(intruder_dir, files[0]), 'r', encoding='utf-8', errors='ignore') as f:
                        return f.read()
        return None
    
    def search_by_keyword(self, keyword: str) -> Dict[str, List[str]]:
        """
        Search for keyword across all vulnerability guides.
        
        Args:
            keyword: Search term (e.g., "weblogic", "apache", "php")
        
        Returns:
            Dict mapping vulnerability types to matching content snippets
        """
        results = {}
        keyword_lower = keyword.lower()
        
        for vuln_type in self.list_available_vulnerabilities():
            content = self.get_vulnerability_guide(vuln_type)
            if content and keyword_lower in content.lower():
                # Extract relevant snippets (3 lines context)
                lines = content.split('\n')
                matches = []
                for i, line in enumerate(lines):
                    if keyword_lower in line.lower():
                        start = max(0, i-1)
                        end = min(len(lines), i+2)
                        snippet = '\n'.join(lines[start:end])
                        matches.append(snippet)
                if matches:
                    results[vuln_type] = matches[:3]  # Top 3 matches
        
        return results
    
    def get_methodology(self, topic: str) -> Optional[str]:
        """
        Get methodology guide from Methodology and Resources folder.
        
        Args:
            topic: e.g., "Linux - Privilege Escalation", "Active Directory Attack"
        
        Returns:
            Methodology content
        """
        method_path = os.path.join(
            self.base_path,
            "Methodology and Resources",
            f"{topic}.md"
        )
        
        if os.path.exists(method_path):
            with open(method_path, 'r', encoding='utf-8', errors='ignore') as f:
                return f.read()
        return None
    
    def list_methodologies(self) -> List[str]:
        """List all available methodology guides"""
        method_dir = os.path.join(self.base_path, "Methodology and Resources")
        if not os.path.exists(method_dir):
            return []
        
        methods = []
        for file in os.listdir(method_dir):
            if file.endswith('.md'):
                methods.append(file.replace('.md', ''))
        return sorted(methods)
    
    def get_cve_exploit(self, cve_name: str) -> Optional[str]:
        """
        Get CVE exploit guide.
        
        Args:
            cve_name: e.g., "Log4Shell"
        
        Returns:
            CVE exploit content
        """
        cve_path = os.path.join(
            self.base_path,
            "CVE Exploits",
            f"{cve_name}.md"
        )
        
        if os.path.exists(cve_path):
            with open(cve_path, 'r', encoding='utf-8', errors='ignore') as f:
                return f.read()
        return None
    
    def get_wordlist_path(self, vuln_type: str, wordlist_name: str = None) -> Optional[str]:
        """
        Get path to a wordlist file for fuzzing.
        
        Args:
            vuln_type: Vulnerability type
            wordlist_name: Specific wordlist file (optional)
        
        Returns:
            Full path to wordlist file
        """
        intruder_dir = os.path.join(self.base_path, vuln_type, "Intruder")
        if not os.path.exists(intruder_dir):
            intruder_dir = os.path.join(self.base_path, vuln_type, "Intruders")
        
        if not os.path.exists(intruder_dir):
            return None
        
        if wordlist_name:
            wordlist_path = os.path.join(intruder_dir, wordlist_name)
            if os.path.exists(wordlist_path):
                return wordlist_path
        else:
            # Return first wordlist found
            files = [f for f in os.listdir(intruder_dir) if f.endswith('.txt')]
            if files:
                return os.path.join(intruder_dir, files[0])
        
        return None


# Example usage
if __name__ == "__main__":
    lib = PayloadLibrary()
    
    print("=" * 70)
    print("PAYLOADSALLTHETHINGS LIBRARY TEST")
    print("=" * 70)
    
    print("\n1. Available Vulnerabilities (first 15):")
    for vuln in lib.list_available_vulnerabilities()[:15]:
        print(f"   - {vuln}")
    
    print("\n2. Available Methodologies (first 10):")
    for method in lib.list_methodologies()[:10]:
        print(f"   - {method}")
    
    print("\n3. Searching for 'weblogic':")
    results = lib.search_by_keyword("weblogic")
    for vuln_type, matches in list(results.items())[:3]:
        print(f"\n   {vuln_type}:")
        for match in matches[:1]:
            print(f"      {match[:150]}...")
    
    print("\n4. SQL Injection Guide (first 500 chars):")
    sql_guide = lib.get_vulnerability_guide("SQL Injection")
    if sql_guide:
        print(f"   {sql_guide[:500]}...")
    
    print("\n5. Wordlist Paths:")
    sql_wordlist = lib.get_wordlist_path("SQL Injection")
    if sql_wordlist:
        print(f"   SQL Injection: {sql_wordlist}")
    
    xss_wordlist = lib.get_wordlist_path("XSS Injection")
    if xss_wordlist:
        print(f"   XSS Injection: {xss_wordlist}")
    
    print("\n" + "=" * 70)
    print("TEST COMPLETE")
    print("=" * 70)
