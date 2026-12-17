# patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-Thor

## Resumen

DeepSeek-V4.1-Flash-1017-U312-Thor es una compilación cuantizada y podada de expertos del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1017`, publicada por el usuario patrickbdevaney. El modelo conserva 312 de los 384 expertos enrutados por capa (6 activos, más 1 experto compartido) y cuantiza los expertos retenidos a una media de 1,767 bits por peso (mayoritariamente IQ1_M, con algunas capas en MXFP4, IQ2_XXS, IQ2_XS y Q3_K), mientras que la ruta densa se sirve mediante una superposición NVFP4. Está empaquetado en el formato `thor-v1` para ejecutarse en una única NVIDIA Jetson AGX Thor de 128 GB, con las tablas Engram leídas por token desde NVMe.

El objetivo es doble: reducir el peso en disco a 108,3 GiB (más 3,42 GiB de superposición) para que un modelo MoE de gran tamaño quepa en memoria unificada de un dispositivo de borde, y minimizar la pérdida de calidad frente al modelo sin podar. La versión v1.1 (2026-12-12) fija como superposición recomendada `overlay_nvfp4_gptq/` (redondeo GPTQ) y añade un ajuste de temperatura por defecto de 1,04 en el servidor CUDA; todos los números de evaluación S10 se midieron con la superposición RTN original.

Es relevante porque documenta con rigor un proceso de poda de expertos y cuantización extrema (por debajo de 2 bits por peso) con evaluaciones pre-registradas, incluidos los intentos fallidos, y porque publica recetas de portabilidad a otras plataformas (DGX Spark, RTX 50/40/30, H100/H200/B200, Apple Silicon, AMD Strix Halo/Radeon/Instinct, Intel Arc y CPU).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con expertos enrutados y experto compartido), con capas de decodificación especulativa DSpark/MTP y torre de visión ViT |
| Parametros totales | no disponible (repo de 123,7 GB; build de 116.322.645.220 bytes, 108,3 GiB) |
| Parametros activos | 6 expertos enrutados activos de 312 retenidos por capa, más 1 experto compartido (recuento total de parámetros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_M (12.359 slots), MXFP4 (77, bit-exacto del origen), IQ2_XXS (27), IQ2_XS (13), Q3_K (4); ruta densa en NVFP4 (GPTQ o RTN); visión y MTP en BF16 sin cambios |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors con layout `thor-v1` (`layer-NN.safetensors`, `mtp-0..2.safetensors`, `vision.safetensors`, `d2-tables.safetensors`), superposiciones `overlay_nvfp4/` y `overlay_nvfp4_gptq/`, manifiestos `thor.json` y `MANIFEST.json`; existe una variante GGUF separada |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1017` (commit `1bae0e1088993b9b82de08f59de5be5a34e42170`) y aplica poda de expertos enrutados: de 384 por capa se conservan 312, con 6 activos por token más 1 experto compartido. El conjunto de expertos retenidos queda fijado por la huella `3c866f2d…` en `keepset.json`, y el servidor informa el modelo como `U312@3c866f2d`. Los 12.480 slots de expertos retenidos suman 97.564.262.400 bytes (90,9 GiB) a una media de 1,767 bits por peso, con la asignación por capa detallada en `thor.json`. La ruta densa conserva los tensores FP8/BF16 del checkpoint base y se sirve desde una superposición NVFP4 de 40 ficheros (3,42 GiB por conjunto), en dos variantes: `overlay_nvfp4_gptq/` (recomendada) y `overlay_nvfp4/` (RTN).

