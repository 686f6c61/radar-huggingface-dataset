# sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-384-Q8_0-MXFP4-MTP-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-REAP-384-Q8_0-MXFP4-MTP-GGUF es una cuantizacion GGUF derivada del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario sh0wie. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 95B parametros totales y aproximadamente 7B parametros activos por token, podado mediante la tecnica REAP hasta retener 384 de los 512 expertos MXFP4 nativos por capa en las 28 capas MoE del tronco, mas la capa MTP embebida blk.40. El tronco denso se cuantiza en Q8_0 y los expertos conservados mantienen su formato MXFP4 original sin recuantizacion.

El modelo resulta relevante para despliegues en Apple Silicon y equipos con 48-64 GB de RAM unificada, ya que el archivo GGUF ocupa 39,80 GiB, un 22,6% menos que la version Q8_0 sin podar y un 33,4% menos que el BF16 original. Incluye soporte de decodificacion especulativa mediante MTP (Multi-Token Prediction) y se ejecuta con builds de llama.cpp que habiliten NemoChonk.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con capa MTP embebida (blk.40) |
| Parametros totales | 95B (segun nombre del modelo base) |
| Parametros activos | ~7B (A7B, segun nombre del modelo base) |
| Longitud de contexto | no disponible en la model card (el ejemplo de llama-server usa --ctx-size 32768) |
| Tipos de cuantizacion | GGUF: tronco denso Q8_0, expertos MXFP4 nativos sin recuantizar |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral con 28 capas de tronco MoE mas una capa MTP embebida (blk.40). Cada capa MoE original dispone de 512 expertos en formato MXFP4 nativo; esta version aplica poda REAP basada en saliencia definida como S[l, e] = media de (peso de router × norma L2 de la salida del experto), calibrada sobre 105.980 tokens (aproximadamente 1M de activaciones de experto enrutadas por capa) en una H200 SXM. Se retienen los 384 expertos mas salientes por capa.

Los 58 tensores MXFP4 de expertos conservados y los 27 tensores MTP de blk.40 se recortan directamente a nivel de byte sin dequantizacion, mientras que el tronco denso se cuantiza a Q8_0. La model card no detalla el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), por lo que esos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en 10 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Razonamiento y generacion de codigo con calidad degradada respecto al modelo sin podar (3 de 4 sondas de codigo superadas frente a 4 de 4 en stock-512).
- Decodificacion especulativa mediante MTP nativo con hasta 3 borradores (--draft-max 3) para acelerar la generacion.
- Servido multi-slot en paralelo con llama-server, siempre que se aplique el parche adaptive-mtp.patch y se desactive --kv-unified.
- Compatible con endpoints de inferencia (tag endpoints_compatible).
- Capacidades de tool calling, agentes y vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con 48 GB de RAM unificada: el modelo cabe con aproximadamente 43,3 GB residentes, permitiendo ejecutar un MoE de 95B en hardware Apple Silicon mediante llama.cpp con build NemoChonk.
- Servido multi-slot en Mac de 64 GB: la combinacion de MTP con --draft-max 3 y --spec-p-min 0.0 permite atender varios slots en paralelo con KV cache amplio.
- Generacion de codigo asistida en local: el modelo conserva 3 de 4 sondas de codigo del modelo original, adecuado para autocompletado y refactorizacion en entornos sin GPU dedicada.
- Asistentes conversacionales multilingues: soporta 10 idiomas, util para atencion al cliente en castellano, frances, aleman, portugues, italiano, japones, coreano, ruso y chino.
- Prototipado de agentes con decodificacion especulativa: el MTP integrado reduce la latencia de generacion en flujos multi-paso donde la velocidad por token es critica.
- Evaluacion de tecnicas de poda MoE: la escalera REAP publicada (de 512 a 192 expertos con metricas de acuerdo top-1 y divergencia KL) sirve como referencia reproducible para investigacion en compresion de modelos.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K) pero si una tabla de calibracion REAP con metricas de fidelidad frente al modelo sin podar:

| Build | Expertos retenidos | Acuerdo top-1 held-out | Divergencia KL | Sondas de codigo (4) |
|---|---:|---:|---:|---|
| stock-512 | 512/512 | 100,00% | 0,0000 | 4/4 |
| REAP-448 | 448/512 | 92,24% | 0,0424 | no disponible |
| REAP-384 (esta version) | 384/512 | 87,09% | 0,1188 | 3/4 |
| REAP-320 | 320/512 | 83,21% | 0,2170 | 2/4 |
| REAP-288 | 288/512 | 79,45% | 0,3141 | 1/4 |
| REAP-256 | 256/512 | 75,13% | 0,4789 | no disponible |
| REAP-192 | 192/512 | 62,09% | 1,0264 | no disponible |
| random-288 | 288/512 | 74,75% | 0,4184 | no disponible |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM estimada: aproximadamente 43,3 GB residentes en inferencia; el archivo GGUF pesa 39,80 GiB.
- Cabe en Mac con 48 GB de RAM unificada con margen ajustado; en Mac de 64 GB deja espacio amplio para KV cache.
- GPU dedicadas recomendadas: no disponibles; la model card solo menciona Apple Silicon y el uso de una H200 SXM para la calibracion REAP, no para inferencia.
- Opciones de despliegue: llama.cpp con build NemoChonk (PR ggml-org/llama.cpp#35025) y llama-server; se requiere el parche adaptive-mtp.patch para servido multi-slot.
- Flags recomendados: --ctx-size 32768, --batch-size 2048, --ubatch-size 512, --flash-attn on, --spec-type draft-mtp --draft-max 3 --spec-p-min 0.0; mantener --kv-unified desactivado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad vs base | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-REAP-384 (esta version) | 95B totales / ~7B activos, 384/512 expertos | no disponible | 87,09% top-1, KL 0,1188 | mistral-5-ecosystem-open-weight-license | GGUF, 39,80 GiB |
| NemoChonk-Nano-95B-A7B-Preview (stock) | 95B totales / ~7B activos, 512/512 expertos | no disponible | 100% | mistral-5-ecosystem-open-weight-license | GGUF Q8_0 de 51,39 GiB; BF16 de 59,8 GiB |
| REAP-448 (misma familia) | 95B totales / ~7B activos, 448/512 expertos | no disponible | 92,24% top-1, KL 0,0424 | mistral-5-ecosystem-open-weight-license | no disponible como archivo independiente |
| REAP-320 (misma familia) | 95B totales / ~7B activos, 320/512 expertos | no disponible | 83,21% top-1, KL 0,2170 | mistral-5-ecosystem-open-weight-license | no disponible como archivo independiente |

## Limitaciones y advertencias

- La poda REAP-384 introduce una divergencia KL de 0,1188 y reduce el acuerdo top-1 al 87,09% respecto al modelo sin podar; las sondas de codigo bajan de 4/4 a 3/4.
- Requiere un build especifico de llama.cpp con soporte NemoChonk; las builds estandar pueden no cargar el modelo.
- Es obligatorio pasar --spec-p-min 0.0, ya que el valor por defecto 0.75 descarta casi la mitad de los borradores MTP validos y serializa los lotes multi-slot.
- --kv-unified debe permanecer desactivado en NemoChonk.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones de uso comercial que deben revisarse en LICENSE.md antes de produccion.
- No hay datos publicados de sesgos, tasas de alucinacion ni rendimiento en benchmarks estandar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion comunitaria.
- La longitud de contexto maxima no esta documentada en la model card; el valor de 32768 aparece solo como ejemplo de configuracion.

## Enlaces

- Hugging Face: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-384-Q8_0-MXFP4-MTP-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- PR de llama.cpp con soporte NemoChonk: https://github.com/ggml-org/llama.cpp/pull/35025
- Parche adaptive-mtp.patch: incluido en el repositorio del modelo
