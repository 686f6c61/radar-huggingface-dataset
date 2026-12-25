# VinyVan/soloni-114m-tdt-ctc-v3

## Resumen

Soloni 114M TDT-CTC v3 es un modelo de reconocimiento automático del habla (ASR) para bambara (`bm`), una lengua hablada en Malí, desarrollado por el usuario VinyVan como ajuste fino del modelo `RobotsMali/soloni-114m-tdt-ctc-v2` de RobotsMali. Resuelve la transcripción de audio en un idioma con recursos limitados, un caso de uso crítico para la documentación lingüística, la educación y los servicios públicos en África Occidental.

El modelo emplea una arquitectura híbrida FastConformer con decodificadores TDT (Token-and-Duration Transducer) y CTC entrenados conjuntamente, lo que permite elegir entre decodificación autoregresiva con predicción de duración y decodificación CTC más rápida y no autoregresiva. Con 114 millones de parámetros, está diseñado para ser ligero y desplegable en hardware modesto, algo clave en entornos con infraestructura limitada.

Su relevancia actual radica en que demuestra que es viable obtener modelos ASR funcionales en lenguas africanas de bajos recursos mediante ajuste fino sobre datasets revisados por humanos como Kunkado, con licencia CC-BY-4.0 que permite uso comercial y reprodibilidad completa del pipeline en NeMo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid FastConformer-TDT-CTC (Conformer con downsampling convolucional 8x, decodificadores TDT y CTC) |
| Parametros totales | 114M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio variable; entrada a 16 kHz mono) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bambara (bm) |
| Licencia | cc-by-4.0 |
| Formato de pesos | checkpoint NeMo (`.nemo`), repo de 0,5 GB; no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo se basa en FastConformer, una variante optimizada de Conformer que aplica un downsampling convolucional de profundidad 8x para reducir la longitud de la secuencia antes de las capas de atención. Sobre esta columna se montan dos decodificadores independientes pero entrenados conjuntamente: un decodificador TDT autoregresivo que predice tanto tokens como duraciones, y un decodificador convolucional con pérdida CTC. Esta hibridación permite escoger en inferencia entre la precisión del decodificador TDT y la velocidad del decodificador CTC.

El ajuste fino se realizó con NVIDIA NeMo durante 13.388 pasos sobre `RobotsMali/soloni-114m-tdt-ctc-v2`, partiendo del dataset `RobotsMali/kunkado` en su subconjunto revisado por humanos (aproximadamente 40 horas según la model card, que aparece truncada en ese punto). El tokenizador se entrenó sobre las transcripciones del conjunto de entrenamiento de Kunkado con el script oficial de NeMo. No se indica en la información disponible si hubo etapas de RLHF, DPO o decodificación especulativa.

## Capacidades

