# wq2012/voicefilter-lite

## Resumen

VoiceFilter-Lite (`wq2012/voicefilter-lite`) es una coleccion de checkpoints preentrenados de un sistema de mejora de voz y extraccion de hablante objetivo (target-speaker extraction) disenado como frontend de reconocimiento automatico del habla (ASR). Lo desarrolla wq2012 y se distribuye bajo licencia Apache-2.0 con la libreria `vflite`. El modelo recibe una mezcla de audio ruidosa y un audio de enrolamiento del hablante objetivo, y devuelve una senal limpia del hablante seleccionado, eliminando ruido, otras voces, reverberacion y eco de extremo lejano.

Los checkpoints se entrenaron desde cero en JAX/Flax sobre corpus publicos de voz, ruido y respuestas al impulso de sala (RIR), y se exportaron a ONNX (FP32 e INT8) y TFLite (INT8) sin dependencia de JAX en inferencia. La familia cubre varias arquitecturas: Conformer causal y no causal, LSTM causal, variantes de mascara compleja (CRM) frente a mascara magnitud universal, y una variante V2 con cancelacion conjunta de eco acustico (Joint-AEC). Los modelos causales operan en streaming con retardos bajos y ocupan entre 5,2 MB y 9,0 MB en INT8, lo que permite ejecucion en CPU y dispositivos de borde.

Su relevancia actual radica en que es un componente de preprocesado agnostico al ASR: la model card reporta mejoras de WER consistentes sobre cuatro motores ASR distintos (Sherpa-ONNX Zipformer, NVIDIA Nemotron-Speech-Streaming 0.6B, Whisper `large-v3-turbo` y Qwen3-ASR-0.6B) en un conjunto de prueba de 360 enunciados y 9 condiciones acusticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (causal y no causal) y LSTM; codificadores de hablante FlaxSpeaker, WeSpeaker-R34, CAM++, ECAPA y variantes destiladas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de flujo de audio por tramas, no de contexto textual) |
| Tipos de cuantizacion | FP32 e INT8 |
| Idiomas soportados | no disponible (el procesado de voz es independiente del idioma; los corpus de entrenamiento incluyen LibriSpeech, MLS, VCTK, MUSAN, OpenSLR-28 y, en variantes `*_full`, VoxCeleb1 y CN-Celeb1) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (FP32/INT8) y TFLite (INT8) |

Datos adicionales relevantes:

| Aspecto | Valor |
|---|---|
| Tamano del repositorio | 0,6 GB |
| Tamano ONNX por checkpoint | Entre 5,2 MB y 9,0 MB en INT8; entre 9,4 MB y 33,0 MB en FP32 segun variante |
| Tipo de tarea | Mejora de voz, extraccion de hablante objetivo, cancelacion de eco acustico |
| Entrada | Mezcla de audio + audio de enrolamiento del hablante objetivo |
| RTF en CPU | Entre 0,244 y 0,952 segun variante (tabla de la model card) |
| Libreria | `vflite` (`pip install vflite`) |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2027-01-01 |
| Pipeline de Hugging Face | no disponible |

## Arquitectura y entrenamiento

La familia combina dos bloques: un extractor de caracteristicas del hablante (speaker encoder) y una red de separacion que predice una mascara aplicada sobre la mezcla. Las variantes principales usan Conformer en configuracion causal (streaming) o no causal (offline), con dos enfoques de mascara: Complex Ratio Mask (CRM), que actua sobre parte real e imaginaria de la STFT, y Universal Magnitude Mask, que actua solo sobre la magnitud. Existe tambien una variante LSTM causal mas ligera (9,4 MB FP32 / 7,2 MB INT8) y una variante Mel-128 no causal especifica para ASR basados en caracteristicas Mel de 128 bandas (18,1 MB FP32 / 5,2 MB INT8).

La V2 introduce cancelacion conjunta de eco acustico (Joint-AEC), tratando la senal de extremo lejano como fuente de interferencia adicional. En la esquema A se emplea un codificador de hablante dedicado (FlaxSpeaker o WeSpeaker-R34); en la esquema B se usan codificadores destilados (WeSpeaker-R34, CAM++, ECAPA) para reducir coste. El entrenamiento fue desde cero en JAX/Flax; la model card no detalla el numero de tokens, horas de audio, composicion exacta de los datasets ni si se aplicaron etapas de RLHF/DPO (no aplicables a un modelo de separacion de audio). La cuantizacion a INT8 se realizo para exportacion a ONNX y TFLite.

