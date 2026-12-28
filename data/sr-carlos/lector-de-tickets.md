# Sr-Carlos/lector-de-tickets

## Resumen

Lector de tickets es un conjunto de tres redes neuronales pequeñas (OCR de detección de líneas, OCR de reconocimiento de texto y un clasificador de alimentos) desarrollado por Sr-Carlos para la app Nevera, que avisa de productos a punto de caducar. El sistema recibe la foto de un ticket de supermercado español o catalán y devuelve los productos, su precio y la categoría de alimento a la que pertenecen, todo ello ejecutándose íntegramente en el dispositivo sin conexión a red.

La relevancia del modelo está en su huella: las tres redes suman 2,0 MB en formato ONNX con cuantización int8, lo que lo hace viable en móviles de gama media sin acceso a la nube ni a GPUs. Se ha obtenido por destilación desde un maestro PP-OCRv6 small (3,03 M de parámetros), seguida de poda y entrenamiento para enteros de 8 bits, y se distribuye con un segundo lector en coma flotante para procesadores sin instrucciones SIMD de enteros.

El modelo se publica bajo licencia Apache 2.0, con soporte de español y catalán, y está orientado a un caso de uso muy concreto: extracción estructurada de líneas de compra con verificación de la suma total para detectar lecturas erróneas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes convolucionales de OCR (detección + reconocimiento) y clasificador de alimentos, en ONNX |
| Parametros totales | 1,59 M (0,43 M detección + 0,64 M reconocimiento + 0,52 M alimentos); el maestro opcional suma 3,03 M adicionales |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de imagen a texto por renglón; no es un modelo de lenguaje) |
| Tipos de cuantizacion | int8 (letras.onnx) y coma flotante (letras_decimales.onnx) |
| Idiomas soportados | es, ca |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El sistema está compuesto por cuatro artefactos en inferencia: `renglones.onnx` (0,43 M de parámetros, 0,62 MB) detecta líneas de texto y deriva de un PP-OCRv6 tiny de PaddlePaddle vuelto a entrenar; `letras.onnx` (0,64 M, 0,79 MB) reconoce cada línea y parte del PP-OCRv6 tiny al que se añadieron dos capas de atención nuevas; `letras_decimales.onnx` (0,64 M, 0,76 MB) es la misma red en coma flotante para CPUs sin instrucciones de enteros; y `alimentos.onnx` (0,52 M, 0,55 MB) clasifica del nombre impreso a la familia de alimento, entrenado desde cero. Se incluye además `maestro/letras.onnx` (3,03 M, 12,2 MB), derivado de PP-OCRv6 small, que se usó como profesor y no es necesario en producción.

El entrenamiento siguió tres pasos descritos en la model card: limpieza de datos, destilación desde el maestro hacia el alumno y, posteriormente, poda del alumno y entrenamiento con enteros de 8 bits. El conjunto de datos propio es `Sr-Carlos/tickets-de-la-compra`. El modelo también incorpora una lógica de autoverificación en inferencia: como los importes deben sumar el total del ticket, si no cuadran la imagen se vuelve a leer hasta dos veces con otro tamaño y se conserva, renglón a renglón, la lectura con mayor confianza.

## Capacidades

- Detección de renglones de texto en fotografías de tickets con papel arrugado, doblado, enrollado, curvo o hecho una bola.
- Reconocimiento de caracteres en condiciones de luz variable (día, flash, bombilla, sombra, contraluz, penumbra), desenfoque, movimiento, rotaciones de hasta 50 grados, giro de la hoja y tinta desgastada o rayada.
- Extracción estructurada de productos con nombre, cantidad, importe, familia de alimento y puntuación de confianza (`sure`).
- Clasificación del producto en familia de alimento (chocolate, aceitunas, tofu, picatostes, etc.) y en grupo.
- Cálculo del campo `missing`, que indica cuánto falta para que la suma de productos coincida con el total del ticket.
- Verificación automática de coherencia mediante reintentos de lectura con distintas escalas.
- Ejecución completa en el dispositivo (on-device) sin conexión, con dependencias mínimas (numpy, scipy, pillow, onnxruntime).
- Idiomas: español y catalán.
- No dispone de tool calling, modo de razonamiento ni capacidades de visión generativa más allá del OCR y la clasificación descritos.

