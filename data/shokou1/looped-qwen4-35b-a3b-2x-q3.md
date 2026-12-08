# Shokou1/Looped-Qwen4-35B-A3B-2x-q3

## Resumen

Looped Qwen4-35B-A3B · 2x-q3 es una variante experimental del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario Shokou1. No se trata de un reentrenamiento, sino de un parche de runtime para llama.cpp que hace ejecutar dos veces el bloque de capas intermedias 20–23 (indexadas desde cero) compartiendo los pesos originales. El grafo resultante ejecuta 44 pasos de capa sobre los 40 conjuntos de pesos originales, manteniendo cachés de atención y estados recurrentes separados para cada pasada. Se distribuye como GGUF cuantizado en UD-Q3_K_XL, pensado para inferencia local en GPUs de 24 GB de VRAM.

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidades multimodales de entrada imagen-texto, y este paquete conserva esa ruta de visión siempre que se cargue el proyector visual oficial por separado. La propuesta del autor es explorar la eficiencia de tokens mediante el "looping" de capas: en un ejemplo de reparación de código con la variante 3x-q4 se observó una reducción del 3,7 % en tokens generados (8.557 frente a 8.888) manteniendo los mismos 6/6 tests superados. Para esta variante 2x-q3 en concreto no se han publicado evaluaciones de capacidad emparejadas, por lo que la evidencia disponible se limita a corrección de ejecución y reutilización de caché.

El interés actual radica en que demuestra una técnica de modificación en tiempo de inferencia (sin reentrenar) aplicable a modelos MoE grandes, con un consumo de VRAM que cabe en una GPU de consumo de 24 GB. La licencia Apache 2.0 del modelo base facilita su uso comercial, aunque el parche de runtime y los artefactos auxiliares deben evaluarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención QSA + Gated DeltaNet) con bucle de runtime sobre capas 20–23 |
| Parametros totales | 56.376.690.560 (aprox. 56,4 B) |
| Parametros activos | 35B-A3B (aprox. 3 B activos, según nomenclatura del modelo base) |
| Longitud de contexto | No disponible (las pruebas de humo usan 1.024 tokens; el modelo base no especifica en la información proporcionada) |
| Tipos de cuantizacion | UD-Q3_K_XL (única incluida en este repo); variantes 2x-q4, 3x-q4 y 3x-q3 en repos separados |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con bloque MTP auxiliar incluido; el runtime lo omite al cargar) |
| Pasos de capa ejecutados | 44 (40 capas de pesos + 4 pasos extra por el bucle 2x en capas 20–23) |
| Tamaño del repositorio | 30,9 GB |
| Descargas | 2.214 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atención QSA (con caché de clave/valor e indexador propios) y capas recurrentes Gated DeltaNet, que mantienen estado recurrente y de convolución. Sobre esa arquitectura, este paquete aplica un parche de runtime en llama.cpp que repite el bloque de cuatro capas (índices 20–23, base cero) dos veces en total. Los pesos permanecen congelados: no hay reentrenamiento ni ajuste fino. Cada pasada adicional dispone de su propia caché QSA (clave/valor e indexador) y de su propio estado Gated DeltaNet (recurrente y de convolución), lo que incrementa el uso de memoria de forma controlada.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO, ya que la model card no lo detalla. La innovación técnica destacable es precisamente el bucle de capas en tiempo de inferencia, que busca mejorar la eficiencia de tokens (menos tokens de salida para el mismo resultado) sin modificar los pesos. El paquete incluye además un bloque MTP (multi-token prediction) auxiliar en el archivo Q3, que el runtime omite al cargar y que en estas pruebas se usó con decodificación especulativa desactivada. La inferencia documentada es solo de texto y con pesos congelados.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento de varios pasos y modo de pensamiento (etiquetas think), aunque esta variante Q3 no ha sido evaluada con pares de capacidad con el conmutador de pensamiento.
- Entrada de imágenes y texto (image-text-to-text): la ruta de visión se conserva si se carga el proyector visual oficial por separado.
- Lectura de imágenes renderizadas: en las pruebas de humo identificó el número 42 y nombró formas y colores; transcribió con exactitud texto en fuente regular ("QWEN4 37").
- Reparación de código: en la variante 3x-q4 superó 6/6 tests en un ejemplo de corrección de código.
- Reutilización de caché de prompt y reanudación en frío (cold-start replay) verificadas en las pruebas.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como servicio.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Inferencia local en GPU de consumo: el paquete está dimensionado para 24 GB de VRAM (probado en RTX 5090 Laptop), lo que permite ejecutar un MoE de 56 B con cuantización Q3 en equipos de escritorio o portátiles de gama alta.
- Investigación sobre eficiencia de tokens: comparar el modelo con y sin bucle para medir la reducción de tokens de salida en tareas de razonamiento, replicando el experimento de reparación de código del autor.
- Reparación y corrección de código asistida: usar el modelo en pipelines de CI para sugerir parches que deben pasar tests automatizados, aprovechando la mejora de eficiencia observada en la variante 3x.
- Análisis de imágenes con preguntas en lenguaje natural: cargando el proyector visual, se pueden hacer preguntas sobre capturas, diagramas o documentos renderizados, útil para prototipos de accesibilidad o extracción de información visual.
- Despliegue de servicio conversacional bilingüe (inglés/chino): gracias a la compatibilidad con endpoints, puede exponerse como API para asistentes en esos dos idiomas.
- Evaluación de técnicas de bucle de capas: servir de banco de pruebas para investigadores que quieran medir el impacto del looping en calidad, latencia y memoria antes de aplicarlo a otros modelos.
- Prototipado de asistentes con contexto corto: las pruebas de humo a 1.024 tokens y la reutilización de caché lo hacen adecuado para aplicaciones de conversación con prompts repetidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye pruebas de humo de corrección (respuestas correctas a preguntas de capitales en inglés y chino, reutilización de caché idéntica token a token) y una comparación de eficiencia de tokens en la variante 3x-q4 (8.557 frente a 8.888 tokens, −3,7 %, con 6/6 tests). No hay datos de MMLU, HumanEval, GSM8K ni comparaciones de calidad para esta variante 2x-q3.

