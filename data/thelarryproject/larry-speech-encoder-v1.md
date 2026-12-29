# thelarryproject/larry-speech-encoder-v1

## Resumen

larry-speech-encoder-v1 es el primer modelo publicado por thelarryproject dentro de su fase 1: un codificador de unidades discretas de habla (speech unit IDs) con una cabeza CTC auxiliar de alineamiento. Lo desarrolla el propio proyecto thelarryproject y se distribuye bajo licencia CC-BY-4.0 en Hugging Face. Su proposito no es la transcripcion automatica, sino convertir audio en una secuencia de IDs discretos utiles para un decoder posterior de sintesis de voz con clonado de hablante.

Arquitectonicamente es un encoder tipo transformer con atención no causal, frontend log-mel y subsampling convolucional, capas SAN-M con FSMN en lugar de atención multi-cabeza clasica en la primera mitad del stack, una capa FSQ de cuantizacion con codebook de 15.360 codigos y una segunda pila de 6 capas transformer MHA convencionales. El modelo tiene 163.639.199 parametros totales y fue entrenado sobre unas 40.252,8 horas de audio y ~3,7 mil millones de tokens SentencePiece.

Es relevante porque propone un pipeline de datos y entrenamiento con trazabilidad legal estricta: solo datos PD, CC0 o CC-BY, y ningun modelo previo entrenado con licencias NC, ND o SA participo en el filtrado o la evaluacion. Esto lo convierte en una referencia interesante para proyectos que necesitan modelos de voz con procedencia verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder no causal con capas SAN-M (FSMN + MHA), capa FSQ y cabeza CTC |
| Parametros totales | 163.639.199 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se detallan formatos cuantizados) |
| Idiomas soportados | ingles (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo procesa audio en 5 etapas secuenciales: un frontend log-mel a 100 Hz, un frontend convolucional de subsampling que baja a 25 Hz (factor 4), una primera pila de 6 capas transformer SAN-M no causales con fusion intermedia a 12,5 Hz tras la capa 3, una capa FSQ que cuantiza en un codebook fijo de 15.360 codigos y una segunda pila de 6 capas transformer con atención multi-cabeza convencional, cerrando con una cabeza CTC sobre el vocabulario del tokenizer SentencePiece empaquetado. Las capas SAN-M sustituyen la MHA tradicional por FSMN con memoria convolucional (kernel 31 antes de la fusion y 15 despues).

El entrenamiento utilizo 40.252,8 horas de audio repartidas entre Libriheavy-large (37.000 h), Common Voice 27.0 (1.800 h), SCOTUS (~1.100 h), HiFi-TTS v1 (~289,8 h), VCTK (~39,3 h) y LJSpeech (~23,7 h), totalizando ~3,66 mil millones de tokens CTC SentencePiece. La validacion suma 206,7 horas. CV27, SCOTUS, VCTK y LibriSpeech son speaker-disjoint respecto a sus splits de entrenamiento; Libriheavy y HiFi-TTS no. No se menciona RLHF ni DPO: la cabeza CTC se entrena con la misma distribucion ponderada de datos que el resto del modelo. La implementacion es una aproximacion al codigo usado en CosyVoice2 para entrenar un tokenizer de habla similar, pero no una copia directa.

## Capacidades

- Codificacion de audio en secuencias de unit IDs discretos (codebook FSQ de 15.360 codigos) para reconstruccion de habla downstream.
- Cabeza CTC auxiliar sobre vocabulario SentencePiece, util como tarea proxy de alineamiento.
- Generacion de representaciones de habla condicionadas para decoders de clonado de voz (junto con speaker embedding, F0/harmonicos y condicionamiento opcional).
- Procesamiento de audio en ingles unicamente.
- No soporta tool calling, function calling ni uso como agente: no es un modelo de lenguaje.
- No soporta vision ni audio multimodal como entrada/salida mas alla del pipeline ASR descrito.

## Casos de uso

- Tokenizer para pipelines TTS con clonado de hablante: el modelo produce unit IDs que un decoder posterior (con speaker embedding y F0/harmonicos) convierte en habla plausible. Es el proposito declarado por el autor.
- Investigacion en representaciones discretas de habla: el codebook FSQ con perplexity 5.827 y uso del 99,9% sirve como banco de pruebas para estudiar la difusion del espacio discreto y el impacto de la cuantizacion.
- Generacion de datasets de audio con trazabilidad legal: al estar entrenado solo con PD/CC0/CC-BY y sin modelos derivados de NC/ND/SA, encaja en proyectos que exigen auditoria de procedencia.
- Evaluacion comparativa de arquitecturas SAN-M/FSMN: al exponer una implementacion de referencia, sirve para experimentos controlados sobre el efecto de FSMN frente a MHA en encoders de voz.
- Base para modelos de ASR en ingles: aunque la cabeza CTC no es el uso principal, su WER normalizado del ~5,52% ponderado permite usarlo como punto de partida y fine-tuning en dominios ingleses.
- Experimentos de re-sintesis y control prosodico: combinando los IDs generados con condicionamiento F0 y de hablante, se pueden estudiar variaciones prosodicas sobre el mismo contenido linguistico.
- Pipeline de investigacion para alineamiento CTC: como proxy task, permite validar estrategias de alineamiento sobre salidas cuantizadas antes de construir un modelo productivo.

## Benchmarks y rendimiento

Metricas publicadas por el autor (evaluacion sobre la cabeza CTC como tarea proxy, con normalizacion estilo Whisper):

| Metrica | Valor |
|---|---|
| WER normalizado ponderado (todos los datasets) | ~5,52% |
| WER normalizado CV27 | ~13,4% |
| WER normalizado HiFi-TTS-all | ~0,510% |
| WER normalizado Libriheavy test-clean-large | ~3,39% |
| WER normalizado Libriheavy test-other-large | ~6,56% |
| WER normalizado LibriSpeech ASR | ~5,00% |
| WER normalizado SCOTUS | ~4,33% |
| WER normalizado VCTK | ~1,27% |
| Perplexity del codebook FSQ | 5.827 |
| Uso del codebook FSQ | 0,999 (99,9%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es un LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 0,7 GB en safetensors, por lo que el modelo completo en fp32 ronda ~0,65 GB de pesos; en fp16/bf16 aproximadamente la mitad. Con overhead de activaciones para audio largo, se puede asumir un rango de 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB en adelante, RTX 4090) es sobrada; tambien cabe en GPUs integradas y CPU.
- Cabe en consumer GPU: si, con amplio margen.
- Opciones de despliegue: la libreria propietaria `larry` del autor; no se indica soporte en vLLM, llama.cpp, Ollama o TGI (no disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| larry-speech-encoder-v1 | 163,6 M | no disponible | CC-BY-4.0 | Hugging Face, libreria `larry` | Speech unit IDs + FSQ (15.360 codigos), solo ingles |
| CosyVoice2 speech tokenizer (referencia) | no disponible | no disponible | Apache-2.0 | Repositorio QwenAudio/CosyVoice | Referencia arquitectonica; el autor indica que es una aproximacion, no copia |
| Whisper small/medium (ASR) | 244 M / 769 M | 30 s (aprox.) | MIT / Apache-2.0 segun version | Hugging Face y repos oficiales | Enfoque ASR directo, no tokenizer de habla |
| EnCodec / DAC (codecs neuronales) | no disponible en esta ficha | no disponible | MIT / CC-BY-NC segun version | Hugging Face | Compresion de audio para reconstruccion, no disenados como tokenizer para TTS con clonado |

No hay comparativas publicadas especificas con modelos de la misma tarea en la informacion disponible.

## Limitaciones y advertencias

- La cabeza CTC no esta pensada para inferencia real: el autor advierte que usar el modelo para ASR o alineamiento CTC directo no esta soportado explicitamente, ya que la cuantizacion FSQ degrada la salida y no se ha estudiado el efecto.
- Solo ingles: no se reporta soporte multilingue.
- Riesgo de alucinacion/errores en transmision: el WER del 13,4% en Common Voice 27 es alto y refleja dominios ruidosos o con acentos; no se recomienda uso directo en produccion como ASR.
- Consentimiento de datos: el autor aclara que no obtuvo consentimiento explicito de los titulares de licencias para entrenamiento con IA; se asume consentimiento por la licencia PD/CC0/CC-BY.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero obliga a mantener la trazabilidad del modelo derivado; conviene revisar la clausula de atribucion en contextos de redistribucion.
- Tamanos y contextos de audio maximo no documentados: la longitud de contexto (en segundos de audio) no aparece en la informacion disponible, por lo que audios largos pueden requerir segmentacion.
- Dependencia de la libreria `larry`: no es una libreria estandar del ecosistema (transformers, vLLM, etc.), lo que limita su despliegue sin adaptadores propios.
- El modelo no es un LLM: no tiene capacidades de razonamiento, generacion de texto libre ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/thelarryproject/larry-speech-encoder-v1
- Repositorio del proyecto (mencionado en la model card): https://github.com/Mekadrom/larry
- CosyVoice (referencia arquitectonica): https://github.com/QwenAudio/CosyVoice
- Papers referenciados en tags: arxiv:2407.05407, arxiv:2412.10117, arxiv:2505.17589
