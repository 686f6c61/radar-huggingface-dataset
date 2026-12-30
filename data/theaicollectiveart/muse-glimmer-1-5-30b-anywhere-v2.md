# TheAiCollectiveART/Muse-Glimmer-1.5-30B-Anywhere-V2

## Resumen

Muse-Glimmer-1.5-30B-Anywhere-V2 es una conversion cuantizada en formato FEQ (Framework, Engine & Quantized Packaging) del modelo `meta-models/Muse-Glimmer-1.5-30B` de Meta Superintelligence Labs, publicada por TheAiCollective.art (Autonomous Recycled Tech). El modelo original es un Transformer denso de 52 capas con 30B parametros nominales en BF16 (59,55 GB), y esta version lo empaqueta para ejecutarse en equipos con 8 GiB de RAM o VRAM, incluidos portatiles, sobremesas y telefonos, mediante los runtimes FEQ v4.6+ y Construct U v1.27+.

La relevancia de esta publicacion es el empaquetado: combina cuantizaciones de bajo bit-width especificas por componente (Q4_256_FWHT para atencion y `lm_head`, NVQ2F-68 o RVQ92_sym10 para las capas MLP) con un runtime propio que soporta ejecucion en CPU (NEON en ARM64 y builds glibc C11 en Linux) y streaming de embeddings por `pread`. El repo ocupa 17,3 GB e incluye los dos tiers de cuantizacion del MLP, con huellas de 9,1 GiB (Fast) y 10,9 GiB (Quality).

El modelo se distribuye bajo Apache-2.0 tanto en los pesos originales como en la conversion. La ficha no aporta informacion sobre el pipeline, los idiomas soportados ni datos de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas, 6656 de dimension oculta |
| Parametros totales | 30B (segun nombre del modelo; `embed_tokens` y `lm_head` con vocabulario de 202048) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_256_FWHT (4,0625 bpw), NVQ2F-68 (2,125 bpw), RVQ92_sym10 (2,875 bpw), Q8_row (8,0 bpw), FP32 para RMSNorms |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | FEQ (FEQ v4.6+/v4.7.5), ejecutable con Construct U v1.27+ |

## Arquitectura y entrenamiento

El modelo base es un Transformer denso de 52 capas con 6656 de dimension oculta y un vocabulario de 202048 tokens, segun las dimensiones de `embed_tokens` y `lm_head` indicadas en la model card. La version FEQ mantiene la estructura original pero aplica cuantizacion granular por componente: la atencion (`q/k/v/gate/o`) y la `lm_head` usan Q4_256_FWHT a 4,0625 bpw, mientras que las matrices MLP (`gate/up/down`) tienen dos variantes, NVQ2F-68 a 2,125 bpw (tier Fast) y RVQ92_sym10 a 2,875 bpw (tier Quality). Las RMSNorms se conservan en FP32 con pre-centrado (`1+w`), y `embed_tokens` se cuantiza a Q8_row con carga por streaming mediante `pread`.

La model card no documenta datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones arquitectonicas del modelo original. Las innovaciones destacables pertenecen al empaquetado: construccion especifica para CPU con NEON en ARM64 (incluye correccion del wraparound `int16` en `NVQ2F-68` en FEQ v4.7.5 y hardening de builds glibc C11 en Linux), y soporte offline de STT TinyASR v0.2.0 mas `chat-voice.js` extraido en Construct U v1.36.0. La model card reporta SNR medios de 17,979 dB para atencion, 18,008 dB para `lm_head`, 10,466 dB para el MLP Fast y 13,72 dB para el MLP Quality.

## Capacidades

- Generacion de texto autoregresiva en formato FEQ, con dos perfiles de calidad/rendimiento seleccionables (Fast NVQ2F-68 o Quality RVQ92_sym10).
- Inferencia en CPU en equipos con 8 GiB de RAM o VRAM (portatiles, sobremesas y telefonos), segun especifica el autor.
- Compatibilidad con ARM64 NEON y con Linux glibc C11.
- Soporte de Construct U, que incluye STT offline (TinyASR v0.2.0) y un componente de voz (`chat-voice.js`).
- Capacidades de razonamiento, codigo, tool calling, agentes o multilingue: no disponibles en la informacion proporcionada.

## Casos de uso

