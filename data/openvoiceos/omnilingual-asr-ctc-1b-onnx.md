# OpenVoiceOS/omnilingual-asr-ctc-1b-onnx

## Resumen

Omnilingual ASR CTC 1B ONNX es la conversión a formato ONNX del modelo de reconocimiento automático del habla (ASR) OmniASR-CTC-1B de Meta Platforms, empaquetada por OpenVoiceOS para su uso con la librería `onnx-asr`. El modelo original forma parte de la familia Omnilingual ASR, que cubre más de 1600 idiomas, de los cuales más de 500 no disponían de ningún sistema de reconocimiento previo según el paper arXiv:2511.09690. Esta conversión facilita el despliegue en CPU sin dependencias de PyTorch.

Se trata de un modelo de arquitectura wav2vec2 con cabecera CTC (Connectionist Temporal Classification) y 1000 millones de parámetros, que procesa directamente formas de onda de audio a 16 kHz y emite logits sobre un vocabulario compartido de 10288 tokens. Al ser un modelo CTC puro, no está condicionado por idioma: no recibe ninguna indicación de la lengua esperada, lo que simplifica la inferencia pero introduce limitaciones en clips cortos.

La relevancia de esta ficha radica en que ofrece una alternativa ligera y portable (INT8 de 1,0 GB) para transcripción multilingüe en entornos sin GPU, con paridad exacta respecto a la implementación de referencia en FP32. Es especialmente útil para lenguas de bajos recursos como el aragonés, asturiano, sardo, ligur o napolitano, presentes en la lista de idiomas del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 con cabecera CTC |
| Parametros totales | 1000 millones (1B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; audio de entrada limitado a menos de 40 segundos |
| Tipos de cuantizacion | FP32 (3,9 GB) e INT8 dinámica (1,0 GB) |
| Idiomas soportados | más de 1600 en el modelo original; no condicionado por idioma en la variante CTC |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data`, `model.int8.onnx`) |
| Vocabulario | 10288 tokens compartidos (espacios reales, sin marcador `▁`) |
| Submuestreo | 320 muestras por frame (20 ms) |
| Entrada | `x`, float32, `[batch, num_samples]`, forma de onda cruda a 16 kHz |
| Salida | `logits`, float32, `[batch, num_frames, 10288]`, sin normalizar |
| Token en blanco | índice 0, token `<s>` |

## Arquitectura y entrenamiento

El modelo subyacente es un wav2vec2 de Meta con extractor convolucional integrado en el grafo ONNX, de modo que no se necesita ningún frontend de características externo: la forma de onda cruda a 16 kHz entra directamente en la red. La cabecera CTC emite logits por frame con un submuestreo de 320 muestras (20 ms por frame) y utiliza decodificación greedy en la práctica. El vocabulario contiene espacios reales en lugar del marcador `▁` habitual, por lo que el decodificador une tokens sin sustitución.

Los datos de entrenamiento provienen del corpus `facebook/omnilingual-asr-corpus`, según indica la model card. No se dispone de información detallada sobre el número de tokens de audio, la composición exacta del dataset ni si hubo etapas de ajuste fino con RLHF o DPO en la información proporcionada. La conversión ONNX fue realizada con sherpa-onnx por Fangjun Kuang y reempaquetada por OpenVoiceOS para el esquema de datos externos de `onnx-asr`. La verificación reportada muestra paridad exacta (12/12 coincidencias de cadena) entre el grafo ONNX FP32 y el port `Wav2Vec2ForCTC` de PyTorch en CPU.

## Capacidades

- Reconocimiento automático del habla multilingüe sobre más de 1600 idiomas en el modelo original, incluyendo lenguas de bajos recursos como aragonés, asturiano, sardo, ligur, napolitano y córnico.
- Transcripción de audio crudo a 16 kHz sin necesidad de extracción de características externa.
- Decodificación CTC greedy con vocabulario compartido de 10288 tokens.
- Ejecución en CPU mediante ONNX Runtime, con variante INT8 de 1,0 GB.
- No soporta tool calling ni function calling (es un modelo puramente ASR).
- No soporta agentes ni razonamiento multi-paso.
- No soporta visión, audio generativo ni modo thinking.
- No está condicionado por idioma: no acepta indicación de la lengua esperada.
- No produce puntuación ni mayúsculas en la mayoría de idiomas.

## Casos de uso

- Transcripción multilingüe en servidores sin GPU: el modelo INT8 de 1,0 GB se ejecuta en CPU con ONNX Runtime, lo que permite desplegar ASR en infraestructura modesta para decenas de idiomas sin coste de GPU.
- Subtitulado de contenido en lenguas minoritarias: para aragonés, asturiano, sardo o ligur, el modelo ofrece transcripción directa donde antes no existía sistema, con la salvedad de que la calidad varía según la lengua (CER de 0,044 en ligur in-domain frente a 0,335 en sardo out-of-domain).
- Procesamiento por lotes de archivos cortos: con clips de menos de 40 segundos y decodificación de una forma de onda a la vez, encaja en pipelines de transcripción de notas de voz, entrevistas cortas o mensajes.
- Preprocesamiento para pipelines de datos: transcripción automática de corpus de audio para alimentar sistemas de búsqueda, indexación o análisis posteriores, aprovechando el vocabulario compartido y la ausencia de condicionamiento de idioma.
- Verificación y control de calidad de audio: al reproducir exactamente la implementación de referencia en FP32, sirve como oráculo de comparación para validar otras conversiones o cuantizaciones.
- Integración en asistentes de voz locales: el tamaño INT8 y la ejecución en CPU permiten incrustar el modelo en dispositivos o entornos de escritorio para dictado y comandos en múltiples lenguas.
- Investigación en lenguas de bajos recursos: permite obtener transcripciones base en idiomas sin ASR previo para estudios lingüísticos o construcción de datasets, con la advertencia de revisar manualmente los resultados en lenguas débiles.

## Benchmarks y rendimiento

La model card reporta una verificación puntual (no un benchmark formal) con decodificación CTC greedy en CPU, cinco clips por idioma, CER y WER calculados tras minúsculas y eliminación de puntuación.

| Idioma | Fuente | CER FP32 | CER INT8 | WER FP32 |
|---|---|---|---|---|
| Swahili (`swh`) | FLEURS-style, Common Voice 17 `sw` | 0,052 | 0,056 | 0,133 |
| Portugués (`por`) | Common Voice 17 `pt` | 0,242 | 0,300 | 0,362 |
| Ligur (`lij`) | `facebook/omnilingual-asr-corpus` (in-domain) | 0,044 | 0,046 | 0,185 |
| Occitano (`oci`) | Common Voice 17 `oc` | 0,141 | 0,135 | 0,517 |
| Sardo (`srd`) | Common Voice 17 `sc` | 0,335 | 0,340 | 0,840 |
| Napolitano (`nap`) | `facebook/omnilingual-asr-corpus` (in-domain) | 0,521 | 0,514 | 0,796 |

Paridad frente a PyTorch (12 clips, dos por idioma, CPU, float32):

| Comparación | Resultado |
|---|---|
| ONNX FP32 vs PyTorch | 12/12 coincidencia exacta de cadena |
| ONNX INT8 vs PyTorch | 2,7 % de diferencia media de caracteres |

Velocidad (AMD Ryzen 5 7600, 6 núcleos, solo CPU, 6 hilos intra-op, máquina compartida):

| Runtime | RTF |
|---|---|
| ONNX INT8 | 0,25 – 1,05 |
| ONNX FP32 | 0,84 – 1,9 |
| PyTorch FP32 (referencia) | 0,38 media |

Las cifras de ONNX se tomaron con la máquina cargada y con optimizaciones de grafo desactivadas en FP32, por lo que deben tratarse como cotas superiores pesimistas.

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; en GPU, el grafo FP32 requiere aproximadamente 4 GB y el INT8 alrededor de 1,5 GB incluyendo overhead de runtime.
- GPU recomendadas: cualquier GPU con al menos 4 GB para FP32 (GTX 1650, RTX 3050) o 2 GB para INT8; A100 y H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU de escritorio.
- Opciones de despliegue: `onnx-asr` (requiere el fork de TigreGotico para el tipo `omnilingual-ctc`), ONNX Runtime; la conversión se generó con sherpa-onnx.
- Latencia y throughput: RTF de 0,25 a 1,05 en INT8 y de 0,84 a 1,9 en FP32 sobre Ryzen 5 7600 en CPU; en GPU se espera un RTF muy inferior a 0,1, aunque no se proporcionan mediciones.
- Restricción de batch: el grafo no acepta entrada de longitud, por lo que debe decodificarse una forma de onda a la vez.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Omnilingual ASR CTC 1B ONNX (esta ficha) | 1B | audio < 40 s | > 1600 (sin condicionamiento) | Apache 2.0 | ONNX FP32/INT8 |
| facebook/omniASR-CTC-1B (original) | 1B | audio < 40 s | > 1600 | Apache 2.0 | PyTorch |
| aadel4/omniASR-CTC-1B-v2 | 1B | audio < 40 s | > 1600 | Apache 2.0 | PyTorch (Wav2Vec2ForCTC) |
| Variantes LLM de Omnilingual ASR | no disponible | no disponible | > 1600 con condicionamiento de idioma | Apache 2.0 | no disponible |

Las variantes LLM de Omnilingual ASR permiten condicionar el idioma, a diferencia de la familia CTC, lo que las hace preferibles cuando se necesita control de la lengua de salida.

## Limitaciones y advertencias

- El audio de entrada debe ser inferior a 40 segundos; clips más largos degradan gravemente la calidad. Es necesario usar un detector de actividad de voz (VAD) para segmentar.
- No produce puntuación ni mayúsculas en la mayoría de idiomas.
- El grafo no acepta entrada de longitud, por lo que solo se decodifica una forma de onda a la vez, lo que limita el throughput en lote.
- La familia CTC no puede recibir indicación del idioma esperado; un clip corto puede decodificarse en el sistema de escritura equivocado (se documenta un caso de portugués transcrito en escritura árabe).
- Los resultados en ligur y napolitano son optimistas por ser datos in-domain del corpus de Meta; el napolitano presenta CER de 0,521 por la ortografía densa en apóstrofos y habla rápida.
- El sardo muestra un rendimiento débil out-of-domain (CER 0,335, WER 0,840) con discrepancias ortográficas frente a la referencia.
- Riesgo de sesgo y alucinación inherente a modelos ASR entrenados sobre corpus desbalanceados; no se documentan sesgos específicos en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el archivo LICENSE de Meta y atribuir los pesos a Meta Platforms, Inc.
- La verificación reportada es un spot check de cinco clips por idioma, no un benchmark representativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVoiceOS/omnilingual-asr-ctc-1b-onnx
- Modelo base: https://huggingface.co/facebook/omniASR-CTC-1B
- Paper: https://arxiv.org/abs/2511.09690
- Repositorio Omnilingual ASR de Meta: https://github.com/facebookresearch/omnilingual-asr
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Fork de onnx-asr con soporte `omnilingual-ctc`: https://github.com/TigreGotico/onnx-asr
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Port PyTorch de referencia: https://huggingface.co/aadel4/omniASR-CTC-1B-v2
- Dataset: https://huggingface.co/datasets/facebook/omnilingual-asr-corpus
