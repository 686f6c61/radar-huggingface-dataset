# Reza2kn/Shenava-Rizeh-v1.6-CoreML-fp16

## Resumen

Shenava-Rizeh-v1.6-CoreML-fp16 es la exportación a Core ML (formato ML Program, compatible con iOS 16 y macOS 13 o superior) del modelo de reconocimiento automático del habla Shenava Rizeh v1.6, desarrollado por Reza2kn. Se trata de un sistema ASR de tipo Zipformer2 RNN-T (transducer) de aproximadamente 60 millones de parámetros, especializado en persa (farsi) y con soporte secundario de inglés. El modelo base está pensado para ejecutarse en entornos de bajos recursos, y esta variante concreta empaqueta el encoder, el decoder y el joiner en paquetes `.mlpackage` para su despliegue nativo en dispositivos Apple.

La relevancia de esta ficha radica en que permite ejecutar ASR de calidad en el propio dispositivo (on-device) en iPhone, iPad y Mac, sin depender de servicios en la nube. La model card reporta una mejora sustancial respecto a la versión anterior (v1.5): en el benchmark completo "Uniform Triple Threat" con tinyasr y KenLM (beam 16) pasa de 3.201 a 3.119, y en el conjunto de poesía (Poetry WER, Ganjoor reservado, sin LM) baja del 18,8% al 13,7%.

