# przemyslvwm/PP-OCRv6_small_rec_pl-husarz

## Resumen

PP-OCRv6_small_rec_pl-husarz es un modelo de reconocimiento de líneas de texto (rec) para OCR de documentos en polaco, desarrollado por el usuario przemyslvwm como un fine-tune de PaddlePaddle/PP-OCRv6_small_rec y convertido a formato ONNX. Resuelve un problema concreto del modelo base: la pérdida de caracteres diacríticos polacos (ą→a, ł→l, Ę→E, Ź→Ż) incluso en texto impreso limpio. La versión v3, la recomendada, corrige además regresiones introducidas en v2 sobre caracteres ajenos al alfabeto polaco (ß, ×), ceros iniciales, mayúsculas en siglas y numeración romana.

El modelo mantiene el mismo formato de entrada, salida y diccionario que el modelo base, de modo que puede sustituirse sin cambios en el código de aplicación (por ejemplo, en RapidOCR). El repositorio se denominó anteriormente PP-OCRv6_small_rec_pl-husarz y la dirección antigua redirige a la actual. Es un proyecto privado no asociado a PaddlePaddle ni a Baidu, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de texto (rec) de la familia PP-OCRv6, con salida CTC; arquitectura interna no detallada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de reconocimiento de líneas de texto; entrada de altura fija 48 px y anchura variable) |
| Tipos de cuantizacion | FP32, sin cuantización |
| Idiomas soportados | polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (archivos PP-OCRv6_rec_small_pl-v3.onnx y PP-OCRv6_rec_small_pl-v2.onnx, 21,2 MB cada uno) |

Especificaciones adicionales relevantes:

| Parametro | Valor |
|---|---|
| Entrada | float32 [N, 3, 48, W] (altura 48 px, anchura variable) |
| Salida | [N, T, 18710], softmax sobre clases CTC |
| Diccionario | 18 708 caracteres (ppocrv6_dict.txt de PaddleOCR sin cambios), embebido en metadatos ONNX bajo la clave `character` |
| Modelo base | PaddlePaddle/PP-OCRv6_small_rec (finetune) |
| Libreria | onnx |
| Pipeline | image-to-text |

## Arquitectura y entrenamiento

El modelo es un fine-tune del reconocedor de líneas PP-OCRv6_small_rec de PaddlePaddle, convertido a ONNX. La entrada es una imagen de línea de texto normalizada a 48 px de altura con anchura variable; la salida es una secuencia de logits sobre un vocabulario de 18 708 caracteres decodificada mediante CTC. El diccionario de caracteres se almacena dentro de los metadatos del propio archivo ONNX, por lo que no se necesita un archivo de vocabulario externo.

El entrenamiento se centró en corregir la pérdida de diacríticos polacos del modelo base y, en la versión v3, en evitar la sobrecorrección: se añadieron datos con caracteres ajenos al alfabeto polaco (ß, ×, ä, ü, ö, é), ceros iniciales en números, siglas en mayúsculas y numeración romana, junto con ejemplos contra la sobrecorrección. Los conjuntos de test se congelaron antes del entrenamiento de cada versión y no se usaron para seleccionar el checkpoint (la selección se hizo sobre un conjunto de validación). No se detallan en la información disponible el número de tokens, la composición exacta del dataset ni el uso de RLHF/DPO (no aplicable a un modelo de reconocimiento).

## Capacidades

- Reconocimiento de líneas de texto en imágenes, con salida de secuencia de caracteres mediante CTC.
- Reconocimiento correcto de diacríticos polacos (ą, ć, ę, ł, ń, ó, ś, ź, ż) en texto impreso, incluyendo degradaciones como fotocopia o foto.
- Manejo de caracteres ajenos al alfabeto polaco presentes en documentos (ß, ×, ä, ü, ö, é).
- Conservación de ceros iniciales en números (0,5%, 0-100), mayúsculas en siglas (ZUS, NFZ, PPK) y numeración romana (I., II., III.).
- Integración directa como módulo `rec` en RapidOCR, sustituyendo al modelo base sin cambios de código.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de modelos generativos; es exclusivamente un modelo de image-to-text para OCR.

## Casos de uso

- Digitalización de documentos administrativos polacos: el modelo reconoce líneas de texto con diacríticos correctos, lo que permite extraer texto de formularios, cartas y expedientes sin perder caracteres como ą o ł, críticos para búsqueda y validación posterior.
- OCR en aplicaciones móviles de escaneo: la versión v3 mantiene un 98,7% de palabras con caracteres polacos en imágenes preparadas como en app móvil (detección de página, enderezado, JPEG, escalado a 2000 px), por lo que es adecuada para pipelines de captura con cámara.
- Procesamiento de documentos legales y notariales: en líneas sintéticas de estilo jurídico con datos ficticios, v3 alcanza un 98,4% de precisión en caracteres polacos y un CER del 0,62%, lo que lo hace apto para extracción de cláusulas y referencias normativas.
- Reconocimiento de numeración y referencias en documentos: la mejora en numeración romana (98/95/93% en I./II./III.) y en ceros iniciales (97-98%) lo hace útil para indexar apartados, artículos y cantidades monetarias.
- Sustitución directa en pipelines RapidOCR existentes: al conservar el mismo formato de entrada, salida y diccionario, se puede reemplazar el modelo `rec` sin modificar el código, lo que facilita la actualización de sistemas OCR ya en producción.
- Procesamiento de documentos con caracteres extranjeros: la capacidad de leer ß y × correctamente (100% en el test) es relevante para documentos comerciales o técnicos que incluyan marcas, unidades o nombres extranjeros.
- Extracción de texto en entornos sin GPU: el modelo es FP32 ONNX de 21,2 MB y se ha probado en CPU con onnxruntime, lo que permite desplegarlo en servidores modestos o dispositivos edge.

