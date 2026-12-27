# Xylolabs/Hy4.1-flash-GGUF

## Resumen

Hy4.1-flash-GGUF es una cuantización en formato GGUF del modelo multimodal Hy4.1-flash de Tencent, preparada por Xylolabs para su uso con llama.cpp en tareas de texto e imagen (pipeline image-text-to-text). El modelo base es una arquitectura MoE de 220.000 millones de parámetros totales —de los cuales 64.000 millones corresponden a parámetros Engram— con aproximadamente 12.000 millones de parámetros activos por token, lo que lo sitúa en la categoría de modelos de razonamiento de gran escala con coste de inferencia contenido.

El repositorio incluye 34 archivos cuantizados en distintos niveles (desde Q8_0 de 201,5 GB hasta IQ2_M de 91,9 GB), con proyectores de visión en Q8_0 (714 MB) y BF16 (1,04 GB). Destaca por su rigor en la evaluación de la cuantización: el autor publica divergencia KL frente a BF16 y tasa Top-1 para cada nivel, y afirma que su Q4_K_M presenta entre un 22 % y un 46 % menos de divergencia KL que el siguiente archivo público de tamaño comparable.

Es relevante ahora por su volumen de descargas (más de 137.000) y porque permite ejecutar un modelo de 220B en hardware que no podría alojar los pesos completos, manteniendo el soporte multimodal y el modo de razonamiento. La licencia Tencent Hy License 1.0 condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal, base transformer con parametros Engram; modelo base tencent/Hy4.1-flash |
| Parametros totales | 218.938.353.741 (≈220B), de los cuales 64B son parametros Engram |
| Parametros activos | ≈12B |
| Longitud de contexto | Al menos 75.000 tokens en pruebas de sesiones de codigo; el ejemplo de arranque usa -c 32768 (maximo nativo no disponible) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, IQ2_M; proyectores de vision en Q8_0 y BF16; cuantizacion con imatrix |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | tencent-hy-license (Tencent Hy License 1.0, categoria "other") |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Hy4.1-flash es un MoE multimodal de 220B parámetros totales con 64B de parámetros Engram y aproximadamente 12B activos por token. Los parámetros Engram se distribuyen en un shard de 35,64 GB que el autor recomienda mantener en una unidad SSD durante la inferencia. El modelo procesa entradas de texto e imagen gracias a proyectores de visión separados. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

Las innovaciones documentadas en esta ficha se centran en la cuantización y el despliegue: cuantización con matriz de importancia (imatrix), evaluación sistemática de divergencia KL y Top-1 de todos los archivos, y soporte de decodificación especulativa mediante DFly2.1 en el ecosistema del modelo base. El control de razonamiento se expone vía chat template con el parámetro `reasoning_effort`, con valores `high` (por defecto) y `no_think`.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable (`reasoning_effort`: `high` o `no_think`).
- Comprensión de imágenes y texto (image-text-to-text) mediante proyectores de visión.
- Desarrollo frontend y tareas de programación, con soporte de sesiones largas (probado hasta 75.000 tokens de contexto).
- Uso de ordenador (computer use), según la model card del modelo base.
- Conversación multiturno con plantilla de chat Jinja (`--jinja`).
- Capacidades multilingües limitadas a inglés y chino.
- Compatible con endpoints (endpoints_compatible) y con el servidor OpenAI-compatible de llama.cpp.
- Soporte de decodificación especulativa en el modelo base mediante DFly2.1.

## Casos de uso

- Asistente de programación en local: el modelo mantiene sesiones de codificación de 20.000 a 75.000 tokens con un throughput medido de 20,7 tokens/s en un RTX 3090 con 64 GB de RAM (IQ3_XXS), adecuado para agentes de edición de código con contexto amplio sin GPU de datacenter.
- Análisis multimodal de documentos: interpretación de capturas, diagramas e imágenes técnicas junto con preguntas en texto gracias al pipeline image-text-to-text y a los proyectores de visión incluidos.
- Desarrollo frontend asistido: generación y revisión de código de interfaz, aprovechando las mejoras específicas del modelo base en desarrollo frontend documentadas por Tencent.
- Automatización de "computer use": agentes que interpretan pantallas y ejecutan acciones guiadas, con el modo de razonamiento `high` activado para planificación multi-paso.
- Atención al cliente en inglés o chino: conversaciones multiturno con contexto largo, sirviendo varias peticiones por servidor llama.cpp (`-np` configurable según carga).
- Investigación sobre cuantización: el repositorio publica 34 archivos con métricas KL y Top-1, útil como banco de pruebas para estudiar el impacto de cuantizaciones por debajo de 4,5 bits por peso (IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, IQ2_M).
- Despliegue en entornos con memoria limitada: el nivel IQ2_M (91,9 GB) permite ejecutar el modelo en configuraciones de un único nodo con varias GPU o en configuraciones híbridas GPU+RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización frente al modelo BF16 en llama.cpp sobre una H200:

| Cuantizacion | Tamano | KL (respuestas propias) | KL (WikiText-2) | KL (held-out) | Top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 201,5 GB | 0,0048 | 0,0098 | 0,0189 | 98,6 % |
| Q6_K | 165,5 GB | 0,0057 | 0,0114 | 0,0194 | 98,4 % |
| Q5_K_M | 149,0 GB | 0,0066 | 0,0140 | 0,0208 | 98,3 % |
| Q4_K_M | 133,5 GB | 0,0095 | 0,0171 | 0,0258 | 98,0 % |
| Q4_K_S | 128,9 GB | 0,0121 | 0,0228 | 0,0287 | 97,7 % |
| IQ4_XS | 122,6 GB | 0,0164 | 0,0298 | 0,0340 | 97,3 % |
| Q3_K_M | 114,2 GB | 0,0186 | 0,0355 | 0,0450 | 97,1 % |
| IQ3_S | 107,9 GB | 0,0268 | 0,0460 | 0,0473 | 96,7 % |
| IQ3_XXS | 100,5 GB | 0,0437 | 0,0730 | 0,0701 | 95,6 % |
| IQ2_M | 91,9 GB | 0,1084 | 0,1554 | 0,1379 | 93,6 % |

Datos de velocidad publicados por un tercero (bottleneckmaxxer): IQ3_XXS en un RTX 3090 con 64 GB de RAM alcanza 27,1 tokens/s en prompts cortos y 20,7 tokens/s en sesiones de codificación con contexto de 20K a 75K tokens. En H200, IQ2_M con `-np 1` pasa de 57 a 77 tokens/s en petición única.

## Requisitos de hardware

- VRAM estimada: entre 91,9 GB (IQ2_M) y 201,5 GB (Q8_0) para los pesos; añadir 714 MB (Q8_0) o 1,04 GB (BF16) de proyectores de visión. El shard Engram de 35,64 GB debe residir en SSD.
- GPU recomendadas: H200 (mediciones del autor), configuraciones multi-GPU A100/H100 para niveles Q4 y superiores; un RTX 3090 con 64 GB de RAM ejecuta IQ3_XXS con 27,1 tokens/s en prompts cortos.
- Cabe en GPU de consumo solo con niveles bajos y descarga a RAM/SSD: IQ2_M e IQ3_XXS en configuraciones como RTX 3090 + 64 GB de RAM.
- Opciones de despliegue: llama.cpp (b13681 o posterior; `llama-server` con `--jinja`), servidor OpenAI-compatible de llama.cpp; el modelo base documenta también vLLM, SGLang y Transformers. Formatos alternativos del mismo autor: NVFP4, INT4, MLX, EXL3, Sushi, Basalt y Strata.
- Ajustes de rendimiento: `-fitt 4096` reserva 4.096 MiB libres por GPU; `-np 1` maximiza latencia de petición única; `--no-repack` en CPUs Xeon Intel AMX sin GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato y disponibilidad |
|---|---|---|---|---|
| Hy4.1-flash-GGUF (Xylolabs) | 220B totales / ≈12B activos | Hasta 75K probado | Tencent Hy License 1.0 | GGUF, llama.cpp; 34 archivos en Hugging Face |
| tencent/Hy4.1-flash (base) | 220B totales / ≈12B activos | No disponible | Tencent Hy License 1.0 | Transformers, vLLM, SGLang; Hugging Face y ModelScope |
| Otras cuantizaciones de Hy4.1-flash (NVFP4, INT4, MLX, EXL3, Sushi, Basalt, Strata del mismo autor) | 220B totales | No disponible | Tencent Hy License 1.0 | Formatos distintos de GGUF para otros motores |

No se dispone en la información proporcionada de modelos de terceros comparables de tamaño o tarea similares con datos verificables.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- Los niveles por debajo de 4,5 bits por peso (IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, IQ2_M) degradan notablemente la fidelidad: IQ2_M llega a KL 0,1084 en respuestas propias y Top-1 del 93,6 %, frente al 98,6 % de Q8_0.
- Riesgo de alucinación inherente a modelos de razonamiento; no se han publicado benchmarks de fiabilidad en la información disponible.
- Seis archivos (Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS, IQ2_M) fueron reemplazados el 25 y 26 de diciembre de 2026; las descargas antiguas deben repetirse, y Q3_K_M perdió 0,4 puntos de Top-1 held-out en la nueva versión.
- Licencia Tencent Hy License 1.0 con restricciones adicionales respecto a licencias permisivas; revisar LICENSE y NOTICE antes de uso comercial.
- Despliegue exigente en memoria: incluso el nivel más pequeño ocupa 91,9 GB y requiere gestionar el shard Engram de 35,64 GB en SSD, lo que añade latencia y complejidad.
- El máximo de contexto nativo no está documentado; los 75.000 tokens son una medición de pruebas, no una garantía de ventana soportada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- README en chino del modelo base: https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md
- Web oficial: https://hy.tencent.ai/research/hy4-flash
- GitHub del modelo base: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Otras cuantizaciones del autor: https://huggingface.co/Xylolabs/models?search=Hy4.1-flash
- Aviso de licencia (NOTICE): https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF/blob/main/NOTICE
- Métricas completas (BENCHMARKS.md): https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF/blob/main/BENCHMARKS.md