## Casos de uso

- Gestión de despensa y caducidad en una app móvil: el modelo convierte la foto de un ticket en una lista de productos y familias de alimento que la app Nevera usa para avisar de caducidades; funciona sin conexión y con 2 MB de modelo, lo que permite incluirlo en la app sin costes de servidor.
- Extracción de gasto doméstico: los campos `name`, `amount`, `food` y `total` permiten poblar una base de datos de compras con importes verificados; si `missing` es 0, la lectura es consistente y puede registrarse sin revisión manual.
- Digitalización de tickets para contabilidad y control de gastos de empresa: el modelo lee tickets en español y catalán con buena tolerancia a distorsiones (papel arrugado, fotos de lado, penumbra) y devuelve texto plano por renglón más importes.
- Clasificación automática de alimentos para recomendaciones dietéticas: `alimentos.onnx` mapea el nombre impreso a familia (por ejemplo, chocolate o aceitunas) con un 90 % de acierto en 433 nombres no vistos, lo que permite agregar el ticket en catálogo de productos.
- Extracción en dispositivos de gama media sin GPU: la cuantización int8 y las 2 MB totales permiten procesar tickets en terminales con SIMD de enteros; en CPUs sin esas instrucciones existe el lector en coma flotante con rendimiento similar (95,6 % de renglones sin errores frente al 95,9 % del int8 en 215 tickets reales).
- Escaneo masivo de archivos históricos de tickets físicos: las métricas por condición muestran resistencia razonable a escaneos (86 % de renglones sin error), fotos de pantalla (90 %) y envío por mensajería (88 %), útil para digitalizar lotes de documentos fotografiados sin necesidad de servidor.
- Integración en pipeline de OCR previo a un modelo de lenguaje: el JSON de salida (`rows`, `products`, `total`, `missing`) alimenta directamente una capa posterior de análisis o generación de informes en castellano.

## Benchmarks y rendimiento

La model card publica cifras de evaluación sobre tickets no vistos en entrenamiento (renglones leídos sin un solo error):

| Examen | Renglones | Sin un solo fallo |
|---|---:|---:|
| 215 tickets reales de 19 países, con arrugas, poca luz o a distancia | 3.402 | 95,9 % |
| 188 tickets reales re-fotografiados con cámara simulada | 5.059 | 77,2 % |
| 300 tickets sintéticos con todas las situaciones mezcladas | 14.493 | 89,5 % |

Comparativa de lectores completos (con las reglas de composición de la app Nevera):

| | PP-OCRv6 tiny sin reentrenar | Este modelo | ML Kit (Google) |
|---|---:|---:|---:|
| Tickets españoles que suman su total a la primera lectura, de 91 | 79 | 85 | 71 |
| Los mismos con un máximo de tres lecturas | 86 | 87 | 82 |
| Productos bien reconocidos en 117 productos de otras 11 fotos | 91 | 115 | 96 |

Otros resultados publicados: acierto del clasificador de familia de alimento en 388 de 433 nombres no vistos (90 %); y en la prueba de 300 fotos sintéticas, hasta 13.493 renglones correctos en las condiciones más favorables (luz de día, papel liso) y el peor caso en penumbra con un 63 % de renglones sin error.

No se han publicado resultados de benchmarks sobre MMLU, HumanEval, GSM8K ni otros conjuntos de propósito general, porque el modelo es de OCR y clasificación, no de lenguaje.

## Requisitos de hardware

