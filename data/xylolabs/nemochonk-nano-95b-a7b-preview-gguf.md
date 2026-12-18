# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GGUF es un repositorio de cuantizaciones GGUF calibradas del modelo Mistral 5 Nano Preview (NemoChonk 95B), publicado por Xylolabs. El modelo base lo desarrolla Mistral AI en colaboración con NVIDIA a través de la Nemotron Coalition y es un modelo de mezcla de expertos (MoE) con 95.192 millones de parámetros totales y 6,7B activos, pensado para servir en una única GPU.

El modelo base destaca por combinar un contexto de 1 millón de tokens, entrada multimodal (texto e imagen) y un esfuerzo de razonamiento configurable (low, high, max) en un paquete MoE de precisión MXFP4. Este repositorio ofrece variantes cuantizadas desde `Q8_0` (101,30 GB) hasta `IQ1_S` (21,53 GB), con calibración imatrix y métricas de perplejidad medidas frente a la referencia nativa MXFP4 + BF16.

Es relevante ahora porque permite ejecutar un modelo de clase frontera de 95B en GPUs de consumo o estaciones de trabajo con VRAM limitada mediante cuantizaciones agresivas, aunque las variantes por debajo de 4,5 bpw degradan notablemente la precisión (Top-1 del 58,81% en `IQ1_S` frente al 98,07% en `Q8_0`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida con componentes SSM y atención (arquitectura `nemochonk` en llama.cpp) |
| Parámetros totales | 95.192.439.439 (95,2B) |
| Parámetros activos | 6,7B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantización | Q8_0, MXFP4_MOE, Q3_K_XL, IQ3_XXS, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | Aproximadamente 50 idiomas (según model card del modelo base) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (shards múltiples en Q8_0, MXFP4_MOE y Q3_K_XL; archivo único en IQ3_XXS e inferiores) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 95,2B parámetros totales y 6,7B activos por token, lo que reduce el coste de inferencia a alta volumetría. La arquitectura `nemochonk` combina proyecciones de atención, componentes SSM (state space model) y proyecciones latentes, según se desprende de la descripción de las cuantizaciones del repositorio. El modelo fue preentrenado conjuntamente por Mistral AI y NVIDIA a través de la Nemotron Coalition, y utiliza el tokenizador `n4-v6` (tekken en versiones Mistral v15) con un vocabulario de aproximadamente 262.000 tokens.

El repositorio de Xylolabs aplica cuantizaciones calibradas con imatrix: los expertos MoE enrutados se almacenan en `Q8_0` o en `MXFP4_MOE` nativo, mientras que atención, SSM, proyecciones latentes y embeddings se mantienen entre `Q8_0` y `Q5_K`. Las métricas de perplejidad se midieron con `llama-perplexity` sobre `160×512` tokens de WikiText-2, chat Mistral v15 y texto retenido, comparando contra la referencia nativa MXFP4 + BF16. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento con esfuerzo configurable (low, high, max; por defecto high).
- Entrada multimodal: texto e imagen como entrada, texto como salida.
- Generación de código, resumen y traducción en aproximadamente 50 idiomas.
- Ventana de contexto de 1M tokens para documentos largos y sesiones agénticas extendidas.
- Flujos agénticos y razonamiento multi-paso (la model card recomienda descomponer tareas y definir herramientas explícitamente).
- Compatibilidad con `llama.cpp` y `llama-server` mediante la arquitectura `nemochonk`.
- Tokenización tekken con `--special` en `llama-server`.
- No se menciona soporte explícito de tool calling ni function calling en la información disponible.

## Casos de uso

- Atención al cliente y copilotos conversacionales: el modelo gestiona conversaciones multi-turno con contexto de hasta 1M tokens, útil para historiales largos o bases de conocimiento extensas, con solo 6,7B parámetros activos que mantienen bajo el coste por petición.
- Generación de código en producción: con esfuerzo de razonamiento configurable por petición, se puede usar `low` para autocompletado sensible a latencia y `max` para revisión de código o tareas complejas.
- Análisis de documentos largos: la ventana de 1M tokens permite procesar informes, contratos o expedientes completos sin troceado agresivo, reduciendo pérdida de contexto.
- Traducción multilingüe: soporte de aproximadamente 50 idiomas para pipelines de localización y traducción automática en entornos empresariales.
- Flujos agénticos multi-paso: la model card indica que el modelo está diseñado para sesiones agénticas extendidas; se recomienda descomponer la tarea en pasos explícitos y definir las herramientas disponibles.
- Despliegue en una sola GPU: con 6,7B parámetros activos y cuantizaciones desde 21,53 GB (`IQ1_S`) hasta 101,30 GB (`Q8_0`), es viable en estaciones de trabajo con una H100/H200 o, en cuantizaciones bajas, en GPUs de consumo con suficiente VRAM.
- Investigación y ajuste fino local: el modelo base está orientado también a investigadores que necesitan ejecutar y ajustar un modelo de clase frontera en local.

## Benchmarks y rendimiento

Métricas de cuantización medidas con `llama-perplexity` (`160×512` tokens, WikiText-2, chat Mistral v15 y texto retenido) frente a la referencia nativa MXFP4 + BF16:

| Cuantización | Tamaño | bpw | KL media | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 101,30 GB | 8,51 | 0,00238 | 98,07% | 7/7 |
| MXFP4_MOE | 53,38 GB | 4,49 | 0,04256 | 91,84% | 7/7 |
| Q3_K_XL | 45,53 GB | 3,83 | 0,06549 | 90,09% | 7/7 |
| IQ3_XXS | 40,60 GB | 3,41 | 0,09464 | 87,91% | 7/7 |
| IQ2_XS | 32,44 GB | 2,73 | 0,34821 | 76,97% | 7/7 |
| IQ2_XXS | 28,21 GB | 2,37 | 0,52928 | 71,63% | 7/7 |
| IQ1_M | 24,74 GB | 2,08 | 0,85371 | 64,39% | 6/7 |
| IQ1_S | 21,53 GB | 1,81 | 1,15735 | 58,81% | 6/7 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) del modelo base; la model card menciona el índice Artificial Analysis Intelligence Index v5.0.2 y una comparativa con Inkling 2 Sm, pero los valores no aparecen en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada según cuantización: desde 21,53 GB (`IQ1_S`) hasta 101,30 GB (`Q8_0`); `MXFP4_MOE` ocupa 53,38 GB y `Q3_K_XL` 45,53 GB.
- GPU recomendadas: el modelo base está pensado para 1x H100 o 1x H200 en FP8; las cuantizaciones `Q3_K_XL` e inferiores pueden caber en GPUs de consumo con 24-48 GB de VRAM (por ejemplo, RTX 4090 o estaciones de trabajo con más memoria), aunque la model card no lo confirma explícitamente.
- Despliegue: `llama.cpp` con soporte de arquitectura `nemochonk` (PR #35025 / #35028). Ejemplo de la model card: `llama-server -hf Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GGUF:Q3_K_XL -ngl 99 -c 8192 -fit off --special`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral 5 Nano Preview (base) | 95,2B totales / 6,7B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face (mistralai) |
| NemoChonk-Nano-95B-A7B-Preview-GGUF | 95,2B totales / 6,7B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face (Xylolabs) |
| Inkling 2 Sm | no disponible | no disponible | no disponible | mencionado en la model card, sin datos |

No se dispone de información suficiente para comparar con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bpw degradan notablemente la precisión: `IQ1_S` cae al 58,81% de Top-1 y 1,15735 de KL media, frente al 98,07% y 0,00238 de `Q8_0`.
- La model card advierte de que el modelo no está diseñado para diagnóstico médico, asesoramiento legal ni otras decisiones de alto riesgo sin revisión humana.
- Riesgo de alucinación: no se aportan datos específicos, pero es un riesgo inherente a modelos generativos de este tipo.
- Licencia `mistral-5-ecosystem-open-weight-license`: es una licencia "other" con condiciones específicas que deben revisarse antes de uso comercial.
- Requiere `llama.cpp` con soporte de arquitectura `nemochonk` (PRs #35025 y #35028); sin esa versión no se puede cargar el modelo.
- Para `llama-server` con tokenización tekken de Mistral v15 hay que pasar `-fit off` y `--special`.
- No se especifican sesgos conocidos ni limitaciones idiomáticas concretas más allá del soporte de aproximadamente 50 idiomas.
- El repositorio tiene 58 descargas y 1 like en el momento de la consulta; es una publicación reciente (creada el 18 de diciembre de 2026).

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil de Mistral AI en Hugging Face: https://huggingface.co/mistralai
