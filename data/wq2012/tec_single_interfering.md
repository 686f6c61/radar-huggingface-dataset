# wq2012/tec_single_interfering

## Resumen
TecSingleInterfering es un modelo de cancelacion de eco textual (Textual Echo Cancellation, TEC) publicado por el autor independiente wq2012. Resuelve un problema concreto de procesamiento de audio: eliminar de una senal de microfono la voz sintetica de un asistente TTS que se esta reproduciendo por los altavoces, usando como informacion auxiliar unicamente el texto que el sistema esta sintetizando. Frente a la cancelacion de eco acustico clasica (AEC), que necesita la senal de referencia completa, TEC solo requiere el transcript del TTS, lo que reduce drasticamente el ancho de banda del side input.

El modelo es una reproduccion open source del trabajo presentado en IEEE SLT 2021 (arXiv:2008.06006), implementada con Lingvo y TensorFlow, y distribuida tambien como modelo TFLite cuantizado de 19 MB. La arquitectura es un sequence-to-sequence con atencion multi-fuente y decodificador autorregresivo sobre espectrogramas, con 18,2 millones de parametros entrenables y un coste de unos 4,6 GFLOPS por inferencia.

Es relevante para desarrolladores que construyen asistentes de voz, sistemas de comunicacion en tiempo real o pipelines de reconocimiento de voz donde el propio TTS del dispositivo contamina la captura del usuario. Al ser Apache 2.0 y pesar tan poco, es viable en dispositivos con recursos limitados, aunque su rendimiento esta lejos del sistema original de Google y debe evaluarse con cuidado antes de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sequence-to-sequence con atencion multi-fuente monotona (SpeechEncoderV1 + TtsEncoderV2 + MultiSourceFbeDecoderV1) |
| Parametros totales | 18.214.084 variables; 18.206.463 entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa espectrogramas por segmento; sin ventana declarada) |
| Tipos de cuantizacion | Dynamic-range quantized (model.tflite, 19,02 MB); checkpoint FP32 de 218,51 MB |
| Idiomas soportados | No disponibles (el encoder de texto usa vocabulario ASCII de 98 simbolos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint Lingvo/TensorFlow y TFLite |

## Arquitectura y entrenamiento
El modelo combina tres bloques. El encoder de voz (SpeechEncoderV1) aplica dos convoluciones 3x3 con stride (2,2), una Bi-CLSTM con stride (1,1) y tres capas Bi-LSTM sobre el espectrograma del microfono. El encoder de texto (TtsEncoderV2) procesa el transcript del TTS con un vocabulario ASCII de 98 simbolos, embeddings de 512 dimensiones, tres Conv1D y una Bi-LSTM. El decodificador (MultiSourceFbeDecoderV1) es autorregresivo, con Pre-Net de 2x256, LSTM de dos capas, factor de reduccion de frames r=4 y una PostEditConvNet convolucional de cinco capas, y emplea atencion multi-fuente monotona sobre ambas entradas.

El entrenamiento se realizo sobre LibriTTS a 24 kHz mezclado a 0 dB SNR con voz reverberante de LJ Speech (interferencia TTS de un solo hablante), con respuestas al impulso sinteticas generadas por metodo de imagen y RT60 de 0,25 s. Los splits son pequenos: 400 utterances de entrenamiento, 100 de validacion, 100 de test-clean y 100 de test-other. Se uso early stopping por perdida de validacion sobre 500 pasos con batch size 8 y Adam con lr=1e-3. No se documenta RLHF ni DPO; es un modelo supervisado puramente de reconstruccion espectral. La model card advierte que el paper original uso codigo interno de Google y 281k utterances, por lo que esta reproduccion no es equivalente al sistema publicado.

## Capacidades
- Reconstruccion de voz limpia a partir de una mezcla de microfono con interferencia TTS de un solo hablante, incluyendo reverberacion.
- Cancelacion de eco textual: utiliza el transcript del TTS como referencia ligera (menos de 0,1 KB) en lugar de la senal acustica completa.
- Funcionamiento a 24 kHz con espectrogramas como entrada y salida.
- Inferencia en TFLite cuantizado, apta para despliegue en dispositivos.
- No soporta tool calling, agentes, vision, audio generativo ni razonamiento multi-paso.
- Capacidades multilingues: no documentadas; el vocabulario de texto es ASCII.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso
- Asistentes de voz en dispositivos: el modelo elimina la voz del propio asistente captada por el microfono durante la reproduccion, usando el texto sintetizado como referencia de bajo coste; encaja por su tamano reducido y su TFLite de 19 MB.
- Videollamadas y conferencias con TTS integrado: si la aplicacion lee notificaciones o mensajes en voz alta, TEC puede limpiar la senal del usuario antes de enviarla, con un side input de apenas 74 bytes.
- Pipelines de ASR en tiempo real: como preprocesado previo al reconocedor, reduce la contaminacion por la voz del asistente; en los datos de evaluacion baja el WER de la senal de microfono (80,32 % en test-clean) a 29,76 %.
- Sistemas de altavoz inteligente con wake word: permite separar la voz del usuario de la respuesta TTS en curso, aunque con la advertencia de que el WER resultante sigue siendo alto.
- Investigacion en cancelacion de eco: reproduce el trabajo de SLT 2021 con codigo abierto y sirve como linea base reproducible frente a variantes como AEC-NLMS o el modelo sin side input.
- Prototipado en movil o edge: el TFLite cuantizado y los 4,62 GFLOPS permiten experimentar en hardware modesto antes de escalar a un modelo mayor.
- Evaluacion comparativa de metodos: permite medir MCD y WER con intervalos de confianza bootstrap frente a otros modelos del mismo autor.

## Benchmarks y rendimiento
Resultados de la reproduccion open source (N = 100 mezclas por split, 0 dB SNR, condicion de un solo hablante interferente):

| Metrica | test-clean | test-other | Referencia del paper |
|---|---|---|---|
| WER (%) | 29,76 (IC 95 % [23,09, 36,97]) | 50,59 (IC 95 % [41,96, 59,66]) | 15,5 / 39,8 |
| MCD (dB) | 5,52 (IC 95 % [5,16, 5,89]) | 5,55 (IC 95 % [5,18, 5,93]) | 7,51 / 8,54 |
| Side input (KB) | 0,074 | 0,076 | 0,10 |
| Complejidad (GFLOPS) | 4,62 | 4,65 | 7,27 |

Comparativa con lineas base y otros modelos del autor en la misma condicion:

| Metodo | WER test-clean (%) | WER test-other (%) | MCD test-clean (dB) | Side input (KB) | GFLOPS |
|---|---|---|---|---|---|
| GroundTruth | 3,86 | 6,62 | 0,00 | 0,000 | 0,00 |
| MicrophoneSignal | 80,32 | 102,77 | 9,92 | 0,000 | 0,00 |
| NlmsAec | 58,38 | 85,77 | 9,51 | 235,403 | 0,24 |
| NoSideInputSingleInterfering | 39,08 | 54,35 | 7,07 | 0,000 | 4,17 |
| AecSingleInterfering | 7,91 | 17,29 | 4,97 | 235,403 | 6,36 |
| TecSingleInterfering | 29,76 | 50,59 | 5,52 | 0,074 | 4,62 |

## Requisitos de hardware
- VRAM estimada: inferior a 1 GB en FP32 (checkpoint de 218,51 MB) y del orden de decenas de MB en TFLite cuantizado; no se publican cifras exactas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es sobrada; el modelo cabe tambien en CPU.
- Cabe en GPU consumer: si, en practicamente todas; tambien es viable en movil o edge por el TFLite de 19 MB.
- Despliegue: TensorFlow/Lingvo para el checkpoint y runtime TFLite para el modelo cuantizado; no hay soporte documentado para vLLM, llama.cpp ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; solo se publica la complejidad de 4,62 GFLOPS por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Side input | WER test-clean (%) | MCD test-clean (dB) | Licencia |
|---|---|---|---|---|---|
| TecSingleInterfering | 18,2 M | 0,074 KB | 29,76 | 5,52 | Apache 2.0 |
| AecSingleInterfering | No disponible | 235,403 KB | 7,91 | 4,97 | No disponible |
| NoSideInputSingleInterfering | No disponible | 0,000 KB | 39,08 | 7,07 | No disponible |
| NlmsAec (clasico) | No aplica | 235,403 KB | 58,38 | 9,51 | No disponible |

La ventaja de TEC es el tamano minimo del side input (unas 3.000 veces menor que AEC) con una calidad intermedia; su desventaja es un WER notablemente peor que el modelo AEC del mismo autor.

## Limitaciones y advertencias
- Rendimiento muy inferior al sistema del paper original (29,76 % frente a 15,5 % de WER en test-clean), segun reconoce la propia model card.
- Entrenado solo con 400 utterances y con una unica condicion (un hablante interferente, LJ Speech, RT60 de 0,25 s); la generalizacion a otras voces, idiomas o acusticas no esta validada.
- El vocabulario de texto es ASCII de 98 simbolos, lo que limita el soporte de idiomas no latinos o con caracteres especiales.
- No se documentan sesgos demograficos ni linguisticos, pero el dataset (LibriTTS, LJ Speech) esta sesgado hacia ingles y voces de audiolibros.
- Riesgo de artefactos y alucinacion espectral: al ser un modelo generativo autorregresivo sobre espectrogramas, puede introducir distorsiones no presentes en la senal original.
- No es un producto oficial de Google; la model card lo declara explicitamente.
- Uso comercial permitido por Apache 2.0, pero sin garantias ni soporte; conviene validar con datos propios antes de produccion.
- Solo 25 descargas y 0 likes en Hugging Face: ecosistema minimo y poca validacion externa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wq2012/tec_single_interfering
- Repositorio GitHub: https://github.com/wq2012/tec
- Paquete PyPI textual-echo-cancellation: https://pypi.org/project/textual-echo-cancellation/
- Demo interactiva: https://huggingface.co/spaces/wq2012/tec
- Paper (IEEE SLT 2021, arXiv:2008.06006): https://arxiv.org/pdf/2008.06006
- Pagina de demos de audio: https://google.github.io/speaker-id/publications/TEC/
- Modelo sin side input: https://huggingface.co/wq2012/vanilla_seq2seq_single_interfering
- Modelo AEC: https://huggingface.co/wq2012/aec_single_interfering
- Lingvo: https://github.com/tensorflow/lingvo