- El tamaño total en disco es de aproximadamente 2,0 MB para las tres redes de inferencia y 12,2 MB si se incluye el maestro opcional.
- No requiere GPU: está pensado para CPU de móvil mediante ONNX Runtime.
- En CPUs con instrucciones SIMD de enteros de 8 bits (en Android, comprobable viendo `asimddp` en `/proc/cpuinfo`), usar `letras.onnx`; en CPUs sin esas instrucciones (o en ordenadores sin VNNI), usar `letras_decimales.onnx`, que `predict.py` selecciona por defecto.
- Despliegue: ONNX Runtime con numpy, scipy y pillow; el paquete se instala con `pip install numpy scipy pillow onnxruntime`.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/idiomas | Tamaño en disco | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Lector de tickets (este modelo) | 1,59 M en inferencia (3,03 M maestro opcional) | es, ca; imagen a texto por renglón | 2,0 MB | Apache 2.0 | 95,9 % renglones sin error en 215 tickets reales; 85/91 tickets que cuadran a la primera |
| PP-OCRv6 tiny (PaddlePaddle, sin reentrenar) | No detallado | Multilingüe genérico | No detallado | No detallado | 79/91 tickets que cuadran a la primera lectura; 86/91 con hasta tres |
| PP-OCRv6 small (PaddlePaddle) | 3,03 M (maestro incluido) | Multilingüe genérico | 12,2 MB | No detallado | Usado como profesor; se le atribuye no acertar ni la mitad de las letras en renglones ilegibles |
| ML Kit Text Recognition (Google) | No disponible | Multilingüe | SDK propietario | Propietaria | 71/91 tickets que cuadran a la primera; 82/91 con tres lecturas |

## Limitaciones y advertencias

- Las métricas comparativas están sesgadas a favor: según la propia model card, las reglas de composición de la app Nevera se ajustaron mirando varios de los 91 tickets de prueba, por lo que las tres columnas son optimistas; la implementación de `predict.py` usa reglas más sencillas y cuadra 73 tickets.
- En las dos filas de evaluación de tickets re-fotografiados y sintéticos quedan excluidos los renglones ilegibles, definidos como aquellos en los que ni el maestro acierta la mitad de las letras; la evaluación no es, por tanto, sobre el cien por cien del texto.
- El reconocimiento en penumbra cae al 63 % de renglones sin errores y a un 80 % en papel "hecho una bola"; las fotografías en malas condiciones producen errores suficiente como para recomendar el mecanismo de reintento y la verificación por suma total.
- El clasificador de alimentos acierta el 90 % de familias en nombres no vistos, lo que deja un 10 % de error persistente en la etiqueta `food`; conviene no confiar en esa etiqueta como dato crítico sin revisión.
- El modelo solo cubre español y catalán y está entrenado con tickets de supermercado; no está validado para otros tipos de documento (facturas en otros formatos, albaranes, recibos manuscritos).
- Riesgo de alucinación en el sentido de lectura errónea: el modelo puede devolver importes o nombres plausibles pero incorrectos, por lo que la comprobación `missing` debe ser obligatoria en producción.
- Licencia Apache 2.0: permite uso comercial y modificación sin restricciones adicionales conocidas, siempre con atribución y aviso de licencia.
- El repositorio ocupa 0.0 GB y tiene 48 descargas, lo que indica un modelo reciente y poco validado por la comunidad; no hay evidencia pública de inferencia a escala.

## Enlaces

- Hugging Face: https://huggingface.co/Sr-Carlos/lector-de-tickets
- Modelos base (PaddlePaddle): PP-OCRv6_tiny_rec_safetensors, PP-OCRv6_tiny_det_safetensors y PP-OCRv6_small_rec_safetensors
- Dataset: Sr-Carlos/tickets-de-la-compra
- Artículos referenciados en los tags: arxiv:2609.16085 y arxiv:1906.10771 (referencias incluidas por el autor; no se dispone del título en la información proporcionada)
