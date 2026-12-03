# saalse/wespeaker-resnet293-lm-coreml

## Resumen

WeSpeaker ResNet293-LM para Core ML es una conversión del modelo de reconocimiento de hablante más grande de WeSpeaker (entrenado sobre VoxCeleb2) al formato Core ML, optimizado para ejecutarse íntegramente en la Apple Neural Engine (ANE), la NPU presente en iPhone, iPad y Mac. Lo desarrolla Alex Samson (saalse) y resuelve un problema concreto: obtener embeddings de voz de 256 dimensiones en el propio dispositivo, sin servidor, con la misma precisión que el original en PyTorch.

El modelo base, Wespeaker/wespeaker-voxceleb-resnet293-LM, es una red ResNet de 293 capas con 28,6 millones de parámetros que produce un vector de voz a partir de 3 segundos de audio a 16 kHz. La conversión empaqueta el frontend de extracción de características (fbank Kaldi) dentro del propio grafo, de modo que la entrada es directamente la matriz de filtros log-mel y la salida es el embedding listo para comparar por similitud coseno.

Su relevancia práctica está en el rendimiento: 12 ms por ventana de 3 segundos en un iPhone 16 (253 veces tiempo real) y 4,9 ms en un M6, con un EER de 0,617 % en VoxCeleb1-O, prácticamente idéntico al 0,612 % del modelo PyTorch evaluado con ventanas de 3 segundos. Todo el grafo se ejecuta en la ANE, lo que habilita verificación e identificación de hablante en tiempo real en dispositivos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet de 293 capas (CNN profunda para embeddings de hablante), convertida a Core ML |
| Parametros totales | 28,6 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana fija de 3 s de audio (298 frames fbank) |
| Tipos de cuantizacion | float16 (pesos del paquete Core ML); entrada fbank float32, salida embedding float32 |
| Idiomas soportados | Independiente del idioma (embedding acústico de hablante); no disponible como lista de idiomas |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.mlpackage` Core ML (55 MB); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La red es una ResNet de 293 capas del proyecto WeSpeaker, entrenada sobre VoxCeleb2 para la tarea de verificación de hablante. El modelo base genera embeddings de 256 dimensiones que se comparan mediante similitud coseno. La conversión a Core ML integra la normalización de media cepstral (CMN) dentro del grafo, de forma idempotente, de modo que la entrada es una matriz fbank de forma `(1, 298, 80)` correspondiente a exactamente 3 segundos de audio a 16 kHz.

El frontend replica el de inferencia de WeSpeaker (`torchaudio.compliance.kaldi.fbank`): frames de 25 ms cada 10 ms con `snip_edges=true`, ventana Hamming, eliminación de DC, pre-énfasis 0,97, FFT de 512 puntos, 80 bins mel entre 20 Hz y 8 kHz y logaritmo natural. Los detalles de entrenamiento del modelo original (número de tokens, composición exacta del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La innovación técnica destacable es la conversión completa del grafo a operaciones compatibles con la ANE, incluyendo el frontend, con una pérdida de precisión no medible (coseno de 0,9998 o superior por utterance frente a PyTorch).

## Capacidades

- Extracción de embeddings de voz de 256 dimensiones a partir de 3 segundos de audio a 16 kHz.
- Verificación de hablante (1:1) mediante similitud coseno entre embeddings.
- Identificación de hablante (1:N) contra una galería de huellas de voz inscritas.
- Agrupamiento de hablantes (clustering) tras un proceso de diarización.
- Procesamiento por ventanas: audio corto se repite hasta 3 s y audio largo se divide en ventanas de 3 s cuyos embeddings se promedian y normalizan L2.
- Ejecución íntegra en la Apple Neural Engine, GPU o CPU, con selección de unidad de cómputo.
- No soporta tool calling, agentes, visión, audio generativo ni razonamiento multi-paso; es un modelo discriminativo de embedding, no generativo.

## Casos de uso

- Verificación de hablante en apps iOS: el usuario inscribe su voz una vez y la app compara el embedding de cada utterance con la huella almacenada mediante similitud coseno, todo en el dispositivo y sin enviar audio a un servidor.
- Control de acceso por voz en macOS: autenticación local en un Mac comparando el embedding de la frase de acceso con la huella inscrita, aprovechando los 4,9 ms por ventana del M6.
- Diarización de reuniones en el dispositivo: tras segmentar el audio, agrupar los segmentos por similitud de embeddings para etiquetar quién habla en cada turno, sin salir del dispositivo.
- Transcripción con etiquetas de hablante en apps de notas: combinar un motor ASR local con este modelo para atribuir cada fragmento transcrito a un hablante conocido.
- Detección de suplantación o voces similares: el autor documenta que una voz parecida requiere su propia huella inscrita, lo que permite diseñar flujos de inscripción múltiple para casos de gemelos o imitadores.
- Análisis forense de llamadas grabadas: el modelo superó a CAM++ y TitaNet-L en 14 llamadas reales (9 h) con un EER del 2,1 % frente al 2,4 % y 3,1 %, respectivamente, lo que lo hace adecuado para verificación sobre audio telefónico.
- Indexación de archivos de audio personales: generar embeddings de todos los clips de una biblioteca y buscar por hablante mediante similitud coseno, con procesamiento local en iPhone o Mac.

## Benchmarks y rendimiento

Precisión en VoxCeleb1-O cleaned (37.611 trials, scoring coseno, sin normalización de scores):

| Configuracion | EER | minDCF(0.01) |
|---|---|---|
| PyTorch, utterance completa | 0,521 % | 0,057 |
| PyTorch, media de ventanas de 3 s | 0,612 % | 0,067 |
| Core ML en ANE, GPU o CPU, media de ventanas de 3 s | 0,617 % | 0,067–0,069 |

Velocidad (mediana de ms por ventana de 3 s, sin fbank):

| Dispositivo | Neural Engine | CPU | GPU | Extremo a extremo |
|---|---|---|---|---|
| M6 (32 GB) | 4,9 ms (612× tiempo real) | 28,7 ms | 7,0 ms | 490× |
| iPhone 16 (A18) | 11,8 ms (253×) | 39,5 ms | 56,6 ms | 207× |
| iPhone 13 Pro (A15) | 15,0 ms (201×) | 53,1 ms | 81,3 ms | 154× |
| M1 Pro (16 GB) | 16,9 ms (177×) | 58,9 ms | 37,0 ms | 143× |

En 14 llamadas reales (9 h), el modelo obtuvo un EER del 2,1 % frente al 2,4 % de CAM++ y el 3,1 % de TitaNet-L. Los turnos de 1 s fallan aproximadamente cinco veces más que los de 3 s.

## Requisitos de hardware

- El paquete Core ML ocupa 55 MB en float16; el repo completo pesa 0,1 GB.
- Requiere macOS 13 o iOS 16 como mínimo.
- Ejecutable en Apple Neural Engine, CPU o GPU; en iPhone la CPU supera a la GPU, por lo que se recomienda `.cpuAndNeuralEngine` y evitar `.cpuAndGPU`.
- Cabe en cualquier iPhone, iPad o Mac compatible con Core ML; no requiere GPU dedicada ni VRAM de escritorio.
- Despliegue mediante el paquete Swift `saalse/wespeaker-coreml` o con `coremltools` en Python.
- La primera carga en la ANE tarda entre 2,5 y 8,5 s por la compilación de Core ML; las cargas posteriores rondan 0,1 s gracias a la caché del sistema.
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | EER (llamadas reales) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeSpeaker ResNet293-LM Core ML | 28,6 M | 3 s fbank, 16 kHz | 2,1 % | CC-BY-4.0 | Core ML, paquete Swift |
| CAM++ | No disponible | No disponible | 2,4 % | No disponible | No disponible |
| TitaNet-L | No disponible | No disponible | 3,1 % | No disponible | No disponible |
| WeSpeaker ResNet293-LM (PyTorch original) | 28,6 M | utterance completa | No disponible | CC-BY-4.0 | PyTorch / ONNX |

La comparación de precisión con CAM++ y TitaNet-L proviene de la evaluación del autor sobre 14 llamadas reales; los datos de parámetros y licencia de esos modelos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La ventana fija de 3 s impone una pérdida de aproximadamente 0,1 puntos de EER frente a la evaluación con utterance completa en PyTorch.
- Los turnos de 1 s fallan unas cinco veces más que los de 3 s, lo que limita su uso en audio muy fragmentado.
- Una voz muy parecida a la del usuario inscrito requiere su propia huella; no se debe confiar solo en la similitud coseno en escenarios de suplantación.
- El modelo es específico de Apple: no se ejecuta fuera del ecosistema Core ML (macOS 13 / iOS 16 o superior).
- No se documentan sesgos demográficos, de acento o de idioma; al ser un modelo biométrico, conviene evaluar el EER en la población objetivo antes de producción.
- Riesgo de falso positivo en verificación 1:1 si no se calibra el umbral de similitud coseno con datos propios.
- La licencia CC-BY-4.0 permite uso comercial con atribución; no se especifican restricciones adicionales en la información disponible.
- La primera carga en la ANE introduce una latencia de varios segundos que debe gestionarse en el arranque de la app.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saalse/wespeaker-resnet293-lm-coreml
- Modelo base: https://huggingface.co/Wespeaker/wespeaker-voxceleb-resnet293-LM
- Paquete Swift: https://github.com/saalse/wespeaker-coreml
- App de benchmark para iPhone: https://github.com/saalse/wespeaker-coreml/tree/main/Examples/SpeakerBenchApp
- Sitio del autor: https://saalse.com
- Hilo en Bluesky sobre la evaluación en llamadas reales: https://bsky.app/profile/saalse.com/post/3n3a7qcnmec22
