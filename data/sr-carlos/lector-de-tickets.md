# Sr-Carlos/lector-de-tickets

## Resumen

Lector de tickets es un conjunto de tres redes neuronales pequeñas (2,0 MB en total) desarrollado por Sr-Carlos para leer fotografías de tickets de supermercado españoles y devolver productos, precios y la familia de alimento a la que pertenece cada uno. El modelo resuelve el problema de extraer información estructurada de recibos en el propio dispositivo, sin conexión, pensado originalmente para Nevera, una aplicación que avisa de alimentos próximos a caducar.

La arquitectura se basa en una red de detección de renglones (`renglones.onnx`, 0,43 M de parámetros) y dos variantes de una red de reconocimiento de texto (`letras.onnx` y `letras_decimales.onnx`, 0,64 M cada una), seguidas de un clasificador de alimentos (`alimentos.onnx`, 0,52 M). Los modelos derivan de PP-OCRv6 de PaddlePaddle, fueron destilados desde un maestro de 3,03 M de parámetros y podados y cuantizados a enteros de 8 bits.

Es relevante ahora por su enfoque de eficiencia extrema: 2 MB de pesos, inferencia local en móvil con ONNX Runtime y una precisión reportada del 95,9 % de renglones sin errores sobre 215 tickets reales. Todo el paquete se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales convolucionales/recurrentes derivadas de PP-OCRv6 (deteccion de renglones + reconocimiento de texto + clasificador de alimentos) |
| Parametros totales | 2,0 M en el paquete desplegable (0,43 M deteccion + 0,64 M reconocimiento + 0,52 M alimentos); maestro de 3,03 M incluido aparte |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, procesa imagen de entrada); no disponible |
| Tipos de cuantizacion | int8 (enteros de 8 bits) para `letras.onnx`; variante float para `letras_decimales.onnx` |
| Idiomas soportados | es (espanol), ca (catalan) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El sistema encadena tres etapas: `renglones.onnx` localiza los renglones de texto en la imagen, `letras.onnx` (o `letras_decimales.onnx`) transcribe cada renglón y `alimentos.onnx` clasifica el nombre del producto en una familia de alimento. La red de detección parte de PP-OCRv6 tiny de PaddlePaddle y fue reentrenada; la red de reconocimiento añade dos capas de atención sobre PP-OCRv6 tiny, se destiló desde un maestro basado en PP-OCRv6 small (3,03 M de parámetros) y se podó; el clasificador de alimentos se entrenó desde cero.

El entrenamiento se realizó sobre el conjunto `Sr-Carlos/tickets-de-la-compra` y datos sintéticos, con un pipeline de limpieza de datos descrito parcialmente en la model card. La cuantización a int8 permite usar `letras.onnx` en procesadores con instrucciones de multiplicación entera (como `asimddp` en Android), mientras que `letras_decimales.onnx` se reserva para dispositivos sin soporte VNNI o equivalente. El pipeline incluye verificación aritmética: si la suma de productos no cuadra con el total, se relee hasta dos veces con otro tamaño de imagen y se elige la lectura más segura por renglón.

## Capacidades

- Reconocimiento de texto en imágenes de tickets de supermercado (OCR) en español y catalán, con manejo de ruido, arrugas, inclinación, giro, luz adversa y tinta gastada.
- Detección automática de renglones y extracción de productos con nombre, cantidad, importe y precio por kilo cuando aplica.
- Clasificación del nombre de producto en familia de alimento (`food` y `group`) con una puntuación de confianza (`sure`) entre 0 y 1.
- Verificación automática del total del ticket y cálculo de la diferencia (`missing`) para detectar lecturas incompletas.
- Relectura adaptativa con cambio de tamaño cuando la suma no cuadra.
- Funcionamiento totalmente sin conexión en el dispositivo.
- No dispone de generación de texto libre, tool calling, capacidades de agentes, visión general ni audio; es un pipeline específico de OCR y extracción estructurada.

## Casos de uso

- **Gestión de despensa y alertas de caducidad en apps móviles**: el pipeline devuelve los productos de cada ticket con su familia de alimento, lo que permite a una app como Nevera mantener inventario y avisar de fechas límite sin enviar fotos a la nube.
- **Contabilidad personal offline**: la extracción de importes y totales verificados (campo `missing`) permite registrar gastos de la compra en el dispositivo, con privacidad total al no requerir conexión.
- **Digitalización de archivos de tickets en lotes**: en un sistema con ONNX Runtime se pueden procesar fotografías almacenadas de recibos españoles o catalanes y generar registros estructurados en JSON para bases de datos o hojas de cálculo.
- **Validación de sumas en reclamaciones**: la comprobación aritmética entre productos y total ayuda a detectar tickets mal leídos o inconsistentes antes de usarlos como justificante.
- **Punto de venta o caja en comercios pequeños**: integrado en un terminal con cámara, el modelo puede transcribir tickets impresos para conciliación entre la impresora y el sistema de caja, incluso en equipos sin GPU.
- **Integración en aplicaciones de nutrición y dietética**: la clasificación a nivel de familia de alimento sirve para categorizar compras y generar estadísticas de consumo sin necesidad de etiquetas externas.
- **Digitalización de compras para subvenciones o ayuda alimentaria**: el campo `missing` y la confianza por producto permiten marcar casos dudosos para revisión manual en lugar de reprocesar automáticamente.

