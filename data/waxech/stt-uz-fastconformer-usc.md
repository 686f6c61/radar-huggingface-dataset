# Waxech/stt-uz-fastconformer-usc

## Resumen

Waxech/stt-uz-fastconformer-usc es un modelo de reconocimiento automatico del habla (ASR) para uzbeko, obtenido por ajuste fino del modelo preentrenado nvidia/stt_uz_fastconformer_hybrid_large_pc sobre un subconjunto del Uzbek Speech Corpus (USC) del ISSAI. Lo desarrolla el usuario Waxech en el marco de un proyecto de curso universitario (COE025, Proyecto 3) y su codigo esta publicado en GitHub. El modelo resuelve la transcripcion de audio en uzbeko con una calidad superior a la del modelo de partida en el dominio del corpus de entrenamiento.

La arquitectura es un FastConformer hibrido con dos cabezas de decodificacion (transducer y CTC) que comparten el mismo codificador y tokenizador. Se entreno sobre 27.144 clips (23,9 horas tras limpieza) durante 27 epocas, seleccionando la mejor epoca (21) por WER sobre una muestra fija de 1000 clips de desarrollo. La salida es texto en minusculas y sin puntuacion, coherente con el texto de entrenamiento.

Es relevante para quien necesite ASR en uzbeko de codigo abierto con pesos NeMo listos para usar, aunque su alcance es limitado: un unico idioma, un dominio acotado y una licencia heredada del modelo base que conviene verificar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer hibrido (encoder Conformer con atencion submuestreada) con cabezas transducer y CTC |
| Parametros totales | no disponible (el modelo base es "large"; el numero exacto no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | uzbeko (uz) |
| Licencia | no disponible; se remite a la licencia del modelo base nvidia/stt_uz_fastconformer_hybrid_large_pc |
| Formato de pesos | .nemo (checkpoint NeMo, ~0,5 GB en el repo) |

## Arquitectura y entrenamiento

El modelo parte de nvidia/stt_uz_fastconformer_hybrid_large_pc (revision cd32f63d620a7b0cb461ed00ecfc45c852eb0bef) y conserva su tokenizador sin cambios. El ajuste fino entrena simultaneamente ambas cabezas del modelo hibrido: la transducer (decodificador RNN-T sobre el encoder) y la CTC. El encoder es un FastConformer, variante de Conformer con submuestreo de la secuencia de entrada para reducir el coste computacional en audio largo, si bien la model card no detalla profundidad, dimensiones ni mecanismos de atencion concretos.

Los datos de entrenamiento proceden de un subconjunto por hablante del split de entrenamiento del Uzbek Speech Corpus (ISSAI), con 27.144 clips y 23,9 horas tras los pasos de limpieza del autor. Se uso una tasa de aprendizaje de 0,0004 seleccionada sobre el conjunto de desarrollo, 27 epocas en total y seleccion del mejor checkpoint por WER sobre una muestra fija de 1000 clips de dev (epoca 21). No se menciona uso de RLHF, DPO ni decodificacion especulativa; los resultados publicados corresponden a decodificacion greedy sin modelo de lenguaje.

## Capacidades

- Transcripcion de voz a texto en uzbeko, con dos modos de decodificacion seleccionables: transducer (por defecto) y CTC.
- Salida en minusculas y sin puntuacion, alineada con el formato del texto de entrenamiento.
- Manejo de audio de duracion variable propio de la arquitectura FastConformer (submuestreo de la secuencia de entrada).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo puramente ASR.
- No se documentan capacidades multilingues: solo uzbeko.
- No se documentan capacidades de vision, audio mas alla de ASR ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion de reuniones y entrevistas en uzbeko: el modelo convierte grabaciones de audio en texto plano, adecuado para actas o busquedas posteriores sobre el contenido hablado.
- Subtitulado automatico de contenido audiovisual en uzbeko: genera transcripciones base que despues se pueden segmentar y sincronizar con el video.
- Analisis de corpus orales para investigacion linguistica: permite convertir el Uzbek Speech Corpus u otros audios en texto para estudios foneticos o lexicos.
- Sistemas de dictado y notas de voz: integrado en una aplicacion, transcribe mensajes de voz de usuarios uzbekoparlantes.
- Indexacion y busqueda de archivos de audio: la transcripcion habilita busqueda por palabras clave sobre archivos de voz de archivos o call centers.
- Prototipado de asistentes de voz en uzbeko: sirve como componente ASR en un pipeline que combine transcripcion con un LLM para respuestas.
- Evaluacion comparativa de modelos ASR en uzbeko: util como referencia de ajuste fino sobre el modelo de NVIDIA en el dominio del USC.

## Benchmarks y rendimiento

Resultados publicados en la model card (decodificacion greedy, sin modelo de lenguaje, texto normalizado):

| Modelo / cabeza | Conjunto | WER | CER |
|---|---|---|---|
| Transducer (C4a) | USC dev | 11,60 % | 3,93 % |
| CTC (C4b) | USC dev | 12,46 % | 3,78 % |
| Modelo base, transducer (A8) | USC dev | 14,26 % | 5,01 % |
| Modelo base, CTC (A9) | USC dev | 15,97 % | 5,22 % |
| Transducer (C4a) | USC test | 11,40 % | 3,41 % |
| CTC (C4b) | USC test | 12,27 % | 3,32 % |
| Modelo base, transducer (A8) | USC test | 12,09 % | 3,66 % |
| Modelo base, CTC (A9) | USC test | 13,10 % | 3,62 % |

No se han publicado resultados en otros benchmarks (p. ej. FLEURS, Common Voice) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el checkpoint ocupa ~0,5 GB en disco y el modelo base es de clase "large", por lo que la inferencia en fp32 requiere del orden de varios GB de VRAM.
- GPU recomendadas: no especificadas en la model card; por tamano, una GPU consumer reciente (RTX 3060/4070 o superior) deberia poder ejecutar la inferencia.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del checkpoint, aunque no se confirma en la documentacion.
- Opciones de despliegue: NeMo (restore_from sobre el archivo .nemo) y, en su caso, exportacion a otros runtimes no documentada; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM, no a ASR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | WER (USC test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Waxech/stt-uz-fastconformer-usc | uzbeko | FastConformer hibrido (transducer + CTC) | 11,40 % (transducer) | heredada del modelo base | Hugging Face, NeMo |
| nvidia/stt_uz_fastconformer_hybrid_large_pc | uzbeko | FastConformer hibrido (transducer + CTC) | 12,09 % (transducer) | ver model card de NVIDIA | Hugging Face, NeMo |
| Otros modelos ASR en uzbeko | uzbeko | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio acotado: el ajuste fino se hizo sobre un subconjunto del Uzbek Speech Corpus, por lo que el rendimiento fuera de ese dominio (ruido, acentos, otros registros) no esta medido.
- Salida sin puntuacion ni mayusculas, lo que limita su uso directo en productos que requieran texto formateado.
- Un solo idioma: no transcribe audio en otros idiomas ni mezclas de idiomas.
- Riesgo de alucinacion y errores en audio con ruido, solapamiento de hablantes o vocabulario especializado; no se documentan medidas de mitigacion.
- Licencia no disponible en la model card: se remite a la del modelo base, por lo que el uso comercial debe verificarse contra la licencia de nvidia/stt_uz_fastconformer_hybrid_large_pc.
- Proyecto de curso con 25 descargas y sin mantenimiento documentado; no hay garantias de soporte ni actualizaciones.
- No se documentan sesgos por genero, edad o dialecto del uzbeko.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Waxech/stt-uz-fastconformer-usc
- Modelo base: https://huggingface.co/nvidia/stt_uz_fastconformer_hybrid_large_pc
- Codigo del proyecto: https://github.com/ata-sesli/nlp-project-3
- Dataset Uzbek Speech Corpus (ISSAI): https://huggingface.co/datasets/issai/Uzbek_Speech_Corpus
