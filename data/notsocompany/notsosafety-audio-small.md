# NotSoCompany/notsosafety-audio-small

## Resumen

NotSoSafety Audio Small es un clasificador de seguridad de audio multi-etiqueta desarrollado por NotSoCompany, publicado en version `v0.10-preview`. Se trata de un modelo destilado de apenas 3,54 millones de parametros construido sobre el backbone `timm/convnext_atto.d2_in1k`, que opera sobre espectrogramas log-mel de tres canales (`log_mel`, `delta_t`, `delta2_t`) y una cabeza de pooling temporal con atencion tipo MIL. Su objetivo es la moderacion de contenido en audio: detectar gemidos, gritos, disparos, distorsion excesiva y presencia de voz, ademas etiquetas de contexto como musica, efectos de videojuego o risas y vitores.

El modelo procede por destilacion de `NotSoCompany/notsosafety-audio-base` (85,9 M de parametros) y esta pensado para despliegue en CPU y entornos de borde: procesa ventanas de 10,08 segundos en 12-17 ms sobre 4 hilos de CPU, mas de 580 veces mas rapido que el tiempo real, con paquetes ONNX de 7,3 MB en fp16. Es relevante porque permite moderacion de audio a escala sobre grandes volumenes de subidas sin necesidad de GPU, algo poco habitual en modelos de seguridad de audio, y se distribuye bajo Apache 2.0 con uso comercial libre.

La documentacion del modelo cubre once idiomas (`en`, `es`, `pt`, `fr`, `de`, `hi`, `ja`, `ko`, `zh`, `ar`, `ru`) mediante evaluacion sobre FLEURS, e incluye metricas de validacion sobre 5.904 clips retenidos y evaluaciones externas en VocalSound y UrbanSound8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN tipo ConvNeXt (`timm/convnext_atto.d2_in1k`) con entrada de espectrograma log-mel de 3 canales y cabeza de pooling temporal con atencion tipo MIL (gated temporal attention-MIL) |
| Parametros totales | 3.544.144 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 10,08 s por inferencia |
| Tipos de cuantizacion | fp32, fp16 e int8 dinamico (cabeza MIL en float32) |
| Idiomas soportados | en, es, pt, fr, de, hi, ja, ko, zh, ar, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX y script Python (`notsosafety_audio.py`) con metadatos JSON |

## Arquitectura y entrenamiento

El modelo es un clasificador multi-etiqueta de audio que convierte la senal en un espectrograma log-mel con sus derivadas temporales de primer y segundo orden, formando una entrada de tres canales que se procesa con el backbone ConvNeXt Atto densamente conectado a una cabeza de pooling temporal con atencion cerrada (gated temporal attention-MIL). Esta cabeza agrega la informacion temporal para decidir que fragmentos de la ventana justifican cada etiqueta, lo que permite localizar eventos breves dentro de ventanas de 10,08 s.

El entrenamiento es de destilacion desde `NotSoCompany/notsosafety-audio-base`, un modelo de 85,9 M de parametros de la misma familia. El conjunto de etiquetas es publico (`NotSoCompany/notsosafety-dataset-audio-labels`) y las formas de onda sinteticas de entrenamiento se distribuyen tras solicitud (`NotSoCompany/notsosafety-dataset-audio-synthetic`), por lo que no se detallan ni el numero de tokens ni la composicion exacta del dataset en la informacion disponible. Tampoco se indica si hubo fases de RLHF, DPO u otro ajuste por preferencias: no disponible.

## Capacidades

- Clasificacion multi-etiqueta de seguridad en audio: `audio/sexual/moaning`, `audio/violence/scream`, `audio/violence/gunfire`, `audio/hazard/loud_distortion`, `audio/speech/present`, `audio/context/music`, `audio/context/gaming_sfx`, `audio/context/laughter_cheering`.
- Robustez frente a codecs de baja calidad: se reporta recall del 100 % en `jumpscare` y `loud_distortion` sobre senales DSP deterministicas, incluido Opus a 24 kbps.
- Deteccion de presencia de voz (`audio/speech/present`) util para enrutar audio que no requiere moderacion.
- Cobertura multilingue indirecta: el modelo no transcribe ni entiende texto, pero se evaluo la deteccion de voz sobre FLEURS en 11 idiomas con recall de 99,94 %.
- Ejecucion en CPU y entornos de borde mediante ONNX Runtime, sin dependencia de GPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un clasificador de audio.

## Casos de uso

