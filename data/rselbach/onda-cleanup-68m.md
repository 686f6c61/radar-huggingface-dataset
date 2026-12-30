# rselbach/onda-cleanup-68m

## Resumen
Onda Cleanup 68M es un modelo encoder de 68,2 millones de parámetros desarrollado por rselbach y derivado de `jhu-clsp/ettin-encoder-68m`, un encoder basado en la arquitectura ModernBERT. Está diseñado específicamente como postprocesador de transcripciones de dictado en inglés para la herramienta Onda (https://github.com/rselbach/onda), y se distribuye como un GGUF autocontenido de 41,0 MiB en cuantización Q4_K_M.

El modelo resuelve un problema acotado: convertir transcripciones en bruto de ASR en texto limpio, puntuado y formateado sin recurrir a generación autorregresiva. Para ello realiza una única pasada bidireccional del encoder y predice ocho cabezas de edición a nivel de palabra (`op`, `itn`, `case`, `space_before`, `break_before`, `line_prefix`, `md_style`, `punct_after`), que se renderizan de forma determinista en Onda. Esta restricción estructural le impide inventar respuestas o añadir texto adicional.

Es relevante porque demuestra que un modelo de 41 MiB puede superar en precisión y latencia a modelos generativos mucho mayores (hasta 0,8B) en tareas de limpieza de dictado, con ~6,5 ms de latencia mediana en Apple M4 Pro con backend Metal de llama.cpp.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (backbone `jhu-clsp/ettin-encoder-68m`, 22 capas, hidden size 512, arquitectura `modern-bert` en llama.cpp) con cabeza lineal de etiquetado `[79, 512]` embebida |
| Parametros totales | 68.144.640 (backbone 68,2M + cabeza 40,5K) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la model card) |
| Tipos de cuantizacion | Q4_K_M (`q4_0` en embeddings de token + cabeza fp16 embebida) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (`onda-cleanup-68m-Q4_K_M.gguf`, 43.025.824 bytes / 41,0 MiB) |

## Arquitectura y entrenamiento
El modelo se apoya en `jhu-clsp/ettin-encoder-68m`, un encoder de 22 capas con tamaño oculto de 512, al que se añade una proyección lineal única `[79, 512]` más un sesgo `[79]` (40,5K parámetros en total). La cabeza se empaqueta como pesos fp16 little-endian y sesgo fp32 dentro de los metadatos KV del GGUF (`onda.tagger.version="1"`, `onda.tagger.hidden="512"`, `onda.tagger.logits="79"`, `onda.tagger.head_sizes="40,13,5,3,3,3,5,7"`, `onda.tagger.head_f16_b64`). El formato de entrada sigue el patrón `[CLS] App: <AppName|None> [SEP] <word_0> <word_1> ... [SEP]`, extrayendo la embedding de la última capa en el primer subword de cada palabra delimitada por espacios.

El entrenamiento se realizó sobre 33.774 pares de limpieza de dictado en inglés alineados por palabras (DP-aligned), que cubren transcripciones sin puntuar y salidas realistas de ASR puntuadas y capitalizadas (Parakeet / Apple System Speech). El dataset incluye muletillas, tartamudeos, autocorrecciones, cancelaciones completas, números/horas/dinero/porcentajes/años/dígitos hablados, saltos de línea hablados (`new line`, `new paragraph`), comandos Markdown (`header`/`heading`, `bullet`/`bullet point`, `bold`, `italic`), emojis, código/URLs/comandos de terminal y controles negativos literales. Parte de los pares se derivan de datasets sintéticos de dictado y etiquetas de destilación generadas con `deepseek-flash`. No se especifica el uso de RLHF o DPO.

## Capacidades
- Limpieza de transcripciones de dictado en inglés: eliminación de muletillas, tartamudeos, repeticiones y autocorrecciones.
- Puntuación y capitalización automáticas, incluyendo puntuación tras comandos hablados.
- Corrección de formato conversacional hablado a texto normalizado: números, horas, dinero, porcentajes, años y dígitos (ITN).
- Inserción de saltos de línea y párrafos mediante comandos verbales (`new line`, `new paragraph`).
- Formateo Markdown activado por voz: encabezados (`header`/`heading`), listas (`bullet`/`bullet point`), `bold` e `italic`.
- Manejo de emojis, código, URLs y comandos de terminal dictados.
- Etiquetado de tipo de token (pipeline `token-classification`) que predice ocho cabezas de edición determinística.
- Restricción de seguridad estructural: no genera texto libre, por lo que no puede alucinar respuestas ni añadir comentarios.
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso
- Transcripción de notas en aplicaciones de escritorio: el modelo actúa como etapa de postprocesado tras el ASR y convierte una salida sin puntuar en texto limpio con las cabeceras y listas dictadas, gracias a que el renderizado es determinista y no autorregresivo.
- Integración en flujos de dictado de código: las cabezas `md_style` y `line_prefix` permiten transformar comandos hablados en formato de código o Markdown, útil para desarrolladores que redactan documentación hablando.
- Dictado por voz en aplicaciones móviles o de bajo consumo: con 41,0 MiB en Q4_K_M y ~6–7 ms de latencia en Apple Silicon, encaja en dispositivos sin GPU dedicada.
- Normalización de datos de ASR en pipelines de datos: se puede aplicar el modelo en lote sobre transcripciones inglés para normalizar números, capitalización y puntuación antes de almacenar o buscar.
- Privacidad de voz: al tratarse de un modelo local sin generación libre, puede incrustarse en apps de dictado que no quieren enviar audio ni texto a servicios externos.
- Postprocesado de salida de Parakeet o Apple System Speech: la model card indica entrenamiento específico sobre esas salidas puntuadas, por lo que es adecuado como capa de corrección sobre ASR real en producción.
- Filtro de comandos de edición en asistentes de escritura: las cabezas `op` y `case` permiten decidir si una palabra se mantiene, borra o transforma, sin riesgo de que el sistema añada contenido no dictado.

