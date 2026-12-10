def draw_pattern(n):
    def hello(star):
        indent = " " * (n - star)
    
        if star == 1:
            print("*" + indent)
        else:
            print("*" * star + indent )
            hello(star - 1)
            print("*" * star + indent)
    hello(n)
def main():
    draw_pattern(3)
if __name__ == "__main__":
    main()