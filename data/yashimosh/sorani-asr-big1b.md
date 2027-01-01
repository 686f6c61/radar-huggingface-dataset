# yashimosh/sorani-asr-big1b

## Resumen

sorani-asr-big1b es un modelo de reconocimiento automático del habla (ASR) para kurdo sorani (central), identificado con el código de idioma ckb. Lo publica el usuario yashimosh en Hugging Face como un ajuste fino del modelo Meta Omnilingual CTC 1B, en el que se han entrenado las 16 capas superiores de las 48 que componen la red. El objetivo es transcribir audio en sorani a texto escrito con alfabeto kurdo, una tarea con muy pocos recursos públicos en comparación con idiomas mayoritarios.

El modelo se plantea como una "opinión adicional" dentro de un sistema de varios motores: segun su propia model card, por si solo no supera a `sorani-asr-far3000`, pero combinado con otros motores y un modelo de lenguaje de 5 gramos reduce la tasa de palabras erróneas por cada 100 de 51,3 a 36,7 en el conjunto de evaluación. El repositorio ocupa 2,0 GB y los pesos se distribuyen en un único fichero `model.pt`.

Su relevancia actual es acotada pero clara: cubre la transcripción de kurdo sorani con una licencia abierta (CC BY-SA 4.0), publica resultados desglosados por dominio (conversación, sala, eco, noticias, películas) y documenta el pipeline completo en un repositorio de GitHub, lo que permite reproducir la evaluación y el ensemble.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC sobre base Meta Omnilingual CTC 1B; se entrenan las 16 capas superiores de 48 |
| Parametros totales | 1B (aproximado, segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | kurdo sorani (ckb) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`model.pt`, 2,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de Meta Omnilingual CTC 1B, una red de reconocimiento de voz con salida CTC, y se ajusta para sorani entrenando exclusivamente las 16 capas superiores de las 48 totales. La decodificación se realiza con CTC y se apoya en un modelo de lenguaje de 5 gramos externo procedente de RawaHazhar/sorani-asr; la model card remite a `pipeline/letter_scores.py` y `pipeline/ctc_lm.py` del repositorio para replicar ese proceso.

El entrenamiento utiliza 116 horas de audio transcrito manualmente: 82 h de diálogo de películas de CORDI (CC BY-SA 4.0, de Sina Ahmadi y colaboradores), 24 h del Zainab Sorani Kurdish Speech Corpus (CC BY 4.0) y 10 h de FLEURS `ckb_iq` train (CC BY 4.0, Google). Un 60 % de los clips se alteraron con eco simulado, efecto de distancia y sonido real de sala; este último proviene de grabaciones privadas del autor que no se publican. No se indica el uso de RLHF ni de DPO, algo coherente con un ajuste supervisado con pérdida CTC.

## Capacidades

- Reconocimiento automático del habla en kurdo sorani (ckb) con salida en alfabeto kurdo.
- Decodificación CTC opcional con modelo de lenguaje de 5 gramos para reducir errores.
- Integración en un sistema de ensemble con otros motores ASR para mejorar la transcripción final.
- Robustez relativa ante condiciones difíciles: el entrenamiento incluye eco, distancia y ruido de sala en el 60 % de los clips.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso (es un modelo ASR puro).
- No genera puntuación; las palabras extranjeras se transcriben con letras kurdo-sorani.

## Casos de uso

- Transcripción de archivo audiovisual en sorani: el modelo procesa audio de películas y series (dominio presente en los datos de entrenamiento) para generar subtítulos o transcripciones de trabajo.
- Sistema de ASR en modo ensemble: se ejecuta como motor adicional junto a `sorani-asr-far3000` y otros modelos; usar el pipeline del repositorio permite combinar opiniones y bajar la tasa de error de 51,3 a 36,7 palabras erróneas por 100.
- Investigación en ASR de bajos recursos: sirve como punto de partida reproducible para evaluar ajustes de capas superiores sobre modelos multilingües grandes en un idioma con pocos datos.
- Transcripción de noticias y boletines: en el dominio de noticias obtiene 23,3 palabras erróneas por 100 con el modelo de lenguaje, el mejor resultado de su tabla.
- Generación de corpus etiquetados: se puede usar para preanotar audio en sorani que después revisen transcripciones humanas, acelerando la creación de nuevos datos.
- Evaluación comparativa de motores ASR: el repositorio `sorani-asr-bakeoff` y su conjunto de 870 clips permiten reproducir la comparación entre modelos y decidir qué combinación desplegar.
- Transcripción de audio con ruido de sala o reverberación: el entrenamiento con ecos y ruido real de sala lo hace adecuado para grabaciones no controladas, aunque el error en esa condición sigue siendo alto (65,3 por 100 en eco).
- Prototipado de asistentes de voz en sorani: aunque sin puntuación, la salida puede alimentar etapas posteriores de normalización y corrección.

## Benchmarks y rendimiento

Evaluación sobre 870 clips no utilizados en entrenamiento, con el modelo de lenguaje de 5 gramos de RawaHazhar/sorani-asr. Métrica: palabras erróneas por cada 100 (menor es mejor).

| Modelo | Conversación | Sala | Eco | Noticias | Películas | Media |
|---|---|---|---|---|---|---|
| sorani-asr-big1b (este modelo) | 35,3 | 37,2 | 65,3 | 23,3 | 64,5 | 45,1 |
| RawaHazhar/sorani-asr (original) | 45,2 | 49,0 | 65,3 | 22,5 | 74,4 | 51,3 |
| Sistema completo (ensemble) | 32,6 | 33,8 | 43,6 | 17,1 | 56,6 | 36,7 |

El modelo individual mejora al original en conversación, sala y películas, empata en eco y queda ligeramente por detrás en noticias. El sistema completo, que combina varios motores, es el que obtiene los mejores números en todas las categorías.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 4 GB en precisión completa (fp32) para un modelo de 1B parámetros; entre 2 y 3 GB en fp16/bf16. No se publican datos de cuantización.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM, incluso en fp32.
- Opciones de despliegue: la model card indica cargarlo con la librería `omnilingual-asr` y la tarjeta `finetune/cards/sorani_big1b.yaml`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (el formato `model.pt` y la arquitectura CTC no son compatibles con esos servidores de forma directa).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | Licencia | Resultado (palabras erróneas / 100, media) |
|---|---|---|---|---|
| sorani-asr-big1b | 1B (16 capas de 48 entrenadas) | ckb | CC BY-SA 4.0 | 45,1 |
| RawaHazhar/sorani-asr | no disponible | ckb | no disponible | 51,3 |
| sorani-asr-far3000 | no disponible | ckb | no disponible | no disponible en la info proporcionada (la model card lo cita como igual o mejor en solitario) |
| Sistema completo (ensemble) | combinación de varios | ckb | no disponible | 36,7 |

## Limitaciones y advertencias

- Sesgo de evaluación: los clips de conversación, sala y eco del conjunto de prueba proceden del mismo corpus y de los mismos transcriptores que parte de los datos de entrenamiento, por lo que esas cifras favorecen al modelo.
- No genera puntuación; las palabras extranjeras se escriben con letras kurdo-sorani y los nombres propios fallan a menudo.
- Es texto generado por máquina: debe revisarse antes de publicarlo o de actuar en consecuencia.
- Rendimiento alto en error sobre audio con eco (65,3 palabras erróneas por 100) y con películas (64,5).
- Restricción de licencia: CC BY-SA 4.0 obliga a compartir igual y a citar las fuentes y el modelo base.
- Riesgo comercial: el audio de CORDI proviene de películas y series cuyos derechos pertenecen a terceros; la model card advierte explícitamente de que debe comprobarse antes de un uso comercial.
- Las grabaciones de sonido de sala usadas en el entrenamiento son privadas y no se publican, lo que impide reproducir exactamente el entrenamiento.
- Solo cubre kurdo sorani (ckb); no está entrenado para kurdo kurmanji ni otros dialectos.
- No se han publicado datos de cuantización ni de despliegue en servidores de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/yashimosh/sorani-asr-big1b
- Repositorio con código, resultados y pipeline de ensemble: https://github.com/yashimosh/sorani-asr-bakeoff
- Modelo base comparado: https://huggingface.co/RawaHazhar/sorani-asr
- Conjunto de datos FLEURS: google/fleurs (referenciado en la model card)
