from PIL import Image, ImageTk
import requests
import io
import tkinter as tk

index = tk.Tk()
index.title("PokeDex")
index.geometry("500x700")
index.resizable(False, False)

pokemon_name = ""

canvas = tk.Canvas(
    index,
    width=500,
    height=500
)
canvas.pack()
canvas.create_arc(
    50, 50, 450, 450,
    start=0,extent=180,
    fill="red",
    outline="black",
    width=5
)
canvas.create_arc(
    50, 50, 450, 450,
    start=180, extent=180,
    fill="white",
    outline="black",
    width=5
)
canvas.create_oval(
    200, 200, 300, 300,
    fill="lightgray",
    outline="black",
    width=7
)

search_bar = tk.Entry(
    index,
    width=25,
    background="lightgrey"
)
search_bar.place(x=175, y=600)

def create_card():
    pokemon_input = search_bar.get().lower()
    if not pokemon_input:
        return

    pokemon_data = get_pokemon_information(pokemon_input)

    if not pokemon_data:
        return

    get_pokemon_name = pokemon_data["name"].capitalize()
    get_pokemon_id = pokemon_data["id"]
    get_pokemon_height = pokemon_data["height"]
    get_pokemon_weight = pokemon_data["weight"]
    get_pokemon_type = pokemon_data["types"][0]["type"]["name"]
    get_pokemon_image = pokemon_data["sprites"]["other"]["official-artwork"]["front_default"]

    match get_pokemon_type:
        case "normal":
            bg_color = "white"
        case "fire":
            bg_color = "#b32400"
        case "water":
            bg_color = "#3377ff"
        case "grass":
            bg_color = "#006600"
        case "electric":
            bg_color = "#b3b300"
        case "ice":
            bg_color = "#00ffff"
        case "fighting":
            bg_color = "#b35900"
        case "poison":
            bg_color = "#602060"
        case "ground":
            bg_color = "#ff751a"
        case "flying":
            bg_color = "#ccccb3"
        case "psychic":
            bg_color = "#b366ff"
        case "bug":
            bg_color = "#00b33c"
        case "rock":
            bg_color = "#d6d6c2"
        case "ghost":
            bg_color = "#996699"
        case "dragon":
            bg_color = "#999900"
        case "dark":
            bg_color = "#e0e0d1"
        case "steel":
            bg_color = "#d6d6c2"
        case "fairy":
            bg_color = "#ff4dff"

    new_card = tk.Toplevel(index, background=bg_color)
    new_card.title(pokemon_input.capitalize())
    new_card.geometry("350x490")
    new_card.resizable(False, False)
    new_card_canvas = tk.Canvas(new_card, width=350, height=490, background=bg_color)
    new_card_canvas.pack()
    new_card_canvas.create_rectangle(
        75,
        50,
        275,
        250,
        fill="white",
        outline="black",
        width=3
    )
    if get_pokemon_image:
        pokemon_image_response = requests.get(get_pokemon_image)
        image_data = pokemon_image_response.content

        pil_image = Image.open(io.BytesIO(image_data))
        pil_image = pil_image.resize((150, 150))

        tk_image = ImageTk.PhotoImage(pil_image)
        new_card_canvas.create_image(
            175, 150,
            image=tk_image
        )
        new_card_canvas.image = tk_image
    new_card_canvas.create_text(
        75,
        30,
        text=get_pokemon_name,
        font=("Arial",16),
        fill="black",
    )
    new_card_canvas.create_text(
        90,
        280,
        text=f"Type: {get_pokemon_type}",
        font=("Arial",16),
        fill="black",
    )
    new_card_canvas.create_text(
        80,
        300,
        text=f"ID: {get_pokemon_id}",
        font=("Arial", 16),
        fill="black",
    )
    new_card_canvas.create_text(
        58,
        320,
        text=f"height: {get_pokemon_height}",
        font=("Arial", 16),
        fill="black",
    )
    new_card_canvas.create_text(
        61,
        340,
        text=f"weight: {get_pokemon_weight}",
        font=("Arial", 16),
        fill="black",
    )

search_button = tk.Button(
    index,
    text="Search",
    command=create_card

)
search_button.place(x=225, y=650)

base_url = "https://pokeapi.co/api/v2/"

def get_pokemon_information(name):
    url = f"{base_url}/pokemon/{name}"
    response = requests.get(url)

    if response.status_code == 200:
        pokemon_data_list = response.json()
        return pokemon_data_list
    else:
        print(f"Konnte Daten nicht laden fehler code:{response.status_code}")
        error_text = tk.Label(
            index,
            text="Daten konnten nicht Gefunden werden!",
            fg="red",
            font=("Arial", 10)
        )
        error_text.place(x=150,y=550)
        return


pokemon_info = get_pokemon_information(pokemon_name)

index.mainloop()