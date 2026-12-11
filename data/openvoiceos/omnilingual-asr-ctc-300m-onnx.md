# OpenVoiceOS/omnilingual-asr-ctc-300m-onnx

## Resumen

Omnilingual ASR CTC 300M ONNX es la conversión al formato ONNX del modelo de reconocimiento automático del habla `omniASR_CTC_300M_v2` desarrollado por Meta Platforms. Lo publica el repositorio OpenVoiceOS para su uso con la librería `onnx-asr`, empaquetando los pesos originales en un único grafo autocontenido que se ejecuta sobre ONNX Runtime sin dependencias de PyTorch. El modelo pertenece a la familia Omnilingual ASR, que cubre más de 1600 idiomas, de los cuales más de 500 no disponían de ningún sistema de reconocimiento previo según el paper arXiv:2511.09690.

La arquitectura es un encoder wav2vec2 con cabeza CTC y aproximadamente 300 millones de parámetros, la escala más pequeña que Meta liberó en la variante CTC. El grafo incluye el extractor convolucional de características, de modo que acepta directamente forma de onda cruda a 16 kHz y produce logits CTC sobre un vocabulario compartido de 10 288 tokens, con un factor de subsampling de 320 muestras por frame (20 ms).

Su relevancia práctica radica en el rendimiento en CPU: con unos 1,3 GB en FP32 o 328 MB en INT8 dinámico, corre a un RTF de 0,07-0,09 en un Ryzen 5 7600 en reposo, es decir, entre 10 y 15 veces más rápido que tiempo real, un orden de magnitud por encima de la variante de 1B. Eso lo convierte en el valor por defecto recomendado para despliegues en CPU dentro de la familia, a costa de cierta pérdida de precisión frente a escalas mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 con cabeza CTC (encoder convolucional + transformer) |
| Parametros totales | aproximadamente 300 M (escala `omniASR_CTC_300M_v2`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | audio de entrada inferior a 40 segundos; subsampling de 320 muestras por frame (20 ms) |
| Tipos de cuantizacion | FP32 (`model.onnx`, 1,3 GB) e INT8 dinamico (`model.int8.onnx`, 328 MB) |
| Idiomas soportados | mas de 1600 idiomas en la familia; lista concreta no disponible en esta ficha |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafo unico, sin datos externos) + `tokens.txt` y `config.json` |
| Vocabulario | 10 288 tokens, compartido, con espacios reales (no marcador `▁`) |
| Entrada del grafo | `x`, float32, `[batch, num_samples]`, waveform cruda a 16 kHz |
| Salida del grafo | `logits`, float32, `[batch, num_frames, 10288]`, sin normalizar |
| Token blank | indice 0, el token `<s>` |
| Seleccion de idioma | no disponible (la familia CTC no esta condicionada por idioma) |
| Tamano del repo | 1,6 GB |

## Arquitectura y entrenamiento

El modelo es un encoder wav2vec2 seguido de una cabeza de clasificacion CTC. El export ONNX integra el frontend convolucional de wav2vec2 dentro del propio grafo, por lo que no hace falta calcular features mel ni ninguna otra representacion intermedia: se le pasa la forma de onda PCM a 16 kHz y devuelve logits CTC sin normalizar. El subsampling es de 320 muestras por frame, lo que da un frame cada 20 ms, y el token blank ocupa el indice 0 del vocabulario. El vocabulario contiene espacios reales en lugar del marcador `▁` habitual en modelos tipo SentencePiece, de modo que el decodificador une tokens sin sustituciones.

El entrenamiento original corresponde a Meta, sobre el corpus `facebook/omnilingual-asr-corpus`, y se documenta en arXiv:2511.09690. La model card de esta conversion no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO; esos datos deben consultarse en el paper y en el repositorio upstream. La conversion a ONNX la realiza la herramienta sherpa-onnx de Fangjun Kuang, y la cuantizacion INT8 se aplica localmente con `onnxruntime.quantization.quantize_dynamic`, ya que el repositorio hermano INT8 de upstream no incluye pesos. No hay innovaciones de decodificacion especulativa ni attention linear: es un CTC clasico con decodificacion greedy en el ejemplo de uso.

## Capacidades

- Reconocimiento automatico del habla multilingue sobre mas de 1600 idiomas en la familia, sin necesidad de indicar el idioma de antemano.
- Transcripcion de forma de onda cruda a 16 kHz, con el frontend de features incluido en el grafo.
- Ejecucion en CPU pura mediante ONNX Runtime, sin GPU ni PyTorch.
- Cuantizacion INT8 dinamica con precision cercana a FP32 en las pruebas realizadas.
- Decodificacion CTC greedy integrada en la libreria `onnx-asr`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo ASR.
- No soporta vision ni audio mas alla de la transcripcion; no hay modo thinking.
- No hay condicionamiento por idioma en la familia CTC; para ello deben usarse las variantes LLM de Omnilingual ASR.

