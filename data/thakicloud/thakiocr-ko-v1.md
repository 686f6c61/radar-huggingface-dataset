# ThakiCloud/ThakiOCR-KO-v1

## Resumen

ThakiOCR-KO-v1 es un adaptador LoRA de rango 16 sobre el modelo multimodal ATH-MaaS/OvisOCR3, desarrollado por ThakiCloud para la transcripción de imágenes recortadas de palabras en coreano. El adaptador congela la torre de visión y el conector visión-lenguaje del modelo base, y solo entrena las capas del decodificador, con el objetivo de mejorar la precisión de reconocimiento de texto coreano (OCR) sin degradar las capacidades de estructura de documento que ya poseía el modelo original.

El modelo resuelve un problema concreto: el OCR de palabras coreanas aisladas, especialmente en escritura manuscrita y fotografías de exteriores, donde el modelo base presenta tasas de error de carácter (CER) elevadas. Según la model card, en un conjunto de desarrollo interno de 2.400 recortes de palabras, el adaptador reduce el CER agrupado del 25,28% al 7,78%, una reducción relativa del 69,2%. La relevancia actual radica en que demuestra que un ajuste fino ligero y selectivo puede mejorar sustancialmente el OCR de un modelo multimodal existente preservando su comportamiento en tareas de estructura documental.

Se trata de una vista previa de investigación (research preview), no de un producto final. El entrenamiento y la evaluación se realizaron exclusivamente con recortes de una sola palabra, y la generalización a nuevos escritores, fuentes o tipos de documento no se ha probado. El adaptador se distribuye con licencia Apache 2.0 y está pensado para usarse con una revisión concreta y fija del modelo base, junto con un protocolo de inferencia estrictamente definido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre decodificador de un modelo multimodal vision-lenguaje (base: OvisOCR3) |
| Parametros totales | no disponible (el adaptador LoRA es ligero; el modelo base no reporta cifra en la informacion disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la evaluacion se realizo con pesos base en fp32 y generacion bajo autocast bf16) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); modelo base en formato propio de OvisOCR3 |

## Arquitectura y entrenamiento

El adaptador se construye sobre ATH-MaaS/OvisOCR3, un modelo multimodal de imagen a texto. La intervencion consiste en un LoRA de rango 16 aplicado exclusivamente a las capas del decodificador, manteniendo congelados la torre de visión y el conector visión-lenguaje (vision-language merger). Esta decision de diseno se tomo tras comparar dos variantes entrenadas con los mismos datos: M1 (este adaptador, solo decodificador) y M2 (LoRA en decodificador y torre de vision, mas un merger entrenable). M2 obtuvo mejor precision de reconocimiento de palabras (CER de desarrollo 5,98% frente a 7,78%), pero fallo la puerta de preservacion de estructura de tablas preinscrita (coincidencia exacta de estructura de tabla 0,80 frente a 0,98 del modelo base en 50 paginas sinteticas selladas, con tolerancia de 0,04). Por ello se selecciono M1 para preservar el rendimiento en estructura documental.

Los datos de entrenamiento y evaluacion provienen de las mismas fuentes de datos, con 2.400 recortes de palabras en el conjunto de desarrollo (600 por fuente): 605 de escritura manuscrita, 91 de escritura manuscrita de 15 escritores, 91 de texto impreso y 105 fotografias de exteriores. No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni la composicion completa del dataset, ni si se emplearon tecnicas de RLHF o DPO. La evaluacion se realizo con decodificacion greedy, `max_new_tokens=64` y un prompt concreto (`prompts/plain_ocr.txt`) de la revision fija del modelo base.

## Capacidades

- Transcripcion de OCR de una sola palabra coreana a partir de un recorte RGB que contenga exactamente una palabra.
- Reconocimiento de escritura manuscrita coreana, con mejora sustancial frente al modelo base (CER del 17,38% en el subconjunto de 15 escritores, frente al 66,89% del base).
- Reconocimiento de texto impreso coreano (CER del 1,56% en el subconjunto de texto impreso).
- Reconocimiento de texto en fotografias de exteriores (CER del 7,97%).
- Manejo de clases de caracteres: hangul (CER 9,11%), digitos (0,85%), latin (5,04%) y puntuacion (4,14%).
- Preservacion de las capacidades de estructura documental del modelo base (comprobado como ausencia de regresion en paginas sinteticas y en una suite de documentos coreanos de 849 elementos).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al coreano; no se reportan otras lenguas.
- Modo thinking: la plantilla de chat se invoca con `enable_thinking=False`; no se evaluo el modo con etiquetas think.

## Casos de uso

- Digitalizacion de formularios manuscritos coreanos: el adaptador transcribe recortes de palabras individuales extraidos de formularios, lo que permite convertir campos manuscritos en texto estructurado con un CER bajo en el subconjunto de escritura manuscrita (7,23% en 605 recortes).
- Procesamiento de tickets y recibos en coreano: tras segmentar la imagen en palabras, el modelo reconoce digitos y texto impreso con alta precision (CER de digitos 0,85%), adecuado para extraer importes y conceptos.
- Indexacion de archivos historicos manuscritos: para proyectos de patrimonio documental coreano, el adaptador mejora el reconocimiento de escritores no vistos en el conjunto de desarrollo (CER del 17,38% en 15 escritores), aunque con cautela por la falta de pruebas de generalizacion.
- Lectura de carteles y rotulos en fotografias: el modelo reconoce texto en imagenes de exteriores (CER del 7,97%), util para aplicaciones de accesibilidad o traduccion de carteles.
- Preprocesado en pipelines de OCR de pagina completa: el adaptador puede integrarse como etapa de reconocimiento de palabras tras un detector de texto, manteniendo la estructura documental del modelo base en las comprobaciones realizadas.
- Anotacion asistida de corpus de OCR coreano: el adaptador reduce el esfuerzo de correccion manual al bajar el CER agrupado del 25,28% al 7,78% en el conjunto de desarrollo, lo que acelera la creacion de datasets etiquetados.
- Investigacion en ajuste fino selectivo de modelos multimodales: sirve como referencia reproducible de como un LoRA solo en decodificador preserva mejor la estructura documental que un ajuste que incluye la torre de vision.

