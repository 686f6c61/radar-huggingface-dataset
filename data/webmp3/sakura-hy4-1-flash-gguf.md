# webmp3/Sakura-Hy4.1-flash-GGUF

## Resumen

Sakura-Hy4.1-flash-GGUF es una cuantización comunitaria en formato GGUF del modelo tencent/Hy4.1-flash, publicada por el usuario webmp3 el 24 de diciembre de 2026. No se trata de un lanzamiento oficial de Tencent, sino de una conversión independiente orientada a llama.cpp. El modelo base es un transformer de mezcla de expertos (MoE) de 220.000 millones de parámetros totales, de los cuales 64.000 millones corresponden a una tabla n-gram (Engram) y unos 12.000 millones están activos por token.

La particularidad de esta publicación es que la tabla n-gram se almacena una sola vez (35,6 GB en cuantización IQ4_NL) y se comparte entre las cinco tallas disponibles, de Q2_K a Q6_K, por lo que no consume VRAM. El repo ocupa 499,2 GB y acumula 1397 descargas en sus primeros días. Es relevante porque permite ejecutar un MoE de 220B en hardware de consumo recurriendo a offload de expertos a RAM del sistema, a costa de no incluir el proyector de visión, las capas draft DFly2.1 ni los benchmarks medidos sobre la versión cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa y ventana deslizante (proporcion 1:3); 42 capas (1 densa, 41 MoE), 512 expertos por capa, 16 activos mas 1 compartido |
| Parametros totales | 220.000 millones (155.500 millones de backbone + 63.500 millones de tabla n-gram; 63.360.615.936 según metadatos del Hub) |
| Parametros activos | 11.300 millones por token (texto) |
| Longitud de contexto | Hasta 1.000.000 de tokens en el modelo original; los ejemplos de la model card usan 32.768 tokens |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K para el backbone; IQ4_NL para la tabla n-gram compartida; existe una variante experimental TQK7 en un único archivo de 39,9 GB |
| Idiomas soportados | Inglés y chino (según metadatos de la model card); los datos de idiomas del Hub figuran como no disponibles |
| Licencia | Tencent Hy License (identificador `tencent-hy-license`, categoría `other`) |
| Formato de pesos | GGUF, dividido en 2 o 3 partes según la talla, más un archivo NGRAM separado |
| Modelo base | tencent/Hy4.1-flash |
| Libreria | gguf / llama.cpp |

## Arquitectura y entrenamiento

El backbone sigue un diseño MoE con 42 capas, de las que solo la primera es densa. Cada capa MoE contiene 512 expertos, con 16 activos más uno compartido por token, lo que da 11.300 millones de parámetros activos sobre un total de 155.500 millones de backbone. La atención alterna capas dispersas y de ventana deslizante en proporción 1:3. Se añade una tabla n-gram (Engram) de 63.500 millones de parámetros que se consulta como memoria externa y cuya cuantización IQ4_NL ocupa 35,6 GB en disco, fuera de la VRAM.

La model card de esta cuantización no detalla el corpus de entrenamiento, el número de tokens ni si hubo RLHF, DPO u otras fases de alineamiento. El ajuste se hizo con cuantización K-quant e importance matrix, aunque esta última procede del modelo predecesor Hy4-flash y no de Hy4.1-flash, lo que el autor señala como limitación. Tampoco se incluyen las capas draft DFly2.1 del original para decodificación especulativa. La versión solo texto descarta el proyector de visión del modelo base.

## Capacidades

- Generación de texto en inglés y chino, con modelo especializado en conversación y razonamiento.
- Modo de razonamiento con etiquetas think y esfuerzo configurable: `high` (por defecto) o `no_think` para respuestas directas.
- Razonamiento matemático y de conocimiento general, evaluado en el base con MMLU, MMLU-Pro y U-MATH.
- Generación de código (MBPP-plus en el base) y prompts de Python funcionan en pruebas rápidas del Q2_K.
- Uso de ordenador en el modelo instructivo original: 74,9 % de éxito en OSWorld 2.1 según Tencent.
- Capacidad multilingüe limitada a inglés y chino en esta publicación; el base se evaluó con Belebele en cinco idiomas, alemán incluido.
- Sin soporte de visión en esta cuantización: el original acepta imágenes, pero aquí no hay proyector.
- No se ha verificado tool calling, function calling ni razonamiento multi-paso agentico en estas conversiones; el autor lo lista como no medido.
- Ejecución con llama.cpp b13683 o superior mediante `llama-server`, con API compatible con OpenAI.

