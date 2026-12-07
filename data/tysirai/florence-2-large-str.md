# tysirai/Florence-2-large-STR

## Resumen

Florence-2-large-STR es una especializacion del modelo vision-lenguaje Florence-2-large, publicada por el usuario tysirai en Hugging Face, orientada especificamente al reconocimiento de texto en escena (scene text recognition, STR). El modelo parte de la arquitectura Florence-2 de Microsoft (referencia arXiv 2311.06242) y ha sido ajustado para la tarea de image-to-text centrada en la transcripcion de texto contenido en imagenes, un subproblema critico dentro del OCR moderno.

La relevancia de esta variante radica en que el reconocimiento de texto en escena sigue siendo un cuello de botella en pipelines de digitalizacion, accesibilidad y analisis documental, especialmente en condiciones no controladas (perspectiva, curvatura, iluminacion adversa). El autor publica resultados en un conjunto amplio de benchmarks estandar de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y los subconjuntos de Union14M-L), lo que permite evaluar el rendimiento por regimen de dificultad.

El repositorio tiene un tamano declarado de 0.0 GB y 54 descargas en el momento de la consulta, lo que sugiere que los pesos podrian no estar alojados de forma completa o que el modelo se distribuye como endpoint hosted a traves de la libreria propietaria `tysirai`. La licencia de los pesos es MIT, mientras que el codigo se declara Apache-2.0 y los datos de entrenamiento como no divulgados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Florence-2 (vision-lenguaje, transformer encoder-decoder con base en DaViT y seq2seq) |
| Parametros totales | no disponible (la variante large de Florence-2 ronda los 0.77B, dato no confirmado para este checkpoint) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); codigo Apache-2.0; datos de entrenamiento no divulgados |
| Formato de pesos | safetensors (tag del repo); tamano del repo declarado 0.0 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Florence-2, un transformer vision-lenguaje que combina un encoder visual (DaViT) con un decoder seq2seq basado en BART, entrenado originalmente por Microsoft con un enfoque multitarea unificado (captioning, deteccion, grounding, OCR, segmentacion). Sobre esta base, el autor ha realizado un ajuste especifico para la tarea `str/recognition`, es decir, la transcripcion de texto en imagen a secuencia de caracteres.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si se emplearon tecnicas de RLHF o DPO. La model card declara explicitamente que los datos de entrenamiento son "undisclosed" (no divulgados). La innovacion tecnica destacable es el uso de un VLM generativo para una tarea tradicionalmente resuelta con modelos especializados (CRNN, SVTR), lo que permite potencialmente unificar deteccion y reconocimiento en un solo paso, aunque los resultados publicados sugieren que el ajuste no alcanza el estado del arte en escenarios no controlados.

## Capacidades

- Reconocimiento de texto en escena (STR): transcripcion de texto contenido en imagenes a secuencia de caracteres.
- Procesamiento image-to-text en el pipeline declarado (`image-to-text`).
- Capacidad base de Florence-2 para captioning, deteccion y grounding (heredada, aunque el ajuste se centra en STR).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no declaradas).
- Capacidades especiales (thinking mode, vision, audio): vision si (entrada de imagen); thinking mode no disponible.

## Casos de uso

- Digitalizacion de carteles y rotulos: el modelo puede transcribir texto en fotografias de senalizacion urbana; su rendimiento en IIIT5K (71.33% word accuracy) lo hace viable para imagenes relativamente limpias y frontales.
- Accesibilidad visual: lectura en voz alta de texto presente en imagenes capturadas por camara; util en aplicaciones de asistencia para personas con discapacidad visual, con la cautela de que en escenas complejas (IC15, SVTP) la precision cae por debajo del 31%.
- Extraccion de texto en documentos escaneados de buena calidad: para capturas tipo IIIT5K o IC13 (62.19% word accuracy) puede integrarse en pipelines de indexacion documental.
- Preprocesado en sistemas OCR multi-etapa: uso como modulo de reconocimiento cuando el detector previo ya ha recortado la region de texto, aprovechando el ajuste especifico a STR.
- Analisis de imagenes de recibos y tickets en condiciones controladas: adecuado si la captura es frontal y con buena iluminacion; no recomendado para angulos extremos.
- Investigacion en STR: el checkpoint y los resultados publicados en el leaderboard TysirAI permiten reproducir y comparar variantes de Florence-2 ajustadas a reconocimiento de texto.
- Filtrado y moderacion de contenido visual: deteccion de texto en imagenes subidas por usuarios para aplicar politicas, aceptando la tasa de error en escenas no controladas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados; fuente: TysirAI str board 2026.3, run b65649fed250ed4e):

