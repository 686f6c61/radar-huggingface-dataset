# thelarryproject/larry-speech-encoder

## Resumen

`thelarryproject/larry-speech-encoder` es un modelo de codificacion de unidades de voz (speech unit ID encoder) desarrollado por thelarryproject, un proyecto centrado en construir modelos entrenados exclusivamente con datos de dominio publico, CC0 o CC-BY. El modelo no es un sistema de reconocimiento automatico del habla orientado a produccion: su objetivo real es convertir audio en secuencias de codigos discretos procedentes de una capa FSQ con un libro de codigos de 15.360 entradas, pensadas para alimentar un decodificador posterior de sintesis de voz con clonacion de hablante.

La arquitectura combina un frontend log-mel, subsampling convolucional a 25 Hz, un primer bloque de 6 capas transformer con atencion FSMN (estilo SAN-M) que reduce a 12,5 Hz tras la capa 3, la capa de cuantizacion FSQ y un segundo bloque de 6 capas transformer con atencion multi-cabeza tradicional. La cabeza CTC es solo una tarea auxiliar (proxy) de alineamiento durante el entrenamiento, con 163.639.199 parametros totales y 0,7 GB de peso en safetensors.

Su relevancia actual no reside en el rendimiento ASR, sino en la trazabilidad de licencias: el autor documenta que todo el pipeline de datos y filtrado evita material ND, NC o SA, lo que convierte al modelo en un candidato interesante para entornos con requisitos estrictos de procedencia de datos. Es un modelo de fase 1 del proyecto, con solo 74 descargas y 1 like en el Hub a fecha de actualizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido no causal: frontend log-mel, conv subsampling 4x (100 Hz a 25 Hz), 6 capas encoder SAN-M con FSMN y merge a 12,5 Hz, capa FSQ (codebook 15.360), 6 capas transformer MHA y cabeza CTC |
| Parametros totales | 163.639.199 (metadatos del Hub); 163.618.694 segun model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (repositorio de 0,7 GB) |

## Arquitectura y entrenamiento

El modelo procesa audio mediante un frontend log-mel para pasar despues por un subsampling convolucional que reduce la tasa de 100 Hz a 25 Hz. El primer stack contiene 6 capas transformer no causales de estilo SAN-M, que emplean atencion FSMN con memoria convolucional (kernel 31 antes del merge y 15 despues) en lugar de atencion multi-cabeza clasica; tras la tercera capa se aplica un merge adicional que baja la resolucion a 12,5 Hz. A continuacion, una capa FSQ cuantiza la representacion en un espacio fijo de 15.360 codigos, seguida de 6 capas transformer MHA no causales y de una cabeza CTC sobre el vocabulario del tokenizador SentencePiece empaquetado mas un token blank. La model card indica que la implementacion es una aproximacion propia al tokenizador de voz de CosyVoice2, no una copia directa de su codigo.

El entrenamiento utilizo 40.252,8 horas de audio de 7 conjuntos, destacando 37.000 horas de Libriheavy-large, 1.800 de Common Voice 27.0, 1.100 de thelarryproject/scotus, 289,8 de HiFi-TTS v1, 39,3 de VCTK y 23,7 de LJSpeech; la validacion suma 206,7 horas. CV27, scotus, VCTK y LibriSpeech son disjuntos por hablante respecto de sus splits de entrenamiento, mientras que Libriheavy y HiFi-TTS comparten hablantes entre train y validacion. En total se procesaron 3.658.563.934 tokens CTC de SentencePiece. No se mencionan fases de RLHF ni DPO. El autor advierte que el consentimiento explicito de los titulares originales para entrenamiento con IA no se obtuvo y que la conformidad con PD/CC0/CC-BY se asume.

## Capacidades

- Tokenizacion de voz en unidades discretas: produce secuencias de codigos FSQ de un codebook de 15.360 entradas, con perplejidad de 5.827 y uso del 99,9% de codigos en una pasada completa de validacion.
- Extraccion de caracteristicas de habla para reconstruccion por un decodificador posterior (unit IDs mas representacion de hablante y condicionamiento F0/armonicos).
- Reconocimiento automatico del habla solo como tarea proxy mediante la cabeza CTC (decodificacion greedy), no como uso soportado.
- Entrada de audio en ingles; no se documentan capacidades multilingues.
- No se documentan tool calling, function calling, agentes ni modos de razonamiento.
- No se documentan capacidades de vision, audio generativo propio ni thinking mode.

## Casos de uso

