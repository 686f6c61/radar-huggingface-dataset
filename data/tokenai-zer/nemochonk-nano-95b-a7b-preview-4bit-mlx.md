# TokenAI-zer/NemoChonk-Nano-95B-A7B-Preview-4bit-MLX

## Resumen

NemoChonk-Nano-95B-A7B-Preview-4bit-MLX es una cuantizacion no oficial en formato MLX de 4 bits del modelo NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview) de Mistral AI, publicada por el usuario independiente TokenAI-zer para ejecucion en Apple Silicon. Se trata de un modelo de lenguaje de arquitectura MoE (Mixture of Experts) con 95.192B parametros logicos en el tronco y unos 6.7B activos por token, disenado para generacion de texto y razonamiento. Esta variante conserva los pesos MXFP4 originales de los expertos enrutados tal como los publico Mistral y cuantiza a 8 bits el resto de capas lineales, con un promedio efectivo de 4.474 bits por peso.

La relevancia de esta ficha radica en que permite ejecutar un modelo de casi 100.000 millones de parametros en hardware de consumo Apple (un M5 Max de 128 GB lo carga con 53.5 GB de pico de memoria), algo inviable con los pesos BF16 originales. La contrapartida es que solo es compatible con una version no fusionada de mlx-lm (PR #2203) que anade la arquitectura `nemochonk`, por lo que no funciona hoy en LM Studio, Ollama, llama.cpp ni en mlx-lm estable.

El modelo es exclusivamente de texto: el codificador visual se ha omitido porque la implementacion MLX no soporta imagenes. Los pesos del modulo MTP de 3 tokens estan incluidos, pero ningun runtime MLX los aprovecha todavia, de modo que no hay aceleracion de decodificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `nemochonk` (Mistral 5 Nano Preview): 72 subcapas en 40 bloques (32 de atencion lineal GDP con 3 pasos Householder, 8 de atencion dispersa DSA con indexador Lightning), 28 capas MoE latentes con 512 expertos enrutados (top-10) mas un experto compartido, residual ancho de 3 flujos, hidden size 3072 |
| Parametros totales | 98.493B (95.192B en el modelo de lenguaje + 3.300B en el modulo MTP) |
| Parametros activos | ~6.7B por token (segun la model card) |
| Longitud de contexto | 1.048.576 tokens en configuracion; el contexto usable depende de la memoria disponible |
| Tipos de cuantizacion | Esta variante: expertos enrutados MXFP4 grupo 32 (originales), resto de capas lineales y embeddings Affine 8-bit grupo 64, router y proyecciones pequenas en BF16/FP32. Existen variantes 2bit y 3bit del mismo autor |
| Idiomas soportados | 48 idiomas, entre ellos en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other` en el repo) |
| Formato de pesos | safetensors para MLX (11 shards, 51.30 GiB / 55.08 GB); no es GGUF ni PyTorch |

## Arquitectura y entrenamiento

La arquitectura `nemochonk` combina dos mecanismos de atencion: 32 subcapas de atencion lineal GDP (con 3 pasos Householder) y 8 subcapas de atencion dispersa DSA con un indexador Lightning, distribuidas en 40 bloques con un residual ancho de 3 flujos y un tamano oculto de 3072. El componente MoE consta de 28 capas latentes con 512 expertos enrutados, top-10 activos por token, mas un experto compartido. Se incluye un modulo MTP (Multi-Token Prediction) de 1 capa y profundidad 3, almacenado bajo el prefijo `mtp.*`, aunque mlx-lm no lo utiliza.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card de esta cuantizacion solo documenta el proceso de cuantizacion: los expertos enrutados se copian bit a bit desde la revision `9cd610c` de mistralai/NemoChonk-Nano-95B-A7B-Preview (MXFP4 en expertos, BF16 en el resto), y el resto de capas lineales y embeddings se cuantizan a Affine 8-bit con grupo 64. El router (`gate`), las proyecciones `decay_proj` y `beta_proj` del bloque GDP, el `wk` y `weights_proj` del indexador se mantienen en BF16, y los parametros de decaimiento, sesgos del router y pesos del residual ancho en FP32.

## Capacidades

- Generacion de texto y razonamiento (la etiqueta `reasoning` aparece en los tags del repo).
- Conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Capacidad multilingue amplia: 48 idiomas listados, incluyendo espanol, ingles, frances, aleman, portugues, italiano, japones, coreano, ruso, chino, arabe, hindi, bengali, tailandes, hebreo y varios idiomas indios.
- Contexto muy largo: hasta 1.048.576 tokens en configuracion; en la prueba needle-in-a-haystack de la model card se encontro la aguja a 12.048 tokens en las tres variantes (2bit, 3bit y 4bit).
- No dispone de vision: el codificador visual se ha omitido porque la implementacion MLX no soporta imagenes.
- No hay datos en la informacion proporcionada sobre soporte de tool calling, function calling, agentes o modos de pensamiento explicitos.

## Casos de uso

- Inferencia local en Apple Silicon de un modelo de ~100B: con 53.5 GB de pico de memoria en un M5 Max de 128 GB, este modelo permite ejecutar un LLM de gran escala en un portatil o estacion de trabajo Mac sin GPU dedicada, algo imposible con los pesos BF16 originales.
- Analisis de documentos largos: el contexto configurado de 1.048.576 tokens y el exito en la prueba needle a 12.048 tokens lo hacen adecuado para resumir, consultar o extraer informacion de contratos, informes o bases de codigo extensas, siempre que la memoria disponible permita cargar el contexto.
- Generacion de codigo asistida: la model card menciona una prueba de velocidad con un prompt de programacion en Python; el modelo puede usarse como asistente de codigo en entornos locales con MLX, aunque sin datos de benchmarks publicados de HumanEval o similares.
- Traduccion y atencion multilingue: con 48 idiomas soportados, es util para traduccion entre pares de idiomas menos habituales (por ejemplo, neerlandes-hindi o polaco-tailandes) en aplicaciones locales.
- Prototipado de investigacion en arquitecturas hibridas: al exponer una arquitectura con atencion lineal GDP, atencion dispersa DSA y MoE de 512 expertos, sirve para estudiar el comportamiento de estos mecanismos en condiciones cuantizadas.
- Evaluacion comparativa de cuantizaciones: el mismo autor publica variantes 2bit, 3bit y 4bit con el mismo prompt de prueba, lo que permite comparar calidad y memoria entre niveles de cuantizacion en un mismo hardware.
- Razonamiento conversacional offline: para entornos con requisitos de privacidad donde no se puede enviar texto a la nube, el modelo corre integramente en local en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que estas variantes cuantizadas no tienen resultados de benchmarks posteriores a la cuantizacion. Los unicos datos de rendimiento son de velocidad de decodificacion y memoria:

| Variante | Directorio del modelo | Bits/weight efectivos | Memoria pico | Velocidad de decodificacion (media de 3 ejecuciones) | Needle a 12.048 tokens |
|---|---|---|---|---|---|
| 2bit | 37.73 GiB (40.52 GB) | 3.288 | 39.4 GB | 73.9 tok/s (rango 73-75) | si |
| 3bit | 43.17 GiB (46.36 GB) | 3.762 | 45.0 GB | 76.3 tok/s (rango 76-76) | si |
| 4bit (esta) | 51.33 GiB (55.11 GB) | 4.474 | 53.5 GB | 73.1 tok/s (rango 73-73) | si |

Medido el 2026-12-17 en un Apple M5 Max (CPU de 18 nucleos, GPU de 40 nucleos, 128 GB de memoria unificada), macOS 27.2.1, con mlx-lm del PR #2203 (commit `2c56535`) y MLX 0.32.5. Las tres variantes decodifican a velocidad similar porque solo unos 6.7B parametros estan activos por token; la diferencia esta en la memoria.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 53.5 GB de pico medidos para la variante 4bit en la prueba de velocidad; el directorio del modelo ocupa 51.33 GiB (55.11 GB). Las variantes 2bit y 3bit requieren 39.4 GB y 45.0 GB de pico respectivamente.
- Hardware probado: Apple M5 Max con 128 GB de memoria unificada. No hay datos de otros chips Apple en la informacion disponible.
- Solo Apple Silicon: el formato es MLX safetensors y la model card indica explicitamente que requiere Apple Silicon y mlx-lm del PR #2203.
- Opciones de despliegue: unicamente mlx-lm desde el PR #2203 (probado con el commit `2c56535` y MLX 0.32.5), instalable con `pip install "git+https://github.com/dsif2012/mlx-lm@2c56535e8779e7258127d7ea384af87b9e3cdc21"`. La model card advierte que mlx-lm estable, oMLX, LM Studio, llama.cpp y Ollama no pueden cargarlo hoy.
- Latencia y throughput: 73.1 tok/s de media en decodificacion para la variante 4bit en el M5 Max de 128 GB (tres ejecuciones con el mismo prompt de codigo).
- No cabe en GPUs consumer NVIDIA ni en Macs con menos de 64 GB de memoria unificada segun los picos medidos (53.5 GB solo para pesos y estado de inferencia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-4bit-MLX (este) | 98.493B totales, ~6.7B activos | 1.048.576 tokens en config | MLX safetensors, solo mlx-lm PR #2203 | mistral-5-ecosystem-open-weight-license | Repo HF de TokenAI-zer, 0 descargas, 0 likes |
| NemoChonk-Nano-95B-A7B-Preview-2bit-MLX | 98.493B totales, ~6.7B activos | 1.048.576 tokens en config | MLX safetensors, solo mlx-lm PR #2203 | mistral-5-ecosystem-open-weight-license | Repo HF de TokenAI-zer; 39.4 GB de pico, 73.9 tok/s |
| NemoChonk-Nano-95B-A7B-Preview-3bit-MLX | 98.493B totales, ~6.7B activos | 1.048.576 tokens en config | MLX safetensors, solo mlx-lm PR #2203 | mistral-5-ecosystem-open-weight-license | Repo HF de TokenAI-zer; 45.0 GB de pico, 76.3 tok/s |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95.192B en el tronco (BF16/MXFP4) | 1.048.576 tokens en config | Pesos originales de Mistral (MXFP4 en expertos, BF16 en el resto) | mistral-5-ecosystem-open-weight-license | Repo HF de Mistral AI, revision `9cd610c` |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de calidad con otros modelos de la misma categoria; la comparativa se limita a tamano, memoria, velocidad y disponibilidad.

## Limitaciones y advertencias

- Compatibilidad muy restringida: solo carga con mlx-lm del PR #2203, que no esta fusionado. La model card advierte que si la version fusionada cambia el diseno de los pesos, estos archivos pueden necesitar reconstruirse.
- Sin vision: el codificador visual se ha omitido; el modelo es solo de texto.
- Sin aceleracion MTP: los pesos del modulo MTP de 3 tokens estan incluidos, pero ningun runtime MLX los usa, por lo que la decodificacion no se acelera.
- Cuantizacion con perdida: no hay resultados de benchmarks posteriores a la cuantizacion, por lo que la degradacion de calidad respecto al modelo base es desconocida.
- Licencia: mistral-5-ecosystem-open-weight-license, etiquetada como `other`; hay que revisar el archivo LICENSE.md del repo antes de cualquier uso comercial. El autor declara no estar afiliado a Mistral AI ni a NVIDIA.
- Contexto usable limitado por memoria: aunque la configuracion admite 1.048.576 tokens, la model card indica que el contexto real depende de la memoria disponible; la prueba needle solo se verifico a 12.048 tokens.
- Riesgo de alucinacion y sesgos: no hay informacion proporcionada sobre evaluaciones de sesgo o tasas de alucinacion de este modelo.
- Repo con 0 descargas y 0 likes: es una publicacion reciente (creada el 2026-12-17) sin validacion de la comunidad.
- El recuento de parametros de la plataforma no esta verificado; las cifras de esta ficha provienen de la model card y de los headers de safetensors.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TokenAI-zer/NemoChonk-Nano-95B-A7B-Preview-4bit-MLX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante 2bit: https://huggingface.co/TokenAI-zer/NemoChonk-Nano-95B-A7B-Preview-2bit-MLX
- Variante 3bit: https://huggingface.co/TokenAI-zer/NemoChonk-Nano-95B-A7B-Preview-3bit-MLX
- Licencia: https://huggingface.co/TokenAI-zer/NemoChonk-Nano-95B-A7B-Preview-4bit-MLX/blob/main/LICENSE.md
- PR de mlx-lm con la arquitectura `nemochonk`: https://github.com/ml-explore/mlx-lm/pull/2203
- Build del PR usado en las pruebas: https://github.com/dsif2012/mlx-lm
