from modules import mainloop


def main():
    try:
        mainloop()
    except Exception as error:
        print(error)
if __name__ == "__main__":
    main()
