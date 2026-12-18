# nivvis/NemoChonk-Nano-Preview-REAP-77B-A7B

## Resumen

NemoChonk-Nano-Preview-REAP-77B-A7B es una variante podada del modelo multimodal de Mistral AI y la Nemotron Coalition, mistralai/NemoChonk-Nano-95B-A7B-Preview. Se trata de un transformer de mezcla de expertos (MoE) con 76,9 mil millones de parametros en el modelo de lenguaje (81,2 mil millones totales incluyendo vision y MTP) y aproximadamente 7 mil millones de parametros activos por token. La version original tiene 512 expertos enrutados por capa; esta variante aplica poda REAP con una metodologia mejorada de ponderacion por energia total, reduciendo el numero de expertos a 408 (un 20,31% de poda) en las 28 capas MoE principales y en una capa MTP.

El modelo resuelve el problema de despliegue en hardware de gama alta para consumidores: reduce el peso en disco a unos 49,5 GiB (3 shards) y el uso de VRAM a unos 48,2 GiB, lo que permite ejecutarlo en 2x RTX 5090 (64 GB) o en una unica GPU de 64-96 GB. La cuantizacion nativa de Mistral (tronco en MXFP8 y expertos enrutados en MXFP4 empaquetado) se preserva bit a bit sin recuantizacion, manteniendo la fidelidad numerica respecto al modelo base. Su relevancia actual radica en que demuestra que la poda estructural de MoE con una funcion de puntuacion mejorada puede reducir drasticamente la divergencia respecto al original (JSD 0,0352 frente a 0,0673 de la poda REAP estandar) manteniendo la arquitectura de cuantizacion original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con capa MTP |
| Parametros totales | 76,9B en el modelo de lenguaje; 81,2B totales con vision y MTP |
| Parametros activos | ~7B |
| Longitud de contexto | 262.144 tokens (262k) |
| Tipos de cuantizacion | MXFP8 (tronco) + MXFP4 empaquetado (expertos enrutados); preservados bit a bit |
| Idiomas soportados | 50 idiomas, incluyendo en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | Safetensors (3 shards, ~49,5 GiB en disco); carga con formato mistral en vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 28 capas MoE principales mas una capa MTP (multi-token prediction). La version original dispone de 512 expertos enrutados por capa; esta variante aplica poda REAP (Router-weighted Expert Activation Pruning) reduciendo a 408 expertos, alineada para tensor parallelism hasta TP=8. La metodologia de poda reemplaza la media por token del REAP original de Cerebras (`sum / freq`) por `weighted_ean_up_rms_sum`, que calcula la suma ponderada por el router de la norma de activacion en espacio Gram tras la normalizacion de expertos enrutados (`routed_expert_norm`) y la proyeccion por `W_up` latente (768 → 3072). El uso de energia total en lugar de media por token evita que expertos atipicos de baja frecuencia desplacen a expertos de alta frecuencia en un MoE de 512 expertos. La calibracion se realizo sobre 1,05 millones de tokens (512 x 2048) en 10 dominios con el formato nativo de Mistral v15.

La cuantizacion nativa MXFP8/MXFP4 se conserva sin recuantizacion, de modo que los pesos mantienen la representacion original de Mistral. El modelo incluye capacidades multimodales (vision) y de prediccion multi-token (MTP), que se emplea para decodificacion especulativa en vLLM. No se dispone de informacion detallada sobre el dataset de preentrenamiento del modelo base, el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en 50 idiomas.
- Procesamiento multimodal image-text-to-text (entrada de imagenes junto con texto).
- Razonamiento configurable mediante `reasoning_effort` con niveles `low`, `high` y `max` (por defecto `high`).
- Soporte de tool calling y function calling mediante el parser `mistral` de vLLM (`--enable-auto-tool-choice`, `--tool-call-parser mistral`).
- Soporte de razonamiento multi-paso y agentes, con parser de razonamiento dedicado (`--reasoning-parser mistral`).
- Decodificacion especulativa mediante MTP con 3 tokens especulativos configurables.
- Contexto largo de hasta 262.144 tokens con prefix caching.
- Capacidades de codigo, matematicas y dominios tecnicos (evaluadas en los benchmarks de divergencia por dominio: `term`, `swe`, `math`, `code`, `c4en`, `mult`).

## Casos de uso

- Atencion al cliente automatizada multi-turno: el modelo gestiona conversaciones largas gracias a su ventana de 262.144 tokens y su soporte de 50 idiomas, con prefix caching en vLLM para reducir latencia en sesiones repetidas.
- Generacion de codigo en produccion: soporta tool calling y parser de razonamiento, integrable en pipelines de CI/CD para revision de codigo, generacion de tests y correccion de errores en repositorios grandes.
- Analisis de documentos e imagenes: al ser image-text-to-text, permite extraer informacion de capturas, diagramas o documentos escaneados combinados con texto en un mismo prompt.
- Agentes autonomos multi-paso: el soporte de function calling y reasoning effort configurable permite construir agentes que planifican, invocan herramientas y verifican resultados con distintos niveles de profundidad de razonamiento.
- Despliegue en estaciones de trabajo con 2x RTX 5090: con 48,2 GiB de VRAM y TP=2, es viable ejecutar el modelo en hardware consumer de gama alta para prototipado e investigacion local.
- Asistente de investigacion multilingue: cubre 50 idiomas, incluyendo hindi, arabe, tailandes, coreano y japones, adecuado para resumen y traduccion de literatura tecnica.
- Evaluacion de tecnicas de compresion: sirve como referencia para estudiar el impacto de la poda REAP en modelos MoE, con metricas de divergencia publicadas por dominio.

