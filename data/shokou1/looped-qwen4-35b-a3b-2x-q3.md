# Shokou1/Looped-Qwen4-35B-A3B-2x-q3

## Resumen

Looped Qwen4-35B-A3B · 2x-q3 es una cuantización GGUF experimental del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario Shokou1. No se trata de un modelo entrenado desde cero, sino de un parche de runtime para llama.cpp que ejecuta dos veces el bloque de capas intermedias 20-23 (indexadas desde cero) compartiendo los pesos originales congelados. El grafo resultante ejecuta 44 pasos de capa sobre los 40 conjuntos de parámetros originales, y cada pasada adicional mantiene sus propias cachés de atención QSA (clave/valor e indexador) y su propio estado recurrente y de convolución de Gated DeltaNet.

El objetivo declarado es explorar la eficiencia de tokens en modelos con arquitectura de bucle ("looped transformer"): en una prueba de reparación de código con la variante 3x-q4, el autor reporta una reducción del 3,7 % en tokens generados (8.557 frente a 8.888) manteniendo los mismos 6/6 tests superados. Esta ficha corresponde a la variante 2x con cuantización UD-Q3_K_XL, empaquetada para inferencia local en GPUs de 24 GB de VRAM.

El modelo subyacente Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidades multimodales imagen-texto, y este paquete conserva la ruta de visión mediante el proyector oficial de Qwen4. La licencia es Apache 2.0, aunque el modelo base y los pesos cuantizados provienen de Qwen y de Unsloth respectivamente. Es un artefacto de investigación con validación limitada: el propio autor advierte que solo se ha verificado corrección de ejecución, no calidad ni rendimiento a contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de runtime sobre capas 20-23 (2 pasadas); atención QSA y capas Gated DeltaNet en el modelo base |
| Parametros totales | 56.376.690.560 (dato de safetensors del modelo base); el repo GGUF ocupa 30,9 GB |
| Parametros activos | No disponible (el modelo base es MoE 35B-A3B; no se detalla el reparto en esta ficha) |
| Longitud de contexto | No disponible en la informacion proporcionada (las pruebas usan 1.024 y 2.048 tokens) |
| Tipos de cuantizacion | UD-Q3_K_XL (GGUF Q3); variantes del autor: 2x-q4, 3x-q4, 3x-q3 |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con bloque MTP auxiliar incluido y omitido en carga; proyector de visión en BF16 aparte |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atención QSA (con caché de clave/valor e indexador) y capas Gated DeltaNet con estado recurrente y de convolución. Sobre ese modelo, el parche de Shokou1 no entrena nada: los pesos están congelados y la modificación es puramente de grafo de ejecución. El bloque de cuatro capas en los índices 20-23 se ejecuta dos veces, de modo que el grafo realiza 44 pasos de capa mientras almacena los 40 conjuntos de parámetros originales. Cada pasada adicional tiene cachés QSA y estado GDN independientes, lo que incrementa el consumo de memoria de estado (de 25,00 a 27,50 MiB de KV+indexer y de 63,09 a 69,38 MiB de estado GDN al pasar de 1x a 2x, según la tabla de smoke test del autor).

No se especifican datos de entrenamiento propios, número de tokens, composición del dataset ni fases de RLHF/DPO para este artefacto, porque no hay entrenamiento. La decodificación especulativa MTP está desactivada en las pruebas y el bloque MTP auxiliar incluido en el fichero Q3 se omite al cargar. El paquete incluye el parche de runtime de llama.cpp, scripts de arranque (`serve.py`) y trazas de prueba. La cuantización UD-Q3_K_XL proviene del GGUF original de Unsloth, que el script de descarga obtiene y verifica.

## Capacidades

- Generación de texto conversacional en inglés y chino, con soporte de modo de razonamiento (etiquetas think) en el modelo base.
- Razonamiento multi-paso y reparación de código: el autor documenta una prueba de reparación de código MSW con 6/6 tests superados.
- Entrada de imágenes y texto (pipeline image-text-to-text): lee números y formas en imágenes renderizadas y transcribe texto con fuente regular.
- Reutilización de caché de prompt: las pruebas muestran outputs idénticos token a token tras reutilizar caché y tras una petición intermedia en chino.
- Capacidades de tool calling y function calling: no confirmadas explícitamente en la información proporcionada para este artefacto.
- Soporte de agentes y razonamiento multi-paso: no evaluado de forma específica en este paquete.
- Multilingüismo limitado a inglés y chino según los metadatos del repo.

## Casos de uso

- Investigación sobre eficiencia de tokens en arquitecturas con bucle: comparar el número de tokens generados (incluido razonamiento) entre la variante looped y el modelo de una pasada en tareas de código, como hace el autor con la prueba MSW.
- Reparación de código en local: ejecutar el modelo en una GPU de 24 GB para corregir funciones y validar contra una suite de tests, aprovechando la reducción reportada del 3,7 % en tokens de salida.
- Prototipado de asistentes conversacionales bilingües inglés-chino: el modelo responde a preguntas de cultura general y mantiene coherencia entre turnos con caché de prompt.
- Experimentos de visión en local: usar el proyector oficial de Qwen4 para preguntas sobre imágenes renderizadas (números, formas, colores, texto impreso) en un entorno de investigación.
- Evaluación de parches de runtime en llama.cpp: servir el modelo con `serve.py` y medir el impacto del bucle en memoria de estado (KV QSA y GDN) y en latencia con distintas configuraciones de contexto.
- Docencia y divulgación sobre transformers con bucle: reproducir el smoke test con contexto de 1.024 tokens en una RTX 5090 Laptop para ilustrar cómo se comparten pesos entre pasadas y cómo se separan las cachés.
- Pruebas de caché y reutilización de prompt: verificar que las respuestas son idénticas token a token tras reutilizar caché, útil para validar infraestructura de serving.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta pruebas de corrección de ejecución (smoke test) y una comparación de eficiencia de tokens en la variante 3x-q4:

| Prueba | Variante | Tests superados | Tokens generados (incl. razonamiento) | Diferencia |
|---|---|---|---|---|
| Reparación de código MSW | 1x (referencia) | 6/6 | 8.888 | — |
| Reparación de código MSW | 3x-q4 | 6/6 | 8.557 | -331 (-3,7 %) |

| Pasadas | Pasos de capa | QSA KV + indexer (MiB) | Estado GDN (MiB) | Tokens de prompt en caché |
|---|---|---|---|---|
| 1x | 40 | 25,00 | 63,09 | 43 / 47 |
| 2x | 44 | 27,50 | 69,38 | 43 / 47 |
| 3x | 48 | 30,00 | 75,66 | 43 / 47 |

El smoke test se ejecutó con batch 1, contexto 1.024, CUDA 12.8 y una RTX 5090 Laptop de 24 GB. No hay datos de throughput ni de latencia publicados.

## Requisitos de hardware

- VRAM estimada: el repo GGUF ocupa 30,9 GB, por lo que la variante UD-Q3_K_XL no cabe completa en 24 GB con el proyector cargado en GPU; el autor probó en una RTX 5090 Laptop de 24 GB y ofrece la opción `--mmproj-cpu` para mantener el proyector en CPU cuando la GPU está llena.
- GPU recomendadas: RTX 5090 Laptop (24 GB) validada por el autor; para holgura se recomienda una GPU de 32 GB o superior (A100 40 GB, H100, RTX 6000 Ada). No hay datos de rendimiento en A100/H100 en la información disponible.
- Cabe en GPU de consumo: sí, con cuantización Q3 y gestión cuidadosa de memoria; el proyector de visión puede residir en CPU.
- Opciones de despliegue: llama.cpp con el parche incluido y el script `serve.py` (variantes `2x-q3`, `2x-q4`, `3x-q4`, `3x-q3`); el paquete incluye el runtime parcheado. No se mencionan vLLM, TGI ni Ollama para este artefacto.
- Latencia y throughput: no disponibles. El autor indica que velocidad y comportamiento a contexto largo requieren evaluación separada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Bucle | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped Qwen4-35B-A3B 2x-q3 (este) | 56,4 B totales (base 35B-A3B) | No disponible | 2 pasadas sobre capas 20-23 | Apache 2.0 | Hugging Face, GGUF |
| Qwen4-35B-A3B (base) | 35B-A3B | No disponible | 1 pasada | Apache 2.0 | Hugging Face |
| Looped Qwen4-35B-A3B 3x-q4 (misma familia) | 56,4 B totales | No disponible | 3 pasadas | Apache 2.0 | Hugging Face, GGUF |
| UD-Q3_K_XL GGUF de Unsloth (base cuantizado) | 35B-A3B | No disponible | 1 pasada | Apache 2.0 | Hugging Face, GGUF |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de la prueba de eficiencia de tokens del autor.

## Limitaciones y advertencias

- Validación limitada: el autor indica explícitamente que los registros solo cubren corrección de ejecución; no hay evaluación pareada de capacidad que demuestre una mejora de calidad, y la variante Q3 no tiene evaluación pareada del conmutador de modo de razonamiento.
- Sin benchmarks de calidad: no hay resultados de MMLU, HumanEval, GSM8K ni similares para este artefacto.
- OCR poco fiable: los dígitos de siete segmentos en baja resolución no siempre se leen correctamente; una imagen fue devuelta como `31` en todas las variantes probadas.
- Idiomas limitados a inglés y chino; no se garantiza un comportamiento correcto en castellano.
- La licencia Apache 2.0 se aplica al artefacto, pero los pesos base provienen de Qwen y la cuantización de Unsloth; conviene revisar las condiciones de ambos orígenes antes de uso comercial.
- El parche de runtime es específico de llama.cpp y requiere el paquete incluido; no es un GGUF estándar que funcione sin el parche.
- El bloque MTP auxiliar se ignora al cargar y la decodificación especulativa está desactivada en las pruebas, por lo que no se aprovecha esa aceleración.
- Riesgo de alucinación inherente al modelo base; no se han realizado evaluaciones específicas de sesgo en este artefacto.
- Contexto de prueba limitado a 1.024 y 2.048 tokens; el comportamiento a contexto largo no está caracterizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q3
- Variante 2x-q4: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q4
- Variante 3x-q4: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q4
- Variante 3x-q3: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q3
- Informe técnico: https://huggingface.co/Shokou1/looped-qwen4-report
- PDF del informe: https://huggingface.co/Shokou1/looped-qwen4-report/blob/main/paper.pdf
- Repositorio GitHub: https://github.com/ShokouP/looped-qwen4
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF original de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/3ef64303abd0e81681d257437fc35d1ab0d49519
- Proyector de visión oficial: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF-old/blob/139730111990ae9f6dee8c4660d15a3b7a127c95/mmproj-Qwen4-35B-A3B-BF16.gguf
