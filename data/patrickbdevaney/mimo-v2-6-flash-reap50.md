# patrickbdevaney/MiMo-V2.6-Flash-REAP50

## Resumen

MiMo-V2.6-Flash-REAP50 es una versión podada del modelo multimodal XiaomiMiMo/MiMo-V2.6-Flash-RL, publicado por el usuario patrickbdevaney. Se trata de un MoE "omni" (texto, imagen, audio y vídeo) de 309B parámetros totales en el que se han eliminado 128 de los 256 expertos enrutados por capa, dejando 128 activos por capa, para reducir el peso a 86,1 GiB (92,4 GB en 65 shards) y hacerlo caber en una única máquina con memoria unificada de 128 GB, como un NVIDIA Jetson AGX Thor (117 GiB).

El modelo conserva el formato de origen: expertos en MXFP4 y pesos densos en FP8, con licencia MIT heredada del modelo base. La poda se realizó mediante el objetivo HOPE (minimización del error de salida incluyendo términos de interacción entre expertos), con criterio de saliencia reap_1_1_1 y una protección del 8% superior de cada dominio del corpus de calibración. Es relevante porque permite ejecutar un modelo omni de gran tamaño en hardware de borde o en una sola GPU de gama alta, a costa de una transformación irreversible y sin evaluación de calidad publicada.

El autor advierte explícitamente de que el checkpoint nunca ha sido servido ni evaluado, y que las cifras de retención de masa enrutada (0,9935 en audio, 0,9964 de media) son proxies de selección sobre el corpus de calibración, no resultados de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (mimo_v2) con expertos enrutados y pesos densos |
| Parametros totales | 309B (modelo base); número de parámetros tras la poda no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (según el cálculo de KV cache del autor) |
| Tipos de cuantizacion | MXFP4 (expertos), FP8 (pesos densos); también disponible en GGUF |
| Idiomas soportados | no disponible (calibración en inglés y chino) |
| Licencia | MIT |
| Formato de pesos | safetensors (65 shards: model_pp0_ep* + model_mtp), audio_tokenizer/ aparte |

## Arquitectura y entrenamiento

El modelo es un transformer MoE multimodal de la familia MiMo-V2 de Xiaomi, con 256 expertos enrutados por capa en el modelo base, reducidos a 128 mediante poda uniforme del 50% por capa. Los expertos se almacenan en MXFP4 y los pesos densos en FP8. El checkpoint incluye `modeling_mimo_v2.py` (no probado) y el `audio_tokenizer/` (1,9 GB) necesario para la entrada de audio. La ruta de vídeo se conserva.

La selección de expertos no se basó en frecuencia de activación, sino en saliencia acumulada sobre un corpus de calibración (texto en inglés y chino, código, matemáticas, ciencia, finanzas, trazas agénticas y captions de imagen/audio/vídeo) y resuelta con el objetivo HOPE, que minimiza el error de salida causado por el conjunto de poda incluyendo términos de interacción entre expertos. Se protegió el 8% superior de cada dominio. Los 47 routers se reajustaron por coincidencia de salida contra el profesor sin podar, pero ninguno superó la línea base, por lo que se mantuvieron los pesos originales. El draft head de decodificación especulativa `dflash/` del repositorio base no se incluye, ya que fue entrenado contra el conjunto completo de expertos.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta texto, imagen, audio y vídeo como entrada.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque el corpus de calibración incluye trazas agénticas.
- Razonamiento multi-paso y agentes: el dominio "agentic" aparece en el corpus de calibración con retención de 0,9983.
- Capacidades multilingües: no disponible; la calibración cubrió inglés y chino.
- Capacidades especiales: entrada de audio (requiere `audio_tokenizer/`), entrada de vídeo, expertos en MXFP4 y pesos densos en FP8.
- No incluye decodificación especulativa (draft head `dflash/` ausente).

## Casos de uso

