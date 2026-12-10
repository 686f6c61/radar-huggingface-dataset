# tawankri/typhoon-asr-streaming-115m-coreml

## Resumen

Typhoon ASR Streaming 115M (Core ML) es una conversion no oficial al formato Core ML del modelo de reconocimiento automatico del habla en tailandes `typhoon-ai/typhoon-asr-streaming-115m`. El modelo original, desarrollado por Typhoon AI y afinado a partir de `scb10x/typhoon-asr-realtime` (SCB DataX), que a su vez deriva de `nvidia/stt_en_fastconformer_transducer_large` (NVIDIA), implementa un sistema ASR en streaming con arquitectura FastConformer-RNNT de 115 millones de parametros. Esta version Core ML permite ejecutar el modelo de forma nativa en macOS 15 o superior, con pesos en FP16 y un tamano de repositorio de 0,2 GB.

La relevancia de esta conversion radica en que traslada un modelo ASR de tailandes pensado para inferencia en servidor (PyTorch/NeMo) a un entorno de dispositivo Apple, con decodificacion por chunks en tiempo real y cache de encoder entre llamadas. Segun la model card, en un Apple M1 con 8 GB el encoder tarda 13,39 ms por llamada en CPU (pico de 77 MB) y 31,16 ms en GPU (199 MB), con una tasa de error de caracteres (CER) de 15,39 y 15,14 respectivamente sobre 100 clips del split de test de FLEURS Thai.

El modelo esta pensado para aplicaciones de dictado, transcripcion en vivo y asistentes de voz en tailandes sobre hardware Apple. La licencia es CC BY 4.0, heredada del modelo original, y la conversion no cuenta con el respaldo de los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-RNNT (encoder Conformer con atencion cache-aware + prediction network + joint network) |
| Parametros totales | 115 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (streaming por chunks; chunk 13 / left 2 = 1,04 s por paso) |
| Tipos de cuantizacion | FP16 (unica variante publicada); INT8 convertida y probada pero no publicada por superar el limite de CER |
| Idiomas soportados | tailandes (th) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML ML Program (`.mlpackage`), FP16; front-end log-mel en `Assets/frontend.bin`; tokenizer/vocabulario incluidos |

## Arquitectura y entrenamiento

El modelo original es un sistema ASR en streaming basado en FastConformer con decodificador RNNT (transducer). El encoder procesa el audio por chunks con atencion cache-aware: la conversion fija la configuracion oficial de demo (chunk 13, left 2, equivalente a 1,04 s por paso) y expone dos funciones, `first` y `next`, con formas estaticas; la cache del encoder la transporta el llamante entre invocaciones. La prediction network y la joint network se agrupan en un unico grafo de paso greedy (`step.mlpackage`). El front-end log-mel no forma parte de los grafos y se distribuye como asset separado (`Assets/frontend.bin`).

La conversion se realizo con coremltools 9.0, ML Program, objetivo minimo macOS 15 y computo FP16. Los pesos originales no se han modificado ni reentrenado. Se convirtio y probo una variante INT8 (cuantizacion `linear_symmetric` por canal de salida via `optimize.coreml`), pero no se publico porque en GPU su CER superaba en 0,32 al FP16, por encima del limite de 0,3 fijado por el autor. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni tecnicas de RLHF/DPO del modelo original en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla en tailandes en modo streaming, decodificando chunk a chunk.
- Transcripcion en tiempo real con latencia de paso de 1,04 s (configuracion chunk 13 / left 2).
- Ejecucion nativa en macOS 15 o superior mediante Core ML.
- Inferencia en CPU (recomendada) o GPU; no compatible con el Neural Engine en esta conversion (el encoder multifuncion no carga con `.cpuAndNeuralEngine`).
- Salida de texto con normalizacion VISAI aplicada en la evaluacion (port en Swift del normalizador).
- No soporta tool calling, function calling, agentes, vision, audio mas alla de la entrada de voz ni capacidades multilingues: solo tailandes.

## Casos de uso

