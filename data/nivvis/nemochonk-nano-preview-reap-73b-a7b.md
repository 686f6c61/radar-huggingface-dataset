# nivvis/NemoChonk-Nano-Preview-REAP-73B-A7B

## Resumen

NemoChonk-Nano-Preview-REAP-73B-A7B es una variante podada del modelo MoE multimodal `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario nivvis. El modelo original tiene 95B parametros totales con 7B activos; esta version reduce el numero de expertos enrutados un 25% (de 512 a 384 en las 28 capas MoE principales y la capa MTP), quedando en 72,6B parametros de lenguaje (76,8B totales incluyendo vision y MTP) con 7B activos. El objetivo es hacer caber el modelo en 2x RTX 5090 (64 GB) manteniendo vision y decodificacion especulativa MTP de 3 tokens.

La poda se realiza con la metodologia REAP (Router-weighted Expert Activation Pruning) mejorada con una ponderacion `weighted_ean_up_rms_sum` que sustituye la media por token de REAP vanilla por la suma total de energia router-ponderada en el espacio latente de `W_up`. Segun la model card, esto reduce la divergencia Jensen-Shannon 1,84x frente a REAP vanilla al 25% de poda. Los pesos conservan el formato nativo de Mistral (tronco MXFP8 y expertos enrutados MXFP4 empaquetados) sin recuantizacion, ocupando ~47,4 GiB en disco.

Es relevante porque demuestra que es posible comprimir un MoE de 512 expertos a 384 con perdida de calidad medida (JSD 0,0425 frente a 0,0784 de REAP vanilla) y desplegarlo en hardware consumer de gama alta con 619.673 tokens de cache KV en 2x RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con MTP |
| Parametros totales | 76,8B (72,6B de lenguaje + vision + MTP) |
| Parametros activos | 7B |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | MXFP8 (tronco) + MXFP4 (expertos enrutados empaquetados) |
| Idiomas soportados | 50 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or) |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors (3 shards, ~47,4 GiB en disco) |

## Arquitectura y entrenamiento

El modelo es una variante podada de un MoE multimodal de Mistral AI y la Nemotron Coalition. La arquitectura base emplea 28 capas MoE principales mas 1 capa MTP (multi-token prediction), cada una con 512 expertos enrutados originalmente. Esta version aplica REAP con ponderacion `weighted_ean_up_rms_sum`: para cada experto se calcula la suma total (no la media) de la activacion router-ponderada proyectada a traves de `routed_expert_norm` y el `W_up` latente (768 a 3072), normalizada por el RMS de la salida. El proceso de calibracion uso 1,05M de tokens (512 x 2048) en 10 dominios con el formato nativo de Mistral v15.

La poda elimina 128 de 512 expertos enrutados en todas las capas MoE (25,00%), manteniendo alineacion con tensor parallelism hasta TP=16. Los pesos se preservan bit a bit en el formato nativo de Mistral: tronco MXFP8 y expertos enrutados MXFP4 empaquetados, sin recuantizacion. El modelo conserva las capacidades multimodales (vision) y la decodificacion especulativa MTP de 3 tokens del modelo base. No se dispone de informacion sobre el dataset de entrenamiento original del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto multimodal (image-text-to-text): acepta imagenes y texto como entrada.
- Razonamiento con niveles de esfuerzo configurables: `reasoning_effort` con valores `low`, `high` y `max` (por defecto `high`).
- Decodificacion especulativa MTP de 3 tokens, con tasa de aceptacion de 2,1 a 2,3 segun la model card.
- Soporte de tool calling y function calling (parser `mistral` en vLLM, `--enable-auto-tool-choice`).
- Soporte de modo razonamiento con parser dedicado (`--reasoning-parser mistral`).
- Capacidades multilingues en 50 idiomas, incluyendo lenguas europeas, asiaticas, arabe, persa, hindi, tailandes, hebreo y varias indias.
- Contexto largo de 262.144 tokens con cache KV de 619.673 tokens en 2x RTX 5090.
- Compatible con vLLM (fork `Mistral5-NemoChonk-Preview` con parche SM120).

## Casos de uso

- Atencion al cliente multimodal: el modelo puede procesar imagenes adjuntas por el usuario (capturas, documentos, fotos de producto) junto con texto en conversaciones multi-turno, aprovechando los 262K tokens de contexto para mantener historial extenso.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, formularios o graficos escaneados combinando vision y generacion de texto, con soporte de tool calling para volcar resultados estructurados a sistemas externos.
- Asistente de codigo con razonamiento: el modo `reasoning_effort` permite ajustar la profundidad de razonamiento en tareas de programacion, y la decodificacion MTP acelera la generacion en pipelines de CI/CD o revision de codigo.
- Agentes autonomos multi-paso: el soporte de tool calling y razonamiento con parser dedicado facilita la construccion de agentes que planifican, invocan herramientas y verifican resultados en varios pasos.
- Despliegue en hardware consumer de gama alta: con 2x RTX 5090 (64 GB) se obtiene un modelo MoE de 7B activos con vision y contexto de 256K, adecuado para prototipado y despliegue local en entornos con presupuesto limitado.
- Procesamiento multilingue de contenido: cobertura de 50 idiomas permite clasificacion, traduccion o resumen de contenido en lenguas europeas, asiaticas y de Oriente Medio sin cambiar de modelo.
- Generacion aumentada por recuperacion (RAG) con contexto largo: los 619.673 tokens de cache KV permiten indexar grandes volumenes de documentos recuperados y mantener conversaciones largas con multiples fuentes.

## Benchmarks y rendimiento

La model card proporciona una evaluacion de calidad (`eval_v3`, 73.728 tokens retenidos, vocabulario completo de 262K) comparando la divergencia respecto al modelo base:

| Variante | Poda | Disco / VRAM | JSD | KL | Top-1 | term JSD | swe JSD | math JSD | code JSD | c4en JSD | mult JSD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Base Nano (E=512) | 0,0% | 59,0 / 57,6 GiB | 0,0000 | 0,0000 | 100,00% | 0,0000 | 0,0000 | 0,0000 | 0,0000 | 0,0000 | 0,0000 |
| Vanilla REAP E=408 | 20,3% | 49,5 / 48,2 GiB | 0,0673 | 0,5275 | 80,32% | 0,0051 | 0,0162 | 0,0038 | 0,0019 | 0,0417 | 0,0707 |
| Vanilla REAP E=384 | 25,0% | 47,4 / 46,1 GiB | 0,0784 | 0,6077 | 78,12% | 0,0065 | 0,0205 | 0,0049 | 0,0027 | 0,0525 | 0,0990 |
| REAP-77B-A7B (E=408, ponderada) | 20,3% | 49,5 / 48,2 GiB | 0,0352 | 0,2610 | 87,73% | 0,0018 | 0,0090 | 0,0012 | 0,0013 | 0,0144 | 0,0190 |
| Este release (E=384, ponderada) | 25,0% | 47,4 / 46,1 GiB | 0,0425 | 0,3141 | 85,94% | 0,0024 | 0,0080 | 0,0020 | 0,0022 | 0,0196 | 0,0287 |

Segun la model card, la ponderacion `weighted_ean_up_rms_sum` reduce el JSD 1,84x frente a REAP vanilla al 25% y 1,58x frente a REAP vanilla al 20%. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~46,1 GiB de pesos (23,0 GiB/GPU en 2x RTX 5090); cargado en vLLM con MTP ocupa 24,6 GiB/GPU, dejando 3,62 GiB/GPU de cache KV (619.673 tokens).
- GPU recomendadas: 2x RTX 5090 (64 GB) es el objetivo de diseno; tambien cabe en GPUs de 96 GB (por ejemplo, 2x 96 GB para la hermana de 283B, no para esta). No se especifican GPUs de datacenter en la informacion disponible.
- Cabe en consumer GPU: si, en 2x RTX 5090 (SM120). No cabe en una sola GPU consumer de 32 GB.
- Opciones de despliegue: vLLM con fork `Mistral5-NemoChonk-Preview` parcheado para SM120 y CUDA 13.0+; requiere `--load-format mistral`, `--config-format mistral`, `--tokenizer-mode mistral`, `--tensor-parallel-size 2`, `--no-enable-extensible-kv-cache` y `VLLM_SPARSE_INDEXER_MAX_LOGITS_MB=128`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 235-352 tok/s agregados con 4-9 peticiones concurrentes y aceptacion MTP de 2,1-2,3; prefill de 48K tokens verificado con needle.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Poda | JSD vs base | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (REAP-73B-A7B) | 76,8B totales / 7B activos | 262.144 | 25,0% | 0,0425 | Mistral 5 Ecosystem | Hugging Face (nivvis) |
| Base Nano (E=512) | 95B totales / 7B activos | 262.144 | 0% | 0,0000 | Mistral 5 Ecosystem | Hugging Face (mistralai) |
| REAP-77B-A7B (E=408) | ~80B totales / 7B activos | 262.144 | 20,3% | 0,0352 | Mistral 5 Ecosystem | Hugging Face (nivvis) |
| NemoChonk-Flash-Preview-REAP-283B-A24B-MXFP8 | 283B totales / 24B activos | no disponible | 34,4% | no disponible | Mistral 5 Ecosystem | Hugging Face (nivvis) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion; el modelo es una poda del base y la model card reporta divergencia respecto a el (JSD 0,0425), lo que implica degradacion medible de la distribucion de salida.
- Limitaciones de contexto o idioma: el contexto maximo es 262.144 tokens; en 2x RTX 5090 la cache KV disponible (619.673 tokens) limita la concurrencia efectiva a 2,36x el contexto de 256K. La cobertura de 50 idiomas no garantiza calidad uniforme en todos ellos.
- Restricciones de licencia: `mistral-5-ecosystem-open-weight-license` (other); es necesario revisar `LICENSE.md` para condiciones de uso comercial.
- Caveats para produccion: requiere un fork especifico de vLLM (`Mistral5-NemoChonk-Preview`) parcheado para SM120 y CUDA 13.0+; no funciona con vLLM estandar. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-18, por lo que no hay validacion comunitaria independiente. La poda elimina expertos que pueden ser criticos en dominios no cubiertos por la calibracion (1,05M tokens en 10 dominios). El modelo es una variante no oficial del base de Mistral AI.

## Enlaces

- Hugging Face: https://huggingface.co/nivvis/NemoChonk-Nano-Preview-REAP-73B-A7B
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Hermana REAP-77B-A7B: https://huggingface.co/nivvis/NemoChonk-Nano-Preview-REAP-77B-A7B
- Hermana Flash-283B-A24B-MXFP8: https://huggingface.co/nivvis/NemoChonk-Flash-Preview-REAP-283B-A24B-MXFP8
- Licencia: LICENSE.md (referenciado en la model card, no se proporciona URL directa)
