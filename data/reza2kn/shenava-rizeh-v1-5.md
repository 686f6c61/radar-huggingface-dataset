# Reza2kn/Shenava-Rizeh-v1.5

## Resumen

Shenava Rizeh v1.5 es un modelo de reconocimiento automático del habla (ASR) especializado en persa (farsi), desarrollado por Reza2kn como un ajuste fino del modelo bilingüe `en-fa` del motor tinyasr. Se trata de un transductor Zipformer2 de aproximadamente 60 millones de parámetros, almacenado con pesos cuantizados a 4 bits en un fichero de 34 MB, diseñado para ejecutarse íntegramente en CPU sin necesidad de GPU en Android, iOS, escritorio y navegador mediante WebAssembly.

El modelo resuelve el problema de la transcripción de voz offline en persa con recursos mínimos, un caso históricamente mal cubierto por los sistemas ASR comerciales. Para ello, el autor partió del modelo original de tinyasr (el motor que impulsa la transcripción en dispositivo de Telegram) y lo ajustó sobre unas 149 horas de audio persa etiquetado por profesores automáticos (ElevenLabs Scribe v2) y verificado por un segundo profesor, seguido de un promediado de pesos 50/50 con el original para preservar sus capacidades previas.

La relevancia actual del modelo radica en su relación entre calidad y coste computacional: con solo 60M de parámetros y 34 MB de pesos, mejora sustancialmente al modelo base en el benchmark PersianASR Triple Threat y conserva capacidades de inglés heredadas del modelo bilingüe original. Su licencia GPL-3.0 y su formato propietario TZF3 condicionan, no obstante, su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 (transductor RNN-T) |
| Parametros totales | 60M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de streaming, sin ventana declarada) |
| Tipos de cuantizacion | int4 e int8 (formato TZF3); pesos PyTorch en precisión completa para icefall |
| Idiomas soportados | Persa (fa) e ingles (en) |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | TZF3 (tinyasr), ONNX (VAD), PyTorch state dict (.pt), KenLM binario (LM opcional) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Zipformer2 de k2-fsa/icefall, un transductor RNN-T con atención basada en convoluciones y mecanismos de downsampling por etapas, pensado para inferencia de baja latencia y streaming. Los pesos se extrajeron del formato TZF original mediante un mapeo de tensores 1:1 hacia icefall, verificado porque la salida greedy es idéntica a la del motor Rust. El ajuste fino se realizó con entrenamiento consciente de cuantización (QAT), con pesos falsamente cuantizados a los mismos grupos int4/int8 del formato TZF, pérdida RNN-T sobre el vocabulario persa y un ancla de destilación sobre la salida del codificador del modelo original congelado. Se entrenaron 2 épocas con AdamW y tasa de aprendizaje 1e-5.

Los datos de entrenamiento (149 horas) provienen de audiolibros de Telegram verificados por profesor, el corpus Tarjoman y NasleMana, etiquetados con ElevenLabs Scribe v2 y verificados por un segundo profesor; las etiquetas conservan puntuación y medios espacios. El modelo final es el promedio 0.5·original + 0.5·ajustado, recuantizado a TZF. El modelo base original se entrenó principalmente con YODAS v3 (ESPnet, CC BY 3.0). Se incluye además un modelo de lenguaje KenLM de 4-gramas (corpus RaahNaameh más Wikipedia persa, con las frases del benchmark eliminadas) para fusión superficial opcional en el decodificador.

## Capacidades

- Reconocimiento de voz en persa con puntuación y medios espacios preservados en la salida.
- Reconocimiento de voz en inglés heredado del modelo bilingüe original.
- Inferencia en streaming y offline sobre CPU, sin GPU.
- Ejecución multiplataforma mediante el motor tinyasr: Android, iOS, escritorio y navegador (WASM).
- Detección de actividad de voz integrada mediante Silero VAD v5 (ONNX).
- Fusión superficial opcional con KenLM de 4-gramas (parámetros α 0.2, β 1.5) mediante un parche al motor.
- Soporte de hotwords (listas de palabras con peso) para sesgar el reconocimiento hacia vocabulario específico.
- No dispone de tool calling, capacidades de agente, visión ni audio más allá del propio ASR.

## Casos de uso

- Transcripción offline en aplicaciones móviles: integración como reemplazo directo del fichero `en-fa.tzf` en cualquier app basada en tinyasr, con inferencia en CPU y 34 MB de pesos, adecuado para dispositivos de gama baja sin GPU.
- Subtitulado y notas de voz en persa: el modelo procesa audio a 16 kHz y genera transcripciones con puntuación, útil para apps de mensajería o grabación que necesiten privacidad total al no enviar audio a la nube.
- Procesamiento por lotes de archivos de audio: el CLI `tbench_fz` permite transcribir listas TSV de ficheros WAV con múltiples hilos, apropiado para digitalizar archivos de audiolibros o entrevistas.
- Sesgo de vocabulario en dominios específicos: mediante hotwords se puede priorizar terminología médica, jurídica o nombres propios en la transcripción, útil en dictado especializado.
- Mejora de precisión con modelo de lenguaje: en aplicaciones donde la latencia no es crítica, la fusión con el KenLM de 4-gramas reduce el error en comparación con la decodificación sin LM, adecuado para transcripción de reuniones o conferencias.
- Reconocimiento bilingüe persa-inglés: al conservar el inglés del modelo original, sirve para contenidos mixtos frecuentes en comunidades persa-hablantes, como charlas técnicas con términos en inglés.
- Aplicaciones web sin instalación: la compilación a WASM permite ofrecer transcripción en el navegador sin backend, útil para demos o herramientas de accesibilidad.

