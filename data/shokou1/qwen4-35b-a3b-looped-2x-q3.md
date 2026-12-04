# Shokou1/Qwen4-35B-A3B-Looped-2x-Q3

## Resumen

Qwen4-35B-A3B-Looped-2x-Q3 es un experimento de investigacion de la comunidad, publicado por el usuario Shokou1, que aplica un parche de runtime a llama.cpp para ejecutar de forma iterada un bloque de capas intermedias del modelo base Qwen4-35B-A3B. Concretamente, las capas 20 a 23 (indexadas desde cero) se ejecutan dos veces, de modo que el grafo completo realiza 44 pasos de capa aunque solo se almacenan los 40 conjuntos de pesos originales. Es, por tanto, una tecnica de "looped transformer" aplicada sobre pesos congelados, sin reentrenamiento.

El modelo base Qwen4-35B-A3B es un transformer de tipo MoE (mezcla de expertos) de Qwen, con 35B parametros totales y 3B activos por token, y emplea atencion QSA (con cache de clave/valor e indexador propios) combinada con capas Gated DeltaNet con estado recurrente y de convolucion. El experimento mantiene esos pesos intactos y solo modifica el modo en que el runtime recorre las capas, gestionando caches separadas para cada pasada anadida.

La relevancia de esta ficha es doble: por un lado documenta una tecnica poco habitual (repeticion de capas en inferencia) sobre una arquitectura hibrida reciente; por otro, advierte de que se trata de un artefacto de investigacion con validacion minima (un smoke test de dos prompts), sin evaluacion de calidad, throughput ni contexto largo. No es un modelo listo para produccion, sino una receta reproducible para estudiar el efecto del "looping" de capas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (Qwen4) con atencion QSA y capas Gated DeltaNet; parche de runtime con repeticion del bloque de capas 20-23 |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (modelo base MoE) |
| Longitud de contexto | No disponible (el smoke test usa 1.024 tokens; el contexto maximo del base no se especifica) |
| Tipos de cuantizacion | Q3 (variante UD-Q3_K_XL de Unsloth) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 (pesos base); parche y codigo de lanzamiento bajo MIT |
| Formato de pesos | GGUF (llama.cpp), con bloque MTP auxiliar que el runtime omite al cargar |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, que combina atencion QSA (con cache de clave/valor e indexador) y capas Gated DeltaNet con estado recurrente y de convolucion. Este experimento no entrena ni ajusta pesos: parte del GGUF UD-Q3_K_XL publicado por Unsloth y aplica un parche a llama.cpp (revision fijada 59b7165) que hace que el bloque de capas 20-23 se ejecute dos veces en el grafo de inferencia.

Cada pasada adicional mantiene su propia cache QSA de clave/valor e indexador, asi como su propio estado recurrente y de convolucion de Gated DeltaNet, sin compartir buffers entre pasadas. El resultado es un grafo de 44 pasos de capa sobre 40 conjuntos de pesos. El experimento se realizo con pesos congelados, inferencia solo de texto y decodificacion especulativa MTP desactivada; el bloque MTP incluido en el fichero Q3 se salta en la carga. No hay datos sobre el dataset de entrenamiento del base ni sobre fases de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto en ingles y chino (unico ambito validado en el smoke test).
- Razonamiento y respuesta a preguntas simples (el smoke test verifica respuestas correctas sobre capitales como Tokio y Pekin).
- Reutilizacion de cache de prompt: se comprobo que la salida codiciosa es identica token a token tras reutilizar cache y tras intercalar una peticion en chino.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponibles; el experimento es solo texto.
- Modo "thinking": no disponible en la informacion proporcionada.
- Decodificacion especulativa MTP: desactivada en este experimento.

## Casos de uso

- Investigacion sobre looped transformers: el paquete permite reproducir la comparativa 1x/2x/3x con `verify_matrix.py` y medir el efecto de repetir capas sobre calidad y coste, usando pesos congelados y un parche reproducible.
- Estudio de gestion de caches en arquitecturas hibridas: al mantener caches QSA y estados Gated DeltaNet separados por pasada, sirve para analizar el coste en memoria de las pasadas adicionales (de 25,00 a 27,50 MiB de QSA KV+indexer y de 63,09 a 69,38 MiB de estado GDN al pasar de 1x a 2x).
- Validacion de parches de llama.cpp: el repositorio incluye el patch, Dockerfile, scripts de descarga y verificacion, util para probar modificaciones del grafo de inferencia sobre una revision fijada del runtime.
- Experimentos de contexto corto en hardware de consumo: con 28,8 GiB en disco y ejecucion en una RTX 5090 Laptop de 24 GB, es viable para pruebas locales de un solo request y contexto de 1.024 tokens.
- Reproducibilidad de artefactos de investigacion: los ficheros `evidence.json` y `variants.json` fijan revisiones y hashes, lo que facilita replicar el smoke test en otros equipos.
- Docencia y divulgacion tecnica: sirve para ilustrar como funciona el grafo de capas de un MoE hibrido y que implica repetir un bloque intermedio sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta un smoke test cualitativo (respuestas correctas a dos preguntas sobre capitales) y medidas de memoria de cache:

| Passes | Layer steps | QSA KV + indexer (MiB) | GDN state (MiB) | Cached prompt tokens |
|---|---:|---:|---:|---:|
| 1x | 40 | 25,00 | 63,09 | 43 / 47 |
| 2x | 44 | 27,50 | 69,38 | 43 / 47 |
| 3x | 48 | 30,00 | 75,66 | 43 / 47 |

El propio autor indica que la calidad, el throughput y el comportamiento en contexto largo requieren evaluacion separada.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 28,8 GiB en disco en cuantizacion Q3; el runtime coloca los buffers principales del modelo en GPU y usa lecturas bajo demanda para el embedding por capa, por lo que el consumo real de VRAM no se detalla en la informacion disponible.
- GPU recomendadas: el smoke test se ejecuto en una RTX 5090 Laptop GPU de 24 GB con CUDA 12.8; la receta apunta por defecto a SM 120.
- Cabe en GPU de consumo: si, al menos en una RTX 5090 Laptop de 24 GB para contexto de 1.024 tokens y un unico request; no hay datos para otras GPU de consumo.
- Opciones de despliegue: llama.cpp parcheado (revision 59b7165) construido con Docker; scripts `serve.py`, `verify.py` y `verify_matrix.py`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no publica medidas de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Looped-2x-Q3 (este) | 35B totales / 3B activos | No disponible | Apache-2.0 (base) + MIT (parche) | GGUF en HF, 0 descargas | Parche de runtime con repeticion de capas 20-23; validacion minima |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | Apache-2.0 | Modelo oficial de Qwen | Sin repeticion de capas; referencia directa del experimento |
| Qwen4-35B-A3B-GGUF UD-Q3_K_XL (Unsloth) | 35B totales / 3B activos | No disponible | Apache-2.0 | GGUF en HF | Cuantizacion origen que este experimento descarga y verifica |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor lo describe explicitamente como experimento comunitario independiente, no como modelo listo para produccion.
- Validacion minima: solo un smoke test de dos prompts (capitales en ingles y chino) con contexto de 1.024 tokens; no hay evaluacion de calidad, sesgos, alucinacion ni robustez.
- Sin datos de throughput ni latencia: no se puede estimar el coste de las pasadas adicionales en produccion.
- Contexto largo no evaluado: el comportamiento mas alla de 1.024 tokens es desconocido.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano.
- Dependencia de una revision concreta de llama.cpp (59b7165) y de un parche propio; la compatibilidad con versiones futuras no esta garantizada.
- Decodificacion especulativa MTP desactivada y bloque MTP saltado en carga: se pierde esa posible aceleracion.
- Requiere Docker con acceso a GPU NVIDIA y Python 3.11+; la receta apunta a SM 120 por defecto.
- Licencia: pesos base Apache-2.0 y parche/codigo MIT, lo que en principio permite uso comercial, pero la ausencia de evaluacion desaconseja su uso en produccion sin validacion propia.
- Riesgo de sesgos y alucinaciones del modelo base: no documentado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shokou1/Qwen4-35B-A3B-Looped-2x-Q3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de origen (Unsloth, revision fijada): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/3ef64303abd0e81681d257437fc35d1ab0d49519
- Repositorio de llama.cpp (revision fijada): https://github.com/ggml-org/llama.cpp
- Artefactos del repositorio: `evidence.json`, `variants.json`, `verify_matrix.py`, `LICENSE-Qwen4`, `LICENSE-llama.cpp` (incluidos en la pagina del modelo)