## Casos de uso

- Chat de razonamiento en local: el modo `no_think` permite respuestas directas y el modo `high` activa razonamiento extendido con contexto de hasta 32k tokens en los ejemplos del autor, útil para asistentes personales sin conexión.
- Análisis de documentos largos: la ventana de hasta 1M tokens del modelo original facilita resumir contratos o informes extensos, siempre que el usuario configure un contexto realista y verifique que la cuantización no degrada la atención.
- Automatización de escritorio (computer use): el modelo instructivo original alcanza 74,9 % en OSWorld 2.1, lo que sugiere su uso en agentes que controlan interfaces; requiere validación propia porque en GGUF no se ha probado.
- Generación de código en entornos con GPU limitada: con `--n-cpu-moe 41` y Q2_K puede caber en una GPU de 24 GB más 64 GB de RAM, adecuado para autocompletado o generación de scripts en estaciones de trabajo.
- Asistencia técnica en inglés y chino: despliegue con `llama-server` exponiendo la API OpenAI en `127.0.0.1:8080/v1` permite integrarlo en un backend existente para chatbots bilingües.
- Investigación sobre cuantización de MoE: las cinco tallas permiten comparar precisión y uso de memoria con hardware diverso (2× RTX 5090, 4× RTX 4090, Mac de 192 GB) para estudiar el impacto del offload de expertos.
- Pruebas de reasoning en matemáticas: los datos base de U-MATH (69,8) y OCW Courses (64,0) orientan el uso en ejercicios de razonamiento matemático, aunque deben medirse sobre la versión cuantizada.
- Despliegue de alto rendimiento con tabla en SSD: al no cargar los 35,6 GB del Engram en VRAM, equipos con 128 GB de RAM (DGX Spark, Strix Halo) pueden ejecutar Q4_K_M con contexto de 32k.

## Benchmarks y rendimiento

La model card publica resultados de Tencent sobre el modelo sin cuantizar y del base preentrenado. Los datos de la versión cuantizada no se han medido; el autor solo confirma que Q2_K cargó en CPU y acertó 4 de 4 prompts cortos.

Uso de ordenador (modelo instruct, mayor es mejor):

| Benchmark | Hy4.1 flash | Hy4 flash |
|---|---:|---:|
| OSWorld 2.1, éxito | 74,9 % | 68,1 % |

Modelo base preentrenado, few-shot:

| Area | Benchmark | Hy4.1 flash Base | Hy4 Base | Hy3 preview Base | DeepSeek-V4-flash-Base | DeepSeek-V4-Pro-Base |
|---|---|---:|---:|---:|---:|---:|
| Conocimiento | MMLU | 88,7 | 91,6 | 87,5 | 89,7 | 91,1 |
| | MMLU-Pro | 71,1 | 73,9 | 65,8 | 68,6 | 73,4 |
| | SuperGPQA | 57,8 | 62,7 | 52,3 | 52,5 | 54,8 |
| | SimpleQA | 37,5 | 57,2 | 26,4 | 31,3 | 52,1 |
| Razonamiento | HellaSwag (subconjunto) | 85,2 | 87,1 | 85,7 | 85,1 | 86,8 |
| | ARC-Challenge | 95,0 | 97,3 | 96,0 | 97,3 | 97,0 |
| | KOR-Bench | 54,7 | 57,6 | 54,6 | 53,4 | 55,4 |
| Matematicas | U-MATH | 69,8 | 71,6 | 60,9 | 57,4 | 64,8 |
| | OCW Courses | 64,0 | 66,7 | 62,6 | 63,3 | 68,2 |
| Codigo | MBPP-plus | 73,7 | 74,0 | 77,4 | 76,8 | 79,1 |
| Idiomas | Belebele (5 idiomas, incluido aleman) | 93,8 | 95,0 | 94,2 | 94,4 | 95,2 |
| | INCLUDE | 82,8 | 88,1 | 84,3 | 84,0 | 84,3 |

Tencent advierte que estos resultados son del base antes de entrenamiento de instrucciones y que el base a veces no sigue el formato esperado, lo que distorsiona las puntuaciones. No hay datos de KL divergence, herramientas, contexto largo ni velocidad.

## Requisitos de hardware