## Benchmarks y rendimiento

Resultados de CER (tasa de error de caracter) tras normalizacion NFC y eliminacion de espacios, sobre el conjunto de desarrollo de 2.400 recortes (600 por fuente). Menor es mejor.

| Fuente | Base (OvisOCR3) | M1 (este adaptador) | M2 (no liberado) |
|---|---|---|---|
| Agrupado | 25,28% | 7,78% | 5,98% |
| 605 manuscritos | 28,32% | 7,23% | 5,53% |
| 91 manuscritos (15 escritores) | 66,89% | 17,38% | 12,19% |
| 91 impresos | 6,28% | 1,56% | 1,66% |
| 105 fotos de exteriores | 13,23% | 7,97% | 6,47% |

- M1 frente al base, emparejado sobre los mismos elementos: -17,50 pp agrupado (IC 95% -20,32 a -15,12). Todas las fuentes mejoran con un IC que excluye cero.
- M2 frente a M1: -1,80 pp agrupado (IC 95% -2,43 a -1,14); en 91 manuscritos, -5,19 pp con bootstrap agrupado por escritor sobre 15 escritores (IC 95% -7,49 a -3,20).

CER por clase de caracter (M1): hangul 9,11%, digitos 0,85%, latin 5,04%, puntuacion 4,14% (base: 18,87%, 3,75%, 22,30%, 18,42%). La clase latin solo cubre 42 recortes (139 caracteres).

Comprobacion de no regresion en estructura documental (paginas sinteticas selladas y suite de 849 elementos): los datos de la tabla de estructura documental estan incompletos en la informacion disponible; la model card solo indica que M1 no cayo por debajo de las tolerancias preinscritas del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: 7,02 GiB de memoria pico medida en un solo GPU B200 con tamano de lote 1 sobre los 2.400 recortes de desarrollo (el modelo base solo consume 4,95 GiB en las mismas condiciones).
- GPU recomendadas: la evaluacion se realizo en una B200; por el consumo de memoria (7 GiB), tambien cabe en GPU de consumo como RTX 4090 (24 GB) o RTX 3090 (24 GB), aunque no se reportan mediciones en esas tarjetas.
- Cabe en GPU de consumo: si, segun el pico de memoria medido de 7,02 GiB; no se han publicado pruebas en GPU de gama media o baja.
- Opciones de despliegue: la model card solo documenta el uso con `transformers>=5.0` y `peft>=0.21` en PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 0,210 s y p95 de 0,360 s por recorte a tamano de lote 1 (el modelo base: 0,186 s y 0,310 s). No se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER agrupado (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThakiOCR-KO-v1 (M1) | LoRA rango 16 sobre OvisOCR3 | no disponible | 7,78% | Apache 2.0 | Hugging Face |
| OvisOCR3 (base) | no disponible | no disponible | 25,28% | no disponible en la informacion | Hugging Face |
| M2 (variante no liberada) | LoRA sobre decodificador y torre de vision | no disponible | 5,98% | no disponible | No liberado |

No se dispone de datos de otros modelos de OCR coreano comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es una vista previa de investigacion, no un producto: el entrenamiento y la evaluacion usan exclusivamente recortes de una sola palabra; la calidad en OCR de pagina completa no se ha verificado de forma independiente.
- La estructura documental solo se comprobo como "sin regresion frente al modelo base" en 200 paginas sinteticas selladas (incluidas 50 paginas de tablas) y una suite de documentos coreanos de 849 elementos; no es una garantia para documentos reales.
- No se ha probado la generalizacion a nuevos escritores, fuentes, tipos de documento o condiciones de captura; el conjunto de desarrollo proviene de las mismas fuentes que los datos de entrenamiento, lo que puede inflar las metricas.
- La clase latin solo cubre 42 recortes (139 caracteres), por lo que las metricas de esa clase son poco representativas.
- El adaptador debe usarse con el protocolo exacto: revision fija `4833d5d2afa6e769ee933f024504d67ace80a24c` del modelo base, prompt `prompts/plain_ocr.txt`, plantilla de chat con `enable_thinking=False`, tamanos de imagen entre 448x448 y 2880x2880, decodificacion greedy y `max_new_tokens=64`. Otros prompts, tamanos o ajustes de muestreo no se evaluaron.
- Riesgo de alucinacion: no se reporta una evaluacion especifica de alucinacion; al ser un modelo generativo de imagen a texto, existe riesgo de generar texto no presente en la imagen, especialmente en recortes de baja calidad.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base OvisOCR3, no detallada en la informacion proporcionada.
- Para produccion: la revision del modelo base ha cambiado desde la evaluacion (`main` se ha movido), por lo que es imprescindible fijar la revision indicada para reproducir los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/ThakiOCR-KO-v1
- Modelo base ATH-MaaS/OvisOCR3: https://huggingface.co/ATH-MaaS/OvisOCR3
- Tarjeta del modelo en coreano: https://huggingface.co/ThakiCloud/ThakiOCR-KO-v1/blob/main/MODEL_CARD.ko.md
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