No hay reentrenamiento de los pesos ni "healing": el modelo se distribuye sin curar y sin ganancias plegadas. Las capas de decodificación especulativa DSpark/MTP (`mtp-0..2.safetensors`) y la torre de visión con su aligner (`vision.safetensors`, BF16) se mantienen sin cambios respecto al base. Las tablas Engram se leen por token desde NVMe. En la evaluación A/B pre-registrada de 69 filas retenidas, la superposición GPTQ obtiene kl32 0,4730 frente a 0,4901 de la RTN (diferencia −0,0172, IC 95% [−0,0244, −0,0103]) a la misma velocidad (25,08 frente a 25,16 tok/s en decodificación a 8K). El servidor CUDA multiplica por defecto las temperaturas muestreadas por 1,04 (salida greedy sin cambios; KL top-32 en retención −0,015, IC 95% [−0,025, −0,006]), desactivable con `V41_TEMPQUANT=1`.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de gran escala, con 312 expertos retenidos por capa y 6 activos por token.
- Entrada de imagen: pipeline `image-text-to-text`; la torre ViT y el aligner del modelo base se mantienen en BF16.
- Decodificación especulativa mediante las 3 capas DSpark/MTP del modelo base, sin modificar.
- Memoria externa tipo Engram: tablas leídas por token desde NVMe.
- Soporte de cuantización mixta por capa con pools de expertos IQ1_M/IQ2 y superposición NVFP4 para la ruta densa.
- Capacidades de tool calling, agentes, multilingüismo o modo de razonamiento: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en dispositivo de borde: el layout `thor-v1` está diseñado para una única Jetson AGX Thor de 128 GB, con 108,3 GiB de pesos más 3,42 GiB de superposición, lo que permite ejecutar un MoE grande sin clúster GPU.
- Despliegue con memoria limitada y almacenamiento NVMe: las tablas Engram se leen por token desde NVMe, de modo que el modelo puede operar en un host cuyo presupuesto de memoria unificada no admite el checkpoint completo en RAM.
- Evaluación de técnicas de poda de expertos: el repositorio incluye `keepset.json`, `reap_keepset.json`, manifiestos con sha256 y un dataset de puntuaciones de evaluación, útil para reproducir experimentos de poda y comparar configuraciones.
- Aplicaciones multimodal texto-imagen: al conservar ViT y aligner en BF16, el modelo puede recibir imágenes junto con texto en el pipeline `image-text-to-text`.
- Generación de código en local: el modelo base está orientado a código; esta compilación es adecuada para entornos sin acceso a la nube, aunque con la advertencia de bucles en generaciones largas de código.
- Portabilidad a otras plataformas: las recetas en `PORTING/` (DGX Spark, RTX 50/40/30, H100/H200/B200, Apple Silicon, AMD Strix Halo/Radeon/Instinct, Intel Arc, CPU) permiten usar esta compilación como referencia para adaptar el layout a otros hosts.
- Investigación sobre cuantización sub-2-bit: los pools IQ1_M/IQ2 y las superposiciones NVFP4 documentadas sirven como caso de estudio reproducible de cuantización extrema en MoE.

## Benchmarks y rendimiento

La model card cita una evaluación S10 pre-registrada, pero los resultados numéricos de esa evaluación no están incluidos en la información proporcionada. Sí constan los siguientes datos medidos en Jetson AGX Thor:

| Medición | Resultado |
|---|---|
| Decodificación a 8K, superposición GPTQ | 25,08 tok/s |
| Decodificación a 8K, superposición RTN | 25,16 tok/s |
| KL32 en 69 filas retenidas, GPTQ vs RTN | 0,4730 vs 0,4901 (d −0,0172, IC 95% [−0,0244, −0,0103]) |
| KL top-32 en retención, ajuste de temperatura 1,04 | −0,015 (IC 95% [−0,025, −0,006]) |
| Throughput con batching de 4 peticiones | 1,63× (no enviado: falla la comprobación de precisión del cabezal muestreado) |
| Caché de 16 slots por capa para los 72 expertos podados (replay) | cierra 0,925 del hueco kl32 entre U312 y los 384 expertos (IC 95% 0,897–0,960) |

Intentos no enviados en v1.1: redondeo GPTQ para los expertos IQ1_M (kl32 +0,021, FAIL), entrenamiento de ganancias de normalización para frenar bucles en código (bucles Rust 27 → 2 de 150, pass@1 0,160 frente a 0,127, p 0,36; kl32 no mejorado, FAIL), detección de bucles y redibujado en el servidor (bucles 136 → 118 sobre 8 suites; se exigía reducir a la mitad, FAIL), intercambio de 3 expertos para proteger temas marcados (kl32 −0,0004, finanzas peor, FAIL) y redondeo aprendido GSQ (descartado por tiempo estimado de unas 471 h para 40 capas, sobre el límite de 96 h).

