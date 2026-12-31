# webmp3/Sakura-Sleight-2B-GGUF

## Resumen
Sakura · Sleight-2B (GGUF) es una cuantización comunitaria en formato GGUF de Sleight-2B, un modelo de 1.881.825.088 parámetros (cerca de 2B) desarrollado por xyrod6 y orientado a la interacción con interfaces gráficas (computer use / GUI agent). No es un modelo conversacional: responde a preguntas fijas sobre una lista de controles accesibles o sobre una captura de pantalla para decidir el siguiente paso de una tarea (qué control pulsar, dónde escribir, qué atajo usar).

La versión aquí descrita la publica el usuario webmp3 en cinco tamaños de cuantización (Q3_K_M a Q8_0) más un proyector visual en F16, todo bajo licencia Apache 2.0. Su relevancia radica en que permite ejecutar un agente de automatización de escritorio en hardware modesto: las variantes más ligeras ocupan en torno a 1,1-1,4 GB, y con imagen de entrada caben en tarjetas de 4 GB como una GTX 1650. Incluye además un script propio (`hand_gguf.py`) que conecta el programa original del autor (`hand.py`) con llama.cpp.

El pipeline declarado en el Hub es `image-text-to-text`, el idioma soportado es únicamente inglés y la fecha de creación del repositorio es el 28 de diciembre de 2026. El modelo base es xyrod6/Sleight-2B, a su vez derivado de Qwen3.5-2B.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5-2B; no disponible el detalle exacto de capas/atención |
| Parametros totales | 1.881.825.088 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la model card; el ejemplo de servidor usa `-c 8192` |
| Tipos de cuantizacion | GGUF Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyector multimodal mmproj en F16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal GGUF F16 |

## Arquitectura y entrenamiento
Sleight-2B parte de Qwen3.5-2B y conserva un componente de visión que en esta publicación va separado como `mmproj-Sleight-2B-F16.gguf` (668 MB, alrededor de 0,6 GiB). El modelo no genera texto libre: está especializado en elegir el siguiente control a partir de listas de controles de accesibilidad o de capturas de pantalla. La model card indica que el autor lo entrenó con listas de controles de macOS y que en Windows solo se han medido capturas de pantalla. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La cuantización GGUF la realiza la comunidad (webmp3) a partir de los pesos originales, no el autor del modelo. Un detalle relevante: la cabeza de predicción adicional (MTP) del modelo original se ha omitido en estas conversiones, y la model card afirma que esto no cambia las respuestas. Las variantes publicadas abarcan Q3_K_M (1,11 GB), Q4_K_M (1,29 GB), Q5_K_M (1,42 GB), Q6_K (1,56 GB) y Q8_0 (2,01 GB), y se acompañan de `hand.py`, `hand.json` (el programa original del autor, sin modificaciones) y `hand_gguf.py`, un adaptador nuevo para usar los GGUF mediante llama.cpp.

## Capacidades
- Decisión del siguiente paso en una tarea de escritorio a partir de una lista de controles accesibles (botones, campos de texto, filas).
- Localización de un elemento en una captura de pantalla a partir de una instrucción en lenguaje natural (devuelve coordenadas x, y).
- Clasificación del tipo de acción: pulsar (`click`), escribir (`type`), atajo (`press`), tarea terminada (`finished`) o derivar a planificador (`planner`, cuando no está seguro).
- Estimación de confianza (`certainty`) asociada a cada decisión.
- Capacidad de "esperar" cuando no ha recibido suficiente información para actuar.
- Lectura de controles de programas de Windows (según la descripción del autor).
- Apoyo a tareas completas mediante `hand.run` en el programa del autor.
- Multimodal imagen-texto (capturas de pantalla) mediante el proyector mmproj.
- No es un modelo conversacional; no soporta tool calling genérico ni razonamiento en lenguaje natural libre.

## Casos de uso
- Automatización de tareas repetitivas en macOS: dada una lista de controles de una app (por ejemplo Notes), `hand.next()` devuelve qué control pulsar para "abrir mi nota de la compra". El modelo es adecuado porque fue entrenado específicamente con listas de controles de Mac.
- Asistentes de accesibilidad: para usuarios con movilidad reducida, el modelo sugiere el siguiente control a activar en una app de escritorio a partir de la lista de controles expuesta por el sistema.
- Automatización en Windows con capturas: `hand.look("screenshot.png", "añadir una nota")` devuelve coordenadas sobre la captura; útil en programas de Windows donde solo se dispone de imagen (aunque el autor solo ha medido capturas en Windows).
- RPA ligera en equipos sin GPU dedicada: con Q3_K_M o Q4_K_M el modelo cabe en consumibles y puede ejecutarse en CPU mediante llama.cpp, adecuado para flujos internos de bajo volumen.
- Pipelines de pruebas de interfaz: integrar el modelo en un script de QA que, tras cada paso de una prueba de UI, verifique cuál es el siguiente control objetivo y detecte desviaciones.
- Prototipado de agentes GUI en servidor local: desplegar llama-server con `-c 8192` y consumir la API HTTP del ejemplo para experimentar con automatización sin enviar datos fuera del equipo.
- Generación de pasos en herramientas de automatización de escritorio para tareas de edición sencillas (notas, búsquedas, listas), donde la ventana de contexto usada en el ejemplo (8192) permite incluir listas de controles largas.