- Reconocimiento automático del habla en bambara con entrada de audio a 16 kHz mono (el preprocesador re-muestrea automáticamente audio de mayor frecuencia de muestreo).
- Decodificación dual: TDT (autoregresiva, con predicción de duración) y CTC (no autoregresiva, más rápida).
- Salida como objeto hypothesis con atributo `text` que contiene la transcripción.
- Soporte de decodificación greedy y beam search, con opciones de boosting de frases clave mediante `boosting_tree`.
- Uso de CUDA Graphs en el decodificador TDT por defecto, desactivable para GPUs o versiones de CUDA no compatibles.
- Integración con el ecosistema NVIDIA NeMo (`EncDecHybridRNNTCTCBPEModel`).
- No soporta tool calling, agentes, visión ni otras modalidades: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripción de servicios públicos en Malí: digitalización de consultas médicas, trámites administrativos o llamadas de atención ciudadana en bambara, aprovechando que el modelo funciona con audio de 16 kHz y es lo bastante ligero para servidores modestos.
- Documentación lingüística: transcripción automática de grabaciones de campo de hablantes de bambara para acelerar la anotación de corpus, con revisión humana posterior dada la tasa de error actual.
- Educación y alfabetización: generación de subtítulos para contenidos educativos en bambara, como lecciones de radio o vídeo, reduciendo el coste de transcripción manual.
- Integración en aplicaciones móviles de voz: el tamaño de 114M parámetros permite plantear despliegues en servidores locales o edge con GPUs de gama media, útil en zonas con conectividad limitada.
- Búsqueda y recuperación sobre archivos de audio: indexación de archivos radiofónicos o grabaciones institucionales mediante transcripción previa con el decodificador CTC para maximizar throughput.
- Investigación en lenguas de bajos recursos: línea base reproducible para comparar mejoras de arquitectura, tokenizador o datos en ASR de bambara, dado que el pipeline de NeMo y el código de ajuste están publicados.
- Sistemas de dictado o entrada de texto por voz en bambara: transcripción de notas de voz para usuarios que prefieren dictar antes que teclear, con la ventana de audio variable del modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Dataset | Split | WER | CER |
|---|---|---|---|
| Kunkado (`RobotsMali/kunkado`) | test | 37,13 | 21,18 |
| Nyana Eval (`RobotsMali/nyana-eval`) | test | 32,34 | 16,73 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al no ser tareas aplicables a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 114M parámetros y checkpoint de 0,5 GB, la inferencia en fp32 ronda 0,5-1 GB de VRAM, y menos en fp16 (estimación orientativa, no publicada).
- GPU recomendadas: no se especifican; el modelo usa CUDA Graphs en el decodificador TDT, lo que requiere GPUs NVIDIA con soporte CUDA. En GPUs o versiones de CUDA no compatibles debe desactivarse `use_cuda_graph_decoder`.
- Cabe en GPUs de consumo: por tamaño (114M) sí es apto para tarjetas consumer NVIDIA, aunque el autor no publica lista de GPUs probadas.
- Opciones de despliegue: NVIDIA NeMo (`nemo_toolkit['asr']`), con Python 3.12 probado en el workaround de compatibilidad. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato de checkpoint.
- Latencia y throughput: no disponibles.
- Nota de compatibilidad: el checkpoint se creó con NeMo 2.5.0; con NeMo 2.7.x falla por el esquema estricto de decodificación (`key_phrase_items_list`), y el autor documenta un workaround con `strict=False`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VinyVan/soloni-114m-tdt-ctc-v3 | 114M | audio 16 kHz, ventana variable | bambara | CC-BY-4.0 | Hugging Face (repo 0,5 GB) |
| RobotsMali/soloni-114m-tdt-ctc-v2 | 114M | audio 16 kHz, ventana variable | bambara | no disponible en la información | Hugging Face (modelo base) |
| Otros ASR para bambara | no disponible | no disponible | bambara | no disponible | no disponible |

La información disponible no incluye comparativas con modelos como Whisper, MMS o wav2vec2 en bambara; no se dispone de datos de benchmarks cruzados.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede no generalizar bien en todas las condiciones de habla y dialectos del bambara.
- Es parte de un esfuerzo de investigación en curso, con mejoras y refinamientos esperados en versiones futuras; se recomienda feedback de la comunidad.
- WER del 32-37 % en los datasets de evaluación: la tasa de error es alta, por lo que en producción conviene combinarlo con revisión humana o decodificación con boosting de frases clave.
- Riesgo de alucinación: como todo modelo ASR, puede producir transcripciones plausibles pero incorrectas, especialmente en audio ruidoso o con acentos no vistos.
- Limitación de idioma: entrenado exclusivamente en bambara; no debe esperarse buen rendimiento en otras lenguas.
- Restricción de licencia: CC-BY-4.0 permite uso comercial con atribución; verificar el cumplimiento de atribución en despliegues.
- Incompatibilidad conocida con NeMo 2.7.x sin el workaround documentado (issue NVIDIA-NeMo/Speech#15658).
- Dependencia de CUDA Graphs en el decodificador TDT: si el entorno no los soporta, hay que desactivarlos manualmente.
- Los benchmarks declarados están marcados como no verificados (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VinyVan/soloni-114m-tdt-ctc-v3
- Modelo base: https://huggingface.co/RobotsMali/soloni-114m-tdt-ctc-v2
- Dataset Kunkado: https://huggingface.co/datasets/RobotsMali/kunkado
- Dataset Nyana Eval: https://huggingface.co/datasets/RobotsMali/nyana-eval
- Repositorio de código de ajuste: https://github.com/RobotsMali-AI/bambara-asr
- NVIDIA NeMo: https://github.com/NVIDIA/NeMo
- Documentación de FastConformer: https://docs.nvidia.com/deeplearning/nemo/user-guide/docs/en/main/asr/models.html#fast-conformer
- Issue de compatibilidad NeMo 2.7.x: https://github.com/NVIDIA-NeMo/Speech/issues/15658
- Script de tokenizador: https://github.com/NVIDIA/NeMo/blob/main/scripts/tokenizers/process_asr_text_tokenizer.py
