# Reza2kn/Shenava-Rizeh-v1.6

## Resumen

Shenava Rizeh v1.6 es un modelo de reconocimiento automatico del habla (ASR) en persian (farsi) desarrollado por Reza2kn, pensado para ejecucion offline en dispositivo. Se trata de un transductor Zipformer2 de aproximadamente 60 millones de parametros con pesos cuantizados a 4 bits que ocupan unos 34 MB, y que corre sobre CPU a traves del motor tinyasr en Android, iOS, escritorio y navegador (WASM). La version 1.6 es un promedio 50/50 entre la version 1.5 y un ajuste fino de esta sobre 641 horas adicionales centradas en recitacion de poesia persa (Ganjoor) y comentarios hablados.

El modelo resuelve el reconocimiento de voz persa en entornos con recursos muy limitados, un nicho donde los modelos grandes basados en GPU no son viables. Su relevancia actual radica en que, segun los datos de la model card, con un modelo de lenguaje persa de 4-gramas alcanza una puntuacion TT uniforme de 3.119 en el benchmark PersianASR Triple Threat (11.010 clips), superando a ElevenLabs Scribe v2 (3.141) y quedando solo por detras de tres modelos de la familia Gemini. Ademas mejora notablemente el reconocimiento de poesia, bajando el WER en Ganjoor del 18,8% al 13,7% sin LM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 transducer (RNN-T) |
| Parametros totales | ~60 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio en streaming, no de texto) |
| Tipos de cuantizacion | int4 / int8 (QAT sobre los grupos exactos de TZF); fp32, fp16 e int8 en variantes ONNX/CoreML |
| Idiomas soportados | persa (fa) y ingles (en) |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | TZF3 (.tzf), ONNX, CoreML, tract (Rust) |

## Arquitectura y entrenamiento

El modelo es un transductor Zipformer2 (arquitectura de k2-fsa/icefall, licencia Apache-2.0) entrenado con perdida RNN-T sobre vocabulario persa. La cuantizacion se aplica mediante quantization-aware training sobre los mismos grupos int4/int8 que usa el formato TZF3, y se ancla el encoder por destilacion a la version 1.5. El ajuste fino se realizo durante una epoca con AdamW y learning rate 1e-5, y los pesos finales son el promedio 50/50 entre v1.5 y el modelo ajustado, seguido de recuantizacion.

Los datos de entrenamiento del ajuste suman 641 horas: 250 horas de recitacion de poesia Ganjoor con texto verificado (tras una auditoria de 1.043 horas donde solo se conservaron fragmentos con CER <= 20%), 93 horas de comentarios hablados y anuncios transcritos con Gemini 4 Hydrogen y contrastados contra Rizeh (descartando fragmentos con discrepancia superior al 40% CER), y 149 horas de habla cotidiana de v1.5 reproducidas. La model card indica que se elimino cualquier texto de entrenamiento que compartiera una secuencia de 6 palabras con alguna frase del benchmark para evitar fuga de datos. Los modelos base originales se entrenaron principalmente con YODAS v3 (CC BY 3.0).

## Capacidades

- Reconocimiento automatico del habla en persa (farsi) en modo offline y en dispositivo.
- Soporte de streaming en las variantes sherpa-onnx, tract y CoreML.
- Reconocimiento de recitacion de poesia persa con calidad mejorada respecto a versiones anteriores.
- Deteccion de actividad de voz integrada mediante Silero VAD v5 (requerido por el motor tinyasr).
- Fusion con modelo de lenguaje KenLM 4-gramas en haz (in-beam) y soporte de hotwords mediante un parche del motor.
- Capacidad multilingue limitada: persa e ingles (codigo de idioma `fa` para persa).
- Diarizacion opcional mediante un modelo adicional de 3,5 M de parametros sobre el mismo encoder (variante Shenava-Rizeh-v1.6-Diarization).
- No dispone de generacion de texto, razonamiento, codigo ni vision: es exclusivamente un modelo ASR.

## Casos de uso

- Subtitulado y transcripcion offline en movil: el modelo cabe en 34 MB en int4 y corre en CPU, por lo que puede transcribir conversaciones en persa en Android o iOS sin conexion ni GPU.
- Aplicaciones de accesibilidad para personas con discapacidad auditiva: transcripcion en tiempo real de conversaciones presenciales en persa usando la variante en streaming.
- Dictado por voz en escritorio: integracion en editores de texto o herramientas de productividad mediante el motor tinyasr en Linux, Windows o macOS, con la opcion de anadir el LM de 43 MB para mejorar la precision.
- Transcripcion de archivo de poesia y literatura persa: el ajuste especifico en Ganjoor reduce el WER al 13,7% sin LM y al 10,6% con el LM completo, lo que lo hace adecuado para digitalizar recitales y audiolibros.
- Asistentes de voz para dispositivos con recursos limitados (IoT, Raspberry Pi): el consumo de CPU y memoria es minimo y no requiere GPU ni conexion a la nube.
- Analisis de llamadas y atencion al cliente en persa: procesamiento por lotes en servidor con el LM de 989 MB para obtener la maxima precision en la transcripcion.
- Diarizacion de reuniones: combinando el modelo con la variante Shenava-Rizeh-v1.6-Diarization se obtiene quien habla y cuando, util en actas y transcripciones multi-participante.
- Investigacion en ASR de bajos recursos: el repositorio incluye scripts de conversion TZF a PyTorch, port de fbank, tokenizer y QAT, lo que facilita reproducir o adaptar el entrenamiento.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden al benchmark PersianASR Triple Threat (11.010 clips: VisualEars-Golden-6669 en condiciones reales y FLEURS-fa-4341). La metrica TT se define como 0,6·S³ + 0,2·WER + 0,2·CER (menor es mejor).

