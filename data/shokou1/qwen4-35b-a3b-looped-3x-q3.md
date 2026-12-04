# Shokou1/Qwen4-35B-A3B-Looped-3x-Q3

## Resumen

Qwen4-35B-A3B-Looped-3x-Q3 es un experimento de investigación publicado por el usuario Shokou1 que no constituye un modelo nuevo entrenado desde cero, sino un parche de runtime para llama.cpp aplicado sobre Qwen4-35B-A3B. La modificación consiste en ejecutar el bloque de cuatro capas centrales (índices 20 a 23, base cero) tres veces en lugar de una, de modo que el grafo ejecuta 48 pasos de capa mientras se conservan los 40 conjuntos de pesos originales. Los pases adicionales mantienen cachés de atención QSA e indexadores independientes, así como estado recurrente y de convolución de Gated DeltaNet separado por pase.

El modelo subyacente, Qwen4-35B-A3B, es una arquitectura híbrida de tipo Mixture of Experts con 35 mil millones de parámetros totales y 3 mil millones activos por token, desarrollada por el equipo Qwen de Alibaba. Esta edición concreta se distribuye como cuantización UD-Q3_K_XL en formato GGUF, con pesos congelados y solo inferencia de texto, y desactiva la decodificación especulativa MTP.

La relevancia de esta ficha es acotada: se trata de una prueba de concepto sobre reciclado de capas (looped transformer) en un modelo MoE híbrido, con validación limitada a un smoke test en una GPU de portátil. No hay evaluación de calidad, throughput ni comportamiento en contexto largo, por lo que debe tratarse como material de investigación reproducible y no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con MoE y capas Gated DeltaNet (base Qwen4-35B-A3B); parche de runtime con reciclado de capas 20-23 tres veces |
| Parametros totales | 35B (modelo base); el parche no añade pesos nuevos |
| Parametros activos | 3B por token (MoE, según nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible para esta edición; el smoke test se ejecutó con 1.024 tokens de contexto |
| Tipos de cuantizacion | UD-Q3_K_XL (GGUF de 3 bits, cuantización dinámica); pesos en disco: 28,8 GiB |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 (pesos del modelo base); parche y código de lanzamiento bajo MIT |
| Formato de pesos | GGUF (llama.cpp); el archivo Q3 incluye un bloque MTP auxiliar que el runtime omite al cargar |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina atención QSA con capas recurrentes Gated DeltaNet dentro de una arquitectura Mixture of Experts de 35B parámetros totales y 3B activos. El parche de Shokou1 no reentrena ni ajusta pesos: opera en tiempo de inferencia sobre el grafo de llama.cpp, forzando que el bloque de capas 20 a 23 se ejecute tres veces. Cada pase adicional dispone de caché KV e indexador QSA propios, así como de estado recurrente y de convolución Gated DeltaNet independiente, de forma que los pases no comparten memoria de atención pero sí los pesos congelados.

El resultado es un grafo de 48 pasos de capa sobre 40 capas de parámetros almacenadas. El consumo de memoria asociado al reciclado es medible: la caché QSA más indexador pasa de 25,00 MiB (1 pase) a 30,00 MiB (3 pases), y el estado GDN de 63,09 MiB a 75,66 MiB. No se documenta ningún proceso de entrenamiento adicional, RLHF ni DPO para esta edición; el autor indica explícitamente que las pesas están congeladas y que la decodificación especulativa MTP está desactivada. La innovación técnica es, por tanto, puramente de runtime: reciclado de capas con estado separado por pase sobre un modelo híbrido MoE.

## Capacidades

- Generación de texto en inglés y chino, heredada del modelo base Qwen4-35B-A3B.
- Razonamiento y código: capacidades del modelo base no revalidadas en esta edición; el autor no aporta evaluaciones.
- Reciclado de capas configurable: el paquete permite ejecutar el bloque 20-23 una, dos o tres veces (matriz 1x/2x/3x).
- Reutilización de caché de prompt: el smoke test confirma que la caché se reutiliza y que las salidas en inglés coinciden token a token tras una petición intermedia en chino.
- Inferencia solo de texto: la visión y otras modalidades del modelo base no se prueban en esta edición.
- Sin decodificación especulativa MTP: el bloque MTP auxiliar presente en el GGUF Q3 se omite al cargar.
- Soporte de tool calling y agentes: no disponible en la información proporcionada para esta edición.

## Casos de uso

- Investigación sobre looped transformers: permite experimentar con reciclado de capas en un MoE híbrido real sin reentrenar, comparando 1x, 2x y 3x con la matriz de verificación incluida.
- Reproducibilidad de experimentos de runtime: el paquete fija revisiones de llama.cpp y hashes de archivos en variants.json, lo que facilita replicar resultados en otros entornos.
- Estudio de coste de memoria del reciclado: las trazas de evidence.json permiten medir el incremento de caché QSA y estado GDN por pase adicional en GPUs concretas.
- Pruebas de caché y coherencia multi-idioma: el smoke test bilingüe inglés-chino sirve como base para validar reutilización de caché en pipelines de investigación.
- Docencia y divulgación técnica: útil para explicar en un blog o curso cómo se modifica el grafo de llama.cpp y qué implica compartir pesos entre pases.
- Evaluación comparativa de arquitecturas híbridas: punto de partida para medir si el reciclado de capas mejora razonamiento en modelos con Gated DeltaNet, una vez se realicen las evaluaciones de calidad pendientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo documenta un smoke test cualitativo (respuestas correctas a capitales en inglés y chino) y métricas de memoria del runtime:

| Pases | Pasos de capa | QSA KV + indexador (MiB) | Estado GDN (MiB) | Tokens de prompt en caché |
|---|---:|---:|---:|---:|
| 1x | 40 | 25,00 | 63,09 | 43 / 47 |
| 2x | 44 | 27,50 | 69,38 | 43 / 47 |
| 3x | 48 | 30,00 | 75,66 | 43 / 47 |

El propio autor indica que la calidad, el throughput y el comportamiento en contexto largo requieren evaluación separada.

## Requisitos de hardware

- Pesos en disco: 28,8 GiB para la cuantización UD-Q3_K_XL.
- VRAM: no disponible de forma oficial; el smoke test se ejecutó en una RTX 5090 Laptop con 24 GB, con lecturas bajo demanda de los embeddings por capa y los buffers principales del modelo en GPU.
- GPU recomendadas: el recetario apunta por defecto a SM 120 (arquitectura Blackwell); no se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: viable en al menos una RTX 5090 Laptop de 24 GB según el smoke test; el resto de configuraciones no está validado.
- Despliegue: llama.cpp parcheado (commit 59b7165), compilado con Docker y CUDA, más scripts serve.py y verify.py del repositorio.
- Latencia y throughput: no disponibles; solo se reporta una prueba con batch 1 y contexto de 1.024 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Looped-3x-Q3 | 35B totales / 3B activos | No disponible (probado a 1.024) | Sin benchmarks; solo smoke test | Apache-2.0 (pesos) + MIT (parche) | GGUF en Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible en la información | Sin datos en esta ficha | Apache-2.0 | Disponible en Hugging Face |
| UD-Q3_K_XL de Qwen4-35B-A3B (unsloth) | 35B totales / 3B activos | No disponible en la información | Sin datos en esta ficha | Apache-2.0 | GGUF en Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de esta edición con el modelo base ni con la cuantización original de unsloth.

## Limitaciones y advertencias

- No es un modelo entrenado: es un parche de runtime sobre pesos congelados; no debe presentarse como un modelo nuevo con capacidades mejoradas.
- Validación mínima: solo un smoke test con dos preguntas y contexto de 1.024 tokens; no hay evaluación de calidad, throughput ni contexto largo.
- Sin soporte multimodal ni tool calling verificado en esta edición.
- Idiomas limitados a inglés y chino; el comportamiento en castellano no está evaluado.
- Riesgo de alucinación: inherente al modelo base y no mitigado por el reciclado de capas.
- Dependencia de un commit concreto de llama.cpp y de un parche propio; la reproducibilidad exige aplicar el parche y usar las revisiones fijadas.
- La decodificación especulativa MTP está desactivada y el bloque MTP del GGUF se ignora, lo que puede afectar al rendimiento frente a la cuantización original.
- Uso comercial: los pesos son Apache-2.0 y el parche MIT, pero al ser un experimento de investigación sin evaluación de calidad no se recomienda para producción.
- Sesgos: no documentados por el autor; se heredan los del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shokou1/Qwen4-35B-A3B-Looped-3x-Q3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF original de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/3ef64303abd0e81681d257437fc35d1ab0d49519
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de llama.cpp fijado: 59b716523f1ba73be12a9f0f51eb4c072b7fa523
