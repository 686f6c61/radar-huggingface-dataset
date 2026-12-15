# sumems/Qwen3-ASR-1.7B-INT8

## Resumen

Qwen3-ASR-1.7B-INT8 es una version cuantizada en INT8 (esquema W8A8) del modelo de reconocimiento automatico del habla Qwen/Qwen3-ASR-1.7B, publicada por el usuario sumems. Se trata de un checkpoint derivado, no de un modelo entrenado desde cero: los pesos del decodificador Qwen3 se han comprimido con `llmcompressor` en formato `compressed-tensors` v0.20.1, manteniendo en bfloat16 la torre de audio (`thinker.audio_tower.*`), los embeddings, las RMS norms y la cabeza `lm_head`.

El objetivo es habilitar inferencia de transcripcion de voz en CPU mediante `vllm-cpu`, reduciendo el peso del checkpoint de aproximadamente 3,91 GB en BF16 a 2,48 GB en INT8. El modelo soporta 30 idiomas (entre ellos espanol, ingles, chino, cantonés, arabe, aleman, frances, portugues, japones, coreano, hindi, etc.) y se distribuye bajo licencia Apache 2.0.

Su relevancia actual radica en que permite desplegar ASR multilingue en hosts sin GPU o con VRAM muy limitada, usando una API compatible con OpenAI (`/v1/audio/transcriptions`), a costa de una latencia mayor que la version BF16 en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador LLM Qwen3 (28 capas) + torre de audio (`thinker.audio_tower`) |
| Parametros totales | 2.038.052.480 (~2,04 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 4096` |
| Tipos de cuantizacion | W8A8 INT8 (`compressed-tensors` v0.20.1): pesos int8 simetricos per-channel estaticos, activaciones int8 simetricas per-token dinamicas; torre de audio, embeddings, RMS norms y `lm_head` en bfloat16 |
| Idiomas soportados | 30: zh, en, yue, ar, de, fr, es, pt, id, it, ko, ru, th, vi, ja, tr, hi, ms, nl, sv, da, fi, pl, cs, fil, fa, el, ro, hu, mk |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 2.668.076.864 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen3-ASR-1.7B combina una torre de audio (`thinker.audio_tower`) que codifica la senal acustica con un decodificador de lenguaje Qwen3 de 28 capas (`thinker.model.layers.*`). La cuantizacion se aplico unicamente a las capas `Linear` del decodificador mediante `QuantizationModifier(targets="Linear", scheme="W8A8", ignore=["lm_head"])` de `llmcompressor`, en modo data-free oneshot con observador `memoryless_minmax`. Posteriormente, los pesos cuantizados del decodificador se fusionaron de nuevo con los tensores en bfloat16 de la torre de audio y los ficheros de tokenizer y preprocesador originales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base; estos datos no aparecen en la model card proporcionada. La innovacion tecnica destacable de esta variante es la preservacion selectiva de la torre de audio y `lm_head` en bfloat16, que segun el autor reduce casi a la mitad el ancho de banda de pesos del decodificador y acelera la inferencia en CPU x86_64 (AVX2, AVX-VNNI, AVX-512) sin degradar la codificacion acustica ni la puntuacion multilingue.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) multilingue en 30 idiomas.
- Transcripcion con deteccion automatica de idioma, con recomendacion de indicar `language` explicitamente en clips cortos (menos de 2 segundos) para evitar deriva entre idiomas.
- API compatible con OpenAI (`/v1/audio/transcriptions`) mediante `vllm serve`, consumible con el SDK oficial de OpenAI.
- Decodificacion greedy (`temperature=0.0`) para determinismo y mejor concurrencia.
- Soporte de `prefix caching`, batching (`--max-num-seqs`, `--max-num-batched-tokens`) y ejecucion en modo eager en CPU.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni razonamiento multi-paso; el modelo esta orientado exclusivamente a ASR.

## Casos de uso

- Transcripcion de audio en servidores sin GPU: el checkpoint esta disenado para `vllm-cpu` con `--quantization compressed-tensors`, de modo que se puede desplegar en hosts x86_64 solo con CPU y obtener una API compatible con OpenAI.
- Subtitulado y actas de reuniones multilingues: con 30 idiomas soportados y contexto de hasta 4096 tokens en el ejemplo de despliegue, el modelo puede transcribir grabaciones de reunion en espanol, ingles, frances o aleman desde un unico endpoint.
- Atencion al cliente con voz en centros de llamadas: al exponer `/v1/audio/transcriptions`, se integra en pipelines existentes que ya usan el SDK de OpenAI, permitiendo transcribir llamadas cortas indicando `language` para evitar ambiguedad.
- Procesamiento por lotes de archivos de audio en entornos de bajo presupuesto: el checkpoint de 2,48 GB cabe en maquinas con 8 GB de RAM (el autor sugiere `VLLM_CPU_KVCACHE_SPACE=2` en esos casos) y permite transcripcion offline con `--max-num-seqs 8`.
- Fallback en produccion cuando no hay VRAM disponible: el autor recomienda usarlo como respaldo en entornos con restricciones de VRAM o hosts solo CPU, manteniendo la misma API que la version BF16 en GPU.
- Transcripcion de clips cortos con control de idioma: para audios de 1 a 2 segundos (confirmaciones de una palabra), pasar `language` explicitamente evita que el modelo derive a otro idioma o script.
- Integracion en pipelines de datos para investigacion: permite generar transcripciones multilingues en entornos de desarrollo sin GPU, usando `temperature=0.0` para resultados reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de WER, MMLU ni comparativas numericas con otros modelos; solo menciona cualitativamente que la cuantizacion no degrada la precision de puntuacion en indonesio y multilingue.

## Requisitos de hardware

- VRAM estimada: no aplica en el caso de uso principal (inferencia en CPU). El checkpoint ocupa 2,48 GB en disco (`model.safetensors`), y el repo completo 2,7 GB.
- GPU recomendadas: el autor indica usar GPU con BF16 cuando haya VRAM disponible; no se especifican modelos concretos de GPU (A100, H100, RTX 4090, etc.) en la informacion proporcionada.
- Cabe en consumer GPU: no disponible como dato explicito; el checkpoint INT8 de 2,48 GB es compatible en principio con GPUs de consumo, pero la model card no lo confirma.
- Opciones de despliegue: `vllm` y `vllm-cpu` (con `--quantization compressed-tensors --dtype bfloat16`), instalado con `vllm-cpu[audio]` y `librosa`; requiere `ffmpeg`, `libsndfile1` y `libtcmalloc-minimal4` en Ubuntu/Debian, y `triton-cpu` en x86_64 con `vllm-cpu==0.35.0`.
- Variables de entorno relevantes: `VLLM_TARGET_DEVICE=cpu`, `CUDA_VISIBLE_DEVICES=""`, `VLLM_CPU_KVCACHE_SPACE` (4 GiB por defecto, 2 en maquinas de 8 GiB de RAM), `VLLM_CPU_OMP_THREADS_BIND=auto`, `LD_PRELOAD` con `libtcmalloc_minimal.so.4` y `libiomp5.so`.
- Latencia y throughput: no se proporcionan cifras; el autor advierte que la inferencia en CPU es significativamente mas lenta que la inferencia BF16 en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sumems/Qwen3-ASR-1.7B-INT8 | 2,04 mil millones | no disponible (ejemplo con 4096) | W8A8 INT8 (`compressed-tensors`) | Apache 2.0 | Hugging Face, libreria vllm |
| Qwen/Qwen3-ASR-1.7B (base) | 2,04 mil millones | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Otras alternativas ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al modelo base Qwen/Qwen3-ASR-1.7B: mismo numero de parametros y misma licencia, pero el checkpoint INT8 reduce el peso de 3,91 GB (BF16) a 2,48 GB y esta optimizado para CPU. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- Rendimiento en CPU: la inferencia en CPU es significativamente mas lenta que en GPU con BF16; el autor recomienda reservar este checkpoint para entornos sin VRAM o hosts solo CPU.
- Ambiguedad de idioma en clips cortos: en audios de menos de 2 segundos conviene pasar `language` explicitamente para evitar deriva a otro idioma o script.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se documenta; al ser un modelo ASR, el riesgo se manifiesta como transcripciones erroneas o deriva de idioma en audios ambiguos.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada en la model card; el ejemplo de despliegue fija `--max-model-len 4096`.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la arquitectura, pesos y capacidades proceden del Qwen Team (Qwen/Qwen3-ASR-1.7B), por lo que deben respetarse los terminos del modelo base.
- Caveats de produccion: el despliegue en CPU requiere configurar `triton-cpu` y, en algunos casos, enlazar el directorio `dist-info` de `vllm_cpu`; el autor recomienda `temperature=0.0` para determinismo y mejor concurrencia, y `--enforce-eager` en el ejemplo de servicio.

## Enlaces

- Hugging Face: https://huggingface.co/sumems/Qwen3-ASR-1.7B-INT8
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Repositorio de llmcompressor: https://github.com/vllm-project/llmcompressor
- Rueda de triton-cpu (referenciada en la model card): https://github.com/triton-lang/triton-cpu/releases/download/v3.8.0/triton-3.8.0+cpu-cp312-abi3-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl
