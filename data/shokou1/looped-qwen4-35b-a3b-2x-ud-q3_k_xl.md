# Shokou1/LOOPED-Qwen4-35B-A3B-2X-UD-Q3_K_XL

## Resumen

LOOPED Qwen4-35B-A3B 2X UD-Q3_K_XL es una distribución experimental publicada por el usuario Shokou1 que empaqueta el modelo Qwen4-35B-A3B (Qwen, arquitectura MoE con capacidades de visión) junto con un parche de runtime para llama.cpp que repite el bloque de capas 20 a 23 dos veces durante la inferencia. No es un modelo nuevo entrenado desde cero, sino una modificación del grafo de ejecución sobre pesos congelados: el modelo conserva las 40 capas de parámetros originales pero ejecuta 44 pasos de capa, compartiendo pesos entre pasadas y manteniendo cachés de atención y estados recurrentes separados por pasada. La motivación declarada es explorar la eficiencia de tokens de los "looped transformers" en inferencia local.

El paquete se distribuye como GGUF cuantizado en UD-Q3_K_XL (unsoloth dynamic), con un tamaño de repositorio de 30,9 GB y pesos que ocupan 28,8 GiB en disco, apuntando a equipos con 24 GB de VRAM. Los parámetros totales reportados en safetensors son 56.376.690.560, aunque el nombre comercial hace referencia a "35B-A3B", lo que sugiere una discrepancia entre el etiquetado del autor y el recuento real de parámetros. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con cero descargas en el momento de la consulta, sin benchmarks de calidad publicados y con capacidades de imagen no verificadas en este build. Resulta útil como referencia para quienes investigan técnicas de repetición de capas y eficiencia de tokens en inferencia local, no como modelo de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bloque de capas repetido (looped transformer); capas 20-23 ejecutadas 2 veces; 44 pasos de capa sobre 40 capas de parámetros |
| Parámetros totales | 56.376.690.560 (según safetensors); el nombre comercial indica "35B-A3B" |
| Parámetros activos | no disponible (el nombre sugiere ~3B activos, sin confirmación numérica en la información) |
| Longitud de contexto | no disponible (las pruebas se hicieron con contexto de 1.024 tokens) |
| Tipos de cuantización | UD-Q3_K_XL (unsoloth dynamic Q3_K_XL); el repo incluye solo esta variante |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards); incluye bloque auxiliar MTP que el runtime omite al cargar |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con atención QSA (con caché de clave/valor e indexador propios) y capas Gated DeltaNet con estado recurrente y de convolución. Sobre esa arquitectura, el parche de Shokou1 introduce una repetición del bloque de capas 20 a 23 (indexación desde cero) durante la inferencia: la primera pasada usa los pesos originales y las pasadas adicionales reutilizan esos mismos pesos con cachés de atención y estados recurrentes independientes. El grafo resultante ejecuta 44 pasos de capa en la variante 2×, frente a los 40 del modelo sin modificar.

No hay entrenamiento adicional: los pesos están congelados y el experimento se limita a inferencia de texto con decodificación especulativa MTP desactivada. El autor reporta que el bloque MTP auxiliar incluido en el archivo Q3 se salta en la carga. La model card menciona un experimento de eficiencia de tokens en una variante 3× Q4 (no esta 2× Q3): en una tarea de reparación de código, ambas configuraciones pasaron 6/6 tests y la versión con bucle generó 8.557 tokens frente a 8.888 (3,7% menos), incluyendo razonamiento. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO para el modelo base en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés y chino, verificado en pruebas de humo con preguntas de capitales (Tokio, Pekín).
- Razonamiento de tipo "thinking" en el modelo base, aunque el autor indica que el modo de pensamiento no se ha evaluado de forma pareada en esta variante Q3.
- Capacidad de visión a nivel de arquitectura (el modelo base es image-text-to-text), pero este paquete no incluye el proyector visual (`mmproj`) y la inferencia con imágenes no se ha probado.
- Reutilización de caché de prompt: verificado que las salidas en inglés coinciden token a token tras reutilizar caché e intercalar una petición en chino.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a inglés y chino según los metadatos.

## Casos de uso

- Investigación sobre looped transformers: permite medir el efecto de repetir un bloque de capas sobre la eficiencia de tokens y la calidad en tareas controladas, usando el runtime y los scripts de verificación incluidos en el paquete.
- Reproducción de experimentos de eficiencia de tokens: el autor documenta un caso de reparación de código con 6/6 tests superados y un 3,7% menos de tokens generados en la variante 3× Q4; sirve como base para replicar la metodología en 2× Q3.
- Inferencia local en GPU de consumo: con pesos de 28,8 GiB y un objetivo declarado de 24 GB de VRAM, encaja en equipos como RTX 4090 o RTX 5090 Laptop para pruebas de texto con contexto corto (1.024 tokens en las pruebas).
- Validación de runtimes de llama.cpp: el paquete incluye un parche sobre una revisión concreta (commit 59b7165) y scripts `serve.py` y `verify.py`, útil para ingenieros que trabajen en forks de llama.cpp.
- Pruebas de caché y estados recurrentes: la separación de cachés QSA y estados Gated DeltaNet por pasada permite estudiar el comportamiento de la caché en arquitecturas híbridas atención/SSM.
- Docencia y divulgación técnica: como ejemplo didáctico de cómo un parche de grafo puede alterar el coste computacional sin reentrenar pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica explícitamente que los registros existentes solo cubren corrección de ejecución y que "la calidad, el throughput y el comportamiento en contexto largo requieren evaluación separada".