Los checkpoints se dividen en dos niveles de licencia de datos: los `*_perm` (permisivos, aptos para uso comercial) entrenados solo con LibriSpeech, MLS, VCTK, MUSAN y OpenSLR-28; y los `*_full` (investigacion multi-corpus), que anaden VoxCeleb1 y CN-Celeb1 exclusivamente como interferentes y fuentes de eco de extremo lejano.

## Capacidades

- Extraccion de hablante objetivo a partir de un audio de enrolamiento: aisla la voz del hablante seleccionado dentro de una mezcla con multiples voces.
- Mejora de voz y reduccion de ruido en condiciones de SNR variable.
- Supresion de reverberacion mediante modelado con respuestas al impulso de sala (RIR).
- Cancelacion de eco acustico de extremo lejano (variante V2 Joint-AEC).
- Procesado en streaming con arquitecturas causales, adecuado para ASR en tiempo real.
- Procesado offline con arquitecturas no causales para mayor calidad cuando la latencia no es critica.
- Compatibilidad como frontend agnostico con motores ASR diversos: Sherpa-ONNX Streaming Zipformer (80-fbank), NVIDIA Nemotron-Speech-Streaming 0.6B (128-Mel, 160 ms), Whisper `large-v3-turbo` (128-Mel) y Qwen3-ASR-0.6B (128-Mel).
- Ejecucion en CPU y en dispositivos de borde mediante ONNX y TFLite INT8.
- Deteccion de hablante ausente: la model card reporta metricas de falsos positivos con hablante ausente (Absent FA, por enunciado), entre 3,24 y 9,69 segun variante.
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades multimodales: es un componente de senal de audio.

## Casos de uso

- **Preprocesado de ASR en tiempo real en dispositivos de borde**: las variantes causales en INT8 (8,1 MB) con RTF en CPU de 0,344 a 0,952 se pueden incrustar delante de un ASR de streaming como Zipformer o Nemotron-Speech-Streaming para reducir el WER de 46,83 % (sin procesar) a 27,80 % (V1 Conformer CRM causal) en la prueba de 9 condiciones.
- **Llamadas con manos libres y cancelacion de eco**: la variante V2 Joint-AEC Conformer CRM causal (29,5/8,1 MB) modela el eco de extremo lejano junto con el ruido y las voces interferentes, reduciendo el WER de Zipformer de 46,83 % a 28,69 %.
- **Sistemas de reunion con multiples hablantes**: con un audio de enrolamiento del participante objetivo, el modelo aisla su voz para transcripcion selectiva; Absent FA de 5,27 por enunciado en la variante causal permissiva permite filtrar segmentos sin el hablante objetivo.
- **Transcripcion offline de grabaciones con ruido**: las variantes no causales (Conformer CRM no causal, WER 26,68 % en Zipformer; 20,98 % en Whisper) son adecuadas cuando se procesa audio ya grabado y se prioriza calidad sobre latencia.
- **Integracion con Whisper para dictado o subtitulado**: la variante Mel-128 no causal (5,2 MB INT8) trabaja directamente sobre caracteristicas Mel de 128 bandas, compatible con Whisper `large-v3-turbo`, reduciendo el WER de 29,03 % a 27,96 % en ese motor.
- **Frontend para asistentes de voz con altavoz**: el modelo ataca ruido de fondo y reverberacion de sala; STOI pasa de 0,757 (sin procesar) a 0,812 con la variante CRM causal y SI-SDRi mejora en +4,64 dB.
- **Pipelines de investigacion en separacion de voz**: las variantes `*_full` con VoxCeleb1 y CN-Celeb1 como interferentes sirven para estudiar robustez frente a voces reales de multiples dominios, aunque con restricciones de uso comercial derivadas del nivel de datos.

## Benchmarks y rendimiento

La model card publica una matriz verificada sobre un conjunto de prueba de 360 enunciados en 9 condiciones acusticas, evaluada con cuatro motores ASR. WER en porcentaje (menor es mejor); Absent FA en falsos positivos por enunciado (menor es mejor); SI-SDRi en dB (mayor es mejor); STOI (mayor es mejor); CPU RTF (menor es mejor).

