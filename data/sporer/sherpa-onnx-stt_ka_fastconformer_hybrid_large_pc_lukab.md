# Sporer/sherpa-onnx-stt_ka_fastconformer_hybrid_large_pc_lukab

## Resumen

El modelo `Sporer/sherpa-onnx-stt_ka_fastconformer_hybrid_large_pc_lukab` es una exportación a ONNX del modelo de reconocimiento automático del habla (ASR) georgiano `lukab/ka-fastconformer`, que a su vez es un ajuste fino de `nvidia/stt_ka_fastconformer_hybrid_large_pc`. Lo publica el usuario Sporer con el objetivo de ofrecer una versión directamente desplegable con la librería sherpa-onnx, sin necesidad de depender del framework NeMo en producción. La exportación incluye únicamente la rama transducer (RNNT) del modelo original.

La arquitectura es un FastConformer híbrido con cabezal transducer, un diseño de NVIDIA que combina atención con convoluciones depthwise para reducir el coste computacional en secuencias de audio largas. El modelo está especializado en georgiano (`ka`) y se distribuye en formato ONNX en precisión fp32, con un tamaño de repositorio de 0,5 GB.

Su relevancia práctica radica en la combinación de un rendimiento superior al modelo base de NVIDIA en el conjunto FLEURS georgiano (WER 16,4 % frente a 18,2 %) con una licencia permisiva CC-BY-4.0 y un formato de despliegue ligero y portable. La advertencia del autor sobre la pérdida de precisión con cuantización int8 (WER 19,0 %) es un dato relevante para cualquier plan de despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer hibrido con cabezal transducer (RNNT); exportacion solo de la rama transducer |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, ventana dependiente del encoder Conformer) |
| Tipos de cuantizacion | solo fp32 (int8 dinamico descartado por perdida de precision) |
| Idiomas soportados | georgiano (ka) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`, `joiner.onnx`) + `tokens.txt` |

## Arquitectura y entrenamiento

El modelo es un FastConformer, una variante del Conformer que sustituye parte del mecanismo de atencion por convoluciones depthwise y reduce la resolucion temporal de las representaciones, lo que disminuye el coste de atencion cuadratico en audio largo manteniendo la precision. Sobre el encoder se monta un decodificador transducer (RNNT) con un joiner que combina representaciones acusticas y linguisticas paso a paso. La exportacion a ONNX conserva unicamente esta rama transducer, que es la que sherpa-onnx consume mediante `OfflineRecognizer.from_transducer(..., model_type="nemo_transducer")`.

El linaje de entrenamiento es: el modelo base `nvidia/stt_ka_fastconformer_hybrid_large_pc` (entrenado por NVIDIA sobre corpus multilingues y ajustado para georgiano con puntuacion y capitalizacion) fue ajustado finamente por lukab para producir `lukab/ka-fastconformer`, y Sporer realizo la exportacion ONNX con un script basado en `restore_from` + `export` de NeMo. No se dispone de informacion sobre el volumen de tokens de audio, la composicion exacta del dataset de ajuste fino ni si se aplicaron tecnicas de RLHF o DPO (no aplicables habitualmente en ASR). La innovacion tecnica destacable es la propia exportacion: preservar la precision fp32 y descartar int8 tras comprobar empiricamente la degradacion (WER 16,4 % a 19,0 %).

## Capacidades

- Reconocimiento automatico del habla en georgiano (transcripcion de audio a texto).
- Decodificacion transducer (RNNT) en modo offline, adecuada para ficheros de audio completos.
- Manejo de audio con puntuacion y capitalizacion gracias al modelo base `_pc` de NVIDIA (aunque la evaluacion FLEURS se realizo con puntuacion eliminada).
- Integracion nativa con sherpa-onnx, lo que permite despliegue en C++, Python, Android, iOS y WebAssembly.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo puramente ASR).
- No soporta vision, audio generativo ni modos de pensamiento.
- Capacidad multilingue limitada al georgiano; no se ha validado su comportamiento en otros idiomas.

## Casos de uso

- Transcripcion de reuniones y entrevistas en georgiano: el modelo procesa audio completo en modo offline con un RTF de 0,08 a 4 hilos, lo que permite transcribir una hora de audio en unos cinco minutos en CPU.
- Subtitulado de contenido audiovisual georgiano: la salida con puntuacion del modelo base facilita la generacion de subtitulos legibles sin postprocesado linguistico adicional.
- Asistentes de voz para aplicaciones moviles: al distribuirse como ONNX y ser compatible con sherpa-onnx, puede embeberse en apps Android e iOS sin servidor.
- Archivado y busqueda de grabaciones: transcripcion por lotes de archivos historicos en georgiano para indexacion y busqueda textual.
- Atencion al cliente telefonica: transcripcion de llamadas para analisis de calidad y cumplimiento, desplegable en CPU con coste bajo.
- Investigacion linguistica y corpus: generacion de transcripciones para estudios del georgiano, con la ventaja de una licencia CC-BY-4.0 que permite redistribucion con atribucion.
- Prototipado rapido en Python: integracion en pipelines con `sherpa-onnx` en pocas lineas, util para validar productos de voz antes de invertir en infraestructura.

## Benchmarks y rendimiento

Evaluacion sobre FLEURS georgiano (120 enunciados, sherpa-onnx 1.13.8, puntuacion eliminada):

| Metrica | Este modelo (fp32) | NVIDIA base | Este modelo (int8, descartado) |
|---|---|---|---|
| WER | 16,4 % | 18,2 % | 19,0 % |
| CER | 4,1 % | no disponible | no disponible |
| RTF (4 hilos) | 0,08 | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K no aplican a un modelo ASR) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,5 GB en fp32; la inferencia en GPU requiere aproximadamente 1 GB de VRAM, y en CPU el consumo de RAM es del orden de 0,5-1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060 o superior es mas que suficiente. Para alto throughput, A100 o H100 permiten procesar lotes grandes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1650, RTX 3050, RTX 4090).
- Opciones de despliegue: sherpa-onnx (C++, Python, Android, iOS, WASM), con `OfflineRecognizer.from_transducer` y `model_type="nemo_transducer"`. No se distribuye en formato GGUF ni es compatible directamente con vLLM, llama.cpp, Ollama o TGI (no es un modelo generativo de texto).
- Latencia y throughput: RTF de 0,08 con 4 hilos en CPU, es decir, unas 12,5 veces mas rapido que tiempo real; una hora de audio se transcribe en aproximadamente 5 minutos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER FLEURS-ka | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (Sporer, ONNX) | no disponible | no disponible | 16,4 % | CC-BY-4.0 | ONNX |
| lukab/ka-fastconformer (NeMo) | no disponible | no disponible | no disponible | no disponible en la informacion | NeMo |
| nvidia/stt_ka_fastconformer_hybrid_large_pc | no disponible | no disponible | 18,2 % | no disponible en la informacion | NeMo |

No se dispone de informacion sobre otros modelos ASR georgianos comparables (por ejemplo, Whisper o MMS) en la documentacion proporcionada, por lo que no se incluyen en la tabla.

## Limitaciones y advertencias

- Solo soporta georgiano; su uso en otros idiomas producira transcripciones incorrectas.
- La cuantizacion int8 degrada notablemente la precision (WER de 16,4 % a 19,0 %), por lo que el autor solo distribuye fp32, lo que limita la reduccion de memoria.
- El WER del 16,4 % implica que aproximadamente uno de cada seis caracteres o palabras se transcribe mal; no es adecuado para transcripcion legal o medica sin revision humana.
- Riesgo de alucinacion en audio ruidoso o con acentos no representados en el entrenamiento; no se han publicado evaluaciones de robustez.
- La exportacion cubre solo la rama transducer; no se incluye la rama CTC del modelo hibrido original, lo que puede limitar ciertas estrategias de decodificacion.
- Licencia CC-BY-4.0: permite uso comercial con atribucion a NVIDIA y lukab; es obligatorio incluir el credito correspondiente.
- Modelo con 0 descargas y 1 like en el momento de la ficha: no hay evidencia de validacion por parte de la comunidad.
- No se dispone de informacion sobre sesgos demograficos o dialectales en el corpus de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Sporer/sherpa-onnx-stt_ka_fastconformer_hybrid_large_pc_lukab
- Modelo base del ajuste fino: https://huggingface.co/lukab/ka-fastconformer
- Modelo original de NVIDIA: https://huggingface.co/nvidia/stt_ka_fastconformer_hybrid_large_pc
- sherpa-onnx (repositorio y documentacion): https://github.com/k2-fsa/sherpa-onnx
- NeMo (framework de exportacion): https://github.com/NVIDIA/NeMo
