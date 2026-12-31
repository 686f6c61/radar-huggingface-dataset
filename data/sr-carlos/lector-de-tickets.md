# Sr-Carlos/lector-de-tickets

## Resumen

`Sr-Carlos/lector-de-tickets` es un pipeline de OCR especializado en tickets de supermercado espanoles, desarrollado por el usuario Sr-Carlos. No es un modelo generativo de lenguaje, sino un conjunto de cuatro redes pequenas (0,43 M, 0,64 M y 0,52 M de parametros, mas un modelo de palabras de 0,05 M) que reciben la foto de un ticket y devuelven los productos, sus precios y la categoria de alimento a la que pertenece cada uno. El conjunto pesa unos 2,0 MB y esta disenado para ejecutarse completamente en el dispositivo, sin conexion.

El modelo parte de los detectores y reconocedores PaddlePaddle PP-OCRv6 (`tiny` y `small`), reentrenados y complementados con dos capas de atencion nuevas en el modulo de reconocimiento. Posteriormente se destilo desde un maestro de 3,03 M de parametros, se podo y se convirtio a enteros de 8 bits, con una variante en coma flotante (`letras_decimales.onnx`) para procesadores sin instrucciones SIMD de enteros. La relevancia practica es clara: OCR de tickets con validacion aritmetica integrada (los importes deben sumar el total), en un tamano apto para moviles de gama media y con licencia Apache 2.0.

La libreria es ONNX y el idioma de los datos de entrenamiento es espanol y catalan. El repositorio ocupa 0,0 GB segun los metadatos de Hugging Face, con 64 descargas y ninguna marca de "me gusta" en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuatro redes de vision y una red de etiquetado de palabras; detectores y reconocedores derivados de PP-OCRv6 con dos capas de atencion anadidas en el reconocedor |
| Parametros totales | 1,59 M en las redes ONNX operativas (0,43 M + 0,64 M + 0,52 M); 0,05 M adicionales en `palabras.json`; 3,03 M en el maestro, no necesario para inferencia |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision, sin ventana de contexto de texto) |
| Tipos de cuantizacion | Int8 (enteros de 8 bits) y coma flotante (variante `letras_decimales.onnx`) |
| Idiomas soportados | Espanol (es), catalan (ca) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y JSON (`palabras.json`) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de OCR en cascada: `renglones.onnx` detecta las lineas de texto sobre la imagen, `letras.onnx` (o su version decimal) reconoce el contenido de cada linea y `alimentos.onnx` clasifica el nombre leido en una familia de alimento. La red de palabras (`palabras.json`) se aplica despues para asignar a cada palabra un papel funcional: nombre (`N`), importe (`A`), precio unitario (`U`), cantidad (`Q`), kilos (`K`), descuento (`D`), total (`T`) u otro (`O`), marcando con `▶` la primera palabra de cada producto.

El entrenamiento parte de pesos de PaddlePaddle PP-OCRv6: `PaddlePaddle/PP-OCRv6_tiny_det_safetensors` y `PaddlePaddle/PP-OCRv6_tiny_rec_safetensors` para los modulos operativos, y `PaddlePaddle/PP-OCRv6_small_rec_safetensors` para el maestro. Al reconocedor `tiny` se le anadieron dos capas de atencion, se le distilo desde el maestro `small` de 3,03 M de parametros, se le aplico poda y se convirtio a int8. La red de palabras y `alimentos.onnx` se entrenaron desde cero con tickets de texto sinteticos y con el dataset `Sr-Carlos/tickets-de-la-compra`.

Como innovacion funcional, el sistema incorpora una comprobacion aritmetica: si la suma de los importes extraidos no coincide con el total del ticket, el pipeline relee la imagen hasta dos veces con otro tamano y elige por linea la lectura con mayor confianza. La salida incluye un campo `missing` con la diferencia entre la suma de productos y el total (`0.0` si cuadra) y un campo `sure` en el rango 0 a 1 para la clasificacion de alimento.

## Capacidades

