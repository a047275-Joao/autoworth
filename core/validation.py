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


def price_verdict(price, median, sample_size):
    """Explain asking price versus a median; require a minimally useful sample."""
    if sample_size < 3 or median is None or median <= 0:
        return "Dados insuficientes", "É necessária uma amostra de pelo menos 3 anúncios comparáveis para avaliar o preço."
    difference = (price - median) / median
    if difference <= -0.10:
        return "Abaixo das referências", f"O preço está {abs(difference):.0%} abaixo da mediana. Confirma o estado, o histórico e se os dados dos anúncios são comparáveis."
    if difference < -0.03:
        return "Preço potencialmente bom", f"O preço está {abs(difference):.0%} abaixo da mediana das referências."
    if difference <= 0.03:
        return "Em linha com as referências", "O preço está dentro de 3% da mediana dos anúncios comparáveis."
    if difference < 0.10:
        return "Acima das referências", f"O preço está {difference:.0%} acima da mediana. Pode valer a pena negociar ou verificar diferenças de equipamento e estado."
    return "Bastante acima das referências", f"O preço está {difference:.0%} acima da mediana. Verifica se há diferenças relevantes ou considera negociar."