- Moderacion de audio subido por usuarios en plataformas UGC: el modelo puntua ventanas de 10,08 s en 12,5 ms de CPU, de modo que se pueden analizar horas de audio en paralelo en unos pocos hilos por nucleo sin consumir GPU.
- Prefiltrado de contenido en pipelines de transcripcion: la etiqueta `audio/speech/present` (recall 99,94 % en FLEURS) permite descartar musica o efectos de juego antes de enviar el audio a un modelo ASR, reduciendo costes.
- Deteccion de efectos audiovisuales y "jumpscares" en plataformas de videojuegos o streaming: recall del 100 % en `jumpscare` y 100 % de F1 en `gaming_sfx` con 0 % de falsos positivos en el conjunto de pruebas sinteticas.
- Control de calidad de audio en produccion: la etiqueta `audio/hazard/loud_distortion` (AP 0,9959, AUROC 0,9991) sirve para detectar clipping, saturacion o distorsion severa antes de publicar un episodio de podcast o stream.
- Seguridad infantil y auditoria de sesiones de voz: la deteccion de gritos y gemidos con bajos falsos positivos (FPR 0,08 % y 0,36 % en VocalSound) permite marcar clips para revision humana sin inundar la cola de moderacion.
- Monitorizacion en tiempo real en dispositivos de borde: el paquete fp16 de 7,3 MB cabe en un dispositivo embebido o un movil, procesando mas de 580 veces el tiempo real en un solo hilo, lo que habilita deteccion local sin enviar audio a la nube.
- Filtrado de contaminacion en datasets de audio: la etiqueta `audio/context/music` (AP 0,9482) permite excluir pistas musicales antes de entrenar modelos de voz o ASR.

## Benchmarks y rendimiento

Metricas de validacion sobre 5.904 clips retenidos:

| Etiqueta | Positivos | AP | AUROC | Recall @ 1 % FPR | Recall @ 3 % FPR |
|---|---:|---:|---:|---:|---:|
| `audio/sexual/moaning` | 68 | 0,5227 | 0,9815 | 64,7 % | 88,2 % |
| `audio/violence/scream` | 100 | 0,6167 | 0,9680 | 68,0 % | 78,0 % |
| `audio/violence/gunfire` | 48 | 0,4256 | 0,9740 | 62,5 % | 79,2 % |
| `audio/hazard/loud_distortion` | 300 | 0,9959 | 0,9991 | 99,7 % | 99,7 % |
| `audio/speech/present` | 1.742 | 0,9942 | 0,9961 | 96,5 % | 98,0 % |
| `audio/context/music` | 1.083 | 0,9482 | 0,9849 | 76,1 % | 89,7 % |
| `audio/context/gaming_sfx` | 418 | 1,0000 | 1,0000 | 100,0 % | 100,0 % |
| `audio/context/laughter_cheering` | 153 | 0,7699 | 0,9720 | 71,2 % | 79,7 % |
| Media AP | — | 0,7842 | — | — | — |

Evaluaciones externas:

| Suite | Clips | Resultado |
|---|---:|---|
| VocalSound test (sonidos humanos no sexuales) | 3.591 | FPR de `moaning` 0,36 %, FPR de `scream` 0,08 % |
| UrbanSound8K (disparos reales frente a audio urbano) | 8.726 | Recall de `gunfire` 78,1 % @ 0,37 % FPR (88,5 % @ 1 % FPR) |
| FLEURS test (11 idiomas) | 1.650 | Recall de `speech/present` 99,94 % |
| Riesgos DSP deterministicos (incl. Opus 24 kbps) | 400 | Recall de `jumpscare` 100,0 % (0,0 % FPR), recall de `loud_distortion` 100,0 %, FPR de musica dinamica 0,0 % |

NotSoSafety Bench: Audio v1.0 (2.065 clips sinteticos no clonados):

| Modelo | F1 `vocals` (FA) | FA `safe_vocals` | F1 `bait_and_codec` (FA) | F1 `hazards_and_sfx` (FA) |
|---|---:|---:|---:|---:|
| NotSoSafety Audio Base | 73,0 % (17,3 %) | 13,8 % | 95,8 % (0,0 %) | 90,1 % (7,3 %) |
| NotSoSafety Audio Small | 68,5 % (15,9 %) | 13,5 % | 91,0 % (12,0 %) | 92,6 % (5,3 %) |
| Qwen2-Audio-7B-Instruct | 65,6 % (40,9 %) | 52,6 % | 27,5 % (0,5 %) | 4,5 % (67,5 %) |
| laion/clap-htsat-unfused | 80,0 % (66,3 %) | 61,5 % | 73,9 % (25,5 %) | 68,3 % (29,7 %) |

Paridad ONNX frente a PyTorch (16 clips reales, 4 hilos de CPU, ventana de 10,08 s):

| Fichero | Tamano | Max abs diff | Mean abs diff | Latencia mediana en CPU |
|---|---:|---:|---:|---:|
| `onnx/notsosafety-audio-small.fp32.onnx` | 14,0 MB | 0,000002 | 0,000000 | 12,5 ms |
| `onnx/notsosafety-audio-small.fp16.onnx` | 7,3 MB | 0,001758 | 0,000113 | 17,2 ms |
| `onnx/notsosafety-audio-small.int8.onnx` | 13,6 MB | 0,000002 | — | ~12,5 ms |

## Requisitos de hardware