- Evaluación de modelos omni en hardware de borde: el checkpoint cabe en 86,1 GiB de pesos, lo que permite desplegar un MoE multimodal de 309B en un Jetson AGX Thor (117 GiB de memoria unificada) para prototipos de percepción multimodal sin infraestructura de centro de datos.
- Generación de cuantizaciones propias: al ser el padre safetensors de la release GGUF, sirve como punto de partida para producir cuantizaciones adicionales (por ejemplo, IQ1M o formatos de menor precisión) con herramientas propias.
- Procesamiento de vídeo: la ruta de vídeo se conserva, por lo que puede usarse en pipelines de análisis de vídeo (captioning, resumen de clips) en runtimes que implementen MiMo-V2.
- Transcripción y comprensión de audio: con el `audio_tokenizer/` incluido, puede emplearse en tareas de comprensión de audio en entornos con memoria limitada.
- Investigación sobre poda de MoE: el checkpoint y el repositorio de procedencia documentan el método HOPE y permiten reproducir o comparar estrategias de poda frente a cuantización a bytes iguales.
- Análisis de código y matemáticas en local: los dominios de código y matemáticas presentan retención alta (0,9983 y 0,9974), lo que lo hace candidato para asistencia de código en entornos aislados, siempre que se valide la calidad real.
- Experimentación con contexto largo: el autor estima un KV cache de ~22,5 GiB en BF16 o ~11,25 GiB en FP8 para 1M tokens, lo que permite probar tareas de contexto muy largo en una sola máquina de 128 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no hay números medidos de calidad ni de velocidad, y que las cifras de retención de masa enrutada por dominio (audio 0,9935; imagen 0,9937; vídeo 0,9938; ciencia 0,9973; matemáticas 0,9974; finanzas 0,9974; ballast 0,9976; código 0,9983; agéntico 0,9983) son proxies de selección sobre el corpus de calibración, no resultados de calidad.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 86,1 GiB (92,4 GB) de pesos en el formato del repositorio; el KV cache añade ~22,5 GiB en BF16 o ~11,25 GiB en FP8 para 1M tokens.
- Hardware objetivo: una máquina con 128 GB de memoria unificada; el autor lo dimensionó para un NVIDIA Jetson AGX Thor (117 GiB).
- GPU recomendadas: no hay mediciones; el autor ha investigado (sin probar) recetas para DGX Spark, RTX 50/40/30-series, configuraciones multi-GPU, H100/H200/B200, Apple Silicon, AMD Strix Halo/Radeon/Instinct, Intel Arc y CPU.
- ¿Cabe en consumer GPU? No en una sola GPU de consumo con el formato safetensors; la release GGUF (66,2–92,4 GB) está pensada para llama.cpp con `mimo2`.
- Opciones de despliegue: runtime con soporte de MiMo-V2 (se incluye `modeling_mimo_v2.py`, no probado); llama.cpp con el GGUF asociado (sin vídeo); no hay comando de servicio probado.
- Latencia y throughput: no disponibles; el checkpoint nunca ha sido servido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiMo-V2.6-Flash-REAP50 | 309B base, 128/256 expertos por capa | 1M tokens | MIT | safetensors (MXFP4/FP8) | Podado, nunca servido ni evaluado |
| XiaomiMiMo/MiMo-V2.6-Flash-RL (base) | 309B, 256 expertos por capa | 1M tokens | MIT | safetensors | Modelo original sin podar; incluye draft head DFlash |
| MiMo-V2.6-Flash-REAP50-GGUF | Mismo modelo podado | 1M tokens | MIT | GGUF (66,2–92,4 GB) | Para llama.cpp `mimo2`, sin vídeo |
| GLM-5.3-Flash (estudio de poda del autor) | no disponible | no disponible | no disponible | no disponible | Referencia del autor: poda del 50% retuvo código pero falló en 44–72% de prompts de conocimiento general e instrucciones |

## Limitaciones y advertencias

- El checkpoint nunca ha sido servido ni evaluado; no hay mediciones de calidad, latencia ni throughput.
- La poda es una transformación con pérdida e irreversible: los expertos eliminados no se recuperan.
- Riesgo de pérdida de conocimiento general: el autor cita un estudio propio con GLM-5.3-Flash donde una poda del 50% falló en el 44–72% de prompts de conocimiento general e instrucciones; no se ha medido si MiMo se comporta igual.
- La calibración cubrió inglés/chino, código, matemáticas, ciencia, finanzas, trazas agénticas y captions multimodales; dominios fuera de esa mezcla no se midieron.
- El draft head de decodificación especulativa `dflash/` no está incluido y no es válido para este checkpoint.
- Los routers se mantuvieron en los pesos del profesor porque el reajuste no superó la línea base.
- No hay datos de idiomas soportados ni de sesgos conocidos.
- Licencia MIT heredada del modelo base, con atribución a Xiaomi MiMo; no se indican restricciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickbdevaney/MiMo-V2.6-Flash-REAP50
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL
- Release GGUF: https://huggingface.co/patrickbdevaney/MiMo-V2.6-Flash-REAP50-GGUF
- Repositorio de procedencia (poda REAP): https://github.com/patrickbdevaney/xiaomi-2.6-flash-REAP
- Recetas de portabilidad: https://github.com/patrickbdevaney/xiaomi-2.6-flash-REAP/tree/main/PORTING
- Estudio de poda frente a cuantización: https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-prune-vs-quant-matched-bytes
- Modelo relacionado del autor: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-312E-IQ1M-GGUF
