def printAllBooksInfo(library: list) -> str:
    for book in library:
        name = f"Название: {book[0]}"
        author = f" Автор: {book[1]}"
        yearOfPublication = f" Год издания: {book[2]}"
        numberOfPages = f" Страниц: {book[3]}"
        print(name, author, yearOfPublication, numberOfPages)


def findOldestBook(library: list) -> str:
    nameOfOldestBook = ""
    oldestBook = 999999999
    for book in library:
        if book[2] < oldestBook:
            nameOfOldestBook = book[0]
            oldestBook = book[2]
    return f"Название: {nameOfOldestBook} Год издания: {oldestBook}"


def findAverageNumOfPagesInLibrary(library: list) -> int:
    numOfPagesOfAllBooks = 0
    numOfBooks = 0
    for book in library:
        numOfBooks +=1
        numOfPagesOfAllBooks += book[3]

    return int(numOfPagesOfAllBooks / numOfBooks)


def ifBookInLibrary(library, bookName):
    for book in library:
        if book[0] == bookName:
            return f"Книга {bookName} есть в библиотеке"
    return f"Книга  {bookName}  не найдена в библиотеке"


def print_Book_info(book: tuple):
    name = f"Название: {book[0]}"
    author = f" Автор: {book[1]}"
    yearOfPublication = f" Год издания: {book[2]}"
    numberOfPages = f" Страниц: {book[3]}"
    return name, author, yearOfPublication, numberOfPages




book1 = ("Идиот", "Достоевский", 1869, 500)
book2 = ("Бесы", "Достоевский", 1872, 603)


library = [("Идиот", "Достоевский", 1869, 500), ("Бесы", "Достоевский", 1872, 603),("Дубровский", "Пушкин", 1841, 90)]


print("Список всех книг в библиотеке: ")
printAllBooksInfo(library)

oldestBook = findOldestBook(library)
print("Самая старая книга в библиотеке: ")
print(oldestBook)

averageNumOfPages = findAverageNumOfPagesInLibrary(library)
print("Среднее кол-во страниц всех книг: ")
print(averageNumOfPages)

findingBookName = str(input("Введите название книги которую вы ищете: "))
resultIfBookInLibrary = ifBookInLibrary(library, findingBookName)
print(resultIfBookInLibrary)