## Requisitos de hardware

- VRAM/memoria: 108,3 GiB de pesos del build más 3,42 GiB de la superposición NVFP4 cargada (solo se carga una de las dos). El objetivo declarado es una Jetson AGX Thor de 128 GB de memoria unificada.
- GPU recomendadas: NVIDIA Jetson AGX Thor (plataforma medida y soportada). Recetas investigadas pero no probadas para DGX Spark, RTX 50/40/30-series, configuraciones multi-GPU, H100/H200/B200, Apple Silicon, AMD Strix Halo/Radeon/Instinct, Intel Arc y CPU.
- GPU de consumo: no cabe en tarjetas de consumo convencionales por tamaño; las recetas para RTX 50/40/30-series están investigadas pero no testadas.
- Despliegue: servidor CUDA propio del repositorio (mono-stream; el batching de 4 peticiones no se envió por fallos de precisión), con variables como `V41_TEMPQUANT=1`. Existe una variante GGUF separada con entrada de imagen y un drafter DSpark opcional. No se documentan vLLM, llama.cpp, Ollama ni TGI para este layout.
- Latencia y throughput: decodificación a 8K de 25,08 tok/s (GPTQ) y 25,16 tok/s (RTN) en Jetson AGX Thor. La futura carga bajo demanda de los 72 expertos podados desde NVMe tiene un coste estimado de unos 31,6 MB de lecturas por token, todavía sin medir.

## Comparativa con modelos similares

| Modelo | Expertos enrutados | Cuantización | Tamaño en disco | Licencia | Estado |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-U312-Thor (este) | 312 de 384 por capa | IQ1_M/IQ2/MXFP4 + NVFP4 | 108,3 GiB + 3,42 GiB | MIT | Recomendado para Thor en v1.1 |
| DeepSeek-V4.1-Flash-1017-REAP192-Thor | 192 de 384 por capa | no disponible | no disponible | MIT | Reemplazado por U312-Thor; U312 queda más cerca del modelo sin podar en todas las medidas S10 y supera más suites de las 21 |
| DeepSeek-V4.1-Flash-1017-U312-GGUF | 312 de 384 por capa | GGUF | no disponible | MIT | Variante GGUF con entrada de imagen y drafter DSpark opcional |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base) | 384 de 384 por capa | FP8/BF16 | no disponible | MIT | Modelo sin podar de referencia |

## Limitaciones y advertencias

- Regresión medida: el modelo entra en bucles en generaciones largas de código (documentado como la única regresión medida frente al modelo sin podar).
- Cuantización extrema: los expertos retenidos están a 1,767 bits por peso de media, con posible pérdida de calidad frente al modelo base; los números S10 completos no están en la información disponible.
- El servidor es mono-stream: el batching de 4 peticiones no se envió porque falla la comprobación de precisión del cabezal muestreado (el mismo error existe a batch 1).
- El ajuste de temperatura por defecto (×1,04) altera las salidas muestreadas; para salida greedy no hay cambio.
- La carga bajo demanda de los 72 expertos podados desde NVMe no está implementada (prevista para v1.2) y su coste de velocidad solo está estimado.
- El modelo se distribuye sin "healing": no se ha plegado ninguna ganancia de recuperación.
- Licencia MIT heredada del modelo base; no se indican restricciones adicionales, pero conviene verificar los términos del modelo base.
- Idiomas soportados y longitud de contexto no disponibles en la información proporcionada.
- Las recetas de portabilidad a plataformas distintas de Jetson AGX Thor están investigadas pero no probadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-Thor
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Variante GGUF: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-GGUF
- Build anterior REAP192-Thor: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-Thor
- Repositorio de portabilidad y recetas: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/tree/main/PORTING
- Dataset de puntuaciones de evaluación: https://huggingface.co/datasets/patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-eval-scores
