# REaksaa/drama-dub-zh-km

## Resumen

`drama-dub-zh-km` es una herramienta de doblaje automático de vídeo de chino a jemer (khmer) creada por REaksaa. No es un modelo único, sino un pipeline completo de modelos que encadena detección de actividad vocal (Silero VAD), reconocimiento de voz (SenseVoice Small en ONNX con cuantización INT8), identificación de hablante (3D-Speaker CAM++), traducción (SMaLL-100 en CTranslate2 INT8) y síntesis de voz (Piper en jemer), empaquetado como CLI escrito en Rust con un runtime Python auxiliar.

El proyecto está optimizado para entornos con recursos muy limitados: funciona 100 % offline en servidores CPU con uno o dos hilos y se ha medido en AWS Lambda con 3.538 MB de memoria, con un stack de modelos que ocupa aproximadamente 589 MB en disco. La propuesta técnica incluye sincronización de labios y cues sin deriva (0 ms), estiramiento temporal WSOLA preservando el tono en el rango [1,00×, 2,00×], control de longitud exacto (±1 ms) y un modo daemon en memoria caliente para procesar episodios en lotes.

Es relevante ahora porque cubre un caso de uso de nicho —doblaje de dramas chinos al jemer en infraestructura barata y sin conexión— que los modelos generalistas no abordan, y lo hace con un conjunto de ingeniería de precisión temporal documentada con métricas de rendimiento reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos: VAD (Silero VAD v5 ONNX) + ASR (SenseVoice Small ONNX INT8) + speaker ID (3D-Speaker CAM++ ONNX) + traducción (SMaLL-100 CTranslate2 INT8) + TTS (Piper en jemer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa por segmentos de locución, no por ventana de contexto de LLM) |
| Tipos de cuantizacion | INT8 (QUInt8 en ONNX; INT8 en CTranslate2); pesos ONNX y CT2, con estiramiento temporal WSOLA en Rust |
| Idiomas soportados | zh, en, km |
| Licencia | MIT |
| Formato de pesos | ONNX (VAD, ASR, speaker ID) y CTranslate2 INT8 (traducción), más pesos Piper para TTS |
| Tamano del stack en disco | ~589 MB (VAD 2,3 MB, ASR 266 MB, speaker ID 27 MB, traducción 220 MB, TTS 74 MB) |
| Librería / runtime | Piper; CLI en Rust (edición 2024) + runtime Python; requiere ffmpeg y ffprobe en PATH |
| Plataforma | Linux x86_64; binario precompilado y compilación desde código fuente |
| Repo en Hugging Face | 0,0 GB reportados en la ficha del repo |

## Arquitectura y entrenamiento

El sistema es un pipeline secuencial de cinco etapas acopladas por un orquestador Rust que también implementa la gestión de audio a nivel de muestra: un VAD Silero v5 ONNX de 2,3 MB aplica una pasada de alta recall con auditoría de huecos; un ASR SenseVoice Small ONNX cuantizado a INT8 (266 MB) decodifica con relleno de ±100 ms y segmenta en frases y cláusulas en los límites de puntuación; un modelo CAM++ de 3D-Speaker (27 MB) agrupa hablantes por similitud de coseno y el propio Rust clasifica el género mediante F0; la traducción se hace con SMaLL-100 en CTranslate2 INT8 (220 MB) con etiquetas de género de género dramático y de género del hablante; y la síntesis final usa Piper jemer (74 MB) con voces fijas o un pool de 48 actores reales.

Las innovaciones declaradas son de ingeniería, no de entrenamiento: las claves se estampan sobre un lienzo PCM muestreado a 48 kHz (nunca concatenación con ffmpeg) para eliminar la deriva de inicio; el ajuste de velocidad usa estiramiento WSOLA con preservación de tono en Rust puro, acotado a [1,00×, 2,00×], con desvanecimiento de 18 ms y separación mínima de 25 ms entre claves; se aplica sonorización uniforme a -16 dBFS y ducking de música de fondo al 12 % durante el habla. Existe un modo daemon con `--batch-json` que mantiene todos los modelos calientes en RAM, con un pico de ~1,24 GB RSS en modo caliente y ~500 MB en arranque en frío de un episodio. No se documentan datos de entrenamiento, composición del dataset ni uso de RLHF o DPO para los componentes; los repositorios de los modelos concretos (sensevoice-small-drama-v6, small100-zh-en-km-v18, piper-km-v8-slimhg-voice) son los que contienen esa información.

## Capacidades