- Ejecucion local de un LLM de 30B en portatiles con 8 GiB: el tier Fast (9,1 GiB) permite servir el modelo en equipos donde un BF16 de 59,55 GB seria inviable, usando FEQ como runtime.
- Prototipado en Raspberry Pi o dispositivos ARM64: el build NEON de FEQ v4.7.5 y el hardening para glibc C11 estan orientados a plataformas ARM y Linux de recursos limitados.
- Inferencia privada en escritorio sin GPU: con CUDA innecesario, el modelo se ejecuta en CPU, lo que permite flujos donde los datos no pueden salir del equipo.
- Asistentes por voz offline: Construct U incluye TinyASR v0.2.0 (STT offline) y `chat-voice.js`, lo que facilita pipelines de chat con transcripcion local sin servicios externos.
- Servir una API OpenAI-like local: el comando `feq serve --model muse-glimmer-1.5-30b --port 8080` levanta un endpoint HTTP en el puerto 8080 para integrar el modelo en aplicaciones locales.
- Evaluacion comparativa de ruido de cuantizacion: los tiers NVQ2F-68 (10,466 dB SNR) y RVQ92_sym10 (13,72 dB SNR) permiten medir el impacto de la calidad de cuantizacion en tareas concretas antes de elegir uno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Metricas de calidad de cuantizacion reportadas por el autor:

| Componente | Formato | Bits/wt | Huella | SNR medio |
|---|---|---|---|---|
| Atencion (q/k/v/gate/o) x 52L | Q4_256_FWHT | 4,0625 bpw | 2,10 GiB | 17,979 dB |
| MLP Fast Tier | NVQ2F-68 | 2,125 bpw | 5,13 GiB | 10,466 dB |
| MLP Quality Tier | RVQ92_sym10 | 2,875 bpw | 6,94 GiB | 13,72 dB |
| `lm_head` [202048, 6656] | Q4_256_FWHT | 4,0625 bpw | 0,64 GiB | 18,008 dB |
| `embed_tokens` [202048, 6656] | Q8_row (streamed) | 8,0 bpw | 1,25 GiB | Exacto |
| RMSNorms | FP32 | 32 bpw | 5,3 MiB | Exacto |

## Requisitos de hardware

- Huella del tier Fast (NVQ2F-68): aproximadamente 9,1 GiB, segun el autor; ejecutable en equipos con 8 GiB de RAM o VRAM.
- Huella del tier Quality (RVQ92_sym10): aproximadamente 10,9 GiB.
- GPU recomendadas: no disponible. El modelo esta disenado para inferencia en CPU, con enfasis en ARM64 NEON.
- Caben en GPU de consumo: no confirmado; la model card solo garantiza ejecucion en CPU en equipos con 8 GiB.
- Opciones de despliegue: FEQ (`feq download`, `feq serve --port 8080`) y Construct U v1.27+ (v1.36.0 en la ultima actualizacion). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Anywhere-V2 | 30B densos | no disponible | FEQ (2,125-8 bpw) | Apache-2.0 | FEQ | Hub de HF, 0 descargas al momento del alta |
| meta-models/Muse-Glimmer-1.5-30B (original) | 30B densos | no disponible | BF16 (59,55 GB) | Apache-2.0 | BF16 | Referenciado como `base_model` |
| Otras alternativas de ~30B densos | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos, idiomas ni comportamiento del modelo base; no hay garantia de rendimiento en tareas concretas.
- El SNR del tier Fast es 10,466 dB frente a 13,72 dB del tier Quality; degradaciones en tareas sensibles a precision son plausibles y deben evaluarse por carga de trabajo.
- Riesgo de alucinacion: no cuantificado. No hay benchmarks ni evaluaciones publicadas en la informacion disponible.
- Longitud de contexto no disponible, lo cual limita el diseno de pipelines que dependan de ventanas largas.
- Dependencia de un runtime especifico (FEQ) y de su ecosistema (Construct U); la integracion con herramientas estandar como vLLM o llama.cpp no esta documentada.
- La publicacion tiene 0 descargas y 0 likes en el momento del alta, por lo que no hay validacion de la comunidad.
- La licencia Apache-2.0 permite uso comercial, siempre que se respete la atribucion a Meta Superintelligence Labs y a TheAiCollective.art indicada en `NOTICE`.

## Enlaces

- Hugging Face: https://huggingface.co/TheAiCollectiveART/Muse-Glimmer-1.5-30B-Anywhere-V2
- Sitio del autor: https://TheAiCollective.art
- FEQ (Framework-Engine-Quantized): https://github.com/DannyB-bit/Framework-Engine-Quantized
- Release FEQ v4.7.5: https://github.com/DannyB-bit/Framework-Engine-Quantized/releases/tag/v4.7.5
- Construct U: https://github.com/DannyB-bit/construct-u
- Release Construct U v1.36.0: https://github.com/DannyB-bit/construct-u/releases/tag/v1.36.0
