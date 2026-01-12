import os

class FileManager:

    def create_file(self, filename):
        try:
            with open(filename, 'x'):
                print(f"File '{filename}' created successfully!")
        except FileExistsError:
            print("File already exists!")
        except Exception as e:
            print("Error:", e)

    def view_all_files(self):
        files = os.listdir()
        if not files:
            print("No files found.")
        else:
            print("\nFiles in directory:")
            for file in files:
                print(file)

    def delete_file(self, filename):
        try:
            os.remove(filename)
            print(f"'{filename}' deleted successfully!")
        except FileNotFoundError:
            print("File not found!")
        except Exception as e:
            print("Error:", e)

    def read_file(self, filename):
        try:
            with open(filename, 'r') as f:
                content = f.read()
                print(f"\nContent of '{filename}':\n{content}")
        except FileNotFoundError:
            print("File not found!")
        except Exception as e:
            print("Error:", e)

    def edit_file(self, filename):
        try:
            with open(filename, 'a') as f:
                content = input("Enter data to add: ")
                f.write(content + "\n")
                print("Content added successfully!")
        except FileNotFoundError:
            print("File not found!")
        except Exception as e:
            print("Error:", e)

    def run(self):
        while True:
            print("\n---- File Management App ----")
            print("1. Create File")
            print("2. View All Files")
            print("3. Delete File")
            print("4. Read File")
            print("5. Edit File")
            print("6. Exit")

            try:
                choice = int(input("Enter choice: "))
            except ValueError:
                print("Please enter a number!")
                continue

            if choice == 1:
                filename = input("Enter filename: ")
                self.create_file(filename)
            elif choice == 2:
                self.view_all_files()
            elif choice == 3:
                filename = input("Enter filename: ")
                self.delete_file(filename)
            elif choice == 4:
                filename = input("Enter filename: ")
                self.read_file(filename)
            elif choice == 5:
                filename = input("Enter filename: ")
                self.edit_file(filename)
            elif choice == 6:
                print("Thank you for using File Manager!")
                break
            else:
                print("Invalid choice!")


# Run the program
fm = FileManager()
fm.run()

# import os
#
# def create_file(filename):
#     try:
#         with open(filename,'x') as f:
#             print(f'file name {filename}: created successfully!')
#     except FileExistsError:
#         print(f'file name {filename} does exist')
#     except Exception as E:
#         print("An occurred error")
#
# def view_all_files():
#     files=os.listdir()
#     if not files:
#         print("no files have been found")
#     else:
#         print("Files in directory")
#         for file in files:
#             print(file)
#
# def delete_files(filename):
#     try:
#         os.remove(filename)
#         print(f"{filename} has been deleted successfully")
#     except FileNotFoundError:
#         print(f"{filename} doesn't exist")
#     except Exception:
#         print("some error has occurred")
#
# def read_file(filename):
#     try:
#         with open('sample.txt','r') as f:
#             content = f.read()
#             print(f"content of {filename} :\n {content}")
#     except FileNotFoundError:
#         print(f"{filename} doesn't found")
#     except Exception as e:
#         print(f"error occurred")
#
#
# def edit_file(filename):
#     try:
#         with open('sample.txt','a') as f:
#             content=input("Enter the data you want to add = ")
#             f.write(content + "\n")
#             print(f'content added to {filename}')
#     except FileNotFoundError:
#         print(f"{filename} not found")
#     except Exception as e:
#         print("error occurred")
#
# def main():
#     while True:
#             print('---- File Management App ----')
#             print('1: Create File')
#             print('2: View all files')
#             print('3: Delete file')
#             print('4: Read file')
#             print('5: Edit file')
#             print('6: Exit/Stop app')
#
#             choices=int(input("Enter the operation number: "))
#             if choices==1:
#                 filename=input("Enter the filename")
#                 create_file(filename)
#             elif choices==2:
#                 view_all_files()
#             elif choices==3:
#                 filename=input("Enter the filename")
#                 delete_files(filename)
#             elif choices==4:
#                 filename = input("Enter the filename")
#                 read_file(filename)
#             elif choices==5:
#                 filename = input("Enter the filename")
#                 edit_file(filename)
#             elif choices==6:
#                 print("thank you for using us!")
#                 break
#             else:
#                 print("Invalid input")
#
# main()