El modelo mantiene la misma interfaz que la exportación Core ML de la v1.5, por lo que se presenta como una actualización directa (drop-in) para aplicaciones ya integradas. La licencia es GPL-3.0, heredada de tinyasr, lo que condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 RNN-T (transducer: encoder + decoder + joiner) |
| Parametros totales | ~60 M (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | audio de hasta 30 s por ventana (entrada fija 3000 frames fbank) |
| Tipos de cuantizacion | fp16 (encoder fp16 con reducciones, softmax y norms en fp32) e int4 (bloques de 32) |
| Idiomas soportados | persa (fa) e ingles (en) |
| Licencia | GPL-3.0 |
| Formato de pesos | Core ML `.mlpackage` (ML Program); repo de 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un transducer RNN-T con encoder Zipformer2. La exportación Core ML se divide en tres submodelos: `encoder.mlpackage`, `decoder.mlpackage` y `joiner.mlpackage`, más un pequeño bucle RNN-T implementado en la aplicación. El encoder recibe una entrada `x` float32 de forma (1, 3000, 80) correspondiente a características fbank zero-padded a 30 segundos, junto con `x_lens` int32 que indica el número real de frames; el padding se enmascara de forma exacta. La salida `encoder_out` tiene forma (1, 748, 512) y ya viene proyectada para el joiner, junto con `encoder_out_lens`. El decoder recibe `y` int32 (1, 2) con los dos últimos tokens (inicialmente [0, 0]) y devuelve `decoder_out` (1, 512). El joiner produce `logit` (1, 2080) y aplica un enmascaramiento de los ids 32 a 1055 (bloque de inglés); el token blank es 0 y se permiten como máximo 3 símbolos por frame.

Las características acústicas son kaldi fbank con muestras en [-1, 1]: ventana de 25 ms y paso de 10 ms, ventana povey, pre-énfasis 0.97, dither 0, FFT de 512 puntos, 80 bins mel de 20 a 7600 Hz, logaritmo y `snip_edges=false`. La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si hubo RLHF o fine-tuning con DPO; esa información no está disponible en la documentación proporcionada. La innovación técnica destacable es la propia exportación: el encoder fp16 mantiene en fp32 las reducciones, softmax y normalizaciones para preservar precisión, y se valida contra el modelo PyTorch fp32 sobre un clip de referencia de 30 s en un Mac con chip M2.

## Capacidades

- Reconocimiento automático del habla (ASR) para persa, con soporte de inglés.
- Transcripción de audio de hasta 30 segundos por ventana mediante entrada fbank preprocesada.
- Decodificación RNN-T con bucle propio en la aplicación (máximo 3 símbolos por frame).
- Inferencia en dispositivo (on-device) en iOS 16 / macOS 13 o superior mediante Core ML.
- Ejecución en CPU, GPU y Neural Engine (ANE) según la unidad de cómputo seleccionada.
- Variante int4 pensada para reducir el tamaño de la aplicación cuando el espacio es crítico.
- Capacidad de diarización de hablantes mediante un encoder derivado (`encoder_spk.mlpackage`) disponible en el repositorio Shenava-Rizeh-v1.6-Diarization.
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso: es un modelo puramente acústico.

## Casos de uso

- Transcripción de voz en aplicaciones iOS nativas: integración de los tres `.mlpackage` y del bucle RNN-T para dictado offline en iPhone o iPad, sin enviar audio a servidores externos y con la privacidad que ello implica.
- Subtitulado y notas de voz en macOS: uso del encoder fp16 con `.cpuAndGPU` para obtener latencia baja (64 ms por 30 s en GPU del M2 según la model card) en herramientas de escritorio.
- Asistentes de voz para persa: el modelo transcribe comandos y consultas en farsi con un WER competitivo en el benchmark interno, adecuado para interfaces conversacionales básicas.
- Aplicaciones de accesibilidad: dictado y transcripción en tiempo real para usuarios con movilidad reducida, aprovechando la ejecución on-device y la ausencia de cuota de API.
- Procesamiento por lotes de archivos de audio: uso del modelo en macOS para transcribir grabaciones de hasta 30 s por segmento, por ejemplo entrevistas o podcasts, con la variante int4 si el tamaño del binario es prioritario.
- Diarización de reuniones: combinación con `encoder_spk.mlpackage` del repositorio de diarización para identificar quién habla en cada segmento, útil en actas automáticas de reuniones en persa.
- Investigación en ASR de bajos recursos: el modelo sirve como referencia reproducible para comparar exportaciones Core ML frente a PyTorch fp32, ya que incluye `run_coreml.py` y `reference/` como comprobación de paridad.

## Benchmarks y rendimiento

| Metrica | v1.6 | v1.5 |
|---|---|---|
| Uniform Triple Threat (tinyasr + KenLM, beam 16) | 3.119 | 3.201 |
| Poetry WER (Ganjoor reservado, sin LM) | 13,7% | 18,8% |

Rendimiento de la exportación Core ML en un Mac con M2 sobre un clip de referencia de 30 s:

| Fichero | Tamano | Error vs fp32 | Tokens identicos | CPU / GPU / ALL (ms por 30 s) |
|---|---|---|---|---|
| `encoder.mlpackage` (fp16) | 150 MB | 0,08% (GPU, ALL), 0,5% (CPU), 0,1% (ANE) | si, en toda unidad de computo | 238 / 64 / 144 |
| `encoder-int4.mlpackage` (int4, bloques de 32) | 70 MB | 8,3% (cuantizacion) | si, en toda unidad de computo | 228 / 730 / 833 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que se trata de un modelo ASR y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra de VRAM; el modelo esta pensado para memoria unificada de dispositivos Apple. El encoder fp16 ocupa 150 MB y el int4 70 MB, mas decoder y joiner.
- GPU recomendadas: no aplica GPU dedicada; el destino son chips Apple (M1, M2 y posteriores) y el Neural Engine de iPhone/iPad.
- Cabe en cualquier dispositivo Apple compatible con iOS 16 / macOS 13; la variante int4 requiere iOS 18.
- Opciones de despliegue: Core ML (ML Program) con `.cpuAndGPU` recomendado para velocidad; el paquete int4 no es aceptado por el compilador del ANE y Core ML recurre a CPU/GPU. Existen otras variantes del mismo modelo para sherpa-onnx (offline y streaming, fp32/int8/int4), ONNX fp16, tract-streaming en Rust puro y tinyasr (`.tzf` int4 para CPU/WASM).
- Latencia: en M2, 64 ms por 30 s de audio en GPU con fp16; 238 ms en CPU; 144 ms con `.ALL`. La variante int4 es notablemente mas lenta (730 ms en GPU, 833 ms con `.ALL`).
- Throughput: no se proporciona una cifra de throughput agregado; la latencia por clip de 30 s es el dato disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Shenava-Rizeh-v1.6-CoreML-fp16 | ~60 M | 30 s por ventana | fa, en | GPL-3.0 | Core ML | Exportacion on-device para Apple |
| Shenava-Rizeh-v1.6 (base) | ~60 M | 30 s por ventana | fa, en | GPL-3.0 | `.tzf` int4, tinyasr | Motor CPU/WASM, incluye KenLM y codigo de entrenamiento |
| Shenava-Rizeh-v1.6-sherpa-onnx | ~60 M | 30 s por ventana | fa, en | GPL-3.0 | ONNX fp32/int8/int4 | Offline y streaming |
| Shenava-Rizeh-v1.6-tract-streaming | ~60 M | no disponible | fa, en | GPL-3.0 | Rust puro | Streaming sin dependencias de Python |
| Shenava-Rizeh-v1.6-Diarization | ~63,5 M (encoder + 3,5 M) | 30 s por ventana | fa, en | GPL-3.0 | Core ML | Anade salida de caracteristicas de hablante |

No se dispone de datos de benchmarks comparativos con modelos ASR de terceros en la informacion proporcionada; las unicas comparaciones publicadas son internas entre versiones (v1.5 frente a v1.6).

## Limitaciones y advertencias

- Licencia GPL-3.0: su integracion en aplicaciones propietarias puede obligar a liberar el codigo bajo la misma licencia; revisar implicaciones legales antes de uso comercial.
- Modelo especializado en persa; el soporte de ingles existe pero los ids 32 a 1055 se enmascaran en el joiner, por lo que el rendimiento en ingles no esta documentado.
- Ventana maxima de 30 s por inferencia; audios mas largos requieren segmentacion externa.
- El WER en poesia (13,7%) sigue siendo alto en terminos absolutos; el dominio literario es especialmente dificil.
- La cuantizacion int4 introduce un error del 8,3% frente a fp32 y no se ejecuta en el Neural Engine, con latencia mucho mayor; no es adecuada si prima la precision o la velocidad.
- Riesgo de alucinacion y errores de transcripcion en audio ruidoso, con acentos no estandar o con solapamiento de hablantes; no se documentan sesgos especificos.
- No es un modelo de lenguaje: no soporta generacion de texto libre, razonamiento, codigo ni tool calling.
- La model card no detalla la composicion del dataset de entrenamiento ni posibles sesgos demograficos o dialectales; esa informacion no esta disponible.

## Enlaces

- [Hugging Face: Reza2kn/Shenava-Rizeh-v1.6-CoreML-fp16](https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-CoreML-fp16)
- [Modelo base: Shenava-Rizeh-v1.6](https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6)
- [Shenava-Rizeh-v1.6-sherpa-onnx](https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-sherpa-onnx)
- [Shenava-Rizeh-v1.6-ONNX-fp16](https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-ONNX-fp16)
- [Shenava-Rizeh-v1.6-tract-streaming](https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-tract-streaming)
- [Shenava-Rizeh-v1.6-CoreML-iOS15-fp16 (streaming)](https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-CoreML-iOS15-fp16)
- [Shenava-Rizeh-v1.6-Diarization](https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-Diarization)
