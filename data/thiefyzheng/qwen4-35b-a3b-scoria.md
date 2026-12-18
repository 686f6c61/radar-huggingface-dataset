# thiefyzheng/Qwen4-35B-A3B-scoria

## Resumen

Qwen4-35B-A3B-scoria es un repositorio de pesos cuantizados en formato `.scoria` del modelo Qwen4-35B-A3B (identificador interno `qwen4exp`), un modelo de arquitectura Mixture-of-Experts (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B. Lo publica el usuario thiefyzheng y está diseñado específicamente para ejecutarse en una única GPU AMD RX 7900 XTX (24 GiB, arquitectura `gfx1100`) mediante el motor de inferencia scoria, basado en HIP/ROCm.

El interés principal del repositorio no reside en el modelo base, sino en el trabajo de cuantización: el pack por defecto (`iqks3-dk20-hcu10-h6-mq4-i8g64`, 48,0 GB) aplica una receta híbrida con expertos en IQ5_KS/IQ5_K, matrices densas en int8 con una escala por cada 64 pesos, cabezal `lm_head` en 6 bits y capas de conexión hiperconectada en f16 en las primeras capas. El autor reporta una divergencia KL (KLD) frente a BF16 de 0,01408 en código y 0,03244 en Wikitext, mejor que la cuantización UD-Q4_K_XL de Unsloth a un tamaño casi idéntico (5,31 frente a 5,32 bpw).

Incluye además el tokenizador, ficheros de configuración, el codificador de visión en BF16 (ejecutado en CPU de forma perezosa) y la capa de decodificación especulativa MTP, de modo que no es necesario descargar el checkpoint BF16 original de 110 GB. El contexto declarado en el perfil de ejecución recomendado es de 262.000 tokens con streaming de KV en INT8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con capas de conexión hiperconectada (hc), GDN y capa MTP de decodificación especulativa |
| Parametros totales | 35B (según nomenclatura del modelo) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | 262K tokens (perfil `iq5`); no se detalla la longitud máxima nativa del modelo base |
| Tipos de cuantizacion | IQ5_KS, IQ5_K, Q4_K (capa MTP), int8 con grupo de 64 (`i8g64`), q6g32 (lm_head), Q8_0 (tabla PLE en RAM), f16 (hc en capas 0-9), BF16 (encoder de visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.scoria` (formato propietario del motor scoria); ficheros auxiliares `config.json`, `tokenizer_config.json`, `tiktoken.model`, `tokenization_qwen4.py` |

Tamaño del repositorio: 141,8 GB. Tamaño del pack por defecto: 48,0 GB (44,7 GiB), con 22,60 GiB residentes en GPU y 22,06 GiB en RAM del host.

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con 40 capas (índices 0-39) y proyecciones de experto enrutadas `gate`, `up` y `down`. El pack incorpora además tensores de conexión hiperconectada (`input_mix_weight_up`), una tabla PLE de n-gramas de 20,3 GiB almacenada en Q8_0 en RAM del host, un codificador de visión en BF16 que se ejecuta en CPU bajo demanda y una capa MTP (Multi-Token Prediction) usada como borrador para decodificación especulativa.

En cuanto al entrenamiento del modelo base, la información disponible no detalla el número de tokens, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Lo que sí se documenta es el proceso de cuantización posterior: los expertos enrutados se cuantizaron con el cuantizador de ik_llama.cpp usando una matriz de importancia (`imatrix/imatrix-mix-v2.pt`) calibrada con una mezcla de código, chat y prosa; la proyección `down` se promovió a IQ5_K (5,5 bpw) en las capas 0-19 tras un barrido por capas, y los tensores hc se mantuvieron en f16 en las capas 0-9 por ser los más sensibles por byte. El estudio completo de cuantización (GPTQ, rotación de Hadamard, calibración de imatrix, tipos IQK/trellis, barridos por capa y comparación con HQQ, MXFP4 y NVFP4) está en `research/QUANT-RESEARCH.md` del repositorio del motor.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de 35B con 3B activos.
- Capacidad de visión mediante el codificador BF16 incluido en el pack, ejecutado en CPU de forma perezosa; el repositorio incluye `preprocessor_config.json`, `processor_config.json` y `video_preprocessor_config.json`, lo que sugiere soporte de imagen y vídeo.
- Decodificación especulativa mediante la capa MTP incluida, con modo MTP 3 documentado en el benchmark `specbench`.
- Contexto largo de hasta 262K tokens con streaming de KV en INT8 y caché GPU de 2048 grupos.
- Procesamiento de código y texto en prosa, según la mezcla de calibración empleada (código, chat y prosa).
- No se documenta soporte de tool calling, function calling ni comportamiento de agente multi-paso en la información disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Inferencia local de contexto largo en una sola GPU de consumo: con 262K tokens de ventana y streaming de KV en INT8, el pack permite analizar repositorios completos o documentos extensos en una RX 7900 XTX de 24 GiB sin depender de servicios en la nube.
- Asistencia de programación en local: los expertos se calibraron con una mezcla que incluye código y el autor reporta KLD de 0,01408 sobre código respecto a BF16, por lo que es adecuado para autocompletado y revisión de código con calidad cercana al modelo sin cuantizar.
- Servidor de inferencia de alto rendimiento en hardware AMD: con ~163 tok/s en decodificación plana y 208,9 tok/s con MTP 3, el pack sirve para servir múltiples peticiones concurrentes en un entorno ROCm/HIP donde no se dispone de GPUs NVIDIA.
- Procesamiento de documentos con imágenes y vídeo: el codificador de visión incluido permite tareas de descripción de imágenes o extracción de información de vídeo, ejecutando la parte visual en CPU para no consumir VRAM de la GPU.
- Evaluación de técnicas de cuantización: el repositorio incluye resultados KLD crudos y el estudio de cuantización, útil para investigadores que comparen familias de cuantización (IQK, HQQ, MXFP4, NVFP4) sobre una misma referencia BF16.
- Despliegue en estaciones de trabajo con 32 GiB de RAM: el pack `g4u5d5` está pensado para escritorios sin iGPU con ~21,5 GiB de VRAM y 32 GiB de RAM de host, lo que permite ejecutar el modelo en equipos de gama alta domésticos.
- Investigación sobre decodificación especulativa: la capa MTP cuantizada a Q4_K permite medir la aceptación de borradores y el impacto en throughput sin sacrificar VRAM.

## Benchmarks y rendimiento

Calidad frente a BF16 (24 fragmentos de 512 tokens, KLD de la distribución del siguiente token; ± es el error estándar):

| Expertos | bpw | KLD código | top-1 código | KLD wiki | top-1 wiki |
|---|---:|---:|---:|---:|---:|
| `q5g64` (pack `g5u5d5`) | 5,25 | 0,01689 | 95,96% | 0,04173 | 92,39% |
| Unsloth UD-Q4_K_XL | 5,32 | 0,01619 | 95,83% | 0,03575 | 92,86% |
| **Este pack** | **5,31** | **0,01408 ±0,0014** | **96,24%** | **0,03244** | **93,07%** |

Con expertos en BF16 y el resto igual, la referencia marca 0,0122 en código y 0,0218 en Wikitext.

Rendimiento (scoria v0.2.2, una RX 7900 XTX a 1250 MHz de reloj de VRAM, perfil `iq5`, contexto de 262K, sin offload a segunda GPU):

| Métrica | Valor |
|---|---|
| Decodificación plana | ~163 tok/s |
| Decodificación con MTP 3 (`specbench`, 24 prompts) | 208,9 tok/s |
| Referencia llama.cpp Vulkan `UD-Q4_K_XL` con `--spec-type draft-mtp` | ~114 tok/s |
| Prefill macro-batch 8K a 512 tokens de contexto | 3.394 tok/s |
| Prefill a 2K / 8K / 32K | 5.334 / 5.760 / 5.542 tok/s |
| Prefill a 61K / 131K / 250K | 5.221 / 4.597 / 3.782 tok/s |
| Prefill a 250K con MTP 3 cargado | 3.126 tok/s |

## Requisitos de hardware

- VRAM: 22,60 GiB residentes en GPU para el pack por defecto; ~21,5 GiB para el pack `g4u5d5` con KV en FP16.
- RAM del host: 22,06 GiB para el pack por defecto (tabla PLE en Q8_0); el autor recomienda al menos 48 GiB de RAM con el pack por defecto y 32 GiB con el pack `g4u5d5`.
- GPU objetivo: AMD RX 7900 XTX (24 GiB, `gfx1100`). El autor menciona compatibilidad con offload opcional de prefill a una RTX 5060M.
- No cabe en GPUs de consumo con menos de 24 GiB de VRAM en la configuración documentada; no se proporcionan datos para otras GPU AMD o NVIDIA.
- Despliegue: motor scoria (compilado con `-DCMAKE_HIP_ARCHITECTURES=gfx1100`), servidor incluido `tools/serve.py` en el puerto 8090. Se menciona llama.cpp Vulkan como referencia comparativa, pero el pack `.scoria` no es un formato GGUF.
- Throughput y latencia: ver la tabla de benchmarks; la decodificación ronda 163-209 tok/s y el prefill cae desde ~5.760 tok/s a 8K hasta 3.782 tok/s a 250K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-scoria (este pack) | 35B totales / 3B activos | 262K (perfil `iq5`) | `.scoria`, IQ5_KS/IQ5_K + int8 | Apache 2.0 | Hugging Face, motor scoria (ROCm/HIP) |
| Qwen4-35B-A3B (checkpoint BF16 original) | 35B totales / 3B activos | no disponible | BF16, ~110 GB | Apache 2.0 | Requiere descarga completa de 110 GB |
| Qwen4-35B-A3B UD-Q4_K_XL (Unsloth) | 35B totales / 3B activos | no disponible | GGUF, 5,32 bpw en expertos | Apache 2.0 | llama.cpp / Vulkan; ~114 tok/s con MTP en la comparativa del autor |
| Qwen4-35B-A3B pack `g5u5d5` (mismo autor) | 35B totales / 3B activos | 262K | `.scoria`, q5g64 | Apache 2.0 | Deprecado, conservado por archivo; mayor KLD que el pack por defecto |

## Limitaciones y advertencias

- El formato `.scoria` es propietario del motor scoria; no es compatible con llama.cpp, vLLM, Ollama ni TGI sin conversión previa.
- La ejecución está documentada únicamente para AMD RX 7900 XTX con ROCm/HIP (`gfx1100`); no hay datos de funcionamiento en GPUs NVIDIA u otras arquitecturas AMD.
- Los benchmarks de calidad son mediciones del autor sobre 24 fragmentos de 512 tokens; no sustituyen a evaluaciones estándar como MMLU o HumanEval, que no se han publicado.
- El pack por defecto requiere ~48 GiB de RAM de host además de la VRAM; en equipos con menos memoria el modelo no cargará o lo hará con degradación.
- El codificador de visión se ejecuta en CPU, por lo que las tareas multimodales tendrán mayor latencia que las de texto.
- No se documentan sesgos conocidos, riesgos de alucinación ni idiomas soportados del modelo base en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en producción.
- El repositorio tiene 104 descargas y 0 likes en el momento de la consulta; es un proyecto de un único autor y no cuenta con validación externa publicada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/thiefyzheng/Qwen4-35B-A3B-scoria
- Motor scoria: https://github.com/thiefyzheng/scoria
- Estudio de cuantización (referenciado en la model card): `research/QUANT-RESEARCH.md` dentro del repositorio de scoria
- Resultados KLD crudos (referenciados): `research/kld/` dentro del repositorio de scoria
- Matriz de importancia (referenciada): `imatrix/imatrix-mix-v2.pt` dentro del repositorio de scoria
