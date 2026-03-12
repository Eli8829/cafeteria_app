def validar_matricula(matricula):
    return matricula.isdigit() and len(matricula) == 8