- Dictado en vivo en aplicaciones macOS: el modelo decodifica audio por chunks de 1,04 s y puede integrarse en un flujo de captura de microfono que llame alternativamente a las funciones `first` y `next`, manteniendo la cache del encoder entre pasos.
- Transcripcion de reuniones en tailandes en local: al ejecutarse en CPU con 77 MB de pico de memoria, cabe en un Mac con 8 GB y permite procesar audio sin enviar datos a la nube.
- Subtitulado en tiempo real de contenido audiovisual en tailandes: la latencia de 13 ms por paso en CPU deja margen para el postprocesado y la renderizacion de subtitulos.
- Asistentes de voz embebidos en macOS: el modelo puede alimentar un pipeline de comandos por voz en tailandes con inferencia on-device, sin dependencia de servicios externos.
- Herramientas de accesibilidad: transcripcion de voz a texto para usuarios tailandeses con baja latencia y consumo de memoria reducido en equipos Apple.
- Prototipado e investigacion en ASR tailandes: al ser una conversion reproducible con `model.json` que detalla ficheros, tamanos y sha256, sirve como base para comparar el rendimiento de Core ML frente a PyTorch/NeMo en el mismo conjunto de clips.
- Aplicaciones de notas de voz con transcripcion diferida: el modelo puede procesar grabaciones por segmentos en un Mac de gama baja, dado su reducido footprint.

## Benchmarks y rendimiento

Resultados sobre 100 clips del split de test de FLEURS Thai (`google/fleurs` th_th, CC BY 4.0), CER tras el normalizador VISAI. "Original" se refiere al modelo original en PyTorch/NeMo sobre CPU Linux, con los mismos clips y scorer.

| Variante | Unidad de computo | CER original | CER Core ML | Encoder ms p50 | Ops en ANE | Memoria pico MB |
|---|---|---|---|---|---|---|
| fp16 | GPU | 15,40 | 15,14 | 31,16 | - | 199 |
| fp16 | CPU | 15,40 | 15,39 | 13,39 | - | 77 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM/memoria: pico de 77 MB en CPU y 199 MB en GPU para la variante FP16; el repositorio completo ocupa 0,2 GB.
- GPU recomendadas: no se especifican modelos concretos; la model card reporta resultados en un Apple M1 de 8 GB.
- Compatibilidad con hardware consumer: si, cabe en cualquier Mac con macOS 15 o superior y 8 GB de RAM; no se documenta soporte para iPhone/iPad.
- Unidad de computo recomendada: `.cpuOnly` (encoder 13 ms por llamada); `.cpuAndGPU` tambien funciona (31 ms); `.cpuAndNeuralEngine` no carga el encoder multifuncion ("functionName must be nil").
- Opciones de despliegue: Core ML (coremltools 9.0, ML Program); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: 13,39 ms p50 por paso de encoder en CPU y 31,16 ms en GPU; con pasos de 1,04 s el modelo puede sostener decodificacion en tiempo real con holgura.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Formato | Licencia | Contexto/streaming |
|---|---|---|---|---|---|
| tawankri/typhoon-asr-streaming-115m-coreml | 115 M | tailandes | Core ML (FP16) | CC BY 4.0 | streaming, chunk 1,04 s |
| typhoon-ai/typhoon-asr-streaming-115m | 115 M | tailandes | PyTorch/NeMo | CC BY 4.0 | streaming, cache-aware |
| scb10x/typhoon-asr-realtime | no disponible | tailandes | PyTorch/NeMo | CC BY 4.0 | streaming en tiempo real |
| nvidia/stt_en_fastconformer_transducer_large | no disponible | ingles | NeMo | CC BY 4.0 | no streaming (modelo base) |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento de las alternativas mas alla de la relacion de derivacion.

## Limitaciones y advertencias

- Conversion no oficial: no esta afiliada ni respaldada por los autores originales de Typhoon ASR.
- Solo reconoce tailandes; no soporta otros idiomas.
- El Neural Engine no es compatible con esta conversion; hay que usar CPU o GPU.
- La variante INT8 no se publica por superar el limite de CER en GPU (0,32 por encima del FP16 frente al umbral de 0,3).
- El front-end log-mel no esta incluido en los grafos Core ML y debe gestionarse por separado (`Assets/frontend.bin`).
- El repositorio original no incluye fichero LICENSE; la licencia CC BY 4.0 se declara en esta conversion junto con la atribucion.
- Riesgo de alucinacion y errores de transcripcion inherente a los modelos ASR; el CER reportado es de 15,14-15,39 sobre FLEURS Thai, lo que implica un margen de error apreciable en produccion.
- No se documentan sesgos especificos ni composicion del dataset de entrenamiento en la informacion disponible.
- "Typhoon" es una marca registrada de su titular; el uso del nombre en la conversion no implica endorsement.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tawankri/typhoon-asr-streaming-115m-coreml
- Modelo base: https://huggingface.co/typhoon-ai/typhoon-asr-streaming-115m
- Modelo del que deriva el base: https://huggingface.co/scb10x/typhoon-asr-realtime
- Modelo NVIDIA de origen: https://huggingface.co/nvidia/stt_en_fastconformer_transducer_large
- Dataset de evaluacion FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