- Deteccion de renglones de texto en fotografias de tickets, incluidas imagenes enrolladas, giradas, inclinadas o con tinta desgastada.
- Reconocimiento de caracteres optimizado para el formato de ticket de supermercado espanol y catalan.
- Extraccion estructurada de productos con nombre, cantidad, kilos, importe, familia de alimento y grupo.
- Clasificacion del nombre impreso en familias de alimentos (por ejemplo, chocolate, aceitunas, tofu, picatostes).
- Etiquetado funcional de cada palabra leida con ocho roles (`N`, `A`, `U`, `Q`, `K`, `D`, `T`, `O`) y deteccion del inicio de producto.
- Validacion aritmetica del ticket mediante el campo `missing`, con relectura automatica de hasta dos intentos adicionales.
- Estimacion de confianza por producto en la clasificacion de alimento (`sure`).
- Ejecucion completa en el dispositivo con ONNX Runtime, sin dependencia de red.
- Interfaz de linea de comandos (`predict.py`) y utilidad de inspeccion de etiquetas (`palabras.py`).

## Casos de uso

- Aplicacion movil de gasto domestico: el usuario fotografia el ticket tras la compra y la aplicacion obtiene los productos y el total gastado sin subir la imagen a un servidor. El tamano de 2 MB y la ejecucion con ONNX Runtime hacen viable el procesamiento local incluso en moviles de gama media.
- Automatizacion contable de pequenos comercios y autonomos: lectura por lotes de tickets acumulados para extraer importes y clasificarlos por familia de alimento, aprovechando el campo `missing` como control de calidad por documento.
- Etiquetado de dietas y analisis nutricional: la salida por alimento (`food`, `group`) permite agregar el gasto y el consumo por categoria (chocolate, aceitunas, tofu, picatostes) a partir de los tickets del usuario.
- Extraccion de datos para reentrenamiento de modelos de vision: el campo `rows` devuelve las lineas reconocidas tal cual, lo que facilita construir corpus de texto de tickets a bajo coste y sin conexion.
- Validacion de proveedores o compras en aplicaciones B2B de distribucion: el pipeline comprueba que los importes impresos cuadran con el total, reduciendo errores de transcripcion manual en facturas de supermercado.
- Aplicaciones offline en entornos sin cobertura: la ejecucion local permite usar el lector en supermercados subterraneos, almacenes o zonas rurales sin cobertura de datos.
- Procesamiento embebido en terminales de punto de venta o dispositivos con recursos limitados: el modulo `palabras.json` (0,05 M) y los modelos de menos de 0,7 M permiten integrar la extraccion en hardware modesto.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a pruebas sobre tickets no vistos durante el entrenamiento. La metrica es el porcentaje de renglones leidos sin un solo fallo, ignorando espacios y el separador decimal.

| Examen | Renglones | Sin un solo fallo |
|---|---:|---:|
| 215 tickets reales de 19 paises, arrugados, oscuros o lejanos | 3.402 | 95,5 % |
| 188 tickets reales recapturados con camara simulada | 5.059 | 75,6 % |
| 300 tickets inventados con situaciones mezcladas | 14.493 | 89,5 % |
| 160 tickets inventados en papel fino con texto por detras visible | 8.133 | 91,2 % |

Las cifras corresponden a `letras.onnx`. `letras_decimales.onnx` lee sin fallo el 95,6 % de los renglones de los 215 tickets reales. En las tres ultimas filas se excluyen los renglones que el maestro tampoco acierta en al menos la mitad de las letras.

Comparativa frente a otros lectores, contando tickets que suman su total y productos bien reconocidos:

| Metrica | PP-OCRv6 tiny sin reentrenar | Este modelo | ML Kit (Google) |
|---|---:|---:|---:|
| Tickets espanoles que suman su total a la primera lectura (de 91) | 80 | 87 | 74 |
| Los mismos, con un maximo de tres lecturas | 87 | 88 | 82 |
| Productos bien reconocidos en 11 fotos adicionales (de 117) | 91 | 114 | 96 |

Nota del autor: en esa tabla las lecturas de los tres sistemas pasan por las mismas reglas para unir nombres y precios, reglas no publicadas que se corrigieron revisando varios de esos 91 tickets, por lo que las tres columnas son algo optimistas. El `predict.py` publicado incluye reglas mas sencillas: con ellas solas cuadran 72 de los 91 tickets y, con la red de palabras detras, 79. En 460 fotos sinteticas de las que se conoce la compra real, `predict.py` cuadra 319 tickets solo con reglas y 336 con la red de palabras detras.

