import requests
from bs4 import BeautifulSoup
from .models import Product


# extract data from Divar
def crawl_divar():
    page = requests.get('https://divar.ir/s/shiraz/auto')

    if page.status_code == 200:
        soup = BeautifulSoup(page.text, 'html.parser')

        all_cards = soup.find_all('div', attrs={"class": "kt-post-card__body"})

        for card in all_cards:
            title = card.find('h2', attrs={"class": "kt-post-card__title"})
            title_text = title.text.strip() if title else None

            descriptions = card.find_all('div', attrs={"class": "kt-post-card__description"})
            price_text = descriptions[-1].text.strip() if len(descriptions) > 1 else None

            picture = card.find('picture')
            if picture:
                img_tag = picture.find('img')
                if img_tag and img_tag.get('data-src'):
                    image_url = img_tag['data-src']
                else:
                    image_url = img_tag['src'] if img_tag else None
            else:
                image_url = None

            # saving data into database
            Product.objects.create(
                name=title_text or "نام محصول نامشخص",
                price=price_text or "قیمت نامشخص",
                image_url=image_url or "../static/default-product.png"
            )

    else:
        print("Request not Successful!")


# extract data from Tagmond
def crawl_tagmond():
    page = requests.get('https://tagmond.com/p/all-accessories-glasses')

    if page.status_code == 200:
        soup = BeautifulSoup(page.text, 'html.parser')

        all_cards = soup.find_all('li', attrs={"class": "mix color-2 check2 radio2 option2"})

        for card in all_cards:
            title = card.find('h2', attrs={"class": "header3"})
            title_text = title.text.strip() if title else None

            price = card.find('p', attrs={"class": "price-label"})
            price_text = price.text.strip() if price else None

            image = card.find('img', attrs={"class": "product-image-medium"})
            image_url = image['data-original'] if image and 'data-original' in image.attrs else None

            # saving data into database
            Product.objects.create(
                name=title_text or "نام محصول نامشخص",
                price=price_text or "قیمت نامشخص",
                image_url=image_url or "../static/default-product.png"
            )

    else:
        print("Request not Successful!")