## Benchmarks y rendimiento

Los resultados publicados son preliminares, obtenidos en un único paso sobre muestras pequeñas, con los mismos scripts y entorno para todos los motores. Los conjuntos de test se congelaron antes del entrenamiento de cada versión.

Páginas reales (33 fotos de teléfono de textos ficticios impresos, con papel arrugado, fondos, luz y ángulos variados; métrica: porcentaje de palabras con letras polacas del patrón presentes en el resultado, 867 palabras):

| Motor | Palabras con PL | CER de página |
|---|---|---|
| PP-OCRv6 small (base) | 75,2% (652/867) | 4,83% |
| PP-OCRv6 small + corrección léxica de diacríticos (SJP) | 90,1% (781/867) | 3,68% |
| v2 | 95,8% (831/867) | 3,62% |
| v3 | 97,6% (846/867) | 3,30% |

En 19 de esas fotos preparadas como en app móvil: v2 385/396 palabras con PL (97,2%), v3 391/396 (98,7%).

Líneas sintéticas (480 líneas de texto polaco de estilo jurídico con datos ficticios, 4 clases de degradación, fuentes de test excluidas del entrenamiento; `pl_acc` es la precisión en caracteres con diacríticos polacos; entre corchetes, IC95 por bootstrap):

| Motor | CER | pl_acc | pl_acc `ksero` | pl_acc `zdjecie` | CER `czysty` |
|---|---|---|---|---|---|
| PP-OCRv6 small (base) | 1,60% | 87,6% [84,8-90,0] | 77,0% | 86,3% | 0,24% |
| Tesseract 5.5.4 `pol` (psm 7) | 2,56% | 96,1% [94,2-97,8] | 91,8% | 93,4% | - |
| v2 | 0,69% | 98,2% [97,2-99,1] | 93,4% [89,6-96,4] | 99,6% | 0,13% |
| v3 | 0,62% | 98,4% [97,3-99,2] | 93,8% [89,8-96,8] | 100% | 0,04% |

Caracteres fuera del alfabeto, números, siglas y numeración (1 200 líneas sintéticas, 300 textos × 4 clases de degradación, fuentes y vocabulario disjuntos del entrenamiento; entre paréntesis, sin la clase `ksero`):

| Objetivo | PP-OCRv6 small (base) | v2 | v3 |
|---|---|---|---|
| `ß` | 100% (100%) | 20% (17%) | 100% (100%) |
| `×` | 95% (100%) | 7,5% (7%) | 100% (100%) |
| `ä` / `ü` / `ö` / `é` | 87,5-97,5% (100%) | 15-87,5% (13-100%) | 90-96% (100%) |
| `0,5%`, `0,25 zł` | 86,5% (99%) | 27% (19%) | 97% (100%) |
| `0-100` | 96,7% (100%) | 47% (38%) | 98% (100%) |
| Siglas en frase (`ZUS`, `NFZ`...) | 95,2% (99%) | 52,6% (52%) | 93,0% (94,6%) |
| `I.` / `II.` / `III.` | 87 / 78 / 63% | 62 / 67 / 65% | 98 / 95 / 93% |
| Caracteres extranjeros falsos (apariciones) | 96 | 0 | 1 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo es FP32 ONNX de 21,2 MB; la memoria necesaria es mínima y cabe en cualquier GPU consumer, e incluso en CPU.
- GPU recomendadas: no requiere GPU; se ha probado en CPU con onnxruntime 1.32.0 y rapidocr 3.9.2. Cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 4090, A100, H100) puede acelerar la inferencia, pero no es necesaria.
- Cabe en GPU consumer: sí, en todas, dado su tamaño reducido.
- Opciones de despliegue: ONNX Runtime (probado), RapidOCR como motor de integración. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | CER (líneas sintéticas) | pl_acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PP-OCRv6_small_rec_pl-husarz (v3) | OCR rec ONNX | pl | 0,62% | 98,4% | Apache 2.0 | Hugging Face |
| PP-OCRv6 small (base) | OCR rec | multilingüe | 1,60% | 87,6% | Apache 2.0 (según modelo base) | Hugging Face |
| Tesseract 5.5.4 `pol` (psm 7) | OCR completo | pl | 2,56% | 96,1% | Apache 2.0 | Open source |
| v2 | OCR rec ONNX | pl | 0,69% | 98,2% | Apache 2.0 | Hugging Face (misma repo) |

La comparativa se limita a los motores incluidos en los benchmarks del autor; no se dispone de datos de otros modelos OCR polacos en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son preliminares: provienen de un único paso sobre muestras pequeñas y deben interpretarse con cautela.
- El CER de página depende del orden de lectura de las líneas, que determina el módulo de detección y no el reconocedor; el modelo solo reconoce líneas.
- El modelo está especializado en polaco; no se ha evaluado su rendimiento en otros idiomas.
- Riesgo de alucinación de caracteres: el modelo base insertaba caracteres extranjeros falsos (96 apariciones); v3 reduce esto a 1 aparición en el test, pero el riesgo no es cero.
- En siglas en frase, v3 obtiene un 93,0% frente al 95,2% del modelo base, una ligera regresión respecto al base en ese caso concreto.
- El proyecto es privado y no está asociado a PaddlePaddle ni a Baidu; no hay garantía de mantenimiento ni soporte oficial.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base PaddlePaddle/PP-OCRv6_small_rec.
- No se dispone de información sobre sesgos, latencia ni throughput en producción.

## Enlaces

- Hugging Face: https://huggingface.co/przemyslvwm/PP-OCRv6_small_rec_pl-husarz
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec
