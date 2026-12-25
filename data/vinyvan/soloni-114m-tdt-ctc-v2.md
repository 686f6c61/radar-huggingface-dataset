# VinyVan/soloni-114m-tdt-ctc-v2

## Resumen

`soloni-114m-tdt-ctc-v2` es un modelo de reconocimiento automático del habla (ASR) para bambara (`bm`), desarrollado por el usuario VinyVan como ajuste fino del checkpoint `RobotsMali/soloni-114m-tdt-ctc-v0` del proyecto RobotsMali. Emplea una arquitectura híbrida FastConformer con doble decodificador TDT (Token-and-Duration Transducer) y CTC, con 114 millones de parámetros, y se distribuye en formato NeMo listo para inferencia en PyTorch.

El modelo resuelve la transcripción de voz en bambara, una lengua de Mali con recursos limitados en tecnologías del habla. A diferencia de su modelo base, esta versión no produce puntuación ni mayúsculas, ya que esos elementos estaban ausentes en los datos de ajuste fino. Su relevancia radica en que amplía la cobertura de ASR para lenguas africanas de bajos recursos con una licencia permisiva (CC-BY-4.0) y un tamaño reducido que facilita el despliegue en hardware modesto.

El ajuste se realizó con NVIDIA NeMo durante 210.000 pasos sobre el modelo base, y el autor lo describe como parte de un esfuerzo de investigación en curso, con posibles mejoras futuras y una generalización limitada entre dialectos y condiciones de habla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer híbrido con decodificadores TDT y CTC (EncDecHybridRNNTCTCBPEModel) |
| Parametros totales | 114M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; entrada de audio a 16 kHz mono) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bambara (`bm`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | checkpoint NeMo (PyTorch); tamano del repo 0.5 GB |

## Arquitectura y entrenamiento

El modelo usa una arquitectura Hybrid FastConformer-TDT-CTC. FastConformer es una versión optimizada de Conformer con downsampling convolucional depthwise-separable de factor 8. El modelo dispone de dos decodificadores independientes pero entrenados conjuntamente: un decodificador TDT autorregresivo y un decodificador convolucional con pérdida CTC.

El ajuste fino se realizó con NVIDIA NeMo durante 210.000 pasos partiendo de `RobotsMali/soloni-114m-tdt-ctc-v0`. El tokenizador se entrenó sobre las transcripciones de texto del conjunto de entrenamiento de `RobotsMali/kunkado` mediante el script de tokenización de NeMo. Los datos de evaluación y ajuste proceden del conjunto `RobotsMali/afvoices` (African Next Voices). El autor no detalla en la información disponible el número total de tokens de audio, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente a ASR).

## Capacidades

- Transcripción de voz a texto en bambara a partir de audio de 16 kHz mono (con remuestreo interno para frecuencias superiores).
- Decodificación dual: TDT (autorregresiva, con modelado de duración) y CTC (convolucional), seleccionable mediante la estrategia de decodificación de NeMo.
- Inferencia por lotes mediante `asr_model.transcribe([...])`.
- Salida como objeto hipótesis con atributo `text` que contiene la cadena de transcripción.
- No produce puntuación ni mayúsculas (ausentes en el entrenamiento).
- No dispone de tool calling, capacidades de agente, visión, audio generativo ni modo de razonamiento, por tratarse de un modelo ASR especializado.

## Casos de uso

- Transcripción de audio en bambara para archivado y documentación lingüística: el modelo convierte grabaciones de campo en texto transcrito, útil para proyectos de preservación de lenguas con pocos recursos.
- Subtitulado y accesibilidad de contenido en vídeo en bambara: integrado en un pipeline que extrae audio, lo remuestrea a 16 kHz y pasa los segmentos al modelo para generar subtítulos.
- Procesamiento de llamadas y atención ciudadana en Mali: transcripción de conversaciones telefónicas o de radio para análisis posterior, aprovechando el bajo coste de un modelo de 114M parámetros.
- Entrada de voz para aplicaciones móviles o de escritorio: dado su tamaño reducido, puede ejecutarse en dispositivos con recursos limitados para dictado o búsqueda por voz en bambara.
- Generación de datos etiquetados para entrenamiento de modelos posteriores: transcripción masiva de corpus de audio no etiquetado en bambara para ampliar datasets de ASR.
- Investigación en ASR de bajos recursos: el checkpoint sirve como línea base reproducible (NeMo 2.5.0) para experimentos de ajuste fino, comparación de decodificadores TDT frente a CTC o evaluación de técnicas de adaptación.
- Integración en sistemas de análisis de medios (radio, podcasts) en bambara: transcripción por lotes para indexación y búsqueda de contenido hablado.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en la model card:

| Conjunto de evaluacion | Metrica | Valor |
|---|---|---|
| African Next Voices (`RobotsMali/afvoices`, split test, bm) | Test WER | 28,59 % |
| African Next Voices (`RobotsMali/afvoices`, split test, bm) | Test CER | 12,95 % |
| Nyana Eval (`RobotsMali/nyana-eval`, split test, bm) | Test WER | 36,07 % |
| Nyana Eval (`RobotsMali/nyana-eval`, split test, bm) | Test CER | 20,24 % |

No se han publicado en la información disponible resultados de benchmarks comparativos con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 114M de parámetros en precisión de 32 bits el peso ocupa aproximadamente 0,45 GB, por lo que la inferencia en GPU requiere previsiblemente menos de 2 GB de VRAM incluyendo activaciones y buffers.
- GPU recomendadas: cualquier GPU NVIDIA compatible con CUDA; el autor menciona que la decodificación TDT usa CUDA Graphs por defecto, lo que puede provocar errores en algunas GPU o versiones de CUDA, en cuyo caso debe desactivarse `use_cuda_graph_decoder`.
- GPU de consumo: por el tamaño del modelo, es esperable que quepa en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090; el autor no publica mediciones concretas.
- Opciones de despliegue: NVIDIA NeMo (`nemo-toolkit['asr']`), con el que se entrenó y evalúa el modelo. No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo ASR NeMo).
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de compatibilidad: el checkpoint se creó con NeMo 2.5.0; con versiones posteriores (observado en 2.7.x) la carga puede fallar por el campo `key_phrase_items_list` del esquema de decodificación, para lo que el autor documenta un parche de configuración.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto/entrada | WER disponible | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `VinyVan/soloni-114m-tdt-ctc-v2` | 114M | FastConformer TDT+CTC | Audio 16 kHz mono | 28,59 % (afvoices bm), 36,07 % (nyana-eval bm) | CC-BY-4.0 | Hugging Face (NeMo) |
| `RobotsMali/soloni-114m-tdt-ctc-v0` (modelo base) | 114M | FastConformer TDT+CTC | Audio 16 kHz mono | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| Otros modelos ASR para bambara | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable identificado en la información disponible es el modelo base `RobotsMali/soloni-114m-tdt-ctc-v0`. La principal diferencia documentada es que la versión v2 no genera puntuación ni mayúsculas, mientras que el modelo base sí las escribe. No se dispone de datos de benchmarks de otros modelos ASR en bambara para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Generalización limitada: el autor advierte explícitamente de que el modelo puede no generalizar bien entre todas las condiciones de habla y dialectos del bambara.
- Sin puntuación ni mayúsculas: esta versión no puede producir signos de puntuación ni capitalización, por lo que no debe usarse en aplicaciones que las requieran sin un postprocesado adicional.
- Investigación en curso: el modelo forma parte de un esfuerzo de investigación activo; cabe esperar cambios y mejoras en versiones futuras, y su calidad puede no ser estable para producción sin validación previa.
- Riesgo de errores de transcripción: los WER declarados (28,59 % en afvoices y 36,07 % en nyana-eval) implican una tasa apreciable de errores, especialmente en condiciones no vistas durante el entrenamiento; no equivalen a una transcripción fiable sin revisión humana.
- Idiomas: solo soporta bambara (`bm`); no hay evidencia de capacidades multilingües.
- Licencia: CC-BY-4.0 permite uso comercial con atribución; no obstante, el autor indica que el modelo se publica principalmente con fines de investigación.
- Compatibilidad de herramientas: la carga en versiones de NeMo posteriores a 2.5.0 puede fallar sin el parche de configuración documentado; los CUDA Graphs de la decodificación TDT pueden dar errores en cierto hardware.
- Datos de cuantización y despliegue fuera de NeMo no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VinyVan/soloni-114m-tdt-ctc-v2
- Modelo base: https://huggingface.co/RobotsMali/soloni-114m-tdt-ctc-v0
- Repositorio de código de ajuste fino: https://github.com/RobotsMali-AI/bambara-asr/
- Toolkit NVIDIA NeMo: https://github.com/NVIDIA/NeMo
- Script de tokenización de NeMo: https://github.com/NVIDIA/NeMo/blob/main/scripts/tokenizers/process_asr_text_tokenizer.py
- Documentación de FastConformer en NeMo: https://docs.nvidia.com/deeplearning/nemo/user-guide/docs/en/main/asr/models.html#fast-conformer
- Issue de compatibilidad NeMo: https://github.com/NVIDIA-NeMo/Speech/issues/15658
- Dataset African Next Voices: https://huggingface.co/datasets/RobotsMali/afvoices
- Dataset Nyana Eval: https://huggingface.co/datasets/RobotsMali/nyana-eval
- Dataset Kunkado (tokenizador): https://huggingface.co/datasets/RobotsMali/kunkado