Datos de ejecución reportados (prueba de humo, batch 1, contexto 1.024, CUDA 12.8, RTX 5090 Laptop 24 GB):

| Pasadas | Pasos de capa | QSA KV + indexer (MiB) | Estado GDN (MiB) | Tokens de prompt en caché |
|---|---:|---:|---:|---:|
| 1× | 40 | 25,00 | 63,09 | 43 / 47 |
| 2× | 44 | 27,50 | 69,38 | 43 / 47 |
| 3× | 48 | 30,00 | 75,66 | 43 / 47 |

Resultado de eficiencia de tokens en la variante 3× Q4 (no en esta 2× Q3):

| Configuración | Tests superados | Tokens generados (con razonamiento) |
|---|---:|---:|
| Single-pass | 6/6 | 8.888 |
| 3× Q4 looped | 6/6 | 8.557 (3,7% menos) |

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 28,8 GiB en disco; el objetivo declarado es 24 GB de VRAM, lo que implica carga parcial o lecturas bajo demanda de los embeddings por capa.
- GPU probada: RTX 5090 Laptop GPU con 24 GB y CUDA 12.8, con SM 120 como objetivo por defecto del recetario.
- GPU recomendadas: RTX 4090 (24 GB), RTX 5090 (32 GB), A100 40 GB o H100 para margen holgado; no se documenta funcionamiento en GPUs de menos de 24 GB.
- Despliegue: exclusivamente mediante llama.cpp con el parche `llama-qwen4-loop.patch` aplicado sobre el commit 59b716523f1ba73be12a9f0f51eb4c072b7fa523, y el script `serve.py` con el perfil `2x-q3`. No se menciona soporte para vLLM, TGI, Ollama ni otros motores.
- Requisitos de entorno: Python 3.11+, Git y Docker con acceso a GPU NVIDIA.
- Latencia y throughput: no disponibles; solo se reporta una prueba de humo con batch 1 y contexto 1.024, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LOOPED Qwen4-35B-A3B 2× UD-Q3_K_XL | 56,4B (según safetensors) | no disponible | Apache 2.0 | GGUF | Parche de runtime, sin benchmarks de calidad |
| Qwen4-35B-A3B (base) | etiquetado 35B-A3B | no disponible | Apache 2.0 | safetensors/GGUF | Modelo original sin bucle; referencia directa |
| Variantes looped del mismo autor (2× Q4, 3× Q4, 3× Q3) | mismas que la base | no disponible | Apache 2.0 | GGUF | Mismo parche con distinto número de pasadas y cuantización |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoría. La comparación con modelos MoE de tamaño similar de otros fabricantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: cero descargas y un único "like" en el momento de la consulta; no hay evidencia de uso en producción.
- Sin evaluación de calidad: el autor reconoce que no existen resultados pareados que demuestren mejora de calidad; solo se verificó corrección de ejecución y reutilización de caché.
- Discrepancia de parámetros: el nombre indica "35B-A3B" pero safetensors reporta 56,4B totales; conviene verificar el recuento real antes de planificar hardware.
- Visión no funcional en este paquete: la etiqueta `image-text-to-text` describe la arquitectura upstream, no este build; falta el `mmproj` y no se ha probado la inferencia con imágenes.
- Contexto no especificado: las pruebas se limitan a 1.024 tokens; el comportamiento en contexto largo no está evaluado.
- Dependencia de un parche y un commit concretos de llama.cpp: cualquier actualización del runtime puede romper la compatibilidad; no hay soporte para motores estándar como vLLM u Ollama.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano.
- Modo de pensamiento no evaluado en la variante Q3; el bloque MTP se omite, por lo que no hay decodificación especulativa.
- Riesgo de alucinación y sesgos: no documentados por el autor; al ser pesos del modelo base sin ajuste adicional, hereda los sesgos de Qwen4-35B-A3B, no caracterizados en esta ficha.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y el estado experimental desaconsejan su uso en producción sin evaluación propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Shokou1/LOOPED-Qwen4-35B-A3B-2X-UD-Q3_K_XL
- Variante 2× Q4: https://huggingface.co/Shokou1/looped-qwen4-35b
- Variante 3× Q4 (con el experimento de reparación de código): https://huggingface.co/Shokou1/looped-qwen4-35b-3x-q4
- Variante 2× Q3: https://huggingface.co/Shokou1/looped-qwen4-35b-2x-q3
- Variante 3× Q3: https://huggingface.co/Shokou1/looped-qwen4-35b-3x-q3
- GGUF original UD-Q3_K_XL de unsoloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/3ef64303abd0e81681d257437fc35d1ab0d49519
- Proyector visual Qwen4-35B-A3B (BF16): https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF-old/blob/139730111990ae9f6dee8c4660d15a3b7a127c95/mmproj-Qwen4-35B-A3B-BF16.gguf
- Repositorio llama.cpp (commit base del parche): https://github.com/ggml-org/llama.cpp