## Casos de uso

- Subtitulado automatico en tiempo casi real en servidores sin GPU: con RTF de 0,07-0,09 en CPU, un solo nucleo puede transcribir entre 10 y 15 flujos de audio simultaneos por hilo efectivo, lo que permite procesar emisiones en directo en hardware modesto.
- Transcripcion por lotes de archivos de audio de menos de 40 segundos: entrevistas, notas de voz o mensajes cortos se procesan con un solo pase, cortando previamente con VAD si el audio es mas largo.
- Reconocimiento en dispositivos de borde o entornos con recursos limitados: el archivo INT8 de 328 MB cabe en memoria de un mini-PC o una Raspberry Pi de gama alta y no requiere acelerador.
- Indexado y busqueda de archivos de audio en archivos corporativos: transcribir y almacenar el texto permite busqueda full-text sobre grabaciones historicas en idiomas minoritarios que carecen de sistemas comerciales.
- Preseleccion de idioma en pipelines de traduccion o analitica: aunque el modelo no condiciona por idioma, la transcripcion permite detectar el idioma a posteriori y enrutar el texto a un traductor especifico.
- Prototipado e investigacion en linguistica de bajos recursos: sirve para obtener transcripciones aproximadas de idiomas como aragones, asturiano, sardo, ligur o neapolitano, presentes en la lista de idiomas del modelo, antes de invertir en modelos mayores.
- Como componente ASR en asistentes de voz locales (por ejemplo, integrados con OpenVoiceOS): el bajo consumo y la licencia Apache-2.0 permiten distribuirlo dentro de un producto sin obligaciones de atribucion mas alla de la licencia.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar como MMLU o HumanEval, que no aplican a un modelo ASR. Si aporta una comprobacion puntual sobre cuatro clips de Common Voice 17 en dos idiomas fuera de dominio, decodificados con CTC greedy en CPU y medidos tras normalizacion NFC, minusculas y eliminacion de puntuacion:

| Clip | Idioma | Referencia | Hipotesis FP32 | CER | WER |
|---|---|---|---|---|---|
| `por_0` | Portugues | "Estamos aqui para pedir emprestado" | "estamos aqui para pedir em prestado" | 0,03 | 0,40 |
| `por_1` | Portugues | "Graças a Deus você está aqui!" | script incorrecto (arabe) | 0,93 | 1,00 |
| `swh_0` | Suajili | "Wanatokea katika Afrika kusini kwa Sahara tu, mara nyingi milimani." | "wanatokea katika afrika kusimi kwa sahara tu mara nyingi milimani" | 0,02 | 0,10 |
| `swh_1` | Suajili | "Uzito una uwiano sawa na masi." | "uzito wana waino sawa na masi" | 0,17 | 0,33 |

La cuantizacion INT8 reproduce el mismo patron que FP32 en todos los clips, incluido el fallo de script incorrecto en `por_1`, con diferencias de pocos puntos en CER y WER. Ademas, los cuatro clips de muestra de upstream (aleman, ingles, espanol y frances) transcriben correctamente tanto en FP32 como en INT8, con el mismo comportamiento que el modelo de 1B sobre esos mismos clips.

En cuanto a velocidad, medida en un AMD Ryzen 5 7600 (6 nucleos), solo CPU, 6 hilos intra-op y una maquina compartida:

| Runtime | RTF |
|---|---|
| ONNX FP32, maquina en reposo | 0,07 - 0,09 |
| ONNX FP32, maquina cargada | 0,10 - 0,43 |
| ONNX INT8, maquina cargada | 0,12 - 0,17 |

El modelo de 1B en la misma maquina cargada da RTF 0,84-1,9 en FP32, lo que confirma la ventaja de aproximadamente un orden de magnitud del 300M.

## Requisitos de hardware

