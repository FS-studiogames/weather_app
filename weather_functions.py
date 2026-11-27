def c_to_f(c):

    return c * 9/5 + 32


def feels_like(temp, wind):
    if wind > 10:

        its_like = temp - wind / 5
        
        return its_like

    return temp     

def clothing_advice(temp):
    if temp <= 0:
        return "Coat"    
    elif temp <= 9:
        return "Jacket"
    elif temp <= 20:
        return "Sweater"    

    return "T-Shirt"


def weather_emoji(temp, rain):
    if rain:
        return "🌧️" 
    elif temp < 0:
        return "❄️"
    elif temp < 15:
        return "☁️"
    return "☀️"       