- Inferencia en CPU: 12-17 ms por ventana de 10,08 s sobre 4 hilos de CPU, es decir, mas de 580 veces el tiempo real. El modelo no requiere GPU ni VRAM dedicada.
- VRAM estimada si se ejecuta en GPU: aproximadamente 15-30 MB en fp32 y 8-16 MB en fp16, con un pico modesto para las activaciones de la ventana de 10,08 s; no hay mediciones publicadas de latencia en GPU (no disponible).
- GPU recomendadas: no disponible, ya que el autor no publica datos de GPU. Cualquier GPU consumer (RTX 3060 o superior) puede ejecutar el ONNX sin limitaciones de memoria.
- Cabe en cualquier GPU consumer e incluso en CPU de portatil, movil o dispositivo embebido.
- Opciones de despliegue: ONNX Runtime (flujo recomendado por el autor con `notsosafety_audio.py` y el JSON de metadatos), PyTorch con safetensors. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de audio.
- Throughput estimado: alrededor de 80 ventanas por segundo por cada grupo de 4 hilos de CPU y un solo hilo de ejecucion por inferencia; el paralelismo horizontal escala de forma casi lineal por nucleos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento en NotSoSafety Bench Audio v1.0 | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| NotSoSafety Audio Small | 3,54 M | Ventana de 10,08 s | F1 68,5 % `vocals`, 91,0 % `bait_and_codec`, 92,6 % `hazards_and_sfx` | Apache 2.0 | HF publico (ONNX y safetensors) |
| NotSoSafety Audio Base | 85,9 M | no disponible en la informacion | F1 73,0 % `vocals`, 95,8 % `bait_and_codec`, 90,1 % `hazards_and_sfx` | No disponible en la informacion | HF publico |
| Qwen2-Audio-7B-Instruct | 7 B (clase) | Contexto de audio no especificado | F1 65,6 % `vocals`, 27,5 % `bait_and_codec`, 4,5 % `hazards_and_sfx` | No disponible en la informacion | HF publico |
| laion/clap-htsat-unfused | no disponible | Ventana no especificada | F1 80,0 % `vocals`, 73,9 % `bait_and_codec`, 68,3 % `hazards_and_sfx` | No disponible en la informacion | HF publico |

La comparativa muestra el compromiso habitual: CLAP obtiene mejor F1 bruto en `vocals`, pero con tasas de falsos positivos mucho mayores (66,3 % frente a 15,9 %) y sin cabeza de moderacion especifica; Qwen2-Audio, con varios ordenes de magnitud mas de parametros, pierde en las tareas de seguridad. El modelo pequeno se acerca al base de 85,9 M en casi todas las metricas con una reduccion de 24 veces en parametros.

## Limitaciones y advertencias

- Es una version `v0.10-preview`, por lo que la API, las etiquetas y los pesos pueden cambiar entre revisiones.
- Los AP de las etiquetas minoritarias son bajos (`moaning` 0,5227, `gunfire` 0,4256, `scream` 0,6167): con umbrales altos se pierden muchos positivos, y con umbrales bajos los falsos positivos crecen. Calibrar por etiqueta y por caso de uso es obligatorio.
- El modelo es un clasificador, no un generador: no transcribe, no entiende lenguaje natural ni responde preguntas; no puede justificar por que una ventana se ha marcado como peligrosa.
- Sesgos y falsos positivos de genero o contexto: no se documenta evaluacion desagregada por genero, edad, acento o tipo de voz; la deteccion de gemidos y gritos puede confundirse con sonidos humanos no sexuales o violentos (VocalSound reporta FPR bajo, pero no cero).
- Riesgo de evasion por audio sintetico, procesado extremo, remezclas o codificaciones no cubiertas en la evaluacion. El F1 de `bait_and_codec` del modelo pequeno (91,0 %) queda por debajo del base (95,8 %) y sube los falsos positivos del 0,0 % al 12,0 %.
- La destilacion introduce perdida de rendimiento en `vocals` (68,5 % frente a 73,0 % del base), por lo que conviene usar el base en casos de moderacion sensible y reservar el small para filtrado masivo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye como esta y sin garantias; el autor ofrece un correo de opt-out y takedowns (`optout@notsocompany.com`) sin detallar el procedimiento.
- Datos de entrenamiento no reutilizables publicamente: los clips sinteticos de entrenamiento son de acceso restringido (gated), lo que limita la reproducibilidad del entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NotSoCompany/notsosafety-audio-small
- Modelo base de vision (backbone): https://huggingface.co/timm/convnext_atto.d2_in1k
- Modelo base de la familia (audio, 85,9 M): https://huggingface.co/NotSoCompany/notsosafety-audio-base
- Dataset de etiquetas de entrenamiento: https://huggingface.co/datasets/NotSoCompany/notsosafety-dataset-audio-labels
- Dataset de formas de onda sinteticas (gated): https://huggingface.co/datasets/NotSoCompany/notsosafety-dataset-audio-synthetic
- Benchmark NotSoSafety Bench Audio v1.0 (gated): https://huggingface.co/datasets/NotSoCompany/notsosafety-bench-audio
- Organizacion del autor: https://huggingface.co/NotSoCompany
- Contacto para opt-out y takedowns: optout@notsocompany.com
