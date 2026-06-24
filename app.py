import streamlit as st
import random

st.set_page_config(page_title="RPG", layout="wide")

st.title("RPG")

if "hero" not in st.session_state:
    st.session_state.hero = {
        "name": "",
        "hp": 100,
        "max_hp": 100,
        "attack": 10,
        "defense": 5,
        "gold": 100,
        "exp": 0,
        "level": 1,
        "inventory": []
    }
hero = st.session_state.hero
if hero["name"] == "":
    name = st.text_input("Hero name")
    if st.button("Create"):
        if name:
            hero["name"] = name
    st.stop()

left, right = st.columns([1, 2])

with right:
    st.subheader("Actions")
    c1, c2 = st.columns(2)
    with c1:
        if st.button("Fight"):
            monsters = [
                {
                    "name": "Goblin",
                    "attack": 8,
                    "gold": 25,
                    "exp": 25
                },
                {
                    "name": "Skeleton",
                    "attack": 12,
                    "gold": 50,
                    "exp": 40
                }
            ]
            monster = random.choice(monsters)
            damage = random.randint(
                monster["attack"] / 2,
                monster["attack"] * 3
            )
            damage -= hero["defense"] // 2
            damage = max(damage, 2)
            hero["hp"] -= damage
            if hero["hp"] >= 0:
                hero["gold"] += monster["gold"]
                hero["exp"] += monster["exp"]
                if hero["exp"] >= hero["level"] * 100:
                    remaining = hero["exp"] - hero["level"] * 100
                    hero["level"] += 1
                    hero["exp"] = remaining
                    hero["max_hp"] += 10
                    hero["attack"] += 2
                    hero["defense"] += 2
                    hero["hp"] = hero["max_hp"]
                    st.success(f"Level up: {hero['level']}")
                st.success(f"You win {monster['name']}")
                st.warning(f"You lost: {damage}hp")
                st.info(f"You got: {monster['gold']} gold and {monster['exp']} exp")
            else:
                hero["hp"] = 1
                hero["exp"] -= monster["exp"]
                st.error(f"You lose {monster['name']}")
                st.warning(f"You lost {monster['exp']}")
    with c2:
        if st.button("Heal"):
            if hero["gold"] >= hero["max_hp"] / 2:
                if hero["hp"] < hero["max_hp"]:
                    hero["gold"] -= hero["max_hp"] / 2
                    hero["hp"] = hero["max_hp"]
                    st.success(f"You healed")
                else:
                    st.info("Your hp is full")
            else:
                st.warning("Not enough a gold")
    st.divider()
    st.subheader("Shop")
    shop = {
        "Iron sword (+1 attack)": {
            "price": 100,
            "attack": 1
        },
        "Iron shield (+1 defense)": {
            "price": 100,
            "defense": 1
        },
        "Magic sword (+10 attack)": {
            "price": 500,
            "attack": 10
        },
        "Magic shield (+10 defense)": {
            "price": 500,
            "defense": 10
        }
    }
    items = st.selectbox("Choose item", list(shop.keys()))
    if st.button("Buy"):
        product = shop[items]
        if hero["gold"] >= product["price"]:
            hero["gold"] -= product["price"]
            hero["inventory"].append(items)
            if "attack" in product:
                hero["attack"] += product["attack"]
            if "defense" in product:
                hero["defense"] += product["defense"]
            st.success(f"You bought: {items}")
        else:
            st.warning("Not enough gold")

    st.divider()
    st.subheader("Inventory")
    if len(hero["inventory"]) == 0:
        st.write("Empty")
    else:
        for item in hero["inventory"]:
            st.write("- ", item)
with left:
    st.subheader("Hero")
    st.write(f"Hero name: {hero['name']}")
    st.write(f"HP: {hero['hp']}")
    st.progress(hero["hp"] / hero["max_hp"])
    st.write(f"Attack: {hero['attack']}")
    st.write(f"Defense: {hero['defense']}")
    st.write(f"Gold: {hero['gold']:.0f}")
    st.write(f"Level: {hero['level']}")
    st.write(f"Exp: {hero['exp']}")

