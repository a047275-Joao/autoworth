def validate_car(year, mileage, price, make, model):
    errors = []
    if year < 1950:
        errors.append("O ano deve ser igual ou posterior a 1950.")
    if mileage < 0:
        errors.append("A quilometragem não pode ser negativa.")
    if price <= 0:
        errors.append("O preço deve ser superior a zero.")
    if not make.strip() or not model.strip():
        errors.append("Preenche a marca e o modelo.")
    return errors


def comparable_cars(target, cars):
    """Return same-market, same-model listings within a broad year/km window."""
    target_id, make, model, year, mileage, fuel, price, country = target[:8]
    make_key, model_key = make.strip().casefold(), model.strip().casefold()
    matches = []
    for car in cars:
        car_id, car_make, car_model, car_year, car_mileage, car_fuel, car_price, car_country = car[:8]
        if car_id == target_id:
            continue
        if car_make.strip().casefold() != make_key or car_model.strip().casefold() != model_key:
            continue
        if car_country != country or abs(car_year - year) > 3:
            continue
        if mileage and abs(car_mileage - mileage) / mileage > 0.5:
            continue
        matches.append(car)
    return matches
