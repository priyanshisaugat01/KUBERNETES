from django.core.management.base import BaseCommand
from food.models import Dish


# (name, description, ingredients, price, category, spice_level, icon)
DISH_DATA = [
    (
        "Kimchi",
        "Fermented cabbage with chili paste, garlic, and ginger.",
        "Napa cabbage, Korean radish, scallions, garlic, ginger, chili paste, salt",
        4.50, "side", "spicy", "kimchi.png",
    ),
    (
        "Bibimbap",
        "Rice bowl topped with seasoned vegetables, egg, and spicy gochujang sauce.",
        "Rice, spinach, carrots, mushrooms, egg, gochujang",
        9.50, "rice", "mild", "bibimbap.png",
    ),
    (
        "Tteokbokki",
        "Chewy rice cakes simmered in a sweet and fiery chili sauce.",
        "Rice cakes, chili paste, fish cakes, scallions",
        7.00, "street_food", "very_spicy", "tteokbokki.png",
    ),
    (
        "Bulgogi",
        "Thin slices of marinated beef, grilled until smoky and tender.",
        "Beef, soy sauce, garlic, sesame oil, sugar, pear, scallions",
        11.00, "bbq", "mild", "bulgogi.png",
    ),
    (
        "Japchae",
        "Glass noodles stir-fried with vegetables and a savory sesame glaze.",
        "Sweet potato noodles, spinach, carrots, mushrooms, beef, soy sauce, sesame oil",
        8.50, "noodles", "mild", "japchae.png",
    ),
    (
        "Kimchi Jjigae",
        "A bubbling stew of ripened kimchi, tofu, and pork in a rich broth.",
        "Kimchi, pork belly, tofu, scallions, garlic, gochugaru",
        9.00, "soup", "spicy", "jjigae.png",
    ),
    (
        "Korean Fried Chicken",
        "Crispy double-fried chicken glazed in a sticky sweet-spicy sauce.",
        "Chicken, potato starch, gochujang, garlic, soy sauce, honey",
        10.50, "street_food", "medium", "fried_chicken.png",
    ),
    (
        "Hotteok",
        "Golden street-food pancakes filled with melted brown sugar and nuts.",
        "Flour, brown sugar, cinnamon, peanuts, yeast",
        3.50, "dessert", "mild", "hotteok.png",
    ),
    (
        "Bingsu",
        "Fluffy shaved ice topped with sweet red beans, fruit, and condensed milk.",
        "Shaved ice, red beans, condensed milk, rice cake, fruit",
        6.50, "dessert", "mild", "bingsu.png",
    ),
    (
        "Ramyeon",
        "Spicy instant-style noodle soup loaded with egg and scallions.",
        "Noodles, gochugaru, egg, scallions, broth",
        6.00, "soup", "medium", "ramyeon.png",
    ),
    (
        "Samgyeopsal",
        "Thick-cut pork belly grilled tableside and wrapped in lettuce.",
        "Pork belly, lettuce, garlic, ssamjang, sesame oil",
        13.00, "bbq", "mild", "samgyeopsal.png",
    ),
]


class Command(BaseCommand):
    help = "Seeds/refreshes the Korean Food Explorer menu with delivery-app details (price, category, spice level, illustration)."

    def handle(self, *args, **options):
        # Clean up a known duplicate left over from earlier manual testing:
        # a blank "Kimchi" row with no photo, while a lowercase "kimchi" row
        # already holds the real uploaded photo.
        dup = Dish.objects.filter(name="Kimchi", image="").exclude(
            id__in=Dish.objects.filter(name__iexact="kimchi").exclude(image="").values_list("id", flat=True)
        )
        real_kimchi = Dish.objects.filter(name__iexact="kimchi").exclude(image="").first()
        if real_kimchi and dup.exists():
            dup.delete()
            self.stdout.write(self.style.WARNING("Removed duplicate blank 'Kimchi' entry."))

        created, updated = 0, 0
        for name, desc, ingredients, price, category, spice, icon in DISH_DATA:
            dish, was_created = Dish.objects.get_or_create(
                name__iexact=name,
                defaults={
                    "name": name,
                    "description": desc,
                    "ingredients": ingredients,
                    "price": price,
                    "category": category,
                    "spice_level": spice,
                    "icon": icon,
                },
            )
            if was_created:
                created += 1
            else:
                dish.description = desc
                dish.ingredients = ingredients
                dish.price = price
                dish.category = category
                dish.spice_level = spice
                dish.icon = icon  # Always update icon
                dish.save()
                updated += 1

        self.stdout.write(self.style.SUCCESS(f"Done. Created {created} dish(es), updated {updated} dish(es)."))
