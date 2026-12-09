digits = [
    '1111110',
    '0110000',
    '1101101',
    '1111001',
    '0110011',
    '1011011',
    '1011111',
    '1110000',
    '1111111',
    '1111011'
]


def print_number(num):
    positions = [
        [(0, 0), (0, 1), (0, 2)],
        [(0, 2), (1, 2), (2, 2)],
        [(2, 2), (3, 2), (4, 2)],
        [(4, 0), (4, 1), (4, 2)],
        [(2, 0), (3, 0), (4, 0)],
        [(0, 0), (1, 0), (2, 0)],
        [(2, 0), (2, 1), (2, 2)]
    ]

    rows = ['', '', '', '', '']

    for digit in str(num):
        pattern = digits[int(digit)]
        display = [[' ', ' ', ' '] for i in range(5)]

        for i in range(7):
            if pattern[i] == '1':
                for row, col in positions[i]:
                    display[row][col] = '#'

        for i in range(5):
            rows[i] += ''.join(display[i]) + ' '

    for row in rows:
        print(row.rstrip())


print_number(int(input("Enter the number you wish to display: ")))
