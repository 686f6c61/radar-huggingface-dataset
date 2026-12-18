# sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-448-Q8_0-MXFP4-MTP-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-REAP-448-Q8_0-MXFP4-MTP-GGUF es una cuantizacion GGUF para llama.cpp del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario sh0wie. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) de 95B parametros totales y 7B activos, al que se ha aplicado una poda REAP que retiene los 448 expertos MXFP4 mas relevantes de los 512 originales en cada una de las 28 capas troncales MoE, manteniendo intacta la capa MTP embebida (blk.40).

La relevancia de esta ficha radica en que combina tres tecnicas poco habituales en un mismo artefacto: poda estructurada de expertos por saliencia (REAP), cuantizacion nativa MXFP4 sin recuantizar los expertos conservados y preservacion de la cabeza MTP (Multi-Token Prediction) para decodificacion especulativa. El resultado pesa 45,59 GiB en descarga y unos 49,1 GB en RAM, lo que permite ejecutarlo en Macs de 64 GB con margen para KV cache multi-slot.

El modelo soporta diez idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh) y se distribuye bajo la licencia Mistral 5 Ecosystem Open-Weight License, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con capa MTP embebida; 28 capas troncales MoE |
| Parametros totales | 95B (segun el nombre del modelo; recuento de parametros sin verificar por el autor) |
| Parametros activos | 7B (segun el nombre del modelo) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de llama-server usa --ctx-size 32768) |
| Tipos de cuantizacion | Q8_0 para el tronco denso; MXFP4 nativo para los expertos conservados; MTP en MXFP4 |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF (llama.cpp) |

Datos adicionales del artefacto: tamano del repo 49,0 GB; tamano de descarga 45,59 GiB; residencia en RAM aproximada de 49,1 GB; 448 de 512 expertos conservados por capa; 58 tensores MXFP4 de expertos y 27 tensores MTP embebidos en blk.40 sin recuantizar.

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral con 28 capas troncales de mezcla de expertos y una capa MTP (Multi-Token Prediction) embebida en el bloque 40. Sobre ese modelo, sh0wie aplica una poda REAP (Router-weighted Expert Activation Pruning) cuyo criterio de saliencia es S[l, e] = mean(router_weight * ||expert_output||_2). La calibracion se realizo sobre 105.980 tokens, lo que equivale a aproximadamente 1 millon de activaciones de expertos enrutados por capa, ejecutada en una H200 SXM.

La poda retiene 448 de los 512 expertos MXFP4 nativos por capa en las 28 capas troncales MoE, ademas de la capa MTP blk.40. Los 58 tensores MXFP4 de expertos conservados y los 27 tensores MTP se recortan directamente a nivel de byte sin dequantizacion, de modo que los pesos nativos no se alteran. El tronco denso se cuantiza a Q8_0 con coincidencia FP8. Frente al stock de 512 expertos, el modelo podado mantiene un 92,24% de acuerdo top-1 en tokens held-out con una divergencia KL de 0,0424.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens de preentrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en diez idiomas: en, fr, de, es, pt, it, ja, ko, ru y zh.
- Razonamiento y generacion de codigo (la model card reporta "coding probes" de 4 pruebas sobre el modelo stock y las variantes podadas).
- Decodificacion especulativa mediante MTP (Multi-Token Prediction): el modelo incluye una capa MTP embebida en blk.40 que permite draft y verificacion en paralelo con llama.cpp.
- Servido multi-slot en llama.cpp mediante el parche adaptive-mtp.patch de 22 lineas incluido en el repo.
- Compatibilidad con endpoints (tag endpoints_compatible) y pipeline text-generation.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Inferencia local en Mac de 64 GB: el modelo cabe en unos 49,1 GB de RAM residente, dejando margen para KV cache multi-slot; es adecuado para desarrollo y prototipado sin GPU dedicada.
- Servido multi-usuario con llama-server: la combinacion de MTP y el parche adaptive-mtp permite decodificacion especulativa en paralelo con --spec-type draft-mtp --draft-max 3 --spec-p-min 0.0, util para atender varias sesiones concurrentes en un solo equipo.
- Evaluacion de tecnicas de poda de MoE: el repo publica una escalera de calibracion REAP (512, 448, 384, 320, 288, 256 y 192 expertos) con acuerdo top-1 y divergencia KL medidos, lo que lo convierte en un artefacto de referencia para investigar compromisos entre tamano y fidelidad.
- Generacion de codigo asistida en entornos con restricciones de memoria: con 7B parametros activos y cuantizacion Q8_0/MXFP4, el coste por token es bajo en comparacion con modelos densos de tamano equivalente.
- Traduccion y atencion multilingue en diez idiomas: util para pipelines que requieren cobertura de en, fr, de, es, pt, it, ja, ko, ru y zh en un unico modelo.
- Despliegue en CI/CD o entornos de investigacion sin acceso a GPU de datacenter: al ser GGUF compatible con llama.cpp, puede ejecutarse en CPU y Apple Silicon sin dependencias de CUDA.

## Benchmarks y rendimiento

La model card publica una escalera de calibracion REAP con metricas de fidelidad frente al modelo stock de 512 expertos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Build | Expertos conservados | Acuerdo top-1 held-out | Divergencia KL | Coding probes (4 pruebas) |
|---|---:|---:|---:|---|
| stock-512 | 512/512 | 100,00% | 0,0000 | 4/4 |
| REAP-448 | 448/512 | 92,24% | 0,0424 | no disponible |
| REAP-384 | 384/512 | 87,09% | 0,1188 | 3/4 |
| REAP-320 | 320/512 | 83,21% | 0,2170 | 2/4 |
| REAP-288 | 288/512 | 79,45% | 0,3141 | 1/4 |
| REAP-256 | 256/512 | 75,13% | 0,4789 | no disponible |
| REAP-192 | 192/512 | 62,09% | 1,0264 | no disponible |
| random-288 | 288/512 | 74,75% | 0,4184 | no disponible |

Datos de tamano reportados: 45,59 GiB de descarga (-11,3% frente al Q8_0 GGUF sin podar de 51,39 GiB; -23,8% frente al BF16 GGUF stock de 59,8 GiB) y ~49,1 GB de RAM residente.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 49,1 GB residentes en RAM, segun la model card.
- GPU recomendadas: no se especifican GPU concretas en la informacion proporcionada; la calibracion REAP se ejecuto en una H200 SXM, pero no como requisito de inferencia.
- Cabe en consumer GPU: no en GPUs de consumo tipicas (24 GB o menos); si en Macs de 64 GB con Apple Silicon, que es el escenario objetivo declarado en el tag apple-silicon.
- Opciones de despliegue: llama.cpp (requiere build con soporte NemoChonk, ggml-org/llama.cpp#35025) mediante llama-server; no se documentan otras opciones como vLLM, Ollama o TGI.
- Parametros de ejecucion recomendados: --ctx-size 32768, --batch-size 2048, --ubatch-size 512, --flash-attn on, --spec-type draft-mtp --draft-max 3 --spec-p-min 0.0. Es obligatorio pasar --spec-p-min 0.0 (el valor por defecto 0.75 descarta casi la mitad de los drafts MTP validos y serializa los batches multi-slot) y mantener --kv-unified desactivado en NemoChonk.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

La informacion disponible no incluye comparativas con modelos externos al propio repo. La unica comparacion documentada es interna, entre las distintas variantes de poda REAP del mismo modelo base:

| Variante | Expertos conservados | Acuerdo top-1 | Div. KL | Tamano de descarga |
|---|---:|---:|---:|---:|
| stock-512 (Q8_0 GGUF) | 512/512 | 100,00% | 0,0000 | 51,39 GiB |
| REAP-448 (esta ficha) | 448/512 | 92,24% | 0,0424 | 45,59 GiB |
| REAP-384 | 384/512 | 87,09% | 0,1188 | no disponible |
| REAP-320 | 320/512 | 83,21% | 0,2170 | no disponible |

Frente al BF16 GGUF stock (59,8 GiB), esta variante reduce el tamano un 23,8%. No se dispone de datos para comparar con modelos de otras familias (por ejemplo, otros MoE de 95B o de 7B activos) en la informacion proporcionada.

## Limitaciones y advertencias

- La poda REAP introduce una perdida medible de fidelidad: 92,24% de acuerdo top-1 y divergencia KL de 0,0424 frente al modelo stock de 512 expertos. No es una cuantizacion lossless.
- El recuento de parametros (95B totales, 7B activos) procede del nombre del modelo y no esta verificado por el autor, segun la propia ficha de Hugging Face.
- Requiere un build especifico de llama.cpp con soporte NemoChonk (PR #35025); no funciona con versiones estandar sin ese parche.
- El incumplimiento de --spec-p-min 0.0 o la activacion de --kv-unified degradan gravemente el rendimiento MTP y el servido multi-slot.
- La licencia mistral-5-ecosystem-open-weight-license es de tipo "other" y no es una licencia open source estandar; deben revisarse los terminos de LICENSE.md antes de uso comercial.
- No se documentan sesgos conocidos, tasas de alucinacion, ni limitaciones especificas de contexto o idioma en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 2026-12-18) sin validacion comunitaria.
- No se documentan capacidades de tool calling, agentes, vision ni audio; no debe asumirse soporte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-448-Q8_0-MXFP4-MTP-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- PR de llama.cpp con soporte NemoChonk: https://github.com/ggml-org/llama.cpp/pull/35025
- Parche adaptive-mtp.patch: incluido en el repositorio (ruta relativa adaptive-mtp.patch)
- Licencia: LICENSE.md en el repositorio
