# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF es una coleccion de cuantizaciones GGUF calibradas del modelo Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored, una variante "abliterated" y sin censura de Mistral 5 Nano Preview (familia NemoChonk), un modelo de mezcla de expertos (MoE) de 95.192 millones de parametros totales con 6,7B de parametros activos. El modelo original fue desarrollado por Mistral AI en pretraining conjunto con NVIDIA dentro de la Nemotron Coalition.

Su relevancia radica en la combinacion de una ventana de contexto de 1M tokens, entrada multimodal (texto e imagen) y un coste de inferencia bajo gracias a que solo activa 6,7B de parametros por token. Esta variante GGUF permite ejecutar el modelo en llama.cpp con cuantizaciones desde MXFP4 (4,49 bpw, 53,38 GB) hasta IQ1_S (1,81 bpw, 21,53 GB), con calibracion mediante imatrix y evaluacion de perplejidad y KL frente a la referencia nativa.

El modelo base original admite razonamiento ajustable (low, high, max) y esta orientado a desarrolladores y empresas que necesitan capacidades fronterizas en un footprint de GPU reducido (una H100 o H200 en FP8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion, SSM y proyecciones latentes (arquitectura `nemochonk` en llama.cpp) |
| Parametros totales | 95.192.439.439 (95,2B) |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4_MOE, Q3_K_XL, IQ3_XXS, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S; atencion, SSM, proyecciones latentes y embeddings en Q8_0 a Q5_K |
| Idiomas soportados | Aproximadamente 50 idiomas (segun model card del modelo base); no se detalla lista |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (llama.cpp); tokenizador n4-v6 (~262k vocabulario) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 95,2B parametros totales y 6,7B activos, con ventana de contexto de 1M tokens, tokenizador n4-v6 de ~262k entradas y modalidad de entrada texto e imagen con salida de texto. La model card menciona atencion, SSM y proyecciones latentes, lo que indica una arquitectura hibrida con componentes de estado espacial junto a capas de atencion. El modelo original se distribuye en precision MXFP4 (4,25 bits por peso en los expertos enrutados) y fue el primer modelo preentrenado conjuntamente por Mistral AI y NVIDIA en el marco de la Nemotron Coalition.

Esta version GGUF no es un modelo entrenado desde cero, sino una cuantizacion calibrada del checkpoint `b53157c9e7` del modelo base "Uncensored" (abliterated). Los expertos MoE enrutados se cuantizan desde el MXFP4 nativo hasta IQ1_S con calibracion imatrix, mientras que atencion, SSM, proyecciones latentes y embeddings se mantienen entre Q8_0 y Q5_K. La calibracion se evaluo con `llama-perplexity` sobre 160x512 tokens en WikiText-2, Mistral v15 chat y texto reservado. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo ajustable (low, high, max; por defecto high) en el modelo base.
- Entrada multimodal: texto e imagen como entrada, texto como salida.
- Generacion de codigo y resolucion de problemas matematicos (evaluado en GSM8K e IFEval).
- Ventana de contexto de 1M tokens, adecuada para documentos largos y sesiones agenticas extendidas.
- Soporte multilingue en aproximadamente 50 idiomas.
- Razonamiento multi-paso y flujos agenticos (segun uso previsto del modelo base).
- Variante "uncensored/abliterated": se han eliminado las capas de rechazo, lo que permite respuestas sin filtros de contenido.
- Compatible con `llama.cpp` mediante la arquitectura `nemochonk` (PR #35025 / #35028) y con tokenizacion `tekken` de Mistral v15.
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a su ventana de 1M tokens, manteniendo el coste bajo al activar solo 6,7B parametros por token.
- Generacion de codigo en produccion: adecuado para asistencia de programacion y pipelines de CI/CD, con la cuantizacion Q3_K_XL (45,53 GB) como equilibrio entre calidad y footprint.
- Analisis de documentos largos: resumen y extraccion de informacion sobre contratos, informes o bases de codigo que exceden contextos habituales, aprovechando el contexto de 1M tokens.
- Traduccion multilingue: cobertura de aproximadamente 50 idiomas para tareas de traduccion y localizacion en entornos empresariales.
- Flujos agenticos de multiples pasos: sesiones extendidas de agentes que requieren contexto persistente y razonamiento ajustable por peticion (low/high/max).
- Despliegue en hardware limitado: la cuantizacion IQ2_XS (32,44 GB) permite ejecutar un modelo de 95B en GPUs de gama alta de consumo o servidores con VRAM moderada, con una caida de top-1 agreement hasta 76,59%.
- Investigacion y fine-tuning local: el modelo base puede ejecutarse y ajustarse localmente en una sola GPU H100 o H200 en FP8.
- Aplicaciones de vision: clasificacion o descripcion de imagenes combinadas con texto, dado el soporte multimodal de entrada.

## Benchmarks y rendimiento

Evaluacion de capacidad frente al modelo base, en GGUF MXFP4_MOE con llama.cpp, decodificacion greedy (temperature=0), reasoning_effort="low", etiquetas think cerradas y max_length=8192:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 83,43% | 81,61% | -1,82 pp |
| GSM8K (5-shot) | Strict / Flex | 93,86% / 91,51% | 92,65% / 81,73% | -1,21 / -9,78 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,78% | 72,10% | -0,68 pp |
| HellaSwag (10-shot) | Acc (norm) | 83,92% | 83,78% | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 72,64% / 79,26% | 71,72% / 79,38% | -0,92 / +0,12 pp |

Evaluacion de cuantizaciones frente a la referencia nativa MXFP4 + BF16 (perplejidad y KL sobre WikiText-2, Mistral v15 chat y texto reservado):

| Cuantizacion | Tamano | bpw | Mean KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|
| MXFP4_MOE | 53,38 GB | 4,49 | 0,04279 | 91,78% | 7/7 |
| Q3_K_XL | 45,53 GB | 3,83 | 0,06522 | 89,81% | 7/7 |
| IQ3_XXS | 40,60 GB | 3,41 | 0,09622 | 87,75% | 7/7 |
| IQ2_XS | 32,44 GB | 2,73 | 0,35171 | 76,59% | 7/7 |
| IQ2_XXS | 28,21 GB | 2,37 | 0,53645 | 71,01% | 7/7 |
| IQ1_M | 24,74 GB | 2,08 | 0,83815 | 64,46% | 5/7 |
| IQ1_S | 21,53 GB | 1,81 | 1,13719 | 58,99% | 5/7 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 21,53 GB (IQ1_S) y 53,38 GB (MXFP4_MOE) solo para pesos; anadir overhead de contexto KV, que crece con la ventana de 1M tokens.
- GPU recomendadas: el modelo base requiere 1x H100 o 1x H200 en FP8; en GGUF, las cuantizaciones de mayor tamano encajan en GPUs de 80 GB (A100/H100), mientras que IQ2_XS (32,44 GB) e inferiores pueden ejecutarse en GPUs de 40-48 GB.
- Cabe en consumer GPU: IQ2_XS e inferiores son viables en GPUs de 48 GB (RTX A6000, RTX 6000 Ada); las cuantizaciones IQ1_M e IQ1_S (24,74 y 21,53 GB) pueden caber en GPUs de 24 GB con contexto reducido.
- Opciones de despliegue: llama.cpp (requiere soporte de la arquitectura `nemochonk`, PR #35025 / #35028); `llama-server` con `-fit off` y `--special` para tokenizacion `tekken` de Mistral v15. Comando de ejemplo: `llama-server -hf Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF:Q3_K_XL -ngl 99 -c 8192 -fit off --special`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia interna, la comparativa mas cercana es frente al propio modelo base sin abliterar (tabla de benchmarks), donde la variante Uncensored pierde entre 0,14 y 1,82 puntos en MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval.

## Limitaciones y advertencias

- La variante "abliterated/uncensored" elimina las capas de rechazo: puede generar contenido sensible o inapropiado sin filtros, lo que requiere moderacion externa en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la model card del modelo base advierte que no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo.
- Perdida de calidad medible frente al base: hasta -1,82 pp en MMLU y -9,78 pp en GSM8K Flex.
- Las cuantizaciones por debajo de 4,5 bpw muestran degradacion notable: IQ2_XS baja el top-1 a 76,59%, IQ1_M a 64,46% e IQ1_S a 58,99%, con answer check de 5/7 en las dos ultimas.
- Licencia `mistral-5-ecosystem-open-weight-license`: es una licencia "other" con condiciones especificas que deben revisarse antes de uso comercial.
- Requiere una version de llama.cpp con soporte de la arquitectura `nemochonk` (PR #35025 / #35028); no funciona en versiones anteriores.
- La lista completa de idiomas soportados no esta disponible; solo se indica aproximadamente 50 idiomas.
- El contexto de 1M tokens implica un consumo de memoria KV significativo que puede limitar el despliegue en GPUs de gama de consumo.
- Modelo en estado Preview: puede haber cambios en versiones posteriores.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF
- Modelo base: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Repositorio Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF/blob/main/LICENSE.md
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
