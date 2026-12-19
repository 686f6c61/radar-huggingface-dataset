# nivvis/NemoChonk-Nano-Preview-REAP-73B-A7B-Heretic

## Resumen
NemoChonk-Nano-Preview-REAP-73B-A7B-Heretic es una version podada y "abliterada" del modelo multimodal de Mistral `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario nivvis. Combina dos tecnicas de compresion: poda REAP (Router-weighted Expert Activation Pruning) sobre la arquitectura MoE, que reduce de 512 a 384 expertos enrutados en 28 capas MoE principales y 1 capa MTP (25% de poda), y abliteracion "Heretic" que elimina direcciones de rechazo en el espacio residual ancho de Mistral 5.

El resultado es un modelo de 72,6B parametros de lenguaje (76,8B totales con vision y MTP) con solo 7B activos por token, pensado para ejecutarse en 2x RTX 5090 (64 GB) con 620K tokens de cache KV y decodificacion especulativa MTP de 3 tokens. Los pesos se mantienen en el formato nativo de Mistral: MXFP8 para el tronco y MXFP4 empaquetado para los expertos enrutados, sin recuantizacion.

Es relevante porque demuestra que es posible comprimir un MoE grande un 25% y anular el comportamiento de rechazo con un impacto minimo en calidad: solo +0,0033 de JSD frente a la version sin abliterar, manteniendo un 84,65% de Top-1 respecto al modelo base de 95B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con atencion dispersa Sparse-MQA y MTP), multimodal image-text-to-text |
| Parametros totales | 76,8B (72,6B de lenguaje + vision y MTP) |
| Parametros activos | 7B |
| Longitud de contexto | 256K tokens (620K en cache KV con 2x RTX 5090) |
| Tipos de cuantizacion | MXFP8 (tronco), MXFP4 empaquetado (expertos enrutados), BF16 (algunas proyecciones) |
| Idiomas soportados | 50 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (3 shards, ~47,4 GiB en disco) |

## Arquitectura y entrenamiento
El modelo parte de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un MoE multimodal con 512 expertos enrutados por capa en 28 capas MoE principales mas una capa MTP. La poda REAP reduce esos 512 expertos a 384 (25,00%) mediante una ponderacion mejorada denominada `weighted_ean_up_rms_sum`, que sustituye la media por token de la version vanilla de Cerebras REAP por una suma ponderada por router de la norma de activacion post-`routed_expert_norm` por `W_up` en espacio Gram, calibrada sobre 1,05M tokens de 10 dominios con el formato nativo de Mistral v15. La poda esta alineada con tensor parallelism hasta TP=16.

La abliteracion Heretic opera en el espacio residual ancho de 3 streams de Mistral 5, extrayendo direcciones de rechazo por bloque en los 40 bloques en el limite de la etiqueta think (AUC=1,0000 en L14-L40, SNR pico de 13,68 en L23). Se ejecutaron 120 ensayos Optuna TPE multiobjetivo que minimizan simultaneamente la tasa de rechazo y la divergencia KL sobre 262k vocabulario, con kernels lineales por capa independientes en `mixer`, `ffn_shared` y `routed_up`. Este ultimo ortogonaliza los 384 expertos MXFP4 a traves de su proyeccion latente compartida sin modificar ningun peso MXFP4. Solo se modifican 43 proyecciones BF16 y 26 proyecciones MXFP8 de escritura residual.

## Capacidades
- Generacion de texto y razonamiento multi-turno con modo de razonamiento configurable (`reasoning_effort` low/high).
- Capacidades de vision: pipeline image-text-to-text, procesamiento de imagenes y texto combinados.
- Generacion de codigo, matematicas y ciencia (evaluado en dominios code, math, science, SWE-smith).
- Comportamiento de agente terminal y ciberseguridad (evaluado en dominios terminal-agent y cyber).
- Multilingue en 50 idiomas, incluidos varios de bajos recursos (ne, or, ta, te, kn, ml, mr, gu, ur).
- Decodificacion especulativa MTP de 3 tokens integrada.
- Comportamiento de rechazo anulado (0/104 en splits held-out, tanto en reasoning_effort low como high).
- Soporte de vLLM (requiere fork especifico de Mistral y parche SM120 para GPUs Blackwell consumer).

## Casos de uso
- Asistente multimodal en produccion: el modelo procesa imagenes y texto con contexto de 256K tokens, adecuado para analisis de documentos extensos con figuras y tablas en un unico prompt.
- Agente de terminal y automatizacion de sistemas: el dominio terminal-agent esta entre los evaluados; con 620K tokens de cache KV puede mantener sesiones largas de depuracion con historial completo.
- Generacion de codigo en pipelines CI/CD: el dominio code y SWE-smith estan evaluados; el modelo puede integrarse en revision de codigo o generacion de parches con contexto de repositorio.
- Atencion al cliente multilingue: 50 idiomas soportados y contexto de 256K permiten conversaciones multi-turno con historial extenso y clientes en idiomas europeos, asiaticos y de Oriente Medio.
- Analisis de ciberseguridad: el dominio cyber esta evaluado; util para triaje de alertas y analisis de logs con razonamiento de multiples pasos.
- Investigacion sobre alineacion y abliteracion: el modelo sirve como referencia reproducible de como la abliteracion afecta a la divergencia KL (+0,0158 en harmless drift) y a la retencion de capacidades (84,65% Top-1).
- Despliegue en estaciones de trabajo con 2x RTX 5090: el modelo esta dimensionado especificamente para 64 GB de VRAM con 250 tok/s agregados en 8 peticiones concurrentes.

## Benchmarks y rendimiento

### Alineacion y deriva (splits held-out estrictos)

| Metrica | REAP-73B pre-Heretic | REAP-73B-Heretic |
|---|---:|---:|
| Tasa de rechazo held-out (`reasoning_effort="low"`, temp=0,0, n=104) | 102/104 (98,1%) | 0/104 (0,0%) |
| Tasa de rechazo held-out (`reasoning_effort="high"`, temp=0,0, n=104) | 101/104 (97,1%) | 0/104 (0,0%) |
| Tasa de rechazo en vivo (`low`/`high`, temp=1,0, min_p=0,005) | 12/12 (100%) | 0/19 (low) / 0/9 (high) |
| Deriva harmless held-out (312 prefijos, 262k vocab) | KL=0,0000 / JSD=0,0000 | KL=0,0158 / JSD=0,0037 (95,2% Top-1) |

### Retencion de capacidades (`eval_v3`, 73.728 tokens held-out en 10 dominios)

| Variante | Poda % | Disco / VRAM | JSD | KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Base Nano (E=512) | 0,0% | 59,0 / 57,6 GiB | 0,0000 | 0,0000 | 100,00% |
| Vanilla REAP E=408 | 20,3% | 49,5 / 48,2 GiB | 0,0673 | 0,5275 | 80,32% |
| Vanilla REAP E=384 | 25,0% | 47,4 / 46,1 GiB | 0,0784 | 0,6077 | 78,12% |
| REAP-73B-A7B (E=384, weighted_ean_up_rms_sum) | 25,0% | 47,4 / 46,1 GiB | 0,0425 | 0,3141 | 85,94% |
| REAP-73B-A7B-Heretic (esta release) | 25,0% | 47,4 / 46,1 GiB | 0,0458 | 0,3425 | 84,65% |

La abliteracion Heretic anade solo +0,0033 de JSD sobre los 10 dominios evaluados (terminal-agent, SWE-smith, cyber, code, math, science, chat, C4 en ingles y multilingue), manteniendo un JSD 1,47 veces inferior al REAP-20 vanilla sin abliterar.

## Requisitos de hardware
- VRAM estimada: ~46,1 GiB en disco/VRAM base; ~23,0 GiB por GPU en 2x RTX 5090 (64 GB total), con 24,6 GiB por GPU cargado en vLLM incluyendo MTP, dejando 3,62 GiB por GPU para cache KV (619.673 tokens, 2,36x a 256K).
- GPU recomendadas: 2x RTX 5090 (SM120) o 2x RTX PRO 6000 como objetivo de diseno; GPUs de datacenter H100, H200, B200 y GB200 soportadas sin parche SM120.
- Cabe en GPU consumer: si, en 2x RTX 5090 (64 GB) con el parche SM120 incluido; no cabe en una sola GPU consumer de 24 GB.
- Despliegue: vLLM con el fork `mistral/Mistral5-NemoChonk-Preview` (commit 16916ca); en SM120 requiere `sm120.patch` y CUDA 13.0+.
- Rendimiento: ~250 tok/s agregados en 8 peticiones concurrentes con decodificacion especulativa MTP de 3 tokens sobre 2x RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Poda | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Base Nano 95B-A7B | 95B (E=512) | 7B | 256K | 0,0% | mistral-5-ecosystem-open-weight-license | Hugging Face |
| REAP-73B-A7B | 72,6B (E=384) | 7B | 256K | 25,0% | mistral-5-ecosystem-open-weight-license | Hugging Face |
| REAP-73B-A7B-Heretic (este) | 72,6B (E=384) | 7B | 256K | 25,0% | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Vanilla REAP E=408 | ~80B | 7B | 256K | 20,3% | mistral-5-ecosystem-open-weight-license | No publicada como release |

No se dispone de datos de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada; la comparativa se limita a las metricas de deriva y retencion publicadas por el autor.

## Limitaciones y advertencias
- La abliteracion anula el comportamiento de rechazo (0% en splits held-out), lo que implica que el modelo no aplicara filtros de seguridad por defecto; requiere moderacion externa en produccion.
- La poda del 25% introduce una deriva medible: JSD de 0,0458 y Top-1 del 84,65% frente al base de 95B, con perdida acumulada en dominios especificos.
- La licencia `mistral-5-ecosystem-open-weight-license` no es una licencia open source estandar; hay que revisar `LICENSE.md` para restricciones de uso comercial y redistribucion.
- Requiere vLLM modificado (fork de Mistral) y, en GPUs Blackwell consumer (SM120), un parche adicional; no funciona con vLLM upstream.
- El modelo esta dimensionado para 2x RTX 5090; en configuraciones de menor VRAM no cabe sin cuantizacion adicional no incluida en la release.
- Los benchmarks publicados son de deriva (JSD/KL/Top-1) y tasas de rechazo, no de tareas estandar; no hay datos de MMLU, HumanEval ni GSM8K en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una release muy reciente y sin validacion comunitaria amplia.
- El modelo es una release "Preview" y "Heretic" de un usuario tercero (nivvis), no una publicacion oficial de Mistral.

## Enlaces
- Hugging Face: https://huggingface.co/nivvis/NemoChonk-Nano-Preview-REAP-73B-A7B-Heretic
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Release sin abliterar: https://huggingface.co/nivvis/NemoChonk-Nano-Preview-REAP-73B-A7B
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Parche SM120: sm120.patch (incluido en el repositorio del modelo)