## Requisitos de hardware

- Inferencia en CPU sin GPU dedicada: el conjunto operativo ocupa unos 2 MB en disco y menos de 2 M de parametros, por lo que es viable en moviles, Raspberry Pi y mini-PC.
- Variante recomendada segun CPU: `letras.onnx` si el procesador dispone de instrucciones SIMD de enteros (en Android se detecta por `asimddp` en `/proc/cpuinfo`); `letras_decimales.onnx` en caso contrario o en equipos sin VNNI. Es la opcion por defecto de `predict.py` si no se indica otra.
- VRAM estimada: no requiere GPU; en caso de usarse la memoria es del orden de decenas de megabytes. No se publican cifras concretas de VRAM.
- GPU recomendadas: no disponibles como recomendacion especifica, dado que el diseno es para ejecucion en CPU y dispositivos.
- Cabe en GPU de consumo: si, aunque su uso previsto es CPU.
- Opciones de despliegue: ONNX Runtime con `numpy`, `scipy`, `pillow` y `onnxruntime`; despliegue en Android mediante ONNX Runtime Mobile; despliegue en servidor o escritorio con Python (`predict.py`, `palabras.py`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tickets | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`lector-de-tickets`) | 1,59 M operativos (+0,05 M palabras); maestro 3,03 M | No aplica | 87/91 tickets cuadrados a la primera lectura; 114/117 productos en 11 fotos | Apache 2.0 | Hugging Face, ONNX |
| PP-OCRv6 tiny sin reentrenar | No disponible | No aplica | 80/91 y 91/117 | No disponible | PaddlePaddle |
| ML Kit (Google) | No disponible (propietario) | No aplica | 74/91 y 96/117 | Propietaria | SDK de Google |
| PP-OCRv6 small (maestro del modelo) | 3,03 M | No aplica | No disponible como lector de tickets | No disponible | PaddlePaddle |

## Limitaciones y advertencias

- El reconocimiento esta entrenado para tickets de supermercado de Espana; no hay evidencia de generalizacion a otros formatos comerciales ni a idiomas distintos del espanol y el catalan.
- La exactitud cae en condiciones de captura adversas: 75,6 % de renglones perfectos en tickets reales recapturados con camara simulada, frente al 95,5 % en el examen de tickets reales variados.
- En las cifras de tres de los cuatro examenes se excluyen renglones con texto practicamente ilegible, lo que suaviza los porcentajes presentados.
- La comparativa con PP-OCRv6 tiny y ML Kit usa reglas manuales no publicadas y ajena a `predict.py`, por lo que los resultados son algo optimistas. El pipeline publicado con sus reglas simples cuadra 72 de 91 tickets y 79 con la red de palabras.
- La extraccion de productos depende de un campo `sure` de confianza; valores bajos (como 0,544 en el ejemplo del autor) indican clasificacion de alimento poco fiable y deberian filtrarse o revisarse en produccion.
- Riesgo de error en la suma cuando la lectura de importes es incorrecta: el campo `missing` detecta la discrepancia, pero no corrige la causa. La relectura automatica se limita a dos intentos con distinto tamano.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones de los modelos base de PaddlePaddle PP-OCRv6, de las que no se detalla la licencia en la informacion disponible.
- El modelo no incluye una evaluacion de sesgos, DER, ni cobertura de acentos y caracteres especiales mas alla de lo que documentan los examenes publicados.
- `palabras.json` se entrena con tickets de texto inventados, lo que puede introducir un desajuste de dominio frente a tickets reales con abreviaturas de tienda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sr-Carlos/lector-de-tickets
- Dataset de entrenamiento: https://huggingface.co/datasets/Sr-Carlos/tickets-de-la-compra
- Modelo base de reconocimiento (small): https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_safetensors
- Modelo base de reconocimiento (tiny): https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_rec_safetensors
- Modelo base de deteccion (tiny): https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_det_safetensors
- Articulo referenciado (arXiv 2609.16085): https://arxiv.org/abs/2609.16085
- Articulo referenciado (arXiv 1906.10771): https://arxiv.org/abs/1906.10771
