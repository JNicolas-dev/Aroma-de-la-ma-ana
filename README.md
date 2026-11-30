# Cafetería Aroma de la Mañana

Sistema de pedidos de autoservicio para una cafetería, desarrollado en Python y Gradio como proyecto académico de Patrones de Diseño.

## Patrones de diseño implementados

- **Factory Method:** creación de bebidas base.
- **Abstract Factory:** creación de familias de piezas de envase.
- **Decorator:** personalización de bebidas con extras y tamaños.
- **Facade:** coordinación de la confirmación del pedido.
- **Strategy:** aplicación intercambiable de descuentos.
- **State:** gestión de los estados de cada pedido.


- Python 3.10 o superior.
- pip.

```bash
python -m venv .venv
```

```powershell
.venv\Scripts\activate
```

```bash
pip install -r requirements.txt
```

```bash
python app.py
```

Gradio mostrará en la terminal la dirección local para abrir la aplicación en el navegador.

La aplicación está preparada para un servicio web que asigne el puerto mediante la variable de entorno `PORT` y requiera escuchar en `0.0.0.0`.

- El cobro es una simulación académica; no se conecta a bancos ni pasarelas de pago.
- Los pedidos y las ventas se conservan en memoria mientras el proceso está activo. Al reiniciar la aplicación, se reinician esos datos.
- Esta versión no incorpora una base de datos persistente ni sincronización entre varios dispositivos.

El archivo `cafeteria_aroma_de_la_manana_proyecto.ipynb` se conserva como material de desarrollo y explicación de los patrones. La aplicación ejecutable está en `app.py`.