## Benchmarks y rendimiento
La model card publica dos bloques de resultados: los del modelo original (medidos por el autor) y los de la conversión GGUF (comprobaciones pequeñas de la comunidad).

Benchmarks del modelo original (Sleight-2B frente a su punto de partida Qwen3.5-2B):

| Metrica | Sleight-2B | Qwen3.5-2B |
|---|---:|---:|
| Siguiente paso de tarea, 14 apps cotidianas | 93 % | 1 % |
| Punto correcto en captura, mismas apps | 96 % | no probado |
| Punto correcto en captura, otras apps de Mac | 63 % | 48 % |
| Punto correcto en captura, 10 programas adicionales (mayormente Windows) | 68 % | no probado |
| Espera cuando no ha recibido suficiente informacion | 83 % | no probado |

Nota del autor: se cuentan pasos individuales, no tareas completas; en solitario el modelo resolvió 9 de 63 peticiones completas.

Comprobaciones de las cuantizaciones GGUF (40 pasos sintéticos y 12 capturas dibujadas):

| Variante | Mismo paso que el original | Paso correcto | Punto correcto en captura | Diferencia media de certeza |
|---|---:|---:|---:|---:|
| Pesos originales | – | 38/40 | 12/12 | – |
| Q3_K_M | 40/40 | 38/40 | 12/12 | 0,008 |
| Q4_K_M | 40/40 | 38/40 | 12/12 | 0,001 |
| Q5_K_M | 40/40 | 38/40 | 12/12 | 0,003 |
| Q6_K | 40/40 | 38/40 | 12/12 | 0,001 |
| Q8_0 | 40/40 | 38/40 | 12/12 | 0,001 |

Los dos fallos comunes ("skip this song", "I want to change the volume") son idénticos en las originales y en las cuantizadas. En capturas de 1440 × 900 los puntos difieren hasta 71 píxeles del original, siempre dentro del control correcto. No se informan cifras de velocidad ni de throughput.

## Requisitos de hardware
- VRAM estimada con imagen de entrada (todos los pesos en la GPU, `-ngl 99`), según la model card: Q3_K_M 1,3 GiB; Q4_K_M 1,4 GiB; Q5_K_M 1,5 GiB; Q6_K 1,7 GiB; Q8_0 2,0 GiB. Incluye 0,6 GiB del proyector de visión.
- Tarjeta mínima indicada: 4 GB (por ejemplo, GTX 1650), dejando entre 2,0 y 2,7 GiB para contexto y buffers según la cuantización; contextos largos requieren más memoria.
- Cabe en GPU de consumo con 4 GB o más; los archivos también pueden ejecutarse sin tarjeta gráfica (más lento).
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj mmproj-Sleight-2B-F16.gguf -ngl 99 -c 8192 -np 1`), y en general cualquier runtime compatible con GGUF y llama.cpp; el repo no menciona vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles; la model card evita dar cifras de velocidad.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Sakura-Sleight-2B-GGUF (este) | 1.881.825.088 | no disponible (ejemplo con 8192) | GUI agent / computer use multimodal en ingles | Apache 2.0 | GGUF en Hugging Face |
| Sleight-2B (original) | mismo base | no disponible | GUI agent multimodal | Apache 2.0 | pesos en Hugging Face |
| Qwen3.5-2B | no disponible en la informacion | no disponible | LLM de proposito general | no disponible en la informacion | disponible en el Hub |

La model card aporta una única comparación numérica relevante: en el siguiente paso de tarea en 14 apps cotidianas, Sleight-2B obtiene 93 % frente a 1 % de Qwen3.5-2B, su punto de partida. No se dispone de datos de benchmarks comparables con otros agentes GUI de la información proporcionada.

## Limitaciones y advertencias
- No es un modelo conversacional: solo responde a preguntas fijas sobre listas de controles o capturas; debe usarse a través de `hand.py`/`hand_gguf.py`.
- Solo inglés: el autor lo entrenó con listas de controles de Mac; en Windows solo ha medido capturas de pantalla.
- Puede estar seguro y equivocarse; no pide confirmación antes de enviar, pagar o borrar nada. La responsabilidad de las salvaguardas recae en el código del usuario.
- El modelo original resolvió solo 9 de 63 peticiones completas en solitario: es fiable a nivel de paso, no de tarea completa.
- Se ha omitido la cabeza MTP original; la model card afirma que no altera las respuestas, pero es un cambio respecto al modelo base.
- Las cifras de VRAM proceden de los encabezados de los archivos y no se han medido en las tarjetas indicadas; los contextos largos requieren más memoria.
- Las comprobaciones de las cuantizaciones son pruebas pequeñas en máquinas de GitHub sin GPU y no constituyen un benchmark.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución del estándar; la model card no indica restricciones adicionales.

## Enlaces
- Hugging Face: https://huggingface.co/webmp3/Sakura-Sleight-2B-GGUF
- Modelo original Sleight-2B: https://huggingface.co/xyrod6/Sleight-2B
- Sección de benchmarks del original: https://huggingface.co/xyrod6/Sleight-2B#benchmarks
- Licencia Apache 2.0: https://huggingface.co/webmp3/Sakura-Sleight-2B-GGUF/blob/main/LICENSE
- llama.cpp (releases): https://github.com/ggml-org/llama.cpp/releases
- Punto de partida Qwen3.5-2B (enlace truncado en la model card): https://huggingface.co/Qwen/Qwen