- Doblaje automático de vídeo de chino a jemer: ASR sobre audio chino, traducción zh-km y síntesis de voz en jemer.
- Detección de actividad vocal y auditoría de huecos para evitar alucinaciones de música de fondo.
- Identificación y agrupación de hablantes (clustering aglomerativo con coseno por CAM++) y clasificación de género por F0.
- Traducción con etiquetas de género dramático (`general`, `modern`, `ceo`, `ancient`, `xianxia`) y de género del hablante.
- Sincronización exacta de labios y subtítulos: 0 ms de deriva de inicio, sin solapamientos, duración original conservada (±1 ms).
- Ajuste de velocidad preservando el tono con WSOLA entre 1,00× y 2,00×.
- Modo por lotes con modelo en caliente para múltiples episodios en una sola ejecución.
- Motor de TTS seleccionable: Piper offline por defecto o `edge-tts` de Microsoft como alternativa.
- Pool de voces seleccionable: fijo (dos voces, `sid=37` masculina a 128,2 Hz y `sid=15` femenina a 225,0 Hz), pool de 48 actores reales o clonación vía edge.
- Ejecución 100 % offline en CPU, sin GPU.
- Soporte de múltiples idiomas de entrada en la cadena (zh, en, km), aunque el flujo principal es zh → km.

## Casos de uso

- Doblaje de dramas chinos a jemer para distribución en plataformas de streaming de bajo coste: el pipeline completo procesa un episodio de 2 minutos en 19 segundos en un núcleo físico, con sincronización de 0 ms de deriva.
- Procesamiento por lotes de series en AWS Lambda: el modo `--batch-json` mantiene los modelos calientes y permite triturar episodios en paralelo a ~$0,038 por hora de vídeo doblado, viable para catálogos largos sin servidor dedicado.
- Operación en VPS pequeños con uno o dos hilos: el stack de 589 MB y el pico de ~500 MB en frío caben en instancias modestas, lo que permite ofrecer doblaje como servicio desde infraestructura compartida.
- Flujos de trabajo editoriales sin conexión: estaciones de trabajo aisladas (por confidencialidad o por falta de red) pueden doblar material en local usando el binario precompilado y los pesos descargados una sola vez.
- Generación de pistas de voz para prototipos de contenido multilingüe: el control de género dramático (`--genre ceo`, `xianxia`, etc.) y el pool de actores permiten generar borradores de casting sin estudio de grabación.
- Aplicaciones de archivo y preservación: la duración exacta conservada (±1 ms) y el ducking de música de fondo hacen que el resultado sea sustituible en el montaje sin re-editar la línea de tiempo.
- Integración en pipelines CI/CD de medios: el CLI devuelve salida controlada y el modo batch con JSON de entrada permite orquestar doblajes desde un job de integración sin intervención manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (aclaración de ASR, BLEU de traducción o MOS de TTS) en la información disponible. Los únicos datos cuantitativos reportados son métricas de rendimiento de la CLI, medidas en un Xeon con 1 núcleo físico / 2 HT, 100 % offline:

| Vídeo | Duración | Tiempo total | Velocidad | s/min | Deriva / solapamientos |
|---|---:|---:|---:|---:|---|
| Episodio de 1 min (caliente) | 62,14 s | 9,30 s | 6,68× RT | 9,0 s/min | 0 ms / 0 |
| Drama de 2 min (caliente) | 120,60 s | 19,05 s | 6,33× RT | 9,5 s/min | 0 ms / 0 |
| Drama denso de 2 min (caliente) | 120,88 s | 25,12–29,51 s | 4,1–4,8× RT | 12,5–14,6 s/min | 0 ms / 0 |
| Drama de 2 min (frío) | 115,87 s | 29,81 s | 3,89× RT | 15,4 s/min | 0 ms / 0 |

En AWS Lambda (3.538 MB, ~2 vCPU): ~$0,038 por hora de vídeo doblado; ~$0,0064 por vídeo de 10 minutos en ~13 s de tiempo de pared con 10 fragmentos paralelos de 1 minuto.

## Requisitos de hardware

