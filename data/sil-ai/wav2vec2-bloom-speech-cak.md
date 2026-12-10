# sil-ai/wav2vec2-bloom-speech-cak

## Resumen

wav2vec2-bloom-speech-cak es un modelo de reconocimiento automatico del habla (ASR) desarrollado por SIL AI (Summer Institute of Linguistics) y entrenado sobre el corpus Bloom Speech. Esta especializado en el idioma cak, una lengua maya hablada en Guatemala, y forma parte de una familia de modelos dirigida a lenguas de bajos recursos que rara vez cuentan con tecnologia de voz disponible. El modelo se publica bajo acceso restringido (gated) en Hugging Face.

Tecnicamente es un ajuste fino (fine-tuning) de la arquitectura wav2vec2, un transformer convolucional-recurrente disenado originalmente por Meta AI para representaciones auto-supervisadas del habla y adaptado aqui a una tarea supervisada de transcripcion. El repositorio ocupa 3,8 GB, lo que corresponde a los pesos en precision completa del backbone wav2vec2 combinados con la cabeza de clasificacion CTC.

Su relevancia radica en la cobertura linguistica: ofrece un sistema ASR funcional para una lengua con pocos hablantes y escasisimos recursos digitales, con un WER de 20,33 % y un CER de 3,62 % declarados por el autor sobre el conjunto de test de Bloom Speech. Es una pieza util para proyectos de documentacion linguistica, preservacion cultural y acceso a servicios digitales en comunidades cak.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional con cabeza CTC) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio; wav2vec2 procesa ventanas de audio, no texto) |
| Tipos de cuantizacion | no disponible (pesos publicados en precision completa, sin variantes GGUF/ONNX declaradas) |
| Idiomas soportados | cak (lengua maya de Guatemala) |
| Licencia | other (acceso restringido, requiere aceptar condiciones en Hugging Face) |
| Formato de pesos | safetensors / PyTorch (repositorio de transformers, 3,8 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2, que combina un extractor de caracteristicas convolucional sobre la forma de onda cruda con un codificador transformer que produce representaciones latentes del audio. Sobre estas representaciones se aplica una cabeza de clasificacion con perdida CTC (Connectionist Temporal Classification), que permite alinear secuencias de audio y texto sin necesidad de alineamientos foneticos previos. Es un ajuste fino supervisado a partir de un checkpoint wav2vec2 preentrenado.

El entrenamiento se realizo sobre el corpus Bloom Speech, un conjunto de datos multilingue de SIL AI orientado a lenguas de bajos recursos, en su subconjunto cak. No se dispone en la informacion proporcionada del numero de horas de audio, del volumen de tokens ni de la composicion exacta del dataset, ni de si se aplicaron etapas de RLHF o DPO (no aplicables habitualmente en ASR). El modelo fue generado con la libreria `transformers` (etiqueta `generated_from_trainer`) y registra metricas en su model-index, lo que sugiere un flujo de entrenamiento estandar con `Trainer`.

## Capacidades

- Reconocimiento automatico del habla en lengua cak a partir de audio en forma de onda.
- Transcripcion a texto con salida CTC, adecuada para audio de dominio coincidente con Bloom Speech.
- Metricas declaradas de calidad: WER 20,33 % y CER 3,62 % en test.
- No soporta tool calling ni function calling (no es un modelo de lenguaje generativo).
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada exclusivamente al idioma cak.
- No dispone de modo de razonamiento (thinking), vision ni audio generativo; su unica modalidad de entrada es audio y la de salida, texto.

## Casos de uso

- Documentacion linguistica: transcribir grabaciones de campo de hablantes de cak para crear corpus anotados y preservar la lengua, aprovechando que el modelo esta entrenado especificamente sobre este idioma.
- Subtitulado de material audiovisual comunitario: generar transcripciones automaticas de videos y entrevistas en cak para archivos culturales o educativos.
- Accesibilidad en servicios publicos: integrar el modelo en sistemas de dictado o atencion al ciudadano para hablantes de cak, reduciendo la barrera linguistica en tramites.
- Investigacion en linguistica computacional: usar el modelo como linea base para experimentos de ASR en lenguas mayas de bajos recursos y comparar con otros sistemas.
- Educacion bilingue: apoyar herramientas de aprendizaje que transcriban audio en cak y lo contrasten con texto escrito, utiles en escuelas de comunidades maya.
- Anotacion asistida de corpus: pretranscribir audio con el modelo y revisar manualmente, acelerando la creacion de datasets para futuros reentrenamientos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| Bloom Speech cak (test) | WER | 20,33 |
| Bloom Speech cak (test) | CER | 3,62 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos sobre el mismo conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 3,8 GB en precision completa; en fp32 se requieren aproximadamente 4-6 GB de VRAM, y en fp16 alrededor de 2-3 GB, segun el tamano efectivo del backbone wav2vec2 (no confirmado en la informacion).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp32; una RTX 3060, RTX 4090, A100 o H100 ofrecen margen sobrado para inferencia por lotes.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060 y superiores), aunque el dato exacto no esta confirmado.
- Opciones de despliegue: `transformers` con PyTorch, pipeline `automatic-speech-recognition`; compatible con endpoints de Hugging Face (etiqueta `endpoints_compatible`). No se declaran variantes GGUF para llama.cpp/Ollama ni soporte explicito de vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | WER (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wav2vec2-bloom-speech-cak | cak | wav2vec2 + CTC | 20,33 | other (gated) | Hugging Face, acceso restringido |
| wav2vec2-base-960h | ingles | wav2vec2 + CTC | no disponible | Apache 2.0 | Hugging Face, abierto |
| whisper-small | multilingue (99 idiomas) | transformer encoder-decoder | no disponible para cak | MIT | Hugging Face, abierto |

No se dispone de resultados de benchmarks de los modelos alternativos sobre el conjunto Bloom Speech cak, por lo que la comparacion cuantitativa directa no es posible con la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre un corpus limitado de una sola lengua, el rendimiento puede degradarse con acentos, dialectos o registros no representados en Bloom Speech.
- Riesgo de alucinacion: como todo sistema CTC, puede producir transcripciones plausibles pero incorrectas en audio ruidoso o con solapamiento de hablantes.
- Limitaciones de contexto e idioma: el modelo solo transcribe cak; no es multilingue ni admite entrada de texto.
- Restricciones de licencia: licencia "other" con acceso restringido (gated); es necesario aceptar condiciones en Hugging Face y verificar los terminos antes de cualquier uso comercial.
- Caveat para produccion: las metricas del model-index no estan verificadas de forma independiente y el WER del 20 % implica una tasa de error considerable para aplicaciones sensibles; se recomienda revision humana o postprocesado.
- No se declaran cuantizaciones ni formatos alternativos, lo que limita el despliegue en entornos sin PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sil-ai/wav2vec2-bloom-speech-cak
- Dataset Bloom Speech: https://huggingface.co/datasets/sil-ai/bloom-speech
- Organizacion SIL AI: https://huggingface.co/sil-ai
- Paper original de wav2vec2 (referencia de arquitectura): https://arxiv.org/abs/2006.11477
