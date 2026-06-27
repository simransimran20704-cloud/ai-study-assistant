#include <iostream>
#include <string>
 using namespace std;

struct book {
string Book_name;
int bookId;
int quantity;
string Author_name;

};
book library[100];
int count = 0;

void addBook();
void display();
void searchBook();
void issueBook();

void addBook() {
cout << " Book Details : " << endl;
cout << "Book Name : ";
cin.ignore();
getline(cin, library[count].Book_name);

cout << "Book ID : ";
cin >> library[count].bookId;

cout << "Book Quantity : ";
cin >> library[count].quantity;

cout << "Author Name : ";
cin.ignore();
getline(cin, library[count].Author_name);

count++;
cout << "Book Added Successfully!";
}

void display() {
for(int i=0; i<count; i++) {

cout << "\nBook No. " << i + 1 << endl;
cout << "----------------------------------------" << endl;
cout << "Book Name : " << library[i].Book_name << endl;
cout << "Book ID : " << library[i].bookId << endl;
cout << "Book Quantity : " << library[i].quantity << endl;
cout << "Author Name : " << library[i].Author_name << endl;
  }
}

void searchBook() {
int target;
bool found = false;

cout << "Enter Book ID to Search : ";
cin >> target;

for(int i=0; i<count; i++) {
    if(library[i].bookId == target ) {
        cout <<"\nBook Found\n";
        cout << "\nBook Details\n "<< i + 1;
    cout << "Book Name : " << library[i].Book_name << endl;
    cout << "Book ID : " << library[i].bookId << endl;
    cout << "Book Quantity : " << library[i].quantity << endl;
    cout << "Author Name : " << library[i].Author_name << endl;

    found = true;
    break;
    }
   if(found == false) {
    cout << "Book Not Found";
    }
  }
}

void issueBook() {
    int target;
    bool found = false;

    cout << "Enter Book ID to Issue : ";
    cin >> target;

    for(int i=0; i<count; i++) {
        if(library[i].bookId == target) {
            found = true;
        if(library[i].quantity > 0) {
            library[i].quantity--;
            cout <<"Book Issued Successfully!" << endl;
        } 
        else {
            cout << "Book Not available!" << endl;
        }
        break;
    }
  }
  if(found == false) {
    cout << "Book Not Found!" << endl;
  }
}

void returnBook() { 
int target;
bool found = false;

cout << "Enter book ID to Return : ";
cin >> target;

for(int i=0; i<count; i++) {
    if(library[i].bookId == target) {
        found = true;
       library[i].quantity++;

       cout << "Book Returned Successfully!" << endl;
       break;
    }
 }
}

void updateBook() {
    int target;
bool found = false;

cout << "Enter book ID to Return : ";
cin >> target;

for(int i=0; i<count; i++) {
    if(library[i].bookId == target) {
        found = true;

        cout << "Update Details of Book : " << endl;

        cin.ignore();
        cout << "Enter New Book Name : ";
      getline(cin, library[i].Book_name);

      cout << "Enter New Quantity : ";
      cin >> library[i].quantity;

      cout << "Enter New Author Name :  " << endl;
      getline(cin, library[i].Author_name);

      cout << "Book Updated Successfully!" << endl;
      break;
    }
} 
if(found == false) {
    cout << "Book Not Found!";
}
}

void deleteBook() {
        int target;
bool found = false;

cout << "Enter book ID to Return : ";
cin >> target;

for(int i=0; i<count; i++) {
    if(library[i].bookId == target) {
        found = true;
    for(int j=i; j<count-1; j++) {
        library[j] = library[j+1];
    }
   count--;
   cout <<"Book Deleted Successfully!" << endl;
   break;
}
}
if(found == false) {
    cout << "Book Not Found!" << endl;
}
}
int main() {
    int choice;
    do {
        cout << "\n*** Library Management System ***\n";
        cout << "1. Add Book\n";
        cout << "2. Display Books\n";
        cout << "3. Search Book\n";
        cout << "4. Issue Book\n";
        cout << "5. Return Book\n";
        cout << "6. Update Book\n";
        cout << "7. Delete Book\n";
        cout << "8. Exit\n";

        cout << "Enter your choice: ";
        cin >> choice;    
switch (choice) {
case 1:
  addBook();
break;

case 2:
display();
break;

case 3:
searchBook();
break;

case 4:
issueBook();
break;

case 5:
returnBook();
break;

case 6:
updateBook();
break;

case 7:
deleteBook();
break;

case 8:
cout << " Thank You! " << endl;
break;

default:
cout << "Invalid Choice!" << endl;
}
    } while(choice != 8);

return 0;
}