import difflib


def compare_clauses(old_clauses, new_clauses):

    results = []

    old_map = {
        clause["clause_number"]: clause
        for clause in old_clauses
    }

    new_map = {
        clause["clause_number"]: clause
        for clause in new_clauses
    }

    all_clause_numbers = set(old_map.keys()).union(set(new_map.keys()))

    for clause_number in sorted(all_clause_numbers):

        old_clause = old_map.get(clause_number)
        new_clause = new_map.get(clause_number)

        # Added
        if not old_clause and new_clause:

            results.append({
                "clause_number": clause_number,
                "status": "ADDED",
                "old_content": "",
                "new_content": new_clause["content"]
            })

        # Removed
        elif old_clause and not new_clause:

            results.append({
                "clause_number": clause_number,
                "status": "REMOVED",
                "old_content": old_clause["content"],
                "new_content": ""
            })

        # Exits in Both
        else:

            old_text = old_clause["content"]
            new_text = new_clause["content"]

            # Not changed
            if old_text == new_text:

                results.append({
                    "clause_number": clause_number,
                    "status": "UNCHANGED",
                    "old_content": old_text,
                    "new_content": new_text
                })

            # Changed
            else:

                diff = difflib.ndiff(
                    old_text.split(),
                    new_text.split()
                )

                results.append({
                    "clause_number": clause_number,
                    "status": "MODIFIED",
                    "old_content": old_text,
                    "new_content": new_text,
                    "diff": list(diff)
                })

    return results