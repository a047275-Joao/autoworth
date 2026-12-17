"""Small client for the authorized Auto-API Standvirtual offers endpoint."""
import os

import requests


class AutoAPIError(Exception):
    """Raised when Auto-API cannot return a usable offer response."""


def get_credentials(secrets=None):
    secrets = secrets or {}
    api_key = os.getenv("AUTO_API_KEY") or secrets.get("AUTO_API_KEY", "")
    access_name = os.getenv("AUTO_API_ACCESS_NAME") or secrets.get("AUTO_API_ACCESS_NAME", "")
    return access_name.strip(), api_key.strip()


def search_standvirtual(make, model, year, mileage, fuel="Qualquer", price=None, *,
                        access_name, api_key, timeout=20):
    if not access_name or not api_key:
        raise AutoAPIError("Configura AUTO_API_ACCESS_NAME e AUTO_API_KEY para pesquisar anúncios reais.")

    params = {
        "api_key": api_key,
        "page": 1,
        "mark": "VW" if make.strip().casefold() in {"volkswagen", "vw"} else make.strip(),
        "model": model.strip(),
        "year_from": max(1950, int(year) - 3),
        "year_to": min(2050, int(year) + 3),
        "km_age_from": max(0, int(mileage * 0.5)),
        "km_age_to": int(mileage * 1.5) if mileage else 500000,
    }
    fuel_map = {
        "Gasolina": "Gasoline", "Gasóleo": "Diesel", "Elétrico": "Electric",
        "Híbrido": "Hybrid (gasoline)", "Plug-in híbrido": "Plug-in hybrid",
    }
    if fuel in fuel_map:
        params["engine_type"] = fuel_map[fuel]
    if price:
        params["price_to"] = int(price * 1.5)

    url = f"https://{access_name}.auto-api.com/api/v3/standvirtual/offers"
    try:
        response = requests.get(url, params=params, timeout=timeout)
        response.raise_for_status()
        payload = response.json()
    except requests.RequestException as exc:
        raise AutoAPIError(f"Não foi possível contactar a Auto-API: {exc}") from exc
    except ValueError as exc:
        raise AutoAPIError("A Auto-API devolveu uma resposta que não é JSON válido.") from exc

    offers = payload.get("result", []) if isinstance(payload, dict) else []
    normalized = []
    for offer in offers:
        car = offer.get("data", offer)
        try:
            offer_price = float(car["price"])
            offer_year = int(car["year"])
            offer_km = int(car["km_age"])
        except (KeyError, TypeError, ValueError):
            continue
        normalized.append({
            "make": car.get("mark", ""),
            "model": car.get("model", ""),
            "version": car.get("complectation", ""),
            "year": offer_year,
            "mileage": offer_km,
            "fuel": car.get("engine_type", ""),
            "price": offer_price,
            "country": "Portugal",
            "city": car.get("city") or car.get("region") or "",
            "url": car.get("url", ""),
            "source": "Standvirtual via Auto-API",
            "date": car.get("created_at", ""),
        })
    return normalized
