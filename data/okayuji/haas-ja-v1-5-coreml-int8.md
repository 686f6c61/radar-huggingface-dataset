# okayuji/Haas-ja-v1.5-CoreML-INT8

## Resumen

Haas-ja-v1.5-CoreML-INT8 es un paquete de modelos Core ML del sistema de reconocimiento automático del habla (ASR) en japones Haas-ja-v1.5, desarrollado por Third Intelligence y convertido a Core ML por el usuario okayuji. Incluye un codificador FastConformer cuantizado a INT8 para ejecutarse en el Apple Neural Engine (ANE), junto con las redes decoder y joint, el vocabulario SentencePiece de 3.072 piezas y las constantes de preprocesado (ventana de analisis y banco de filtros mel). El repositorio ocupa 0,6 GB.

El modelo resuelve el dictado en japones en dispositivo (on-device) sobre Apple Silicon, con una ventana fija de 15,04 s y una arquitectura TDT (Token-and-Duration Transducer). Es relevante porque permite inferencia local sin conexion con una precision casi identica a la referencia PyTorch en fp32: CER estricto de 3,413 % frente a 3,312 % de la referencia, y un rendimiento de RTFx 246-247 en un M4 Max. No obstante, el paquete no incluye codigo de inferencia: esta pensado para desarrolladores que ya tienen un pipeline montado y quieren exactamente este formato de ficheros y sus constantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer encoder + TDT (Token-and-Duration Transducer), con decoder y joint |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana fija de 15,04 s de audio (1504 frames de entrada) |
| Tipos de cuantizacion | Encoder INT8 (lineal simetrica, per channel); decoder, joint_enc y joint en FLOAT32; conversion intermedia a FLOAT16 |
| Idiomas soportados | Japones (ja) unicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage): encoder, joint_enc, decoder, joint; mas vocab.json, window.f32, mel_filter.f32 y frontend.json |

## Arquitectura y entrenamiento

El modelo base es Haas-ja-v1.5 de Third Intelligence, del que este repositorio es una conversión cuantizada y empaquetada. La arquitectura combina un codificador FastConformer con una cabeza TDT: el codificador procesa 128 bins mel de audio a 16 kHz y produce una secuencia de 1024 dimensiones por frame; la red decoder (con estados recurrentes y convolucionales, inicializados a cero) y la red joint predicen el token y su duracion (0 a 4 frames) sobre un vocabulario de 3.072 tokens SentencePiece, con blank = 3072 y 3.073 clases en total.

La conversión se realizo con coremltools 9.0 desde el fichero oficial `Haas-ja-v1.5.nemo`. El codificador se convirtio a FLOAT16 y se cuantizo a INT8; las 120 LayerNorms del codificador escalan su entrada por 1/16 y su epsilon por 1/256 para mantener las sumas de cuadrados dentro del rango de float16 sin cambiar la funcion. Solo se incluye la ruta por defecto: estilo de salida `verbatim` (vector de modo a cero), sin condicionamiento de hablante y sin streaming. No hay informacion sobre el numero de tokens de entrenamiento ni sobre procesos de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla en japones, con puntuacion y tokenizacion SentencePiece mediante TDT.
- Procesado por ventanas de 15,04 s con manejo de audio largo segun las reglas de `frontend.json`.
- Inferencia on-device en Apple Silicon usando el Apple Neural Engine para el codificador.
- Salida de tokens con duraciones asociadas (TDT), lo que permite decodificacion con blank y control de tiempos.
- Solo estilo `verbatim`: no se incluye el modo `intended`, el condicionamiento de hablante ni el streaming.
- No incluye tool calling, capacidades multimodales, generacion de texto ni razonamiento: es exclusivamente ASR.

## Casos de uso

- Dictado en dispositivo en macOS/iOS: integrar el codificador en el ANE y el resto de paquetes en CPU para transcribir voz en tiempo real o por lotes con una ventana de 15,04 s y CER de 3,413 %, sin enviar audio a la nube.
- Migrar hosts existentes escritos para Haas-ja-v1.0-CoreML-INT8: el formato de ficheros, entradas y salidas es identico, por lo que se sustituyen los paquetes y se gana en precision (CER de 3,664 % a 3,413 % en la misma maquina).
- Transcripcion de reuniones o notas de voz japonesas en local: dividir el audio largo en ventanas de 15,04 s y concatenar segmentos usando `frontend.json`.
- Desarrollo de pipelines propios: el paquete expone firmas concretas (audio_signal [1, 128, 1504], length, encoded [1, 1024, 188], etc.) para construir un decodificador TDT personalizado en Python o Swift.
- Aplicaciones de privacidad estricta: el audio no sale del dispositivo y la licencia Apache 2.0 permite uso comercial sin restricciones adicionales.
- Evaluacion experimental de cuantizacion INT8 en ASR: comparar CER de este paquete (3,413 % estricto) con la referencia fp32 (3,312 %) en el conjunto FLEURS ja_jp test de 650 utterances.

## Benchmarks y rendimiento

Condiciones: Apple M4 Max, 128 GB, macOS 27.3, coremltools 9.0; encoder en CPU_AND_NE y resto en CPU_ONLY. CER sobre 650 utterances de FLEURS ja_jp test con jacer v1.2.0.

| Sistema | CER estricto | CER flex | CER kana | Notas |
|---|---|---|---|---|
| Estos paquetes Core ML INT8 | 3,413 % | 2,685 % | 2,272 % | Medido en el harness |
| Referencia PyTorch fp32 CPU | 3,312 % | 2,657 % | 2,240 % | Mismo audio y scoring |
| Model card oficial | 3,34 % | 2,68 % | 2,22 % | Publicado en asr-ja-bench v2.0 |
| v1.0 Core ML INT8 | 3,664 % | 2,957 % | 2,330 % | Mismo harness y Mac |

Rendimiento: RTFx de 246-247 en 50 utterances de FLEURS; codificador en una ventana de 15,04 s en 28,3-28,4 ms (mediana de 30); primera carga del codificador 8,6 s, cargas posteriores 0,07-0,08 s.

## Requisitos de hardware

- Plataforma: Apple Silicon (Mac con macOS 14 o superior; iOS 17 o superior segun el formato del paquete). Medido en un unico Mac M4 Max con 128 GB y macOS 27.3.
- Computo: codificador en CPU y Neural Engine (`.cpuAndNeuralEngine`), decoder, joint_enc y joint en CPU (`.cpuOnly`).
- VRAM/RAM: no disponible; el repo ocupa 0,6 GB.
- No cabe en GPU NVIDIA: el paquete es Core ML y no se puede ejecutar con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 28,3-28,4 ms por ventana de 15,04 s en el codificador; RTFx 246-247 global.

## Comparativa con modelos similares

| Modelo | Formato | Cuantizacion | CER estricto (FLEURS ja_jp) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| okayuji/Haas-ja-v1.5-CoreML-INT8 | Core ML | Encoder INT8, resto FP32 | 3,413 % | Apache 2.0 | Hugging Face |
| third-intelligence/Haas-ja-v1.5-CoreML | Core ML (código y formato oficial) | no disponible | no disponible | no disponible | Hugging Face (enlace en la card) |
| okayuji/Haas-ja-v1.0-CoreML-INT8 | Core ML | Encoder INT8 | 3,664 % | Apache 2.0 | Hugging Face |
| third-intelligence/Haas-ja-v1.5 (PyTorch) | NeMo | FP32 | 3,312 % (ref.) / 3,34 % (oficial) | no disponible | Hugging Face |

## Limitaciones y advertencias

- No incluye codigo de inferencia: no es un paquete listo para usar desde cero; requiere un pipeline TDT propio o adaptar uno existente.
- Solo japones; no soporta otros idiomas.
- Solo ruta `verbatim`: no hay modo `intended`, condicionamiento de hablante ni streaming. Si se necesitan esas funciones, hay que usar el paquete oficial third-intelligence/Haas-ja-v1.5-CoreML, de formato distinto.
- El estado interno (`rec_out`, `conv_out`) tiene un layout privado distinto al de v1.0; no se puede reutilizar estado entre ambos conjuntos.
- Ventana fija de 15,04 s: el audio mas largo debe segmentarse segun `frontend.json`.
- Validacion realizada en una sola maquina (M4 Max); el rendimiento en otros chips Apple Silicon no esta medido.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; el CER de 3,413 % refleja errores de sustitucion/insercion habituales en ASR.
- Licencia Apache 2.0 con uso comercial permitido.

## Enlaces

- https://huggingface.co/okayuji/Haas-ja-v1.5-CoreML-INT8
- https://huggingface.co/third-intelligence/Haas-ja-v1.5
- https://huggingface.co/third-intelligence/Haas-ja-v1.5-CoreML
- https://huggingface.co/okayuji/Haas-ja-v1.0-CoreML-INT8
- https://huggingface.co/Sanami/haas-ja-coreml