| Metrica | 1x (control) | 2x | 3x |
|---|---:|---:|---:|
| Pasos de capa | 40 | 44 | 48 |
| Caché QSA KV + indexer (MiB) | 25,00 | 27,50 | 30,00 |
| Estado GDN (MiB) | 63,09 | 69,38 | 75,66 |
| Tokens de prompt en caché | 43/47 | 43/47 | 43/47 |

## Requisitos de hardware

- VRAM estimada: el paquete está etiquetado para 24 GB de VRAM; el repo pesa 30,9 GB, por lo que se requiere al menos esa cantidad de memoria o descarga parcial con offload.
- GPU probada: RTX 5090 Laptop (24 GB) con CUDA 12.8, batch 1 y contexto 1.024.
- GPU recomendadas: RTX 4090/5090 (24 GB) para uso local; A100/H100 para mayor contexto o concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB; en GPUs con menos VRAM puede usarse offload a CPU o el proyector visual en CPU con `--mmproj-cpu`.
- Opciones de despliegue: llama.cpp con el parche incluido y el script `serve.py`; el paquete incluye lanzadores y trazas de prueba. No se documenta soporte para vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles; solo se documenta una prueba de un único request a contexto 1.024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Looped Qwen4-35B-A3B 2x-q3 | 56,4 B (≈3 B activos) | No disponible | Apache 2.0 | GGUF en HF | Bucle 2x sobre capas 20–23; 24 GB VRAM |
| Qwen4-35B-A3B (base) | 56,4 B (≈3 B activos) | No disponible | Apache 2.0 | Pesos originales | Sin bucle; referencia de comparación |
| Looped Qwen4-35B-A3B 3x-q4 | 56,4 B (≈3 B activos) | No disponible | Apache 2.0 | GGUF en HF | Tres pasadas; mayor uso de memoria |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No hay evaluación de capacidad emparejada para esta variante 2x-q3: la evidencia solo cubre corrección de ejecución y reutilización de caché, no calidad.
- El modo de pensamiento no ha sido evaluado con pares de capacidad en esta versión Q3.
- El bucle incrementa el uso de memoria (caché QSA y estado GDN adicionales) y añade pasos de cómputo, lo que puede reducir el throughput frente al modelo de una sola pasada.
- Solo se documentan pruebas con contexto de 1.024 tokens; el comportamiento en contexto largo no está verificado.
- Idiomas limitados a inglés y chino; no se garantiza un rendimiento adecuado en castellano.
- La lectura de imágenes de baja resolución (dígitos de siete segmentos) no es fiable: en una prueba devolvió 31 en todas las variantes; las pruebas verifican la ruta de imagen, no la precisión OCR.
- El proyector visual no está incluido en el repositorio y debe descargarse por separado; sin él no hay capacidades de visión.
- El bloque MTP auxiliar incluido en el GGUF Q3 se omite al cargar y la decodificación especulativa está desactivada en las pruebas.
- El parche de runtime es específico de llama.cpp y de esta revisión del modelo base; cambios en el runtime pueden romper la compatibilidad.
- Aunque los pesos del modelo base son Apache 2.0, conviene revisar los términos de los artefactos auxiliares (parche, scripts) antes de un uso comercial en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q3
- Variante 2x-q4: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q4
- Variante 3x-q4: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q4
- Variante 3x-q3: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q3
- Informe técnico: https://huggingface.co/Shokou1/looped-qwen4-report
- PDF del informe: https://huggingface.co/Shokou1/looped-qwen4-report/blob/main/paper.pdf
- Repositorio GitHub: https://github.com/ShokouP/looped-qwen4
- Colección: https://huggingface.co/collections/Shokou1/looped-qwen4-35b-a3b-6b14dcff7612721c640595b9
- Página del proyecto (Space): https://huggingface.co/spaces/Shokou1/Looped-Qwen4
- GGUF original UD-Q3_K_XL: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/3ef64303abd0e81681d257437fc35d1ab0d49519
- Proyector visual oficial: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF-old/blob/139730111990ae9f6dee8c4660d15a3b7a127c95/mmproj-Qwen4-35B-A3B-BF16.gguf
