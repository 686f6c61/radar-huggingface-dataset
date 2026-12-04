# Shokou1/Qwen4-35B-A3B-Looped-2x-Q4

## Resumen

Qwen4-35B-A3B-Looped-2x-Q4 es un experimento de investigacion de la comunidad, publicado por el usuario Shokou1, que aplica un parche a llama.cpp para reejecutar un bloque de cuatro capas intermedias del modelo Qwen4-35B-A3B sin modificar los pesos originales. La idea central es del tipo "looped transformer": en lugar de anadir parametros, se reutilizan las capas 20 a 23 (indexadas desde cero) dos veces, de modo que el grafo ejecuta 44 pasos de capa aunque el modelo solo almacene las 40 capas originales.

El paquete no contiene pesos nuevos ni un fine-tuning: distribuye el parche de runtime, los scripts de lanzamiento y las trazas de prueba, y descarga el GGUF Q4_K_M original del repositorio oficial ggml-org. Se trata, por tanto, de una modificacion de inferencia sobre el modelo base Qwen/Qwen4-35B-A3B, con pesos congelados y decodificacion especulativa MTP desactivada.

Es relevante ahora como banco de pruebas abierto para estudiar el efecto de la profundidad efectiva recurrente en un modelo grande con cuantizacion de 4 bits, asi como el coste en memoria de mantener caches de atencion y estado recurrente separados por cada pasada. El autor solo aporta una prueba de humo; el rendimiento real, la calidad y el comportamiento en contexto largo quedan pendientes de evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion QSA y capas Gated DeltaNet (segun terminologia de la model card), con parche de reejecucion de capas (looped) |
| Parametros totales | 35B (denominacion del modelo base); parametros activos no disponible |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible como especificacion oficial; la prueba de humo se ejecuto con contexto de 1.024 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | apache-2.0 (pesos base); parche y codigo de lanzamiento bajo MIT |
| Formato de pesos | GGUF (Q4_K_M), 33,5 GiB en disco |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de gran tamano con componentes hibridos: la model card menciona atencion QSA con cache de clave/valor e indexador, y capas Gated DeltaNet con estado recurrente y de convolucion. Sobre esa arquitectura, el parche de llama.cpp introduce una reejecucion del bloque de capas 20 a 23 dos veces. Cada pasada mantiene su propia cache QSA (clave/valor e indexador) y su propio estado recurrente y de convolucion de Gated DeltaNet, de forma que el grafo pasa de 40 a 44 pasos de capa conservando las 40 capas de parametros originales.

No hay entrenamiento ni ajuste fino en este repositorio: los pesos permanecen congelados y el experimento se limita a inferencia de texto. La model card no detalla el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable es precisamente el mecanismo de bucle con estado separado por pasada, cuyo coste en memoria se documenta: la cache QSA mas el indexador pasa de 25,00 MiB (1x) a 27,50 MiB (2x) y 30,00 MiB (3x), y el estado GDN de 63,09 a 69,38 y 75,66 MiB respectivamente, para una cache de prompt de 43 de 47 tokens.

## Capacidades

