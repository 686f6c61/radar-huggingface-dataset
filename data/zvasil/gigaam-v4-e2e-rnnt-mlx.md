# zvasil/GigaAM-v4-e2e-rnnt-mlx

## Resumen

GigaAM-v4-e2e-rnnt-mlx es un port no oficial a MLX del modelo de reconocimiento automático del habla GigaAM-v4, desarrollado originalmente por el equipo GigaChat de Sber (ai-sage). El port, publicado por el usuario zvasil, adapta el modelo para su ejecución en Mac con Apple Silicon mediante el framework MLX, manteniendo la arquitectura RNNT (Recurrent Neural Network Transducer) end-to-end del original. El modelo toma un archivo de audio como entrada y produce como salida un JSON con texto transcrito, puntuación, segmentación y marcas temporales por palabra en segundos.

La relevancia de este port radica en que permite ejecutar reconocimiento de voz offline en hardware Apple Silicon con una aceleración significativa respecto a la ejecución en CPU: según las mediciones del autor en un MacBook Pro con M4 Pro y 24 GiB de memoria unificada, el port MLX procesa una grabación de 15:59 en 8,61 s frente a los 17,10 s de la versión oficial en CPU (ratio de medianas de 1,99×). El repositorio ocupa 0,5 GB e incluye pesos y tokenizador listos para usar, con soporte para ruso e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNNT (Recurrent Neural Network Transducer) end-to-end, port a MLX del modelo GigaAM-v4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; procesa grabaciones largas con VAD y segmentación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | pesos MLX incluidos en el repositorio (0,5 GB) |

## Arquitectura y entrenamiento

El modelo es un port del GigaAM-v4 original de Sber, que emplea una arquitectura RNNT end-to-end para reconocimiento automático del habla. El port MLX traduce la inferencia al framework MLX de Apple para aprovechar la GPU y la memoria unificada de los chips Apple Silicon. El modelo original dispone de dos cabezas (raw y E2E); este port utiliza únicamente la cabeza E2E, que produce directamente texto con puntuación y marcas temporales por palabra.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El pipeline de inferencia incluye detección de actividad de voz (VAD) y segmentación por ventanas para procesar grabaciones largas, con decodificación greedy y contexto completo. El port reproduce exactamente las salidas de la versión oficial en CPU: en las pruebas del autor coincidieron todos los segmentos y palabras, incluidas puntuación y marcas temporales absolutas.

## Capacidades

- Reconocimiento automático del habla (ASR) en ruso e inglés.
- Salida estructurada en JSON con texto completo, duración del audio, segmentos y marcas temporales de inicio y fin por palabra en segundos.
- Puntuación automática incluida en la transcripción.
- Segmentación de audio con detección de actividad de voz (VAD) para grabaciones largas.
- Procesamiento offline tras la instalación inicial (no requiere conexión a internet durante la inferencia).
- Manejo de silencios: para audio en silencio devuelve una lista vacía de segmentos.
- No se menciona soporte de tool calling, agentes, visión ni otras modalidades en la información disponible.

## Casos de uso

- Transcripción de reuniones y videollamadas: el modelo procesa grabaciones largas (se han probado archivos de Zoom de 15:59 y de Plaud de 13:39) con segmentación automática y marcas temporales por palabra, lo que facilita la generación de actas y la búsqueda dentro de la transcripción.
- Subtitulado y alineación temporal: las marcas de inicio y fin por palabra permiten generar subtítulos sincronizados o resaltar palabras en interfaces de reproducción.
- Transcripción offline en entornos sin conectividad: al funcionar completamente en local tras la instalación, es adecuado para entornos con requisitos de privacidad o sin acceso a red, como grabaciones médicas o legales.
- Procesamiento por lotes en Mac: con un throughput de aproximadamente 2,3× respecto a CPU en el benchmark de FLEURS (2,68 s frente a 6,21 s para 305,88 s de audio), resulta viable transcribir archivos por lotes en un Mac con Apple Silicon.
- Análisis de llamadas de atención al cliente: la salida JSON con segmentos y tiempos permite extraer métricas como duración de intervenciones, pausas y palabras clave en conversaciones en ruso o inglés.
- Integración en pipelines de investigación ASR: al reproducir exactamente las salidas de la versión oficial, sirve como sustituto acelerado en experimentos de evaluación o comparación de decodificadores.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad (no de precisión) en un MacBook Pro con Apple M4 Pro y 24 GiB de memoria unificada:

