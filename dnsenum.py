import dns.resolver

# user se input lo
domain = input("Enter domain name: ")

records_list = ["A", "MX", "NS", "TXT"]

for record in records_list:
    try:
        answers = dns.resolver.resolve(domain, record)
        print(f"\n{record} Records:")
        for rdata in answers:
            print(rdata.to_text())
    except:
        print(f"{record} record not found")