| Modelo / sistema | Zipformer WER | Nemotron WER | Whisper WER | Qwen3 WER | Absent FA (w/utt) | SI-SDRi (dB) | STOI | ONNX FP32/INT8 (MB) | CPU RTF |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Oracle Clean | 4,55 | 3,64 | 4,66 | 2,89 | 0,25 | -- | -- | -- | -- |
| Unprocessed (Noisy) | 46,83 | 51,24 | 29,03 | 46,80 | 13,83 | -- | 0,757 | -- | -- |
| V1 Conformer CRM (Causal, Perm.) | 27,80 | 28,36 | 17,02 | 19,05 | 5,27 | +4,64 | 0,812 | 29,4/8,1 | 0,445 |
| V1 Conformer CRM (Non-Causal, Perm.) | 26,68 | 29,94 | 20,98 | 21,94 | 9,69 | +4,99 | 0,809 | 29,4/8,1 | 0,699 |
| V1 Conformer Univ.-Mag (Causal, Perm.) | 36,53 | 41,21 | 28,07 | 32,91 | 3,24 | +0,86 | 0,735 | 29,4/8,1 | 0,748 |
| V1 Conformer Univ.-Mag (Non-Causal, Perm.) | 35,38 | 44,21 | 28,23 | 36,98 | 4,29 | +1,08 | 0,745 | 29,4/8,1 | 0,488 |
| V1 Conformer Mel-128 (Non-Causal, Perm.) | -- | -- | 27,96 | 34,23 | 4,20 | -- | -- | 18,1/5,2 | 0,244 |
| V1 LSTM Univ.-Mag (Causal, Perm.) | 32,81 | 37,73 | 21,89 | 29,84 | 5,36 | +1,80 | 0,762 | 9,4/7,2 | 0,330 |
| V1 Conformer CRM (Causal, Full) | 27,83 | 29,06 | 17,34 | 19,99 | 5,08 | +4,67 | 0,816 | 29,4/8,1 | 0,717 |
| V2 Joint-AEC Conformer CRM (Causal, Full) | 28,69 | 32,49 | 19,24 | 23,12 | 4,58 | +4,24 | 0,801 | 29,5/8,1 | 0,344 |
| V1 Scheme-A FlaxSpeaker (Causal) | 25,39 | 26,22 | 17,15 | 17,80 | 5,56 | +5,12 | 0,822 | 33,0/9,0 | 0,952 |
| V1 Scheme-A WeSpeaker-R34 (Causal) | 31,50 | 32,83 | 18,25 | 23,33 | 7,00 | +4,03 | 0,806 | 33,0/9,0 | 0,754 |
| V1 Scheme-B Distilled WeSpeaker-R34 | 30,64 | 32,38 | 20,34 | 21,81 | 5,32 | +3,78 | 0,795 | 29,4/8,1 | 0,595 |
| V1 Scheme-B Distilled WeSpeaker-CAM++ | 31,47 | 31,82 | 21,03 | 23,28 | 5,91 | +3,62 | 0,789 | 29,6/8,2 | 0,756 |
| V1 Scheme-B Distilled WeSpeaker-ECAPA | 33,21 | 34,28 | 21,78 | 25,72 | 5,08 | +3,24 | 0,781 | 29,4/8,1 | 0,712 |

Lectura clave de la tabla: la mejor combinacion global es V1 Scheme-A FlaxSpeaker causal (WER de 25,39 % en Zipformer, 26,22 % en Nemotron, 17,15 % en Whisper y 17,80 % en Qwen3; SI-SDRi +5,12 dB), a costa de un RTF de 0,952 en CPU y 9,0 MB en INT8. Las variantes CRM causales (8,1 MB INT8) ofrecen un equilibrio calidad/coste con RTF de 0,445 en la version permissiva. Las variantes Univ.-Mag son notablemente peores en WER (36,53 % en Zipformer) pero presentan menos falsos positivos con hablante ausente (3,24) y menor coste (LSTM a 7,2 MB). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- **VRAM/RAM estimada para inferencia**: al margen de los pesos (entre 5,2 MB y 9,0 MB en INT8; entre 9,4 MB y 33,0 MB en FP32), el consumo depende de las caracteristicas de audio; la model card reporta RTF en CPU, lo que indica que la inferencia es viable en CPU sin GPU. Tamano exacto de activaciones: no disponible.
- **GPU recomendadas**: no disponible en la model card. Dado que la inferencia es en CPU con RTF entre 0,244 y 0,952, cualquier GPU consumer (por ejemplo RTX 4090) o incluso CPU de portatil seria sobrada en memoria; no se publican medidas en GPU.
- **Cabe en GPU consumer**: si, con holgura en cualquier GPU consumer, y tambien en CPU y dispositivos de borde.
- **Opciones de despliegue**: ONNX Runtime (FP32 e INT8) mediante `vflite.ONNXVoiceFilterLite`, TFLite (INT8), y libreria Python `vflite` (`pip install vflite`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de audio).
- **Latencia y throughput**: RTF en CPU de 0,244 (V1 Conformer Mel-128 no causal, 5,2 MB INT8) hasta 0,952 (V1 Scheme-A FlaxSpeaker causal, 9,0 MB INT8). Mejor RTF (mas bajo) en variantes ligeras: 0,244 a 0,344. Latencia absoluta en milisegundos: no disponible.