| Dataset | Word accuracy (%) | 1 - NED (%) |
|---|---|---|
| IIIT5K | 71.33 | 85.61 |
| SVT | 54.40 | 74.54 |
| IC03 | 56.94 | 74.87 |
| IC13 | 62.19 | 79.13 |
| IC15 | 30.67 | 53.59 |
| SVTP | 29.77 | 52.82 |
| CUTE80 | 50.35 | 72.34 |
| SVHN | 31.15 | 31.19 |
| COCO-Text-V2 (valid) | 17.71 | 37.62 |
| TextZoom | 43.40 | 63.65 |
| Union14M-L curve | 29.35 | 64.64 |
| Union14M-L multi-oriented | 11.61 | 33.63 |
| Union14M-L artistic | 23.89 | 58.85 |

El patron de resultados es coherente con un modelo generativo ajustado a STR: buen rendimiento en datasets de texto limpio y frontal (IIIT5K, IC13) y degradacion marcada en escenas no controladas (IC15, SVTP) y en subconjuntos dificiles de Union14M-L (multi-oriented, artistic). No se han publicado resultados de benchmarks en la informacion disponible para comparativas con modelos especializados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo Florence-2-large en fp16 se situaria en torno a 1.5-2 GB, aunque este dato no esta confirmado para el checkpoint.
- GPU recomendadas: no disponible. Por tamano de la familia Florence-2, una GPU consumer de gama media-alta seria suficiente, pero no hay confirmacion oficial.
- Cabe en GPU consumer: probablemente si, segun el tamano de la familia base; no confirmado.
- Opciones de despliegue: la libreria declarada es `tysirai` (propietaria) y el modelo esta marcado como `hosted`, por lo que el acceso podria ser via endpoint en lugar de inferencia local. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento STR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Florence-2-large-STR (este) | no disponible | no disponible | Ver tabla de benchmarks | MIT (pesos) | Hugging Face, hosted |
| Florence-2-large (Microsoft, base) | ~0.77B | no disponible | No especializado en STR | MIT | Hugging Face |
| SVTR / CRNN especializados | variable (tipicamente <100M) | no aplica | Estado del arte en STR clasico | variable | Multiples repos |

No se dispone de datos de benchmarks comparativos directos en la informacion proporcionada; la comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Rendimiento bajo en escenas no controladas: word accuracy del 30.67% en IC15, 29.77% en SVTP y 11.61% en multi-oriented de Union14M-L, lo que desaconseja su uso en produccion para texto en escena complejo sin un detector y post-proceso robustos.
- Datos de entrenamiento no divulgados: imposibilita evaluar sesgos de dominio, cobertura idiomatica y riesgo de sobreajuste a los benchmarks publicados.
- Resultados no verificados: el campo `verified` es `false` en todos los benchmarks del model-index.
- Riesgo de alucinacion: al ser un modelo generativo, puede producir transcripciones plausibles pero incorrectas, especialmente con texto degradado.
- Restricciones de licencia: pesos MIT permiten uso comercial; el codigo es Apache-2.0; los datos de entrenamiento no divulgados pueden implicar riesgos legales no evaluables.
- Tamano del repo declarado 0.0 GB: posiblemente los pesos no esten alojados en el repositorio y el acceso dependa del servicio hosted del autor.
- Idiomas no declarados: no hay garantia de soporte multilingue ni de alfabetos no latinos.
- Dependencia de la libreria `tysirai`: puede limitar la portabilidad y la integracion con stacks estandar.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/Florence-2-large-STR
- Paper de Florence-2 (referencia arXiv): https://arxiv.org/abs/2311.06242
- Leaderboard de resultados STR: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.3
