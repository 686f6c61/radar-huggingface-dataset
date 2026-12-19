# SpeechAntiSpoofingBenchmarks/DF_Arena_1B_V_1

## Resumen

DF_Arena_1B_V_1 es un modelo de deteccion de voz sintetica (anti-spoofing) desarrollado por SpeechAntiSpoofingBenchmarks, presentado como el checkpoint oficial de la pista DF Arena de Speech-Arena-2025. Resuelve la tarea de clasificacion binaria audio: distinguir locuciones genuinas (bonafide) de locuciones generadas por TTS o conversion de voz. El modelo produce una puntuacion continua `softmax(logits)[bonafide]` donde valores mas altos indican mayor probabilidad de voz autentica.

Tecnicamente es un clasificador de audio de 1148 millones de parametros que combina un front-end auto-supervisado wav2vec 2.0 XLS-R 1B con un cabezal Conformer de 4 bloques y un token de clase. La inferencia es determinista: trabaja sobre una ventana fija de los primeros 64.600 samples (aproximadamente 4,04 segundos a 16 kHz), repitiendo la senal en mosaico si es mas corta, sin recorte aleatorio ni remuestreo. Su relevancia actual radica en que ofrece metricas de EER muy bajas en varios corpus de referencia (0 % en J-SPAW_LA y DFADD, 0,15 % en LibriSeVoc, 1,06 % en ASVspoof2019_LA) dentro de un marco de evaluacion publico y reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 XLS-R 1B (front-end) + attention pooling por capas con gate sigmoide + cabezal Conformer de 4 bloques con class token + clasificador de 2 clases |
| Parametros totales | 1148 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana fija de 64.600 samples, ~4,04 s a 16 kHz) |
| Tipos de cuantizacion | no disponible (checkpoint en FP32) |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | no disponible (repo de 4,8 GB, requiere `custom_code`) |

## Arquitectura y entrenamiento

El modelo parte de un front-end wav2vec 2.0 XLS-R 1B preentrenado de forma auto-supervisada. Los estados ocultos de cada capa se combinan mediante un pooling de atencion con una compuerta sigmoide aprendida por capa sobre un resumen obtenido por attention pooling. La representacion resultante pasa por un cabezal Conformer de 4 bloques que incorpora un token de clase y termina en un clasificador de dos clases (bonafide frente a spoof).

La inferencia se ejecuta en FP32 sobre una ventana determinista de los primeros 64.600 samples (unos 4,04 s a 16 kHz); si el audio es mas corto se repite en mosaico, y no se aplica recorte aleatorio ni remuestreo. La salida es la probabilidad softmax de la clase bonafide. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO; el modelo se enmarca en el benchmark Speech-Arena-2025 y su paper asociado (arXiv:2603.06164).

## Capacidades

- Clasificacion binaria de audio para deteccion de deepfakes de voz (bonafide frente a spoof).
- Puntuacion continua de autenticidad (`softmax(logits)[bonafide]`), apta para umbralizado configurable.
- Procesamiento de ventanas fijas de ~4,04 s a 16 kHz con repeticion en mosaico para audios mas cortos.
- Inferencia determinista y reproducible (sin aleatoriedad en el preprocesado).
- Evaluacion estandarizada en el marco Speech-Arena-2025 con metricas EER y 1-SRR publicadas.
- Soporte linguistico limitado al ingles (`en`).
- No dispone de generacion de texto, tool calling, razonamiento multi-paso ni capacidades multimodales mas alla del audio.

## Casos de uso

- Verificacion de autenticidad en llamadas telefonicas: el modelo puede puntuar cada segmento de ~4 s de una llamada entrante y marcar como sospechosos los tramos con baja probabilidad de bonafide, util en antifraude y banca telefonica.
- Control de calidad en plataformas de audio generado: integrado en un pipeline de subida, permite rechazar o revisar locuciones sinteticas antes de su publicacion.
- Deteccion de deepfakes en contenido periodistico: analisis por ventanas de 4 s para localizar fragmentos manipulados en entrevistas o declaraciones grabadas.
- Evaluacion comparativa de sistemas TTS: usar la puntuacion bonafide como metrica objetiva de la calidad de deteccion frente a un generador concreto en pruebas internas.
- Filtrado en datasets de voz para entrenamiento: descartar muestras sinteticas o contaminadas antes de construir corpus de ASR o de identificacion de hablante.
- Investigacion en anti-spoofing: servir como linea base reproducible (checkpoint oficial de arena) para comparar nuevos detectores bajo el mismo protocolo de ventana fija y preprocesado determinista.
- Proteccion de sistemas de verificacion biomedica por voz: capa previa al reconocedor de hablante que descarta entradas sinteticas antes de la autenticacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (EER %, menor es mejor; 1-SRR % en los dos ultimos):

