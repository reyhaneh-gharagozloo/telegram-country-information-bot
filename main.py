#in the name of god
import requests
import telebot
from telebot.types import ReplyKeyboardMarkup
from config import API_TOKEN
bot = telebot.TeleBot(API_TOKEN)

user_steps={}
user_data={}

commands={
    'start' : 'start the bot',
    'help'  : 'help menu',
    'get_countries_information' : 'get countries information with different ways'
}

def listener(messages):
    for m in messages:
        if m.content_type =='text':
            print(str(m.chat.first_name)+"["+str(m.chat.id)+"]:" + m.text)
            
bot.set_update_listener(listener)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    cid=message.chat.id
    first_name=message.chat.first_name
    bot.reply_to(message,f"Hello {first_name} ,welcome to my bot")

@bot.message_handler(commands=['help'])
def command_help_handler(message):
    cid=message.chat.id
    text='help menu : \n'
    for command,desc in commands.items():
        text+=f'/{command} : {desc} \n'
    bot.send_message(cid,text)
    
@bot.message_handler(commands=['get_countries_information'])
def command_get_countries_information_handler(message):
    cid=message.chat.id
    keyboard=ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add('get all countries info','get country info with name','get country info with fullname','get country info with code')
    keyboard.add('get country info with currency','get country info with language','get country info with capital')
    bot.send_message(cid,'here is your keyboard : ',reply_markup=keyboard,reply_to_message_id=message.message_id)

def get_all_countries_info():
    BASE_URL="https://restcountries.com/"
    response=requests.get(BASE_URL.rstrip('/')+"/v3.1/all")
    try:
        response.raise_for_status()
    except:
        print('we dont hane any response')
    else:
        data=response.json()
        return data

@bot.message_handler(func=lambda message : message.text=='get all countries info')
def button_all_handler(message):
    cid=message.chat.id
    bot.send_message(cid,"too much data.Please search by name instead.")

    
def get_country_info_with_name(name):
    BASE_URL="https://restcountries.com/"
    response=requests.get(BASE_URL.rstrip('/')+f"/v3.1/name/{name}")
    try:
        response.raise_for_status()
    except:
        print('we dont hane any response')
    else:
        data=response.json()
        return data
    
@bot.message_handler(func=lambda message : message.text=='get country info with name')
def button_name_handler(message):
    cid=message.chat.id
    bot.send_message(cid,'please enter name of country that you will khow its information')
    user_steps[cid]='name'
    
@bot.message_handler(func=lambda message:user_steps.get(message.chat.id)=='name')
def step_name_handler(message):
    cid=message.chat.id
    name=message.text
    result=get_country_info_with_name(name)
    if not result:
        bot.send_message(cid,"Country not found")
        return
    country = result[0]
    info = (
        f"country Information:\n"
        f"name: {country['name']['common']}\n"
        f"official: {country['name']['official']}\n"
        f"capital: {country.get('capital', ['Unknown'])[0]}\n"
        f"region: {country['region']}\n"
        f"subregion: {country.get('subregion', 'N/A')}\n"
        f"population: {country['population']}\n"
        f"area: {country['area']} "
        f"currencies: {', '.join(country.get('currencies', {}).keys())}\n"
        f"languages: {', '.join(country.get('languages', {}).values())}"
    )
    bot.send_message(cid,info)
    user_steps.pop(cid)
    
def get_country_info_with_fullname(name):
    BASE_URL="https://restcountries.com/"
    response=requests.get(BASE_URL.rstrip('/')+f"/v3.1/name/{name}?fullText=true")
    try:
        response.raise_for_status()
    except:
        print('we dont hane any response')
    else:
        data=response.json()
        return data
    
@bot.message_handler(func=lambda message : message.text=='get country info with fullname')
def button_fullname_handler(message):
    cid=message.chat.id
    bot.send_message(cid,'please enter fullname of country that you will khow its information')
    user_steps[cid]='fullname'
    
@bot.message_handler(func=lambda message:user_steps.get(message.chat.id)=='fullname')
def step_fullname_handler(message):
    cid=message.chat.id
    fullname=message.text
    result=get_country_info_with_fullname(fullname)
    if not result:
        bot.send_message(cid,"Country not found")
        return
    country = result[0]
    info = (
        f"country Information:\n"
        f"name: {country['name']['common']}\n"
        f"official: {country['name']['official']}\n"
        f"capital: {country.get('capital', ['Unknown'])[0]}\n"
        f"region: {country['region']}\n"
        f"subregion: {country.get('subregion', 'N/A')}\n"
        f"population: {country['population']}\n"
        f"area: {country['area']} "
        f"currencies: {', '.join(country.get('currencies', {}).keys())}\n"
        f"languages: {', '.join(country.get('languages', {}).values())}"
    )
    bot.send_message(cid,info)
    user_steps.pop(cid)
    
def get_country_info_with_code(code):
    BASE_URL="https://restcountries.com/"
    response=requests.get(BASE_URL.rstrip('/')+f"/v3.1/alpha/{code}")
    try:
        response.raise_for_status()
    except:
        print('we dont hane any response')
    else:
        data=response.json()
        return data
    
@bot.message_handler(func=lambda message : message.text=='get country info with code')
def button_code_handler(message):
    cid=message.chat.id
    bot.send_message(cid,'please enter code of country that you will khow its information')
    user_steps[cid]='code'
    
