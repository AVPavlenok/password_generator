import logging
import string
from random import choice, shuffle

logging.basicConfig(
    level=logging.DEBUG,
    filename='sorted.log',
    format="%(asctime)s - %(levelname)s: %(message)s"
)
logger = logging.getLogger()
logger.info('start sorting')

high_letters = string.ascii_letters[:26]
low_letters = string.ascii_letters[26:]
digits = string.digits
punctuation = string.punctuation
password = []
gen_list = []


def add_high_letter():
    password.append(choice(high_letters))


def add_low_letters():
    password.append(choice(low_letters))


def add_digit():
    password.append(choice(digits))


def add_punctuation():
    password.append(choice(punctuation))


def main():
    while True:
        pass_length = input('Введите длину пароля: ')
        if pass_length.isdigit():
            pass_length = int(pass_length)
            break
        else:
            print('Длина пароля должна быть числом!')
    is_letters = True if input('Желаете использовать буквы? (да/нет): ').lower() == 'да' else False
    is_digits = True if input('Желаете использовать цифры? (да/нет): ').lower() == 'да' else False
    is_punctuation = True if input('Желаете использовать знаки пунктуации? (да/нет): ').lower() == 'да' else False

    if is_letters:
        gen_list.extend([add_high_letter, add_low_letters])
        logger.info('В выборку добавлены буквы.')

    if is_digits:
        gen_list.append(add_digit)
        logger.info('В выборку добавлены цифры.')

    if is_punctuation:
        gen_list.append(add_punctuation)
        logger.info('В выборку добавлены знаки пунктуации.')

    if pass_length < gen_list.__len__():
        for _ in range(pass_length):
            choice(gen_list)()
            logger.info(f'В пароль добавлен новый символ: {password[-1:]}')
    else:
        for gen_i in gen_list:
            gen_i()
            logger.info(f'В пароль добавлен новый символ: {password[-1:]}')

        for _ in range(pass_length - gen_list.__len__()):
            choice(gen_list)()


    shuffle(password)
    user_pass = "".join(password)
    print('Сгенерирован новый пароль:', user_pass)

    logger.info(f'Сгенерирован новый пароль: {user_pass}')


if __name__ == '__main__':
    main()