## Benchmarks y rendimiento

Resultados del benchmark PersianASR Triple Threat (11.010 clips: VisualEars-Golden-6669 + FLEURS-fa-4341). Triple Threat = 0.6·S³ + 0.2·WER + 0.2·CER; menor es mejor.

| Modelo | Tamano | TT uniforme | TT oficial |
|---|---|---:|---:|
| tinyasr `en-fa` original, sin LM | 60M int4 | 4.136 | 4.875 |
| Shenava Rizeh v1.5, sin LM | 60M int4 | 3.692 | 4.397 |
| tinyasr `en-fa` + LM persa | 60M int4 + LM | 3.375 | 3.932 |
| Shenava Rizeh v1.5 + LM persa | 60M int4 + LM | 3.201 | 3.790 |
| Shenava Rizeh v1.0 + LM (anterior) | 32M | 5.454 | 6.719 |

Con el LM, v1.5 ocupa la posición 4 del ranking, solo por detrás de Gemini 4 Argon, Gemini 3.5 Flash y ElevenLabs Scribe v2. En la mitad de validación no usada para ajuste, v1.5 + LM obtiene 3.674 frente a 3.834 del original + LM. En inglés, sobre el conjunto dummy de LibriSpeech, el WER es 8.3 frente a 7.8 del original.

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia en CPU. El fichero de pesos ocupa 34 MB (int4) y el repositorio completo 1.3 GB (incluye pesos PyTorch, LM y utilidades).
- GPU recomendadas: no aplica; el motor tinyasr está optimizado para CPU.
- GPU de consumo: irrelevante, ya que no necesita GPU; funciona en CPU de móviles, escritorio y navegador.
- Opciones de despliegue: motor tinyasr (Rust) en Android, iOS, escritorio y WASM; CLI `tbench_fz` para lotes; pesos `.pt` para icefall/Zipformer2 si se desea servir con herramientas k2.
- Latencia y throughput: no disponibles en la información proporcionada; el modelo está descrito como de baja latencia y apto para streaming, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | TT oficial | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shenava Rizeh v1.5 + LM | 60M int4 | no disponible | 3.790 | GPL-3.0 | Hugging Face |
| tinyasr `en-fa` + LM | 60M int4 | no disponible | 3.932 | GPL-3.0 | Hugging Face / GitHub |
| Shenava Rizeh v1.0 + LM | 32M | no disponible | 6.719 | GPL-3.0 | Hugging Face |
| ElevenLabs Scribe v2 | no disponible | no disponible | mejor que v1.5 en el ranking | propietaria | API comercial |
| Gemini 3.5 Flash | no disponible | no disponible | mejor que v1.5 en el ranking | propietaria | API comercial |

La comparación con modelos comerciales solo está disponible a través del ranking del benchmark PersianASR Triple Threat, donde los Gemini y Scribe v2 superan a v1.5 en precisión pero requieren conexión y no ofrecen ejecución en dispositivo.

## Limitaciones y advertencias

- Licencia GPL-3.0-or-later: si se distribuye una aplicación que incorpore el modelo, debe publicarse el código fuente bajo la GPL; esto excluye su uso en productos propietarios cerrados.
- El modelo está especializado en persa; el inglés conserva un WER de 8.3 en LibriSpeech dummy, ligeramente peor que el original (7.8).
- Riesgo de alucinación y errores en vocabulario poco frecuente, aunque el ajuste incluyó un conjunto dirigido a palabras raras; no se publican métricas específicas por dominio.
- Las etiquetas de entrenamiento provienen de un profesor automático (ElevenLabs Scribe v2) verificado por un segundo profesor, por lo que los sesgos y errores sistemáticos de esos sistemas pueden haberse transferido al modelo.
- El formato TZF3 es propietario del motor tinyasr; la integración con otros frameworks requiere convertir los pesos `.pt` a icefall.
- La fusión con KenLM y las hotwords requieren aplicar un parche al motor tinyasr y compilar el CLI, lo que añade complejidad de despliegue.
- No se publican cifras de latencia, throughput ni consumo de memoria en inferencia.
- El modelo fue creado y actualizado en diciembre de 2026 según los metadatos; conviene verificar la vigencia de la información.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.5
- Motor tinyasr: https://github.com/dkaraush/tinyasr
- Benchmark PersianASR Triple Threat: https://huggingface.co/spaces/Reza2kn/PersianASR-TrippleThreat
- Arquitectura Zipformer2 (icefall): https://github.com/k2-fsa/icefall
- Silero VAD: https://github.com/snakers4/silero-vad
- Dataset YODAS v3: https://huggingface.co/datasets/espnet/yodas3
