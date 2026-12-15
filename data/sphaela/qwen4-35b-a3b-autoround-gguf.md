# sphaela/Qwen4-35B-A3B-AutoRound-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Alibaba Qwen, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Incluye un codificador de vision, una tabla de embeddings n-gram PLE de 20.000 millones de parametros y una cabeza MTP (multi-token prediction) de 2.000 millones, con una ventana de contexto nativa de 1 millon de tokens.

Esta ficha cubre la version cuantizada en GGUF publicada por el usuario `sphaela`, generada con la herramienta Intel AutoRound (`alg_ext`, calibracion iterativa) y empaquetada para inferencia local en `llama.cpp`. El repositorio ofrece 11 esquemas de cuantizacion (desde `Q2_K_S` hasta `Q8_0`), proyectores de vision `mmproj` en varias precisiones y cabezas MTP opcionales como sidecars separados.

Su relevancia radica en que permite ejecutar un modelo MoE multimodal de 35B con contexto de 1M en GPUs de consumo (16-24 GB) mediante cuantizacion agresiva pero calibrada, con metricas de degradacion verificadas frente al modelo en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con codificador de vision, tabla PLE n-gram de 20B y cabeza MTP de 2B |
| Parametros totales | 55.518.065.792 (metadatos del Hub; 35B tronco + 20B PLE + 2B MTP segun model card) |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | 1M tokens nativa |
| Tipos de cuantizacion | GGUF: Q2_K_S, Q2_K_MIXED, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; PLE en IQ4_NL o Q8_0; mmproj en BF16, F16, F32, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards por cuantizacion: tronco + tabla PLE) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con 40 capas MoE segun la model card. Combina un tronco de 35B parametros con una tabla PLE (probablemente "Positional/Lexical Embedding" n-gram) de 20B que se carga de forma perezosa desde RAM/SSD mediante `--lazy-mode auto` en `llama.cpp`, y una cabeza MTP de 2B para decodificacion especulativa opcional. Incluye un codificador de vision que habilita la pipeline `image-text-to-text`.

El proceso de cuantizacion emplea AutoRound de Intel con calibracion iterativa `alg_ext`, que optimiza redondeo y recorte por tensor bloque a bloque en las 40 capas MoE, en lugar de depender solo de RTN o imatrix. Los pesos MTP se construyen desde la revision `Qwen/Qwen4-35B-A3B@c93e56b887` y se mantienen separados del tronco para no imponer coste de VRAM cuando no se usan. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Procesamiento multimodal imagen-texto mediante el codificador de vision y los proyectores `mmproj`.
- Razonamiento de multiples pasos y soporte de agentes (etiqueta `conversational` y contexto de 1M tokens).
- Decodificacion especulativa opcional mediante la cabeza MTP (sidecar `MTP/`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1M tokens) gracias a su ventana nativa, manteniendo el historial completo del cliente sin truncar.
- Analisis de documentos extensos con imagenes: al combinar vision y contexto de 1M tokens, permite procesar informes, facturas o articulos cientificos con figuras y tablas en una sola pasada.
- Asistente de codigo en local: la variante `Q4_K_S` (~19,3 GiB de tronco) cabe en GPUs de 24 GB, permitiendo autocompletado y revision de codigo en estaciones de trabajo sin depender de la nube.
- Despliegue en portatiles o equipos de 16 GB: `Q2_K_MIXED` (~12,7 GiB de tronco) permite ejecutar el modelo en GPUs consumer de 16 GB con perdida de calidad controlada (+4,24% ΔPPL frente a BF16).
- Prototipado de agentes con decodificacion especulativa: el sidecar MTP opcional acelera la generacion cuando hay VRAM libre, y puede combinarse con cualquier cuantizacion del tronco mediante `-md`.
- Investigacion en cuantizacion: el repositorio incluye 11 esquemas con metricas de KLD y acuerdo Top-1 frente a BF16, util como referencia para estudiar el impacto de la cuantizacion en modelos MoE multimodales.
- Servicio de inferencia con `llama.cpp` o frontends compatibles: los GGUF estandar permiten integrarse en servidores locales con streaming de la tabla PLE desde disco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card proporciona metricas de fidelidad de cuantizacion frente al tronco BF16 + PLE:

| Cuantizacion | Tamano tronco | ΔPPL | Mean KLD | Acuerdo Top-1 |
|---|---:|---:|---:|---:|
| Q8_0 | 37,66 GB | -0,48% | 0,0226 | 94,04% |
| Q6_K | 29,30 GB | -0,11% | 0,0271 | 93,24% |
| Q5_K_S / Q5_K_M | 24,79-25,50 GB | -0,04% a -0,11% | 0,0439-0,0448 | 91,53% |
| Q4_K_S | 20,71 GB | +0,07% | 0,0730 | no disponible |
| Q3_K_S | 16,02 GB | +2,31% | 0,1676 | no disponible |
| Q2_K_MIXED | 13,68 GB | +4,24% | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada (solo tronco, segun la model card): ~12,0 GiB para `Q2_K_S`, ~12,7 GiB para `Q2_K_MIXED`, ~14,9 GiB para `Q3_K_S`, ~19,3 GiB para `Q4_K_S`, ~23,1 GiB para `Q5_K_S`, ~27,3 GiB para `Q6_K` y ~35,1 GiB para `Q8_0`.
- La tabla PLE (~20B) se carga de forma perezosa desde RAM/SSD con `--lazy-mode auto`, por lo que no consume VRAM de forma fija.
- GPUs recomendadas por la model card: 16 GB para `Q2_K_MIXED`; 20-24 GB para `Q3_K_S`; 24 GB para `Q4_K_S`/`Q4_K_M`; 32 GB para `Q5_K_S`/`Q5_K_M`/`Q6_K`; 48 GB o mas (o 64 GB de memoria unificada) para `Q8_0`.
- Cabe en GPU consumer: si, en tarjetas de 16 GB (`Q2_K_MIXED`), 20-24 GB (`Q3_K_S`, `Q4_K_S`) y 32 GB (`Q5_K_S`).
- Opciones de despliegue: `llama.cpp` (y frontends basados en el, con soporte para `qwen4exp`), con sidecars `MTP/` opcionales y `mmproj` para vision.
- Latencia y throughput: no disponibles en la informacion proporcionada. El ahorro de VRAM al desactivar MTP es de 1,27-3,76 GB segun la model card.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de modelos comparables de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion `Q2_K_S` presenta perdida de calidad notable; la propia model card recomienda `Q2_K_MIXED` cuando la VRAM lo permite.
- Las cuantizaciones de 2 y 3 bits (`Q2_K_MIXED`, `Q3_K_S`) implican degradacion medible (+2,31% a +4,24% ΔPPL frente a BF16) que puede afectar tareas sensibles.
- El modelo base puede alucinar; no se proporcionan datos de mitigaciones especificas en la informacion disponible.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue sin consultar la model card del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base Qwen/Qwen4-35B-A3B.
- Requiere builds recientes de `llama.cpp` con soporte para `qwen4exp`; frontends antiguos pueden no cargar correctamente los shards PLE.
- Es necesario descargar ambos shards (`00001-of-00002` y `00002-of-00002`) en la misma carpeta; la ausencia del segundo impide la carga.
- El contexto de 1M tokens no implica que quepa en VRAM en GPUs pequeñas: requiere headroom adicional para la cache KV.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sphaela/Qwen4-35B-A3B-AutoRound-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Intel AutoRound: https://github.com/intel/auto-round
