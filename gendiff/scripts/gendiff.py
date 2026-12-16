from gendiff import generate_diff, parse_cli_args, get_stylish_str


def main():
    args = parse_cli_args()
    formatted_diff = get_stylish_str(
        generate_diff(file_path1=args.first_file, file_path2=args.second_file)
    )

    print(formatted_diff)


if __name__ == "__main__":
    main()
