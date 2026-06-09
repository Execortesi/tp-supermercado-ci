# Sistema de Procesamiento de Compras - Supermercado

Proyecto integrador para la materia de Programación.  
Implementa un sistema de procesamiento de compras con Integración Continua (CI) usando GitHub Actions.

## Estructura del proyecto

```
├── supermercado.py          # Código principal del sistema
├── test_supermercado.py     # Tests unitarios
├── requirements.txt         # Dependencias
├── .github/
│   └── workflows/
│       └── ci.yml           # Pipeline de CI
└── README.md
```

## Funcionalidades

- **Ordenamiento Bubble Sort** de registros por sucursal, producto y fecha
- **Procesamiento de CSV** con compras por sucursal y producto
- **Cálculo de totales** de unidades e importes
- **Detección del producto** de mayor y menor compra por sucursal
- **Validación de datos** de entrada

## Cómo ejecutar

```bash
python supermercado.py
```

El programa solicitará el path del CSV y si el archivo ya está ordenado.

## Cómo ejecutar los tests

```bash
pip install -r requirements.txt
pytest test_supermercado.py -v
```

## CI/CD

El pipeline de GitHub Actions se activa automáticamente en cada Pull Request hacia `main`.  
El merge solo se permite si todos los tests pasan correctamente.

## Autor
Exequiel Cortesi