## Comparativa con modelos similares

La model card no incluye comparativas con sistemas externos de separacion de voz como DeepFilterNet, Demucs o SepFormer; la unica comparativa disponible es frente a la senal sin procesar y el audio limpio de referencia. Se resumen las alternativas internas de la propia familia:

| Variante | WER Zipformer (%) | WER Whisper (%) | SI-SDRi (dB) | STOI | ONNX INT8 (MB) | CPU RTF | Licencia de datos |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| V1 Conformer CRM (Causal, Perm.) | 27,80 | 17,02 | +4,64 | 0,812 | 8,1 | 0,445 | Permisiva, comercial |
| V1 Scheme-A FlaxSpeaker (Causal) | 25,39 | 17,15 | +5,12 | 0,822 | 9,0 | 0,952 | No especificada en la model card |
| V1 LSTM Univ.-Mag (Causal, Perm.) | 32,81 | 21,89 | +1,80 | 0,762 | 7,2 | 0,330 | Permisiva, comercial |
| V1 Conformer Mel-128 (Non-Causal, Perm.) | -- | 27,96 | -- | -- | 5,2 | 0,244 | Permisiva, comercial |
| V2 Joint-AEC Conformer CRM (Causal, Full) | 28,69 | 19,24 | +4,24 | 0,801 | 8,1 | 0,344 | Multi-corpus (VoxCeleb1/CN-Celeb1) |

Para comparar con modelos de separacion de hablante objetivo de terceros (por ejemplo VoiceFilter original de Google o SpeakerBeam): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- **Sesgos**: no hay informacion sobre sesgos de genero, edad o acento en la informacion proporcionada. Los datasets de entrenamiento (LibriSpeech, MLS, VCTK, MUSAN, OpenSLR-28 y, en `*_full`, VoxCeleb1 y CN-Celeb1) condicionan la distribucion acustica y de hablantes cubierta.
- **Riesgo de alucinacion**: no aplica como modelo generativo de texto, pero existe riesgo de falsos positivos cuando el hablante objetivo esta ausente (Absent FA entre 3,24 y 9,69 por enunciado) y de artefactos de procesado en condiciones no vistas; en particular, las variantes Univ.-Mag muestran menor SI-SDRi (+0,86 a +1,80 dB) que las CRM (+3,24 a +5,12 dB), lo que indica mayor distorsion.
- **Limitaciones de idioma**: el modelo procesa voz a nivel de senal y, en teoria, es independiente del idioma, pero la model card no lo confirma ni detalla cobertura por idioma (idiomas soportados: no disponible).
- **Restricciones de licencia para uso comercial**: la licencia del repo es Apache-2.0, pero los checkpoints `*_full` se entrenaron con VoxCeleb1 y CN-Celeb1 como interferentes y fuentes de eco; esos corpus tienen licencias academicas no comerciales, por lo que para uso comercial deben seleccionarse exclusivamente checkpoints `*_perm`.
- **Caveats para produccion**: las metricas se midieron en 360 enunciados y 9 condiciones; no se documenta robustez frente a dominios fuera de las condiciones de prueba (musica, ruido industrial, microfonos de movil). Los tiempos RTF dependen del hardware concreto y no se especifica la CPU utilizada en las mediciones. La variante Mel-128 solo da resultados para ASR basados en 128 bandas Mel (no compatible con los frontends de 80-fbank).
- **Versionado**: el repositorio se creo y actualizo el mismo dia (2027-01-01) con 0 descargas y 0 likes; no hay evidencia de validacion comunitaria del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wq2012/voicefilter-lite
- Codigo y documentacion: https://github.com/wq2012/voicefilter-lite
- Demo interactiva (aplicacion Gradio en CPU): https://github.com/wq2012/voicefilter-lite/tree/main/hf_space
- Instalacion via pip: `pip install vflite`
- Citacion (CITATION.cff de la serie VoiceFilter-Lite y paper tecnico companero): https://github.com/wq2012/voicefilter-lite (ver `CITATION.cff`)
