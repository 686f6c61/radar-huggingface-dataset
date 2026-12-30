# rezuca/arc-echo

## Resumen

Arc Echo es un codificador de voz (voice encoder) de 3,72 millones de parametros desarrollado por Rezuca, implementado integramente en PyTorch puro sin dependencias de torchaudio ni librosa. Su funcion es convertir formas de onda mono de 16 kHz en tokens de habla a 25 Hz y embeddings agrupados (pooled), pensados tanto para clasificacion de comandos de voz como para su fusion directa con los modelos de lenguaje de la familia Arc (concretamente Arc Triangulum, mediante un proyector lineal 256 a 768).

El modelo resuelve el problema del reconocimiento de comandos cortos en el borde (edge) con un coste computacional minimo: un checkpoint en fp16 de 7,45 MB, una latencia de 3,55 ms por clip de un segundo en GPU (aproximadamente 282 veces mas rapido que el tiempo real) y una precision del 92,6% sobre 1.200 clips de voz humana no vistos de ocho clases de mini_speech_commands. Incluye un front-end STFT en PyTorch puro (n_fft=400, hop=160) y un cargador PCM16 basado en la libreria estandar wave.

Es relevante ahora por su enfoque "from scratch" y su huella extremadamente reducida, que lo hace apto para dispositivos con recursos limitados y para pipelines multimodales donde el coste de anadir un modulo de audio debe ser despreciable. No obstante, el repositorio presenta 0 descargas y 0 likes en Hugging Face, y el checkpoint no ocupa espacio visible en el repositorio (0.0 GB), lo que aconseja verificar la disponibilidad real de los pesos antes de integrarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (4 bloques, d_model=256, 4 cabezas, RMSNorm, SwiGLU d_ff=688) con front-end STFT y downsampler convolucional |
| Parametros totales | 3.718.664 (3,72 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 1 s = 26 frames a 25 Hz) |
| Tipos de cuantizacion | fp16 (checkpoint de 7,45 MB); no se documentan otras |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt), checkpoint fp16 arc_echo_pro_fp16.pt |

## Arquitectura y entrenamiento

El modelo procesa formas de onda de 16 kHz mono PCM16 como float32 en el rango [-1, 1]. El front-end calcula una STFT en PyTorch puro con n_fft=400 y hop=160 (201 bins), aplica log1p al modulo y reduce la tasa de frames de 100 Hz a 25 Hz mediante dos capas Conv1d con stride 2 y activacion GELU. Sobre esa secuencia actua un backbone de cuatro bloques Transformer con d_model=256, cuatro cabezas, RMSNorm y SwiGLU con d_ff=688. La salida se expone en tres modos: classify (logits tras mean-pool y una capa lineal 256 a num_classes), tokens (secuencia de embeddings de 25 Hz) y arc (tokens proyectados a 768 dimensiones mediante una capa lineal 256 a 768 sin sesgo).

El entrenamiento se realizo desde cero con un script especifico (train_echo_pro.py) que aplica aumentacion de datos: desplazamiento temporal aleatorio de mas menos 120 ms, escalado de ganancia de microfono, ruido aditivo, SpecAugment (mascaras de tiempo y frecuencia) y label smoothing de 0,05. Se entreno para ocho clases de mini_speech_commands (down, go, left, no, right, stop, up, yes). No se documenta el numero total de tokens ni la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se indica el hardware ni la duracion del entrenamiento.

## Capacidades

- Clasificacion de comandos de voz cortos entre ocho clases (down, go, left, no, right, stop, up, yes).
- Extraccion de tokens de habla a 25 Hz con dimension 256 para su uso como secuencia.
- Extraccion de embeddings proyectados a 768 dimensiones para fusion multimodal con modelos Arc.
- Robustez a desplazamiento temporal (mas menos 150 ms), ganancia baja (0,25x), saturacion (2,5x) y ruido gaussiano intenso (sigma=0,05).
- Manejo de clips de longitud variable (probado con 0,2 s, 1 s de silencio y 3,0 s).
- Inferencia en fp16 con latencia de 3,55 ms por clip de 1 s en GPU.
- No soporta tool calling, function calling, agentes, vision ni transcripcion abierta (no es un modelo STT tipo Whisper).

## Casos de uso