## Benchmarks y rendimiento

Evaluacion `eval_v3` sobre 73.728 tokens retenidos, con vocabulario completo de 262k frente al modelo base Nano:

| Variante | Poda % | Disco / VRAM | JSD ↓ | KL ↓ | Top-1 ↑ | term JSD | swe JSD | math JSD | code JSD | c4en JSD | mult JSD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Base Nano (E=512) | 0,0% | 59,0 / 57,6 GiB | 0,0000 | 0,0000 | 100,00% | 0,0000 | 0,0000 | 0,0000 | 0,0000 | 0,0000 | 0,0000 |
| REAP estandar E=408 | 20,3% | 49,5 / 48,2 GiB | 0,0673 | 0,5275 | 80,32% | 0,0051 | 0,0162 | 0,0038 | 0,0019 | 0,0417 | 0,0707 |
| Esta version (E=408, weighted_ean_up_rms_sum) | 20,3% | 49,5 / 48,2 GiB | 0,0352 | 0,2610 | 87,73% | 0,0018 | 0,0090 | 0,0012 | 0,0013 | 0,0144 | 0,0190 |
| REAP-73B-A7B (E=384, weighted_ean_up_rms_sum) | 25,0% | 47,4 / 46,1 GiB | 0,0425 | 0,3141 | 85,94% | 0,0024 | 0,0080 | 0,0020 | 0,0022 | 0,0196 | 0,0287 |

La metodologia `weighted_ean_up_rms_sum` reduce el JSD en 1,91x y la KL forward en 2,02x frente al REAP estandar de Cerebras con el mismo ratio de poda del 20,3%. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~48,2 GiB con la cuantizacion nativa MXFP8/MXFP4.
- GPU recomendadas: 2x RTX 5090 (64 GB, TP=2, 24,1 GiB por GPU) o 1 GPU de 64-96 GB. Requiere fork de vLLM parcheado para SM120 (`Mistral5-NemoChonk-Preview`) y CUDA 13.0+.
- Cabe en GPU consumer: si, en 2x RTX 5090. Para mayor concurrencia de KV en 2x RTX 5090 existe la variante REAP-73B-A7B con 47,4 GiB.
- Opciones de despliegue: vLLM con `--tensor-parallel-size 2`, `--max-model-len 262144`, `--max-num-seqs 12`, `--max-num-batched-tokens 4096`, `--enable-prefix-caching`, `--gpu-memory-utilization 0.94`. Para 32 GB por GPU se recomienda `--no-enable-extensible-kv-cache`, `VLLM_SPARSE_INDEXER_MAX_LOGITS_MB=128` y `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`. Opcionalmente `--language-model-only` si no se necesita vision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Disco / VRAM | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-Preview-REAP-77B-A7B (este) | 81,2B (76,9B LM) | ~7B | 262k | 49,5 / 48,2 GiB | mistral-5-ecosystem-open-weight-license | Hugging Face (nivvis) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | ~95B | ~7B | 262k | 59,0 / 57,6 GiB | mistral-5-ecosystem-open-weight-license | Hugging Face (Mistral AI) |
| nivvis/NemoChonk-Nano-Preview-REAP-73B-A7B | ~73B | ~7B | 262k | 47,4 / 46,1 GiB | mistral-5-ecosystem-open-weight-license | Hugging Face (nivvis) |
| nivvis/NemoChonk-Flash-Preview-REAP-283B-A24B-MXFP8 | ~283B | ~24B | no disponible | 158,5 GiB | mistral-5-ecosystem-open-weight-license | Hugging Face (nivvis) |

## Limitaciones y advertencias

- La poda del 20,31% introduce divergencia respecto al modelo base: JSD 0,0352 y Top-1 de 87,73% frente al 100% del original, con mayor degradacion en dominios multilingues (`mult` JSD 0,0190) y de ingles general (`c4en` JSD 0,0144).
- Requiere un fork especifico de vLLM parcheado para SM120 y CUDA 13.0+, lo que limita el despliegue a entornos compatibles.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validacion comunitaria del rendimiento en produccion.
- La licencia `mistral-5-ecosystem-open-weight-license` impone restricciones de uso comercial que deben revisarse en LICENSE.md antes de desplegar en productos.
- Riesgo de alucinacion inherente a modelos de lenguaje de gran escala; no se han publicado evaluaciones de fidelidad factual.
- El modelo base esta marcado como Preview, por lo que su comportamiento puede cambiar en versiones futuras.
- La informacion sobre sesgos conocidos y datos de entrenamiento no esta disponible en la documentacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nivvis/NemoChonk-Nano-Preview-REAP-77B-A7B
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante hermana REAP-73B-A7B: https://huggingface.co/nivvis/NemoChonk-Nano-Preview-REAP-73B-A7B
- Variante hermana Flash REAP-283B-A24B-MXFP8: https://huggingface.co/nivvis/NemoChonk-Flash-Preview-REAP-283B-A24B-MXFP8
- Licencia: LICENSE.md en el repositorio de Hugging Face
