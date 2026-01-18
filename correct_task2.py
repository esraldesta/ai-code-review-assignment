def count_valid_emails(emails):
    """
    Counts emails that:
    - are strings
    - contain exactly one '@'
    - have non-empty local and domain parts
    - have a domain containing at least one dot
    - do not start or end the domain with a dot
    """
    
    count = 0

    for email in emails:
        if not isinstance(email, str):
            continue

        email = email.strip()
        if email.count("@") != 1:
            continue

        local, _, domain = email.partition("@")
        if not local or not domain:
            continue

        if "." not in domain or domain.startswith(".") or domain.endswith("."):
            continue

        count += 1

    return count