| Audio | Duración | Segmentos | Palabras | CPU (raw + E2E, 1 ejecución) | MLX E2E (mediana de 3) |
|---|---:|---:|---:|---:|---:|
| Grabación Plaud | 13:39 | 54 | 926 | 12,06 s | 4,95 s |
| Grabación Zoom | 15:59 | 69 | 2232 | 17,89 s | 8,81 s |
| FLEURS, 24 frases rusas | 5:06 | 25 | 439 | 6,20 s | 2,70 s |

En el benchmark de Zoom con una sola cabeza E2E, la mediana de tres ejecuciones fue de 8,61 s para MLX frente a 17,10 s para CPU (ratio de 1,99×). En el WAV de cinco minutos de FLEURS, las medianas fueron 2,68 s para MLX y 6,21 s para CPU (ratio de 2,32×). En todos los casos las salidas coincidieron exactamente con la versión oficial en CPU (segmentos, palabras, puntuación y marcas temporales). No se han publicado métricas de precisión (WER u otras) en la información disponible.

## Requisitos de hardware

- Hardware: Mac con Apple Silicon (probado en M4 Pro con 24 GiB de memoria unificada).
- Sistema operativo: macOS 14 o superior (límite impuesto por los paquetes MLX 0.30.6); el release se verificó en macOS 27.2.1.
- Software: Git, FFmpeg, uv y Python 3.13.
- VRAM: no disponible; el modelo ocupa 0,5 GB en disco y se ejecuta en memoria unificada.
- Opciones de despliegue: ejecución local mediante el script `transcribe.py` incluido en el repositorio, con entorno gestionado por uv. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: aproximadamente 2× más rápido que la versión oficial en CPU en las pruebas del autor (8,61 s frente a 17,10 s para 15:59 de audio en M4 Pro).

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Ejecución | Rendimiento relativo |
|---|---|---|---|---|---|
| GigaAM-v4-e2e-rnnt-mlx (este port) | RNNT end-to-end en MLX | ru, en | MIT | Apple Silicon (MLX) | 1,99×–2,32× más rápido que CPU en M4 Pro |
| GigaAM-v4 (original, ai-sage) | RNNT end-to-end (dos cabezas) | ru, en | no disponible en la información | CPU (PyTorch) | Referencia de velocidad y salida |
| Otros modelos ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es frente al GigaAM-v4 original en CPU; no se dispone de datos de otros modelos ASR en la información proporcionada.

## Limitaciones y advertencias

- Es un port no oficial: el autor no es el desarrollador original del modelo (Sber / GigaChat Team).
- Solo soporta ruso e inglés; no hay información sobre otros idiomas.
- Requiere hardware Apple Silicon y macOS 14 o superior; no funciona en otras plataformas.
- La precisión frente a transcripciones manuales no se ha medido en la información disponible; las pruebas comparan contra la salida de la versión oficial, no contra verdad de referencia humana.
- No se dispone de datos sobre sesgos, riesgo de alucinación en audio ruidoso ni comportamiento con acentos o dominios específicos.
- La licencia MIT permite uso comercial, pero al ser un port de un modelo base conviene verificar las condiciones del modelo original (ai-sage/GigaAM-v4), cuya licencia no se detalla en la información proporcionada.
- El ejemplo público incluido (FLEURS) está bajo licencia CC BY 4.0 y requiere atribución según el archivo NOTICE.md del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zvasil/GigaAM-v4-e2e-rnnt-mlx
- Instrucciones y benchmarks en inglés: https://huggingface.co/zvasil/GigaAM-v4-e2e-rnnt-mlx/blob/main/README.en.md
- Modelo base original: https://huggingface.co/ai-sage/GigaAM-v4
- Código oficial del decodificador (GitHub): https://github.com/salute-developers/GigaAM/blob/fc30525741be9c11e4d014814a2df3113730da19/gigaam/model.py
- Versión del port en el benchmark: https://huggingface.co/zvasil/GigaAM-v4-e2e-rnnt-mlx/tree/48eff7d90b3289ae8beb0ff78528f117e83e7edf