| Cuantizacion | Partes | Pesos en VRAM | Con contexto 32k, aprox. | Ejemplos de hardware (sin probar por el autor) |
|---|---:|---:|---:|---|
| Q2_K | 2 | 56,8 GB | 62 GB | 2× RTX 5090 (justo), 3× RTX 3090/4090, Mac de 96 GB |
| Q3_K_M | 2 | 74,3 GB | 80 GB | RTX PRO 6000 (96 GB), 4× RTX 3090/4090, 128 GB de RAM (Strix Halo, DGX Spark) |
| Q4_K_M | 3 | 94,1 GB | 100 GB | 4× RTX 5090, 128 GB de RAM (justo), Mac de 192 GB |
| Q5_K_M | 3 | 110,5 GB | 116 GB | 2× RTX PRO 6000, 2× H100 80 GB, Mac de 192 GB |
| Q6_K | 3 | 127,9 GB | 134 GB | 2× RTX PRO 6000, 2× H100 80 GB, Mac de 192 GB |

- Sumar 35,6 GB de SSD para la tabla n-gram compartida (IQ4_NL); no ocupa VRAM.
- Con `--n-cpu-moe` los expertos pueden residir en RAM del sistema; el autor indica que Q2_K cabe en una tarjeta de 24 GB con 64 GB de RAM.
- Las capacidades de hardware están calculadas por tamaño de archivo y no han sido probadas en esas máquinas.
- Despliegue con llama.cpp b13683 o superior; se pasa la tabla con `--ple` y sin ella el modelo no carga.
- LM Studio, Ollama y otras aplicaciones incluyen su propio llama.cpp: necesitan una versión con soporte de Hy4 flash y de tabla separada; no se ha probado ninguna.
- Existe una versión experimental TQK7 en un solo archivo de 39,9 GB, con llama.cpp parcheado, para hardware de unos 40 GiB de VRAM.
- No se han publicado latencias ni throughput medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Activos por token | Contexto | Licencia | Disponibilidad en GGUF |
|---|---|---|---|---:|---|
| Sakura-Hy4.1-flash-GGUF (esta version) | 220.000 millones (155.500M backbone + 63.500M n-gram) | 11.300 millones | Hasta 1M en el original; ejemplos a 32k | Tencent Hy License | Si, Q2_K a Q6_K mas NGRAM IQ4_NL |
| tencent/Hy4.1-flash (original) | 220.000 millones | 12.000 millones aprox. | 1M | Tencent Hy License | No es GGUF; incluye vision y capas draft |
| tencent/Hy4-flash (predecesor) | No disponible | No disponible | No disponible | Tencent Hy License | No disponible |
| DeepSeek-V4-flash-Base | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar tamaño de activos, precio de inferencia ni resultados de la versión cuantizada frente a alternativas equivalentes.

## Limitaciones y advertencias

- Es una publicación no oficial de Tencent; la licencia Tencent Hy License se aplica íntegra y debe revisarse antes de uso comercial.
- Solo texto: se omite el proyector de visión del original, por lo que no acepta imágenes.
- No incluye las capas draft DFly2.1 que aceleran la generación en el original.
- La importance matrix proviene de Hy4-flash, no de Hy4.1-flash, lo que puede degradar la calidad de la cuantización.
- Sin `--ple` con el archivo NGRAM el modelo no carga; los usuarios deben descargar una talla completa y la tabla.
- Solo se probó Q2_K en CPU con cuatro prompts cortos; Q3_K_M a Q6_K no se ejecutaron y no hay mediciones de calidad, herramientas, contexto largo ni velocidad.
- En una comprobación previa el Q2_K completó una frase alemana con una línea en blanco en lugar de la respuesta.
- Riesgo de alucinación no cuantificado; los benchmarks son del base preentrenado y no reflejan necesariamente el comportamiento del chat cuantizado.
- Idiomas soportados limitados a inglés y chino, y el modelo puede fallar en otros idiomas aunque el base se evaluó con Belebele en cinco.
- Las recomendaciones de hardware están estimadas por tamaño de archivo y no probadas.
- Temperatura recomendada 0,9 y top_p 1,0 según Tencent; el modo `no_think` requiere `chat_template_kwargs`.
- El repo ocupa 499,2 GB, por lo que conviene descargar solo la talla deseada con `--include`.

## Enlaces

- Repositorio GGUF: https://huggingface.co/webmp3/Sakura-Hy4.1-flash-GGUF
- Modelo base de Tencent: https://huggingface.co/tencent/Hy4.1-flash
- Versión TQK7 experimental: https://huggingface.co/webmp3/Sakura-Hy4.1-flash-TQ-GGUF
- Explicación en chino: README_zh.md en el repositorio
- Licencia: LICENSE en el repositorio (tencent-hy-license)
- Llama.cpp: https://github.com/ggml-org/llama.cpp
