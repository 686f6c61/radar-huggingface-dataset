# Rebine/Etsu-Embedding-0.8B-Memory-GGUF

## Resumen

Etsu-Embedding-0.8B-Memory-GGUF es la versión cuantizada en formato GGUF del modelo de embeddings Etsu-Embedding-0.8B-Memory, desarrollado por el usuario Rebine. Se trata de un modelo de recuperación de información y similitud semántica de frases (sentence-similarity) especializado en recuperación de memoria, construido a partir del modelo base Qwen3.5-0.8B-Base mediante ajuste fino con InfoNCE multi-positivo. Con 752 millones de parámetros y una dimensión de embedding de 1024, está diseñado para generar representaciones vectoriales densas de texto en chino e inglés.

El modelo emplea una arquitectura híbrida de atención heredada de Qwen3.5: 24 capas en total, de las cuales 18 son de atención lineal y 6 de atención completa, con un tamaño oculto de 1024 y un vocabulario de 248.320 tokens. La longitud de contexto es de 2048 tokens, y utiliza pooling del último token con normalización L2, lo que permite emplear similitud coseno o producto escalar normalizado para comparar embeddings. Soporta dimensiones Matryoshka (MRL) de 128, 256, 512, 768 y 1024, lo que facilita el truncado de vectores para reducir costes de almacenamiento y búsqueda.