@bot.message_handler(func=lambda message:user_steps.get(message.chat.id)=='code')
def step_code_handler(message):
    cid=message.chat.id
    code=message.text
    result=get_country_info_with_code(code)
    if not result:
        bot.send_message(cid,"Country not found")
        return
    country = result[0]
    info = (
        f"country Information:\n"
        f"name: {country['name']['common']}\n"
        f"official: {country['name']['official']}\n"
        f"capital: {country.get('capital', ['Unknown'])[0]}\n"
        f"region: {country['region']}\n"
        f"subregion: {country.get('subregion', 'N/A')}\n"
        f"population: {country['population']}\n"
        f"area: {country['area']} "
        f"currencies: {', '.join(country.get('currencies', {}).keys())}\n"
        f"languages: {', '.join(country.get('languages', {}).values())}"
    )
    bot.send_message(cid,info)
    user_steps.pop(cid)
    
def get_country_info_with_currency(currency):
    BASE_URL="https://restcountries.com/"
    response=requests.get(BASE_URL.rstrip('/')+f"/v3.1/currency/{currency}")
    try:
        response.raise_for_status()
    except:
        print('we dont hane any response')
    else:
        data=response.json()
        return data
    
@bot.message_handler(func=lambda message : message.text=='get country info with currency')
def button_currency_handler(message):
    cid=message.chat.id
    bot.send_message(cid,'please enter currency of country that you will khow its information')
    user_steps[cid]='currency'
    
@bot.message_handler(func=lambda message:user_steps.get(message.chat.id)=='currency')
def step_currency_handler(message):
    cid=message.chat.id
    currency=message.text
    result=get_country_info_with_currency(currency)
    if not result:
        bot.send_message(cid,"Country not found")
        return
    
    result_info=""
    for country in result[:10]:
        info = (
            f"country Information:\n"
            f"name: {country['name']['common']}\n"
            f"official: {country['name']['official']}\n"
            f"capital: {country.get('capital', ['Unknown'])[0]}\n"
            f"region: {country['region']}\n"
            f"subregion: {country.get('subregion', 'N/A')}\n"
            f"population: {country['population']}\n"
            f"area: {country['area']} "
            f"currencies: {', '.join(country.get('currencies', {}).keys())}\n"
            f"languages: {', '.join(country.get('languages', {}).values())}\n"
        )
        result_info+=info
    if len(result) > 10:
        result_info += f"and {len(result)-10} another countries"
    bot.send_message(cid,result_info)
    user_steps.pop(cid)

def get_country_info_with_language(language):
    BASE_URL="https://restcountries.com/"
    response=requests.get(BASE_URL.rstrip('/')+f"/v3.1/lang/{language}")
    try:
        response.raise_for_status()
    except:
        print('we dont hane any response')
    else:
        data=response.json()
        return data
    
@bot.message_handler(func=lambda message : message.text=='get country info with language')
def button_language_handler(message):
    cid=message.chat.id
    bot.send_message(cid,'please enter language of country that you will khow its information')
    user_steps[cid]='language'
    
@bot.message_handler(func=lambda message:user_steps.get(message.chat.id)=='language')
def step_language_handler(message):
    cid=message.chat.id
    language=message.text
    result=get_country_info_with_language(language)
    if not result:
        bot.send_message(cid,"Country not found")
        return
    result_info=""
    for country in result[:10]:
        info = (
            f"country Information:\n"
            f"name: {country['name']['common']}\n"
            f"official: {country['name']['official']}\n"
            f"capital: {country.get('capital', ['Unknown'])[0]}\n"
            f"region: {country['region']}\n"
            f"subregion: {country.get('subregion', 'N/A')}\n"
            f"population: {country['population']}\n"
            f"area: {country['area']} "
            f"currencies: {', '.join(country.get('currencies', {}).keys())}\n"
            f"languages: {', '.join(country.get('languages', {}).values())}\n"
        )
        result_info+=info
    if len(result) > 10:
        result_info += f"and {len(result)-10} another countries"
    bot.send_message(cid,result_info)
    user_steps.pop(cid)
    
def get_country_info_with_capital(capital):
    BASE_URL="https://restcountries.com/"
    response=requests.get(BASE_URL.rstrip('/')+f"/v3.1/capital/{capital}")
    try:
        response.raise_for_status()
    except:
        print('we dont hane any response')
    else:
        data=response.json()
        return data

@bot.message_handler(func=lambda message : message.text=='get country info with capital')
def button_capital_handler(message):
    cid=message.chat.id
    bot.send_message(cid,'please enter capital of country that you will khow its information')
    user_steps[cid]='capital'
    
@bot.message_handler(func=lambda message:user_steps.get(message.chat.id)=='capital')
def step_capital_handler(message):
    cid=message.chat.id
    capital=message.text
    result=get_country_info_with_capital(capital)
    if not result:
        bot.send_message(cid,"Country not found")
        return
    country = result[0]
    info = (
        f"country Information:\n"
        f"name: {country['name']['common']}\n"
        f"official: {country['name']['official']}\n"
        f"capital: {country.get('capital', ['Unknown'])[0]}\n"
        f"region: {country['region']}\n"
        f"subregion: {country.get('subregion', 'N/A')}\n"
        f"population: {country['population']}\n"
        f"area: {country['area']} "
        f"currencies: {', '.join(country.get('currencies', {}).keys())}\n"
        f"languages: {', '.join(country.get('languages', {}).values())}"
    )
    bot.send_message(cid,info)
    user_steps.pop(cid)    

@bot.message_handler(func=lambda message:True)
def echo_message(message):
    bot.reply_to(message,message.text)

bot.infinity_polling()