- VRAM: no aplica; el sistema está diseñado para CPU exclusivamente.
- RAM: ~500 MB de pico en frío por episodio; ~1,24 GB de pico RSS en modo daemon caliente con todos los modelos residentes.
- Almacenamiento: ~589 MB de modelos más el binario y el runtime Python; el repositorio HF reporta 0,0 GB.
- CPU: probado en 1 núcleo físico / 2 hilos HT (Xeon); en Lambda con ~2 vCPU. No se documentan pruebas en GPUs ni en ARM.
- GPU recomendadas: no aplica; no se menciona soporte GPU.
- Opciones de despliegue: binario Linux x86_64 precompilado (`bin/drama-dub-linux-x86_64`) o compilación con cargo (Rust 2024); runtime Python con entorno virtual (`python3 -m venv`) y script `download_models.py`; requiere ffmpeg y ffprobe en PATH; despliegue serverless en AWS Lambda documentado.
- Latencia y throughput: 6,68× tiempo real en episodios de 1 minuto calientes; ~3,9× RT en frío; latencia añadida de ~9 s por minuto de vídeo en caliente y ~15 s/min en frío.

## Comparativa con modelos similares

| Alternativa | Tipo | Idiomas | Licencia | Ejecución | Notas |
|---|---|---|---|---|---|
| `drama-dub-zh-km` | Pipeline completo (VAD + ASR + speaker + MT + TTS) | zh, en, km | MIT | CPU offline | Doblaje de vídeo con sincronía a muestra |
| Whisper + NLLB + VITS (combinación típica) | Pipeline genérico | múltiple | variable según componente | GPU recomendada para tiempos razonables | No ofrece sincronía de labios ni control de duración; requiere orquestación propia |
| `edge-tts` + traductor genérico | TTS en la nube + traducción | amplio | servicio de terceros | requiere red | No offline; sin gestión de hablantes ni ajuste de duración; el propio proyecto lo ofrece como motor alternativo opcional (`--tts-engine edge`) |
| Piper estándar (solo TTS) | TTS | según voz | MIT | CPU | Solo sintetiza; no incluye ASR, segmentación ni sincronía temporal |

Los modelos individuales del stack (SenseVoice Small, SMaLL-100, CAM++, Piper) son alternativas parciales que cubren una etapa cada uno; no se identifica en la información disponible un sistema de doblaje chino→jemer comparable y listo para usar.

## Limitaciones y advertencias

- Alcance estrecho: el flujo principal está pensado para vídeo en chino traducido a jemer; el chino e inglés aparecen como idiomas de la cadena, pero no se documenta un doblaje inverso ni a otros idiomas.
- Sin benchmarks de calidad publicados: no hay datos de WER, BLEU, MOS ni evaluación de naturalidad; solo métricas de sincronización y de tiempo de ejecución.
- Riesgo de errores en cascada: al encadenar ASR, diarización, traducción y TTS, los fallos de una etapa (p. ej. segmentación incorrecta o asignación de género errónea) se propagan a la voz final.
- Alucinaciones de ASR y TTS en música de fondo: el proyecto los mitiga con filtros (<220 ms, >12 caracteres/s, auditoría de huecos), pero no se cuantifica la tasa residual.
- Voces por defecto limitadas: `--voice-pool fixed` usa solo dos voces (un actor masculino y una femenina); el pool de 48 actores reales requiere activarlo explícitamente.
- Límite de velocidad de voz: el estiramiento WSOLA no baja de 1,00× y satura en 2,00×; textos muy largos para una clave pueden quedar comprimidos o no caber exactamente.
- Motor `edge` no es offline y depende de Microsoft edge-tts; usar el modo por defecto (Piper) si la desconexión y la privacidad son requisito.
- Dependencia de entorno: requiere ffmpeg y ffprobe, runtime Python con dependencias, y está documentado solo para Linux x86_64; no se documenta Windows, macOS ni ARM.
- Licencia MIT permisiva: permite uso comercial, pero conviene revisar la licencia de cada modelo componente (Piper, SenseVoice, SMaLL-100, CAM++, Silero VAD), que se publica en sus respectivos repositorios y no se detalla aquí.
- Repositorio de 0,0 GB reportado: conviene verificar que el repo no está vacío o que los pesos se descargan vía `download_models.py` desde los repos enlazados antes de integrarlo.

## Enlaces

- Repositorio principal: https://huggingface.co/REaksaa/drama-dub-zh-km
- ASR SenseVoice Small: https://huggingface.co/REasad/sensevoice-small-drama-v6-onnx-int8
- Traducción SMaLL-100: https://huggingface.co/REasad/small100-zh-en-km-v18-ct2-int8
- TTS Piper en jemer: https://huggingface.co/REaksaa/piper-km-v8-slimhg-voice
- Documentación técnica y flags de la CLI: contenida en la model card del repositorio principal (no se referencian papers ni demos externos en la información disponible)
