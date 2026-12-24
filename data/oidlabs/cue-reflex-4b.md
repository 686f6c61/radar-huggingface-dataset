# oidlabs/cue-reflex-4B

## Resumen

CueReflex-E4B es un modelo de decisión de "sistema 1" desarrollado por OidLabs Team y publicado en noviembre de 2026. Se trata de un adaptador LoRA de rango 32 y alpha 64 entrenado sobre google/gemma-4-E4B-it, un modelo base de la familia Gemma 4 de Google en su variante E4B (instruction-tuned).

A diferencia de un modelo generativo convencional, CueReflex-E4B recibe un estado (estructurado o no estructurado), una pregunta de decisión y un conjunto acotado de criterios u opciones, y devuelve en una única pasada hacia delante una distribución de probabilidad calibrada sobre esas opciones, sin generar texto. Soporta tres tipos de decisión: `choice` (selección categórica entre 2 y 16 opciones), `noul` (verificación binaria sí/no) y `score` (gradación ordinal sobre niveles de rúbrica).

Su relevancia práctica reside en que ofrece una alternativa rápida y calibrada a la generación de texto para tareas de enrutado, clasificación y verificación, con métricas de calibración explícitas (temperaturas ajustadas en validación) y un runtime de inferencia independiente que no requiere servidor. La evaluación diagnóstica local sobre 231 ítems del benchmark público JevBench muestra una mejora sustancial frente al modelo base en modo zero-shot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapter (r=32, alpha=64) sobre transformer google/gemma-4-E4B-it, con readout de letra de respuesta congelado con logit softcapping (30.0) |
| Parametros totales | no disponible (adaptador PEFT; el base es E4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens de prompt (las entradas más largas se rechazan sin truncado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (adaptador); el modelo base requere aceptar los términos de acceso de Google Gemma |
| Formato de pesos | PEFT/safetensors (repo de 1,1 GB); opcionalmente decision_head.pt (no necesario en inferencia standalone) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre google/gemma-4-E4B-it. La cabeza de decisión es un readout congelado de letras de respuesta derivado de los embeddings de salida del modelo base, con logit softcapping a 30.0. El formato de prompt es `sandwich` (Question, State, Question, Options) y las opciones se codifican como letras de `A` a `P` (máximo 16 opciones). No hay generación de texto en la salida: el modelo puntúa cada pregunta por separado y devuelve probabilidades y confianza.

El entrenamiento se realizó sobre ejemplos estructurados de decisión curados y con licencia comercial amigable, cubriendo las tareas `choice`, `noul` y `score`. No se detallan el número de tokens ni la composición exacta del dataset. Las temperaturas de calibración se ajustaron sobre 5.000 decisiones de validación con una política de no afinar (T >= 1.0): `choice` = 1.082983732161117, `noul` = 1.0 y `score` = 1.1896868804989058. El ajuste de tempertura se aplica en el runtime (`inference_config.json`) y `calibration.json` conserva la procedencia del ajuste. El ajuste `noul_commit_band` está activado por defecto: tras el escalado de temperatura, las probabilidades de "sí" en (0.20, 0.50) pasan a 0.199 y las de [0.50, 0.80) a 0.801.

## Capacidades

- Selección categórica (`choice`) entre 2 y 16 opciones con distribución de probabilidad calibrada.
- Verificación binaria (`noul`) con probabilidad de "sí" como confianza.
- Gradación ordinal (`score`) sobre niveles de rúbrica ordenados de 0 a K-1.
- Puntuación en una sola pasada hacia delante sin generación de texto.
- Enrutado de herramientas (tool selection) a partir de descripciones de criterios.
- Calibración de probabilidades mediante temperaturas ajustadas por tipo de decisión y ajuste opcional de banda NOUL.
- Manejo de entradas estructuradas o no estructuradas hasta 8.192 tokens de prompt.
- Cliente Python (`CueReflexClient`) con modo local (`model="."`) y modo servidor (`endpoint="http://..."`), con autenticación opcional mediante `api_key` que envía peticiones a `/v1/systemone`.
- No es compatible como reemplazo directo de los SDK de OpenAI o Gemini.

## Casos de uso

- Enrutado de herramientas en asistentes: dada una petición del usuario en lenguaje natural y un catálogo de herramientas con descripciones, el modelo devuelve la herramienta más probable en una única pasada, con confianza. Es adecuado porque el formato `choice` está pensado exactamente para selección entre criterios acotados.
- Clasificación de tickets de soporte: con un estado estructurado (texto del ticket, metadatos) y una rúbrica de categorías, se obtiene la categoría con probabilidad calibrada para derivar al equipo correspondiente y priorizar por confianza (umbral de escalado humano).
- Filtrado y verificación binaria: usando `noul`, se puede verificar si un documento cumple una condición (por ejemplo, si contiene información sensible o si una respuesta está respaldada por el contexto) con probabilidad de "sí" interpretable.
- Evaluación automática de calidad: mediante `score` sobre niveles ordenados de rúbrica, el modelo funciona como juez rápido de respuestas o candidatos, devolviendo una nota ordinal con distribución sobre los niveles.
- Decodificación especulativa y guía de generación: el modelo actúa como selector rápido de la siguiente categoría o acción plausible en un pipeline generativo, reduciendo latencia al no requerir generación de texto completo.
- Calibración de confianza en producción: las temperaturas ajustadas y el ajuste `noul_commit_band` permiten usar las probabilidades de salida como scores de confianza para automatizar decisiones cuando la confianza supera un umbral.
- Selección de agente o plan: dado un contexto de conversación y una lista de subagentes o pasos, el modelo elige el siguiente paso óptimo entre hasta 16 opciones, adecuado para bucles de decisión de baja latencia.

## Benchmarks y rendimiento

Resultados diagnósticos locales sobre los 231 ítems públicos de JevBench (`original.jsonl`, `easy.jsonl`, `hard.jsonl`), medidos con el evaluador offline usando las temperaturas de la release (`noul_commit_band` desactivado, ECE de 10 bins, mismo criterio que la línea base zero-shot). La precisión es precisión argmax local, no una puntuación oficial de leaderboard.

| Métrica | Zero-Shot (gemma-4-E4B-it) | CueReflex-E4B v0.4 |
|---|---:|---:|
| Accuracy | 64,94% (150/231) | 81,39% (188/231) |
| Log Loss | 1,1725 | 0,4639 |
| Brier Score | 0,5639 | 0,2627 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repo del adaptador ocupa 1,1 GB; en inferencia standalone se descarga y carga automáticamente el modelo base google/gemma-4-E4B-it, por lo que el requisito real de VRAM depende del tamaño completo del base en el formato descargado.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible en la información; depende del base E4B y de la arquitectura de la máquina.
- Opciones de despliegue: cliente Python `CueReflexClient` con carga local (`model="."`) o contra servidor (`endpoint="http://127.0.0.1:8000"`), con API HTTP en `/v1/systemone`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El modelo está diseñado para una única pasada hacia delante sin generación de texto, lo que en principio reduce la latencia respecto a un modelo generativo, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Accuracy JevBench (231) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CueReflex-E4B v0.4 | google/gemma-4-E4B-it | E4B + LoRA r=32 | 8.192 tokens | 81,39% | Apache-2.0 (adaptador) | Hugging Face, PEFT |
| gemma-4-E4B-it zero-shot | — | E4B | no disponible en esta ficha | 64,94% | Términos Gemma | Hugging Face |
| Otros modelos de decisión comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: los 231 ítems públicos de JevBench son evaluación diagnóstica local, no una puntuación oficial de leaderboard.

## Limitaciones y advertencias

- Limitación de longitud: las entradas de prompt superiores a 8.192 tokens se rechazan sin truncado; no hay compresión automática.
- Límite de opciones: máximo 16 opciones por pregunta (`A`–`P`); para catálogos mayores hay que particionar o filtrar previamente.
- No es un reemplazo directo de los SDK de OpenAI o Gemini; el cliente habla con `/v1/systemone`.
- Riesgo de alucinación: el modelo no genera texto, pero su selección y sus probabilidades pueden estar mal calibradas fuera de la distribución de los datos entrenados. La calibración se ajustó sobre 5.000 decisiones de validación, no sobre dominios arbitrarios.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar del base Gemma, podrían heredarse sesgos del modelo base y de los datos de entrenamiento del adaptador.
- Idiomas soportados: no disponibles; no se confirma cobertura multilingüe.
- Licencia: el adaptador es Apache-2.0, pero el modelo base Gemma requiere aceptar los términos de acceso de Google antes de la primera carga, por lo que el uso comercial está sujeto a ambos conjuntos de condiciones.
- El ajuste `noul_commit_band` altera las probabilidades de forma no monótona (bandas (0.20, 0.50) y [0.50, 0.80)); debe revisarse antes de producción para no distorsionar umbrales de decisión.
- `calibration.json` no se carga en la inferencia standalone; solo `inference_config.json` con las temperaturas. Si se modifica la configuración, hay que validar la calibración de nuevo.
- Los resultados de JevBench son diagnósticos locales, no puntuaciones oficiales.
- El repo tiene solo 118 descargas y 1 like; no hay soporte comunitario ni garantía de mantenimiento verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oidlabs/cue-reflex-4B
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Guía de inferencia standalone: https://huggingface.co/oidlabs/cue-reflex-4B/blob/main/inference/README.md
- Ejemplo público JevBench: https://github.com/fstandhartinger/jevbench/blob/609a664e81f46e03731600bd7bd9f1b7a61257c5/datasets/public/easy.jsonl#L44
