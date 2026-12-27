# Younicorn/opus-mt-en-id-CT2

## Resumen

`opus-mt-en-id-CT2` es una conversion a CTranslate2 del modelo de traduccion automatica `Helsinki-NLP/opus-mt-en-id`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki. El modelo traduce de ingles a indonesio y esta pensado para inferencia de alto rendimiento gracias a la integracion de CTranslate2, un framework de ejecucion optimizado que reduce la latencia y el consumo de memoria en comparacion con la inferencia nativa de Transformers.

La conversion incluye dos carpetas de pesos cuantizados (`float16` e `int8_float16`) que permiten elegir entre mayor velocidad o menor huella de memoria en tiempo de carga. El paquete completo ocupa aproximadamente 0,2 GB en disco, lo que lo hace adecuado para entornos de produccion con recursos limitados. La licencia Apache 2.0 y el soporte multilingue limitado a ingles e indonesio lo convierten en una opcion practica para pipelines de traduccion especializados en este par de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianNMT), heredada de Helsinki-NLP/opus-mt-en-id |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (este ultimo para CPU Intel) |
| Idiomas soportados | ingles (en), indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-en-id`, un modelo de traduccion Neuronal encoder-decoder basado en la arquitectura Transformer y entrenado dentro del proyecto OPUS-MT de la Universidad de Helsinki. La model card del autor no detalla la composicion del corpus de entrenamiento, el numero de tokens ni el uso de tecnicas de ajuste como RLHF o DPO; estos datos corresponden al modelo base, para el cual no se han proporcionado detalles en la informacion disponible.

La innovacion principal de esta publicacion es la conversion a CTranslate2 con cuantizacion en 8 bits, que permite cargar los pesos en distintos tipos de computo sin retomar el entrenamiento. El autor documenta una evaluacion sobre `fleurs-en-id` (metrica chrF) en una NVIDIA RTX 4070 Ti (12 GB): la version `float16/` obtiene 63,46 chrF con 269,3 frases/s en GPU y 441 MB de memoria, mientras que la version `int8_float16/` obtiene 63,67 chrF con 206,4 frases/s y 377 MB de memoria. Los resultados muestran que la cuantizacion a int8 no degrada la calidad en este conjunto, aunque reduce el throughput en aproximadamente un 23 % en comparacion con float16.

## Capacidades

- Traduccion automatica de ingles a indonesio.
- Inferencia optimizada mediante CTranslate2 con soporte para CUDA y CPU.
- Seleccion de tipo de computo en tiempo de carga (float16, bfloat16, int8, int16, etc.).
- Reduccion de memoria y de tamano de descarga gracias a la cuantizacion en 8 bits.
- No dispone de soporte documentado para tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues limitadas al par ingles-indonesio.

## Casos de uso

- Traduccion de documentacion tecnica de ingles a indonesio: el modelo puede procesar textos largos por segmentos y generar traducciones con calidad aceptable segun la metrica chrF publicada (63,46 en float16), lo que resulta suficiente para documentacion interna o borradores.
- Localizacion de interfaces y cadenas de aplicaciones: su bajo consumo de memoria (377-441 MB) y su rapidez (mas de 200 frases por segundo en GPU) permiten integrarlo en pipelines de localizacion de alto volumen.
- Traduccion de atencion al cliente: al ser un modelo ligero y de baja latencia, puede desplegarse en un microservicio que traduzca mensajes de usuarios en tiempo real con CUDA o CPU.
- Moderacion de contenido multilingue: su uso en pipelines de clasificacion o revision que requieran normalizar textos en indonesio a partir de fuentes en ingles.
- Generacion de subtitulos o transcripciones traducidas: el throughput documentado de 269,3 frases/s en float16 permite traducir lineas de subtitulos en lotes con baja latencia.
- Investigacion academica sobre cuantizacion en CTranslate2: este repositorio sirve como caso de estudio comparativo entre precisiones (float16 frente a int8_float16) con datos de calidad, velocidad y memoria publicados.
- Integracion en sistemas de recuperacion o indexacion: traducir consultas o documentos para buscar en un corpus en indonesio a partir de entradas en ingles.

## Benchmarks y rendimiento

El autor publica una evaluacion sobre `fleurs-en-id` con metrica chrF, medida en una NVIDIA RTX 4070 Ti (12 GB):

| Precision | Tamano en disco | chrF (fleurs-en-id) | Velocidad (GPU) | Memoria |
|---|---|---|---|---|
| float16 | 149 MB | 63,46 | 269,3 frases/s | 441 MB |
| int8_float16 | 77 MB | 63,67 | 206,4 frases/s | 377 MB |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 377 MB con `int8_float16` y 441 MB con `float16` segun las mediciones del autor (carga ligera).
- GPU de referencia en las mediciones: NVIDIA RTX 4070 Ti de 12 GB.
- Cabe en practicamente cualquier GPU consumer reciente (GTX 1060, RTX 2060, RTX 3050, RTX 4090, etc.) y tambien en CPU.
- Despliegue: CTranslate2 con CUDA o CPU; los formatos permiten carga en float16, bfloat16, int8 y float32. No se documenta compatibilidad con vLLM, TGI, Ollama o llama.cpp en la informacion disponible.
- Latencia y throughput: 269,3 frases/s (float16) y 206,4 frases/s (int8_float16) en la RTX 4070 Ti citada.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Younicorn/opus-mt-en-id-CT2 | 149 MB (float16), 77 MB (int8) | en, id | Apache 2.0 | CTranslate2 | Conversion optimizada del modelo base |
| Helsinki-NLP/opus-mt-en-id | no disponible en la informacion | en, id | Apache 2.0 | Transformers | Modelo original de la Universidad de Helsinki; requiere inferencia estandar de Transformers |
| Otros modelos de traduccion en-ingles/indonesio | no disponible | no disponible | no disponible | no disponible | no disponible |

La ventaja de esta version frente al modelo base reside en el menor consumo de memoria y la mayor velocidad de inferencia en CTranslate2, con una calidad equivalente medida en chrF. No se dispone de datos sobre otros modelos comparables (por ejemplo, NLLB o M2M-100) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documenta ninguna evaluacion de sesgos; al estar entrenado con datos de OPUS, puede reflejar sesgos presentes en corpus paralelos.
- Alucinacion: no se documentan tasas de alucinacion; en modelos de traduccion pequenos, las entradas fuera de dominio o ambiguas pueden generar traducciones incorrectas.
- Cobertura de idioma limitada a ingles e indonesio; no soporta otros idiomas.
- La calidad medida con chrF (~63) es razonable pero inferior a modelos mayores; no es adecuada para traduccion critica sin revision humana.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribucion; conviene revisar la licencia del modelo base `Helsinki-NLP/opus-mt-en-id` por si el repositorio original establece condiciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en la fecha de la consulta, por lo que no existe validacion comunitaria publica.
- No se han publicado resultados de benchmarks estandar ni evaluaciones en idiomas adicionales.
- La conversion a int8 puede introducir pequeñas variaciones en la salida frente a float16; en este caso, la metrica chrF no muestra degradacion, pero no se han evaluado otros dominios.

## Enlaces

- [Hugging Face: Younicorn/opus-mt-en-id-CT2](https://huggingface.co/Younicorn/opus-mt-en-id-CT2)
- [Modelo base: Helsinki-NLP/opus-mt-en-id](https://huggingface.co/Helsinki-NLP/opus-mt-en-id)