- Investigacion sobre tokenizadores de voz: usar la salida FSQ como representacion intermedia para comparar con otros speech tokenizers (por ejemplo, enfoques tipo CosyVoice2) y estudiar la difusion del espacio de codigos.
- Pipeline de sintesis de voz con clonacion de hablante: conectar los unit IDs del encoder con un decodificador que reciba ademas embeddincs de hablante y condicionamiento F0, tal como describe la model card.
- Estudio de linaje de datos en IA: emplear el modelo como referencia auditable en proyectos que exigen demostrar que ni los datos ni los filtros provienen de licencias NC, ND o SA.
- Investigacion academica sobre atencion FSMN en encoders de habla: analizar el efecto del kernel 31/15 y del merge a 12,5 Hz frente a atencion multi-cabeza convencional.
- Extraccion de caracteristicas para analisis prosodico o de contenido en corpus en ingles, aprovechando la resolucion temporal de 12,5 Hz de la salida.
- Base para experimentos de alineamiento CTC en entornos controlados: la cabeza CTC permite estudiar alineamientos sobre el conjunto de validacion, aceptando la perdida de precision que introduce la cuantizacion.
- Evaluacion de robustez por dominio: los splits de validacion cubren dominios muy distintos (Common Voice, SCOTUS, VCTK, HiFi-TTS, Libriheavy) y permiten medir el comportamiento de los codigos por tipo de audio.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a metricas internas del proyecto, no a benchmarks estandar comparables.

| Metrica | Valor |
|---|---|
| WER normalizado (whisper-style) ponderado en validacion | ~5,52% |
| WER normalizado / common-voice 27 | ~13,4% |
| WER normalizado / hifi-tts-all | ~0,510% |
| WER normalizado / libriheavy-test-clean-large | ~3,39% |
| WER normalizado / libriheavy-test-other-large | ~6,56% |
| WER normalizado / librispeech-asr | ~5,00% |
| WER normalizado / scotus | ~4,33% |
| WER normalizado / vctk | ~1,27% |
| Perplejidad del codebook FSQ | 5.827 (maximo teorico 15.360) |
| Uso del codebook | 0,999 |

La model card matiza que estas cifras miden unicamente el rendimiento de la tarea proxy CTC y que la capa de cuantizacion probablemente degrada el rendimiento ASR de forma medible; no se ha realizado ningun estudio especifico al respecto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 163,6 millones de parametros en fp32 el peso ronda los 0,65 GB y en fp16 los 0,33 GB, a lo que se suman los estados intermedios de audio y las capas de atencion (estimacion propia, no publicada).
- GPU recomendadas: no disponible en la documentacion.
- Encaje en GPU de consumo: por tamano de pesos, previsiblemente cabe en cualquier GPU consumer moderna con 4 GB o mas de VRAM; el autor no aporta cifras de consumo.
- Opciones de despliegue: la libreria indicada es `larry`, con soporte de safetensors; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thelarryproject/larry-speech-encoder | 163,6 M | No disponible | Tokenizador de voz con cabeza CTC proxy | CC-BY-4.0 | Hugging Face |
| CosyVoice2 speech tokenizer (referencia citada) | No disponible | No disponible | Tokenizador de voz | Apache-2.0 (codigo) | GitHub QwenAudio/CosyVoice |
| Alternativas ASR comparables | No disponible | No disponible | ASR | No disponible | No disponible |

El propio autor senala que su implementacion es una aproximacion al codigo de entrenamiento del tokenizador de voz de CosyVoice2. No se dispone de otros modelos comparables con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no esta pensado para ASR ni para alineamiento CTC en produccion; la cabeza CTC es una tarea auxiliar y la cuantizacion FSQ degrada la precision de forma no cuantificada.
- El WER ponderado de ~5,52% corresponde a decodificacion greedy con normalizacion estilo Whisper; en Common Voice 27 sube a ~13,4%, lo que indica peor comportamiento en audio menos controlado.
- Solo soporta ingles; no hay datos de otros idiomas.
- No se documentan sesgos especificos, pero el entrenamiento se concentra en Libriheavy-large (37.000 de 40.252,8 horas), lo que puede infrarrepresentar acentos y condiciones de grabacion distintas a las de lectura de audiolibros.
- Riesgo de alucinacion no evaluado en el modelo; no obstante, la perplejidad del codebook (5.827 sobre 15.360) indica un espacio de codigos relativamente difuso, lo que puede afectar la fidelidad de la reconstruccion posterior.
- La licencia es CC-BY-4.0, por lo que el uso comercial es posible con atribucion; sin embargo, el autor reconoce que no obtuvo consentimiento explicito de los titulares y asume conformidad con las licencias PD/CC0/CC-BY, lo que traslada riesgo legal al usuario.
- Las particiones de validacion de Libriheavy y HiFi-TTS comparten hablantes con train, por lo que sus cifras de WER pueden ser optimistas.
- No hay informacion sobre cuantizacion, longitud de contexto ni requisitos de despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelarryproject/larry-speech-encoder
- Repositorio del proyecto: https://github.com/Mekadrom/larry
- Diagrama de linaje: https://huggingface.co/thelarryproject/larry-speech-encoder-v1/resolve/main/docs/provenance.png
- Codigo de referencia CosyVoice: https://github.com/QwenAudio/CosyVoice
- Papers citados en los tags: arxiv:2407.05407, arxiv:2412.10117, arxiv:2505.17589