- Generacion de texto en ingles y chino, segun los idiomas declarados.
- Razonamiento y respuesta a preguntas simples: la prueba de humo verifica respuestas correctas sobre capitales (Tokio y Pekin).
- Reutilizacion de cache de prompt: se comprobo que las salidas en ingles coinciden token a token tras reutilizar cache y tras intercalar una peticion en chino.
- Inferencia solo de texto: la model card indica explicitamente que el experimento es text-only.
- Decodificacion especulativa MTP desactivada en este experimento.
- Soporte de tool calling, function calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre looped transformers: el repositorio permite reproducir la comparativa 1x/2x/3x con `verify_matrix.py` para medir como afecta la reejecucion de capas a la perplejidad y a la coherencia, usando pesos congelados y sin reentrenar.
- Estudio de coste de memoria en inferencia: las trazas de `evidence.json` permiten analizar el incremento de cache QSA y de estado GDN por cada pasada adicional, util para dimensionar despliegues en GPU de 24 GB.
- Banco de pruebas de llama.cpp: el parche aplica sobre un commit fijado (59b7165) y se construye con Docker, lo que facilita entornos reproducibles para validar cambios de runtime en hardware SM 120.
- Validacion de pipelines de cuantizacion GGUF: al descargar y verificar el Q4_K_M oficial, sirve para comprobar la integridad de pesos y la compatibilidad de hashes en flujos de distribucion de modelos.
- Docencia y divulgacion tecnica: el ejemplo de reejecucion de capas con estado separado es un caso didactico concreto para explicar caches de atencion y estados recurrentes en arquitecturas hibridas.
- Pruebas de regresion de inferencia multilingue: la prueba de humo en ingles y chino con reutilizacion de cache sirve como test minimo de correcta generacion y de gestion de cache en servidores de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evidencia es una prueba de humo con lote 1, contexto de 1.024 tokens, CUDA 12.8 y una RTX 5090 Laptop de 24 GB, que verifica respuestas correctas y coincidencia token a token con reutilizacion de cache. El propio autor indica que la calidad, el throughput y el comportamiento en contexto largo requieren evaluacion separada.

| Metrica de la prueba de humo | 1x | 2x | 3x |
|---|---:|---:|---:|
| Pasos de capa ejecutados | 40 | 44 | 48 |
| Cache QSA KV + indexador (MiB) | 25,00 | 27,50 | 30,00 |
| Estado GDN (MiB) | 63,09 | 69,38 | 75,66 |
| Tokens de prompt en cache | 43 / 47 | 43 / 47 | 43 / 47 |

## Requisitos de hardware

- Pesos en disco: 33,5 GiB en cuantizacion Q4_K_M.
- VRAM estimada para inferencia: no disponible de forma oficial; la prueba de humo se ejecuto en una GPU de 24 GB con contexto de 1.024 tokens y lecturas bajo demanda de los embeddings por capa. Para contextos mayores, la VRAM necesaria sera superior y no esta cuantificada.
- GPU recomendadas: no disponible. El recetario apunta por defecto a SM 120; la unica GPU documentada es la RTX 5090 Laptop (24 GB).
- Cabe en GPU de consumo: si, al menos en una RTX 5090 Laptop de 24 GB para el caso de prueba; no hay datos para otras GPU de consumo.
- Opciones de despliegue: llama.cpp parcheado (commit 59b7165) con Docker y CUDA, mediante `serve.py`; no se documenta soporte para vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card no publica tiempos de generacion ni tokens por segundo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento del modelo base Qwen4-35B-A3B ni de alternativas comparables, y no se dispone de cifras verificables para establecer una comparacion rigurosa de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Es un experimento de investigacion de la comunidad, no un modelo oficial de Qwen; el autor lo califica como independiente.
- Solo se ha validado con una prueba de humo de dos preguntas sobre capitales; no hay evidencia de calidad, razonamiento complejo ni contexto largo.
- La model card advierte que la calidad, el throughput y el comportamiento en contexto largo requieren evaluacion separada.
- Inferencia solo de texto y decodificacion especulativa MTP desactivada; no se documentan capacidades multimodales ni de tool calling.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta evaluado.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero aplicables al modelo base.
- Licencia: los pesos base son apache-2.0 y el parche es MIT, lo que en principio permite uso comercial, pero conviene revisar `LICENSE-Qwen4` para los terminos exactos del modelo base.
- El repositorio registra 0 descargas y 0 likes, sin validacion externa conocida.
- Requiere aplicar un parche a un commit concreto de llama.cpp y construir con Docker; no es un GGUF estandar cargable en cualquier runtime.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Shokou1/Qwen4-35B-A3B-Looped-2x-Q4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF original Q4_K_M: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF/tree/139730111990ae9f6dee8c4660d15a3b7a127c95
- llama.cpp (commit fijado): https://github.com/ggml-org/llama.cpp
- Evidencia de pruebas: evidence.json (incluido en el repositorio)
- Variantes y hashes: variants.json (incluido en el repositorio)
- Script de comparativa: verify_matrix.py (incluido en el repositorio)
