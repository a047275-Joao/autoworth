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