## Benchmarks y rendimiento

| Examen | Renglones | Sin un solo fallo |
|---|---:|---:|
| 215 tickets reales de 19 países (arrugados, a oscuras o de lejos) | 3.402 | 95,9 % |
| 188 tickets reales refotografiados con cámara simulada | 5.063 | 77,3 % |
| 300 tickets sintéticos con situaciones mezcladas | 14.493 | 89,5 % |

`letras_decimales.onnx` lee sin error el 95,6 % de los renglones de los 215 tickets reales.

| | PP-OCRv6 tiny sin reentrenar | Este modelo | ML Kit de Google |
|---|---:|---:|---:|
| Tickets españoles con suma correcta a la primera lectura (de 91) | 79 | 85 | 71 |
| Los mismos, con hasta tres lecturas | 86 | 87 | 82 |
| Productos bien reconocidos en otras 11 fotos (de 117) | 91 | 115 | 96 |

Además, la clasificación de familia de alimento acierta 388 de 433 nombres de ticket no vistos (90 %). Las cifras de la comparativa emplean las reglas de agrupación de la app Nevera y son algo optimistas; `predict.py` incluye reglas más sencillas con las que el modelo cuadra 73 tickets de 91.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (inferencia en CPU); 2,0 MB de pesos totales.
- GPU recomendadas: no requiere GPU; cualquier CPU capaz de ejecutar ONNX Runtime.
- Cabe en cualquier dispositivo consumer, incluidos móviles de gama baja y ordenadores sin GPU.
- Opciones de despliegue: ONNX Runtime (dependencias `numpy`, `scipy`, `pillow`, `onnxruntime`); script `predict.py` incluido en el repositorio.
- Selección de red según hardware: `letras.onnx` (int8) en dispositivos con multiplicación entera vectorial (`asimddp` en Android, VNNI en x86); `letras_decimales.onnx` como alternativa por defecto si no se especifica otra cosa.
- Latencia y throughput: no disponible (la model card no publica tiempos de inferencia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lector de tickets (este modelo) | 2,0 M (3 redes) | OCR de tickets es/ca + clasificacion de alimentos | 95,9 % renglones sin fallo en 215 tickets reales; 85/91 sumas correctas | Apache 2.0 | Hugging Face, ONNX |
| PP-OCRv6 tiny (sin reentrenar) | no disponible | OCR general | 79/91 tickets españoles con suma correcta | apache-2.0 (PaddlePaddle) | Hugging Face (modelos base enlazados) |
| ML Kit (Google) | no disponible | OCR de recibos | 71/91 sumas a la primera; 82/91 con tres lecturas | propietaria | SDK móvil de Google |
| PP-OCRv6 small (maestro incluido) | 3,03 M (red de reconocimiento) | OCR general | no disponible | apache-2.0 (PaddlePaddle) | Hugging Face |

## Limitaciones y advertencias

- Es un modelo especializado en tickets de supermercado españoles y catalanes; no es un OCR generalista ni sirve para otros dominios o idiomas.
- Las cifras de precisión sobre tickets reales refotografiados caen al 77,3 %, y en condiciones de poca luz (penumbra) el porcentaje de renglones sin fallo baja al 63 %.
- El rendimiento de la comparativa contra otros lectores está inflado por las reglas de la app Nevera; con las reglas sencillas de `predict.py`, el modelo cuadra 73 de 91 tickets.
- La clasificación de alimentos acierta el 90 % de los nombres no vistos, por lo que un 10 % de categorías será incorrecto.
- Riesgo de alucinación en OCR: en renglones ilegibles la red puede devolver transcripciones plausibles pero falsas; el campo `missing` solo detecta estas fallas cuando la suma no cuadra.
- Riesgo de sesgo por los datos de entrenamiento, limitados a tickets de supermercado españoles; nombres de productos, formatos de precio y monedas distintos a los de España no están cubiertos.
- En renglones que nadie puede leer (donde el maestro no acierta ni la mitad de las letras) las cifras de la model card los excluyen, por lo que la precisión real en escenarios extremos es inferior a las cifras publicadas.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y los créditos al autor.
- El repositorio tiene 0 descargas y 0 likes en la fecha de creación; no hay comunidad ni validación externa que lo respalde.
- El contenido del repositorio indica un tamaño de 0,0 GB en metadatos, aunque la model card describe archivos de hasta 12,2 MB (maestro incluido).

## Enlaces

- Hugging Face: https://huggingface.co/Sr-Carlos/lector-de-tickets
- Modelos base:
  - https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_rec_safetensors
  - https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_det_safetensors
  - https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_safetensors
- Dataset: https://huggingface.co/datasets/Sr-Carlos/tickets-de-la-compra
- Papers citados en los tags: arXiv 2609.16085 y arXiv 1906.10771 (no se especifica su título en la información disponible)