| Corpus | EER % |
|---|---|
| J-SPAW_LA | 0 |
| ArAD | 3,72 |
| DFADD | 0 |
| SONAR | 1,06 |
| DeepVoice | 8,29 |
| EmoFake_test | 1,9 |
| LibriSeVoc | 0,15 |
| CD-ADD | 1,72 |
| ODSS | 6,03 |
| InTheWild | 0,91 |
| DECRO | 4,41 |
| CFAD | 8,32 |
| ASVspoof2019_LA | 1,06 |
| HABLA | 0,86 |
| CVoiceFake_small | 5,84 |
| ASVspoof2021_LA | 4,81 |
| PyAra | 4,19 |
| XMAD | 1,86 |
| ASVspoof2021_DF | 1,88 |
| ASVspoof5 | 17,34 |
| ADD22_eval_31 | 1,12 |
| ADD2023_track12_test_r1 | 5,09 |
| EmoSpoofTTS (1-SRR %) | 0,39 |
| LRLspoof (1-SRR %) | 0,45 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: alrededor de 4,6 GB solo para pesos (1148 M parametros), mas activaciones del front-end XLS-R y del cabezal Conformer; en la practica se recomienda reservar 8-12 GB.
- GPU recomendadas: A100, H100 o L40S para procesamiento por lotes; RTX 4090 o RTX A6000 para inferencia interactiva.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090). No se dispone de pesos cuantizados publicados para reducir requisitos.
- Opciones de despliegue: inferencia con PyTorch y `trust_remote_code=True` (el modelo requiere `custom_code`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | EER ASVspoof2019_LA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DF_Arena_1B_V_1 | 1148 M | ventana fija ~4,04 s @ 16 kHz | 1,06 % | other | Hugging Face (custom_code) |
| AASIST | no disponible | no disponible | no disponible | no disponible | no disponible |
| RawNet2 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos comparativos de otros detectores de anti-spoofing (parametros, contexto, EER o licencia) para completar la comparativa con cifras verificables.

## Limitaciones y advertencias

- Ventana fija de ~4,04 s: audios mas largos se evaluan solo en los primeros 64.600 samples; audios mas cortos se repiten en mosaico, lo que puede alterar la distribucion acustica.
- Requiere audio a 16 kHz y no aplica remuestreo interno, por lo que el llamador debe garantizar el formato.
- Rendimiento desigual entre corpus: EER de 17,34 % en ASVspoof5 y 8,32 % en CFAD, muy superior a los 0 % en J-SPAW_LA o DFADD; no es fiable de forma uniforme en todos los dominios.
- Solo soporta ingles (`en`); el comportamiento en otros idiomas no esta documentado.
- Licencia `other`: es necesario revisar los terminos del repositorio antes de cualquier uso comercial.
- Requiere `custom_code` (`trust_remote_code=True`), lo que implica ejecutar codigo del autor al cargar el modelo.
- Riesgo de falsos positivos y negativos inherente a la clasificacion binaria; conviene calibrar el umbral sobre datos propios.
- No se documentan sesgos demograficos ni comportamiento por genero, edad o acento en la informacion disponible.
- El repo ocupa 4,8 GB y el checkpoint esta en FP32, sin versiones cuantizadas oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SpeechAntiSpoofingBenchmarks/DF_Arena_1B_V_1
- Paper: https://arxiv.org/abs/2603.06164
- Speech Anti-Spoofing Arena (Space): https://huggingface.co/spaces/SpeechAntiSpoofingBenchmarks/SpeechAntiSpoofingArena
