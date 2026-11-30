from database.DAO import DAO

authors = DAO.read_all_authors()

sorted_authors = sorted(authors)

for author in sorted_authors:
    print(author)