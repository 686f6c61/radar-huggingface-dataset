# oidlabs/cue-reflex-4B

## Resumen

CueReflex-E4B es un adaptador LoRA de decisión de tipo "System-1" desarrollado por OidLabs Team sobre el modelo base `google/gemma-4-E4B-it`. A diferencia de un modelo generativo convencional, recibe un estado (estructurado o no), una pregunta de decisión y un conjunto acotado de criterios u opciones, y devuelve en un único forward pass una distribución de probabilidad calibrada sobre las opciones, sin generar texto. Soporta tres tipos de decisión: `choice` (selección categórica entre 2 y 16 opciones), `noul` (verificación binaria sí/no) y `score` (gradación ordinal sobre niveles de rúbrica).

La release v0.4 se centra en mejorar la calidad de decisión, la calibración y el juicio de uso de herramientas, manteniendo una línea base reproducible para evaluación independiente. El adaptador utiliza rango 32 y alpha 64, junto con una cabeza de lectura de letras de respuesta congelada derivada de los embeddings de salida del modelo base y logit softcapping a 30.0. La longitud máxima de prompt es de 8.192 tokens, con rechazo explícito de entradas más largas sin truncado.

Su relevancia actual radica en el patrón de "decisión sin generación": permite enrutar tool calling, clasificar o verificar hipótesis con probabilidades calibradas y menor coste de decodificación que un modelo generativo, con una licencia Apache-2.0 sobre el adaptador. Los resultados publicados en JevBench público (231 ítems) muestran una mejora de precisión del 64,94 % en zero-shot con el base a 81,39 % con CueReflex-E4B v0.4, y una reducción de log loss de 1,1725 a 0,4639.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=32, alpha=64) sobre transformer `google/gemma-4-E4B-it`; cabeza de lectura de letras de respuesta congelada derivada de los embeddings de salida del modelo base, con logit softcapping a 30.0 |
| Parametros totales | No disponible de forma explícita; el repositorio ocupa 1,1 GB y contiene un adaptador PEFT sobre un modelo base E4B |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 8.192 tokens de prompt; las entradas más largas se rechazan sin truncado |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (el modelo base Gemma tiene sus propios términos de acceso) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el runtime standalone descarga automáticamente el modelo base |

## Arquitectura y entrenamiento

CueReflex-E4B es un adaptador LoRA de rango 32 y alpha 64 ajustado sobre `google/gemma-4-E4B-it`. En lugar de generar texto autoregresivamente, el modelo puntúa cada pregunta de decisión de forma independiente y produce una distribución de probabilidad sobre las opciones mediante una cabeza de lectura de letras de respuesta congelada, construida a partir de los embeddings de salida del modelo base, con logit softcapping de 30,0. El formato de prompt es "sandwich" (Pregunta, Estado, Pregunta, Opciones) y admite hasta 16 opciones etiquetadas de `A` a `P`. La inferencia standalone no requiere `decision_head.pt`.

El entrenamiento se realizó sobre ejemplos estructurados de decisión de procedencia comercial, cubriendo las tareas `choice`, `noul` y `score`. No se detalla el número de tokens ni la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO. Las temperaturas de calibración se ajustaron sobre 5.000 decisiones de validación con una política de no afilado (`T >= 1.0`): `choice` = 1,082983732161117; `noul` = 1,0; `score` = 1,1896868804989058. Se incluye un ajuste opcional `noul_commit_band`, activado por defecto en `inference_config.json`, que remapea probabilidades de "sí" en (0,20, 0,50) a 0,199 y en [0,50, 0,80) a 0,801 tras el escalado de temperatura. Los 231 ítems públicos de JevBench se usaron solo para evaluación diagnóstica externa, no para entrenamiento ni calibración.

## Capacidades

- Decisión categórica (`choice`) sobre entre 2 y 16 opciones, con distribución de probabilidad calibrada y confianza de la opción seleccionada.
- Verificación binaria (`noul`) de tipo sí/no con probabilidad de "sí" expuesta directamente.
- Gradación ordinal (`score`) sobre niveles de rúbrica ordenados de 0 a K-1.
- Evaluación en un único forward pass sin generación de texto, lo que reduce el coste de decodificación.
- Procesamiento de estados estructurados o no estructurados mediante formato de prompt "sandwich".
- Soporte de tool calling mediante selección de herramienta entre un conjunto acotado de opciones.
- Scorig por pregunta independiente: cada pregunta se evalúa por separado en una misma petición.
- Cliente Python `CueReflexClient` y servidor HTTP compatible con el endpoint `/v1/systemone` (no es un reemplazo directo de OpenAI ni del SDK de Gemini).
- Ajuste opcional de banda de compromiso para decisiones `noul`.

## Casos de uso

- Enrutamiento de tool calling en agentes: el modelo recibe la petición del usuario y un catálogo de herramientas descritas con criterios y devuelve la herramienta más probable con su confianza, como en el ejemplo público de JevBench de reservar una mesa en un restaurante.
- Clasificación de tickets de soporte: dado el texto de una incidencia y una lista de categorías o colas, se obtiene la distribución de probabilidad por categoría en un forward pass, lo que permite enrutarlo automáticamente y escalar según la confianza.
- Verificación binaria de hipótesis (`noul`): comprobar si una afirmación o una salida de otro modelo cumple una condición dada, útil en pipelines de validación y filtrado.
- Evaluación con rúbrica ordinal (`score`): puntuar respuestas, resúmenes o artefactos según niveles discretos ordenados de un modelo de evaluación, con una calificación calibrada que puede usarse como recompensa o filtro.
- Enrutamiento de intención en asistentes conversacionales: con prompts de hasta 8.192 tokens, se puede incluir contexto de conversación y opciones acotadas para decidir la siguiente acción.
- Desambiguación en pipelines de extracción de datos: ofrecer opciones candidatas y obtener la probabilidad de cada una para registrar la incertidumbre y activar revisión humana cuando la confianza sea baja.
- Selección de modelo o recurso en un sistema compuesto: elegir entre múltiples modelos, endpoints o configuraciones usando criterios descritos y confianza de la decisión.

## Benchmarks y rendimiento

Resultados diagnósticos locales en los 231 ítems públicos de JevBench (`original.jsonl`, `easy.jsonl`, `hard.jsonl`), medidos con el evaluador offline, temperaturas de la release, `noul_commit_band` deshabilitado y ECE de 10 bins. La precisión es exactitud local por argmax, no una puntuación oficial de leaderboard.

| Metrica | Zero-Shot (`gemma-4-E4B-it`) | CueReflex-E4B v0.4 |
|---|---|---|
| Precision | 64,94 % (150 / 231) | 81,39 % (188 / 231) |
| Log loss | 1,1725 | 0,4639 |
| Brier score | 0,5639 | 0,2627 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador PEFT ocupa 1,1 GB en el repositorio y la inferencia carga además el modelo base `google/gemma-4-E4B-it`.
- GPU recomendadas: no disponibles; no se especifican tarjetas concretas.
- Capacidad en GPU de consumo: no disponible; depende del modelo base cargado y de la cuantización empleada, dato no publicado.
- Despliegue: runtime standalone incluido en el paquete `inference/` del repositorio, con cliente Python `CueReflexClient` (modo `model="."` o `endpoint="http://127.0.0.1:8000"`) y servidor HTTP en `/v1/systemone`. La model card no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo indica que cada decisión se resuelve en un único forward pass sin generación de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en JevBench publico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CueReflex-E4B v0.4 | Adaptador LoRA sobre E4B | 8.192 tokens | 81,39 % precision, 0,4639 log loss | Apache-2.0 | Hugging Face (`oidlabs/cue-reflex-4B`) |
| `google/gemma-4-E4B-it` (zero-shot) | Modelo base E4B | No disponible en la informacion proporcionada | 64,94 % precision, 1,1725 log loss | Terminos de Gemma | Hugging Face (`google/gemma-4-E4B-it`) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se reportan tasas; al ser un modelo de decisión, el riesgo se manifiesta como opciones mal seleccionadas o confianza sobrestimada. Las temperaturas de calibracion se ajustaron con una política de no afilado (`T >= 1.0`).
- Contexto: las entradas de más de 8.192 tokens de prompt se rechazan sin truncado.
- Idioma: no se especifican idiomas soportados.
- Licencia: el adaptador es Apache-2.0, pero el modelo base Gemma tiene términos de acceso propios que deben aceptarse antes de la primera carga.
- `noul_commit_band`: activo por defecto en `inference_config.json`; conviene desactivarlo (`"noul_commit_band": false`) si se desean probabilidades solo escaladas por temperatura.
- La inferencia standalone no carga `calibration.json`, que conserva la procedencia del ajuste; las temperaturas efectivas están en `inference_config.json`.
- El endpoint `/v1/systemone` no es un reemplazo directo de los SDK de OpenAI o Gemini.
- Los resultados de JevBench son diagnósticos locales y no puntuaciones oficiales de leaderboard.

## Enlaces

- Hugging Face: https://huggingface.co/oidlabs/cue-reflex-4B
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Guia de inferencia standalone: https://huggingface.co/oidlabs/cue-reflex-4B/blob/main/inference/README.md
- Ejemplo publico de JevBench: https://github.com/fstandhartinger/jevbench/blob/609a664e81f46e03731600bd7bd9f1b7a61257c5/datasets/public/easy.jsonl#L44