## Benchmarks y rendimiento
Evaluado de extremo a extremo con el helper `onda-cleanup-helper` en `llama.cpp` con backend Metal (Apple M4 Pro) y con el renderizador determinista de Onda:

| Benchmark | Casos | Aprobados | Exacto | Word F1 | Latencia p50 / p95 |
|---|---:|---:|---:|---:|---:|
| Dictado sin puntuar (`cases.jsonl`) | 189 | 186 / 189 (98,4%) | 79,9% | 0,993 | 6,5 ms / 10,7 ms |
| ASR real puntuado (`cases_asr.jsonl`) | 78 | 75 / 78 (96,2%) | 87,2% | 0,998 | 6,9 ms / 8,7 ms |
| Barrido de estrés `"new line"` | 50 | 50 / 50 (100,0%) | no disponible | no disponible | ~7 ms |

Comparativa sobre el benchmark de 189 casos:

| Modelo | Tamano | Aprobados | Latencia p50 |
|---|---:|---:|---:|
| Onda Cleanup 68M (Q4_K_M, ModernBERT edit-tagger) | 41,0 MiB | 186 / 189 (98,4%) | 6,5 ms |
| Onda Cleanup 0.6B (Q4_K_M, Qwen3-0.6B generativo) | 294,3 MiB | 178 / 189 (94,2%) | 50 ms |
| Coot Scribe 0.8B (Q4_K_M, generativo) | 509,9 MiB | 134 / 189 (70,9%) | 100 ms |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware
- VRAM estimada: el fichero GGUF Q4_K_M ocupa 41,0 MiB, por lo que la inferencia cabe en cualquier entorno con algo más de memoria que el propio fichero cargado; no se publican cifras exactas de VRAM pico.
- GPU recomendadas: la evaluación se realizó en Apple M4 Pro con backend Metal; no se mencionan pruebas en GPU dedicadas (A100, H100, RTX 4090) ni en CPU.
- Cabe en GPU de consumidor: por tamaño, sí cabe en cualquier GPU integrada o dedicada, pero no hay medición pública que lo confirme.
- Opciones de despliegue: `llama.cpp` (arquitectura `modern-bert`); la integración de referencia es `onda-cleanup-helper`. No se documenta soporte de vLLM, TGI, Ollama ni otros frameworks.
- Latencia y throughput: ~7 ms por pasada en Apple M4 Pro; p50 de 6,5 ms (dictado sin puntuar) y 6,9 ms (ASR real); p95 de 10,7 ms y 8,7 ms respectivamente. No se documenta throughput agregado por segundo.

## Comparativa con modelos similares
| Modelo | Tipo | Parámetros / tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Onda Cleanup 68M | Encoder edit-tagger (ModernBERT) | 68,1M / 41,0 MiB Q4_K_M | no disponible | MIT | GGUF en HF |
| Onda Cleanup 0.6B | Generativo (Qwen3-0.6B) | 0,6B / 294,3 MiB Q4_K_M | no disponible | no disponible | mencionado en la model card |
| Coot Scribe 0.8B | Generativo | 0,8B / 509,9 MiB Q4_K_M | no disponible | no disponible | mencionado en la model card |

En rendimiento sobre el benchmark de 189 casos, Onda Cleanup 68M obtiene 98,4% de aprobados frente al 94,2% de Onda Cleanup 0.6B y el 70,9% de Coot Scribe 0.8B, con latencia p50 de 6,5 ms frente a 50 ms y 100 ms respectivamente. Solo se dispone de los datos publicados por el autor en la model card.

## Limitaciones y advertencias
- Sesgos: no se documentan análisis de sesgo; el entrenamiento se limita a inglés y a voces de ASR específicas (Parakeet, Apple System Speech).
- Alucinación: por diseño no puede generar texto libre, pero sí puede aplicar transformaciones incorrectas sobre palabras dictadas si el contexto de entrenamiento no cubre el dominio.
- Idioma: soporte exclusivo de inglés, pese a que el tag de idioma sea `en`; no hay evidencia de robustez en otros idiomas.
- Contexto: la longitud máxima no se especifica, por lo que el uso en transcripciones muy largas requiere validación propia.
- Licencia: MIT, permite uso comercial con atribución al backbone `jhu-clsp/ettin-encoder-68m` y a los datos de destilación; no se documentan restricciones adicionales.
- Formato propietario: la cabeza de etiquetado se empaqueta en metadatos KV del GGUF con claves `onda.tagger.*`, lo que condiciona su uso fuera del ecosistema Onda.
- Datos del entrenamiento: parte de las etiquetas se generó con `deepseek-flash`, por lo que hereda sesgos de ese modelo.
- Repositorio: 0 descargas y 0 likes en el momento de la consulta; el modelo es reciente y no cuenta con validación independiente externa.

## Enlaces
- Hugging Face: https://huggingface.co/rselbach/onda-cleanup-68m
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Repositorio Onda: https://github.com/rselbach/onda
- Licencia MIT del repositorio (referenciada en la model card): `LICENSE` dentro del repositorio del modelo