| Modelo | TT uniforme | TT oficial | FLEURS / golden (uniforme) | WER poesia (2 h Ganjoor, sin LM) |
|---|---:|---:|---|---:|
| v1.5 + LM persa | 3.201 | 3.790 | 3,47 / 2,93 | 18,8% |
| v1.6 + LM persa | 3.119 | 3.740 | 3,47 / 2,77 | 13,7% |
| v1.5 sin LM | 3.692 | 4.397 | no disponible | no disponible |
| v1.6 sin LM | 3.623 | no disponible | no disponible | no disponible |

Rendimiento segun el modelo de lenguaje utilizado (benchmark completo y poesia Ganjoor):

| LM | Tamano | TT uniforme | WER poesia |
|---|---:|---:|---:|
| ninguno | 0 | 3.623 | 13,7% |
| `shenava-fa-lit-3gram-43mb.bin` | 43 MB | 3.240 | 11,9% |
| `shenava-fa-lit-3gram-66mb.bin` | 66 MB | 3.220 | 11,7% |
| `shenava-fa-wiki-4gram.bin` | 989 MB | 3.119 | 10,6% |

Segun la model card, con LM el modelo ocupa la posicion numero 4 del ranking uniforme, por delante de ElevenLabs Scribe v2 (3.141) y solo por detras de Gemini 4 Argon, Gemini 4 Hydrogen y Gemini 3.5 Flash.

## Requisitos de hardware

- Inferencia en CPU: el modelo int4 ocupa unos 34 MB y esta disenado para ejecutarse en CPU en Android, iOS, escritorio y navegador (WASM).
- No requiere GPU para funcionar; las variantes fp32/fp16 (ONNX, CoreML, sherpa-onnx) son algo mas pesadas pero siguen siendo muy ligeras.
- El LM completo (989 MB) esta pensado para escritorio y servidor; en movil se recomienda el LM de 43 MB o 66 MB.
- El VAD Silero v5 (ONNX) es obligatorio para el motor tinyasr y anade un consumo minimo.
- Opciones de despliegue: motor tinyasr (con parche para fusion KenLM y hotwords), sherpa-onnx (offline y streaming), tract en Rust puro, CoreML en iOS/macOS.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | TT uniforme | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shenava Rizeh v1.6 | ~60 M | no aplica (ASR) | 3.119 (con LM) | GPL-3.0-or-later | Hugging Face, tinyasr, ONNX, CoreML, tract |
| ElevenLabs Scribe v2 | no disponible | no aplica (ASR) | 3.141 | propietaria | servicio en la nube |
| Gemini 4 Hydrogen | no disponible | no aplica (ASR) | por delante de v1.6 (valor no indicado) | propietaria | servicio en la nube |
| Shenava Rizeh v1.5 | ~60 M | no aplica (ASR) | 3.201 (con LM) | GPL-3.0-or-later | Hugging Face |

La comparativa se limita a los datos del benchmark publicado por el autor; no se dispone de cifras de otros modelos ASR persa en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia GPL-3.0-or-later es copyleft: cualquier producto que integre el modelo o el motor tinyasr debe distribuirse bajo la misma licencia, lo que puede ser incompatible con software propietario.
- El modelo esta especializado en persa; el soporte de ingles existe pero no se detallan metricas de calidad para ese idioma.
- El WER en poesia sigue siendo alto (10,6%–13,7%) en comparacion con habla cotidiana, y el conjunto de test de Ganjoor puede compartir recitador con los datos de entrenamiento, segun advierte la propia model card.
- Riesgo de alucinacion en transcripcion: como todo modelo ASR, puede producir texto plausible pero incorrecto, especialmente con audio ruidoso o vocabulario fuera de dominio.
- El benchmark oficial y el uniforme difieren (3.740 frente a 3.119), por lo que conviene citar la metrica concreta al comparar.
- Las etiquetas de los datos de comentarios hablados se generaron con Gemini 4 Hydrogen y se filtraron por discrepancia con Rizeh; pueden persistir errores residuales en ese subconjunto.
- El LM completo de 989 MB no es adecuado para dispositivos moviles; las versiones compactas sacrifican parte de la ganancia en benchmark.
- No hay datos publicados de latencia ni throughput, por lo que el rendimiento en produccion debe medirse en el hardware objetivo.

## Enlaces

- Modelo principal: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6
- Version v1.5: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.5
- Variante sherpa-onnx: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-sherpa-onnx
- Variante ONNX fp16: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-ONNX-fp16
- Variante tract streaming (Rust): https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-tract-streaming
- Variante CoreML fp16: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-CoreML-fp16
- Variante CoreML iOS 15 fp16: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-CoreML-iOS15-fp16
- Variante diarizacion: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-Diarization
- Benchmark PersianASR Triple Threat: https://huggingface.co/spaces/Reza2kn/PersianASR-TrippleThreat
- Motor tinyasr: https://github.com/dkaraush/tinyasr
- Arquitectura Zipformer2 (icefall): https://github.com/k2-fsa/icefall
- Silero VAD: https://github.com/snakers4/silero-vad
- Dataset YODAS v3: https://huggingface.co/datasets/espnet/yodas3