- VRAM: no requiere GPU; en CPU necesita aproximadamente 1,3 GB de RAM en FP32 y unos 330 MB en INT8 para los pesos, mas el overhead del runtime.
- GPU recomendadas: no aplica; el modelo esta pensado para CPU. Si se usa GPU, cualquier tarjeta con soporte ONNX Runtime CUDA (RTX 4090, A100, H100) puede ejecutarlo, pero no se han publicado cifras de latencia en GPU.
- Cabe en cualquier GPU de consumo y en practicamente cualquier CPU moderna; el cuello de botella es el ancho de banda de memoria en INT8 y el computo en FP32.
- Opciones de despliegue: `onnx-asr` (con el tipo de modelo `omnilingual-ctc`, disponible en el fork de TigreGotico, rama `integration`), ONNX Runtime directamente, y sherpa-onnx como exportador y runtime compatible.
- Latencia y throughput: RTF de 0,07-0,09 en FP32 con la maquina en reposo, es decir, 10-15 veces mas rapido que tiempo real con 6 hilos; en INT8, RTF 0,12-0,17 con la maquina cargada. No hay mediciones publicadas en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Omnilingual ASR CTC 300M ONNX (este) | aproximadamente 300 M | audio menor de 40 s | mas de 1600 en la familia | Apache-2.0 | ONNX FP32/INT8 |
| Omnilingual ASR CTC 1B ONNX | aproximadamente 1 B | audio menor de 40 s | mas de 1600 en la familia | Apache-2.0 | ONNX FP32/INT8 |
| Whisper large-v3 | 1550 M | audio de 30 s | 99 idiomas | MIT | safetensors, GGUF, ONNX |
| Whisper small | 244 M | audio de 30 s | 99 idiomas | MIT | safetensors, GGUF, ONNX |

Frente al 1B de la misma familia, el 300M sacrifica precision por velocidad: es aproximadamente un orden de magnitud mas rapido en CPU y ocupa un tercio del espacio, por lo que se recomienda como valor por defecto salvo que un idioma concreto exija mas exactitud. Frente a Whisper small, de tamano comparable, el modelo de Meta cubre un orden de magnitud mas de idiomas pero no ofrece puntuacion ni mayusculas en la mayoria de ellos, y no admite condicionamiento por idioma en la variante CTC. Whisper large-v3 ofrece mejor precision general y salida con puntuacion, pero con 1,55 B de parametros es mucho mas costoso en CPU y cubre solo 99 idiomas.

## Limitaciones y advertencias

- El modelo acepta audio de menos de 40 segundos; los clips mas largos degradan gravemente la transcripcion, por lo que es obligatorio segmentar con VAD.
- No genera puntuacion ni mayusculas en la mayoria de idiomas.
- El grafo no acepta una entrada de longitud, por lo que hay que decodificar una waveform cada vez; no hay batching dinamico con padding.
- La familia CTC no admite condicionamiento por idioma y, como muestra la prueba con `por_1`, un clip corto o poco claro puede devolverse transcrito en un script completamente distinto (arabe en lugar de portugues). Es una limitacion conocida de upstream, no del export.
- La precision del 300M es inferior a la del 1B; si un idioma objetivo no alcanza la calidad necesaria, debe probarse la escala mayor.
- No se detallan sesgos especificos en la model card; al ser un modelo multilingue entrenado sobre corpus de habla, cabe esperar sesgos derivados de la distribucion del corpus `facebook/omnilingual-asr-corpus`, no documentados aqui.
- Riesgo de alucinacion presente en la forma de fallos de script o palabras inventadas en audio ambiguo, como evidencia el clip `por_1`.
- La licencia Apache-2.0 permite uso comercial, pero el `LICENSE` incluido es el de Meta y la atribucion corresponde a Meta Platforms como autora de los pesos; la conversion ONNX y la cuantizacion son trabajo de OpenVoiceOS y sherpa-onnx.
- El uso requiere el tipo de modelo `omnilingual-ctc`, que no esta en la version principal de `onnx-asr` sino en el fork de TigreGotico (rama `integration`), lo que anade una dependencia no estandar en produccion.
- No hay datos publicados sobre latencia en GPU ni sobre rendimiento en idiomas concretos mas alla de los cuatro clips de la verificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVoiceOS/omnilingual-asr-ctc-300m-onnx
- Modelo base: https://huggingface.co/facebook/omniASR-CTC-300M
- Version 1B de la misma conversion: https://huggingface.co/OpenVoiceOS/omnilingual-asr-ctc-1b-onnx
- Paper: https://arxiv.org/abs/2511.09690
- Repositorio de Meta Omnilingual ASR: https://github.com/facebookresearch/omnilingual-asr
- Libreria onnx-asr: https://github.com/istupakov/onnx-asr
- Fork de onnx-asr con soporte `omnilingual-ctc`: https://github.com/TigreGotico/onnx-asr
- Exportador sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Dataset de entrenamiento: https://huggingface.co/datasets/facebook/omnilingual-asr-corpus
