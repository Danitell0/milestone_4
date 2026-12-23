def package_dependency_resolver(packages: dict[str, list[str]]) -> list[str]:
    ordered = []
    remaining = sorted(packages)

    while remaining:
        ready = [
            name for name in remaining
            if not any(dep in remaining for dep in packages[name])
        ]
        if not ready:
            return []
        ordered.extend(ready)
        remaining = [name for name in remaining if name not in ready]
    return ordered

if __name__ =="__main__":
    print(package_dependency_resolver({"app": ["database"], "database": ["driver"], "driver": []}))  # Expected: ["driver", "database", "app"]
    print(package_dependency_resolver({"A": [], "B": ["A"], "C": ["A", "B"]}))  # Expected: ["A", "B", "C"]
    print(package_dependency_resolver({}))  # Expected: []
    print(package_dependency_resolver({"X": ["Y"], "Y": ["X"]}))  # Expected: []
    print(package_dependency_resolver({"web": [], "api": [], "frontend": ["web"], "backend": ["api"]}))  # Expected: ["api", "web", "backend", "frontend"]