- Reconocimiento de palabras de activacion (wake-words) en dispositivos de borde: el modelo cabe en 7,45 MB en fp16 y clasifica comandos de una palabra en milisegundos, lo que permite embeberlo en microcontroladores con GPU o NPU ligera para detectar "stop", "go" o "yes" sin salir del dispositivo.
- Control por voz de electrodomesticos y automatizacion del hogar: con un vocabulario cerrado de ocho comandos y una precision del 92,6% en condiciones limpias, puede mapear cada clase a una accion concreta en un firmware local, evitando el envio de audio a la nube.
- Preprocesado de audio en pipelines multimodales: el modo arc genera tokens de 768 dimensiones compatibles con Arc Triangulum, de modo que se pueden inyectar caracteristicas acusticas en un LLM para tareas de comprension de audio sin un codificador adicional.
- Sistema de deteccion de actividad y tono acustico: los tokens de 25 Hz permiten alimentar clasificadores aguas abajo para detectar energia, tono o cambios de voz, util en monitorizacion ambiental o interfaces accesibles.
- Prototipado rapido en investigacion: al entrenar desde cero con un script de carpetas WAV (data/<clase>/*.wav), se puede reentrenar con un vocabulario propio en 800 pasos y batch 32, lo que sirve para experimentos de clasificacion de eventos sonoros.
- Filtro previo en asistentes de voz: actuar como primera etapa que descarta audio sin comandos antes de invocar un modelo STT mayor, reduciendo el coste computacional en produccion.
- Integracion en robots moviles de bajo consumo: con latencia de 3,55 ms por clip de 1 s en GPU y 282x tiempo real, permite un bucle de control reactivo para comandos direccionales ("left", "right", "stop").

## Benchmarks y rendimiento

Evaluado sobre 1.200 clips de voz humana no vistos de mini_speech_commands (8 clases):

| Condicion | Precision |
|---|---|
| Limpio | 92,6% (0,926) |
| Desplazado en el tiempo (+150 ms) | 92,3% (0,923) |
| Microfono silencioso (ganancia 0,25x) | 89,6% (0,896) |
| Microfono saturado (ganancia 2,5x) | 89,6% (0,896) |
| Ruido gaussiano intenso (sigma = 0,05) | 73,8% (0,738) |

Verificaciones de integridad y rendimiento:

| Comprobacion | Resultado |
|---|---|
| Numero de parametros | 3.718.664 |
| Tamano del checkpoint fp16 | 7,45 MB |
| Latencia de inferencia (fp16, clip de 1 s) | 3,55 ms (aprox. 282x tiempo real) |
| Tensores NaN / Inf | 0 |
| Formas de casos limite (0,2 s / silencio 1 s / 3,0 s) | (1, 6, 256) / (1, 26, 256) / (1, 76, 256) |

Pares mas confundidos en validacion limpia:

| Real hacia Predicho | Recuento |
|---|---|
| go hacia no | 8 |
| no hacia go | 7 |
| down hacia go | 6 |
| left hacia right | 6 |
| down hacia no | 5 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores corresponden a la evaluacion propia del autor sobre mini_speech_commands.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp16, dado que el checkpoint pesa 7,45 MB y el modelo tiene 3,72 M de parametros; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamano, funciona en GTX 1060, RTX 3050, RTX 4090, A100 y H100; tambien en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con soporte fp16; el propio autor indica que el codigo usa cuda si esta disponible y CPU en caso contrario.
- Opciones de despliegue: el modelo se distribuye como voice_encoder.py mas un checkpoint .pt cargado con torch.load; no se documentan exportaciones a GGUF, ONNX, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 3,55 ms por clip de 1 s en fp16 sobre GPU (aproximadamente 282x tiempo real), segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arc Echo | 3,72 M | clips de audio variables (1 s = 26 frames a 25 Hz) | 92,6% en 8 clases de mini_speech_commands | Apache 2.0 | Hugging Face (rezuca/arc-echo), 0 descargas |
| Whisper (variantes tiny/base) | no disponible en esta ficha | ventana de 30 s | no comparable (tarea STT abierta) | MIT | Hugging Face (openai/whisper) |
| Speech Commands clasificadores genericos | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con modelos de la misma categoria; el autor descarta explicitamente la comparacion con Whisper para transcripcion abierta, ya que Arc Echo esta disenado para vocabulario cerrado y comandos cortos.

## Limitaciones y advertencias

- Vocabulario cerrado de ocho clases: no es un modelo de transcripcion abierta; cualquier comando fuera de down, go, left, no, right, stop, up y yes no se reconoce correctamente.
- Solo ingles: la model card declara language: en; no hay soporte multilingue documentado.
- Precision en ruido intenso cae al 73,8% (sigma=0,05), lo que limita su uso en entornos muy ruidosos.
- Confusiones sistematicas entre pares foneticamente cercanos (go/no, down/go, left/right), con hasta 8 errores en 1.200 clips.
- Riesgo de alucinacion: en clasificacion de audio, el equivalente es la prediccion segura de una clase incorrecta cuando el audio no pertenece a ninguna; no hay mecanismo documentado de rechazo (unknown).
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantia; revisar el archivo LICENSE para los terminos completos.
- El repositorio de Hugging Face muestra 0 descargas, 0 likes y 0,0 GB de tamano, creado y actualizado el 2026-12-30; puede indicar que el checkpoint no esta subido o que el proyecto es muy reciente.
- No se documenta el proceso de entrenamiento completo (tokens, hardware, duracion) ni evaluacion fuera de mini_speech_commands, por lo que la generalizacion a otras voces, acentos o microfonos no esta verificada.
- Dependencia de PyTorch 2.1+ y de la carga manual del estado (load_state_dict) sin validacion automatica en entornos de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/rezuca/arc-echo
- Contacto del autor: team.rezuca@gmail.com
- Repositorio de codigo: no disponible (solo se mencionan voice_encoder.py, train_voice_encoder.py y train_echo_pro.py dentro del repo de Hugging Face)
- Paper: no disponible
- Demo: no disponible
- Blog: no disponible