La relevancia de esta ficha radica en que ofrece cuantizaciones GGUF listas para desplegar en entornos con recursos limitados, incluyendo una variante Q4_K_M optimizada (denominada t4) que modifica la tabla de embeddings atados a Q4_0 para reducir el tamaño del archivo. El autor documenta mediciones de rendimiento en una Raspberry Pi 5, lo que lo posiciona como una opción práctica para recuperación de memoria en dispositivos de borde. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 hybrid text model (18 capas de atención lineal + 6 de atención completa) |
| Parámetros totales | 752.393.024 (752M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantización | F16, Q8_0, Q4_K_M (t4, con tabla de embeddings en Q4_0) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura híbrida de Qwen3.5, que combina 18 capas de atención lineal con 6 capas de atención completa sobre un total de 24 capas. El tamaño oculto es de 1024 y el vocabulario de 248.320 tokens. La salida de embedding se obtiene mediante pooling del último token y normalización L2, produciendo vectores de 1024 dimensiones. El modelo soporta dimensiones Matryoshka (MRL) de 128, 256, 512, 768 y 1024, lo que permite truncar los embeddings con una pérdida de calidad controlada.

El ajuste fino se realizó sobre Qwen3.5-0.8B-Base con precisión BF16, empleando una función de pérdida InfoNCE multi-positivo, caché de gradientes, documentos de forma dual y MRL. El código de entrenamiento está disponible en el repositorio github.com/rebinelee/qwen35-embedding-finetune bajo licencia Apache-2.0, aunque el corpus de entrenamiento y el arnés de evaluación son privados. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación de información (information-retrieval).
- Recuperación de memoria (memory-retrieval), orientada a sistemas de memoria de agentes y asistentes.
- Soporte de similitud coseno y producto escalar normalizado entre vectores.
- Embeddings con dimensiones Matryoshka (128, 256, 512, 768, 1024) para truncado adaptable.
- Multilingüe limitado a chino e inglés.
- Capacidad de instrucción mediante prefijo en las consultas (las queries del benchmark llevan prefijo de instrucción).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de extracción de características (feature-extraction), no generativo.

## Casos de uso

- Recuperación de memoria en agentes conversacionales: el modelo indexa turnos previos de conversación y recupera los más relevantes mediante similitud coseno sobre embeddings de 1024 dimensiones, adecuado para contextos de hasta 2048 tokens por fragmento.
- Búsqueda semántica en documentación técnica en chino e inglés: se generan embeddings de los documentos y de las consultas, y se ordenan por producto escalar normalizado, aprovechando el soporte bilingüe.
- Sistemas RAG de bajo consumo en dispositivos de borde: la cuantización Q4_K_M (t4) de 442 MiB permite desplegar el modelo en una Raspberry Pi 5 con un rendimiento medido de 80,4 tok/s en llama.cpp b11312.
- Deduplicación y agrupación de textos: se calculan embeddings de cada texto y se agrupan por umbral de similitud coseno, usando dimensiones MRL reducidas (128 o 256) para acelerar la comparación.
- Filtrado de candidatos en pipelines de moderación o clasificación: se comparan embeddings de mensajes contra vectores de referencia de categorías predefinidas.
- Indexación de memoria a largo plazo en asistentes personales: el modelo genera vectores de recuerdos que se almacenan en una base de datos vectorial y se recuperan por consulta, con la ventaja de que la variante Q8_0 alcanza 146,3 tok/s en llama.cpp v1.0.0.
- Búsqueda de similitud en catálogos bilingües: se comparan descripciones de productos en chino e inglés mediante embeddings normalizados, con truncado MRL a 512 dimensiones para reducir el almacenamiento a la mitad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor únicamente documenta mediciones de velocidad y memoria en Raspberry Pi 5 con llama.cpp, que se resumen a continuación.

Rendimiento en llama.cpp b11312 (Raspberry Pi 5, Cortex-A76, 4 núcleos a 2,4 GHz, `-ub 512`):

| Archivo | Carga | Mediana doc | Mediana query | tok/s | vs F16 | vs Q4_K_M estándar | Memoria dura |
|---|---:|---:|---:|---:|---:|---:|---:|
| F16 | 2,52 s | 11,87 s | 441 ms | 41,6 | 1,00x | 0,68x | 1123 MB |
| Q8_0 | 4,54 s | 8,94 s | 467 ms | 55,1 | 1,32x | 0,90x | n/a |
| Q4_K_M estándar (no distribuido) | 3,78 s | 7,78 s | 520 ms | 60,9 | 1,46x | 1,00x | 1614 MB |
| Q4_K_M (t4) | 3,53 s | 6,04 s | 297 ms | 80,4 | 1,93x | 1,32x | 1552 MB |

Rendimiento en llama.cpp v1.0.0 / b12359 (`-ub 1024`, 29 textos, 3 rondas alternas):

| Archivo | tok/s (media) | Memoria dura (MB) | RSS pico (VmHWM) |
|---|---:|---:|---:|
| Q4_K_M (t4) | 118,2 | 585 | 1088 |
| Q8_0 | 146,3 | 917 | 1752 |

El autor indica que la variante t4 difiere de la Q4_K_M estándar en menos de un error estándar (media +0,06 pp) sobre 4.967 casos de evaluación (valid, golden, locomo, locomo_zh), y que cada dimensión Matryoshka se mantiene dentro de 0,5 pp.

## Requisitos de hardware

- VRAM/memoria estimada: F16 requiere aproximadamente 1,5 GB de pesos; Q8_0 alrededor de 812 MB de archivo pero con repacking en memoria que eleva el consumo; Q4_K_M (t4) unos 464 MB de archivo.
- GPU recomendadas: no se especifican en la información disponible; el modelo está pensado para CPU y dispositivos de borde.
- Cabe en GPU de consumo: sí, por tamaño (menos de 2 GB en todas las cuantizaciones), aunque no hay mediciones publicadas en GPU.
- Despliegue: llama.cpp (llama-server con `--embedding --pooling last`), y por extensión compatible con herramientas que consuman GGUF; no se documentan opciones como vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: medidos en Raspberry Pi 5; 80,4 tok/s con t4 en b11312 y 146,3 tok/s con Q8_0 en v1.0.0. No hay datos de latencia en GPU.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks de calidad ni de especificaciones de modelos alternativos comparables, por lo que la comparativa cuantitativa no está disponible.

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Etsu-Embedding-0.8B-Memory-GGUF | 752M | 2048 | zh, en | Apache-2.0 | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo soporta chino e inglés; no se ha validado su rendimiento en castellano ni en otros idiomas.
- La longitud de contexto está limitada a 2048 tokens, insuficiente para documentos largos sin fragmentación.
- Es un modelo de embeddings, no generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- El corpus de entrenamiento y el arnés de evaluación son privados, lo que impide reproducir los resultados de calidad.
- No se han publicado benchmarks de calidad (MTEB u otros) en la información disponible, por lo que la evaluación comparativa es limitada.
- La variante Q4_K_M (t4) modifica la tabla de embeddings atados a Q4_0, una desviación deliberada de la regla estándar de llama.cpp; su velocidad depende de la versión de llama.cpp (1,22-1,32x más rápida en b11312, misma velocidad en v1.0.0).
- El consumo de memoria no es proporcional al tamaño del archivo: F16 tiene la huella dura más baja porque sus pesos son páginas mmap respaldadas por archivo, y Q8_0 requiere más memoria no reclamable que F16 por el repacking en carga.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí riesgo de recuperaciones irrelevantes si los umbrales de similitud no se calibran por dominio.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base Qwen3.5-0.8B-Base.

## Enlaces

- Modelo GGUF: https://huggingface.co/Rebine/Etsu-Embedding-0.8B-Memory-GGUF
- Modelo base: https://huggingface.co/Rebine/Etsu-Embedding-0.8B-Memory
- Modelo Qwen3.5-0.8B-Base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Código de entrenamiento: https://github.com/rebinelee/qwen35-embedding-finetune
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base/blob/main/LICENSE
