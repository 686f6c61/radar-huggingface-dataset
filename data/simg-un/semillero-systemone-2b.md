# simg-un/semillero-systemone-2b

## Resumen

`semillero-systemone-2b` es un modelo de decisiones tipadas de 2.000 millones de parámetros desarrollado por el usuario `simg-un`. A diferencia de un modelo generativo convencional, recibe un estado (texto libre o JSON) junto con preguntas estructuradas de tres tipos —`choice` (elegir una opción entre N), `noul` (sí/no) y `score` (nivel de una rúbrica ordenada)— y devuelve probabilidades calibradas en una única pasada hacia delante, sin generar texto. Técnicamente es un adapter LoRA (r=16, 16,8 M de parámetros entrenables, 65 MB) montado sobre el modelo base `Qwen/Qwen3.5-2B` (~1.900 M de parámetros, Apache-2.0).

El modelo está entrenado únicamente con datos de licencias permisivas en inglés, español y portugués, e incluye datasets como `caiovicentino1/eikos-decisions`, `AmazonScience/massive`, `google-research-datasets/paws-x`, `google/civil_comments`, `nvidia/HelpSteer2`, `nvidia/Aegis-AI-Content-Safety-Dataset-2.0` y `nvidia/Nemotron-Safety-Guard-Dataset-v3`. Su relevancia actual radica en que ocupa la única entrada de 2B en el benchmark OpenDecisions (Capability 66,7), acercándose a modelos de 4B (67,7–77,1) con una fracción del coste computacional.

El formato de petición es compatible con las APIs denominadas "System One", aunque el autor declara explícitamente que no está afiliado a TypeSafe AI ni a Jev. Existe también una versión ya fusionada sin PEFT (`simg-un/semillero-systemone-2b-merged`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-2B) con adapter LoRA r=16 |
| Parametros totales | ~1.900 M (base Qwen3.5-2B) + 16,8 M entrenables en el adapter |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el ejemplo oficial usa bf16) |
| Idiomas soportados | Inglés (en), español (es), portugués (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter PEFT/LoRA); existe versión fusionada en safetensors |

## Arquitectura y entrenamiento

El modelo es un adapter LoRA de rango 16 (16,8 M de parámetros entrenables, ~65 MB) sobre `Qwen/Qwen3.5-2B`, un transformer decoder-only de ~1.900 M de parámetros. La inferencia no genera texto: se leen los logits de los códigos de letra (A, B, C…) en la posición de respuesta y se aplica un softmax con una temperatura específica por tipo de pregunta, definida en `decision_config.json`. Cada pregunta se resuelve en una sola pasada hacia delante.

El entrenamiento se realizó exclusivamente con datos de licencias permisivas en tres idiomas (en, es, pt), combinando el dataset de decisiones `caiovicentino1/eikos-decisions` con datasets de clasificación, paráfrasis, moderación y seguridad (`AmazonScience/massive`, `google-research-datasets/paws-x`, `google/civil_comments`, `nvidia/HelpSteer2`, `nvidia/Aegis-AI-Content-Safety-Dataset-2.0`, `nvidia/Nemotron-Safety-Guard-Dataset-v3`). No se especifica en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

La innovación técnica destacable es el enfoque de "decisión tipada" con calibración explícita por tipo de pregunta: el prompt del sistema está fijado (`You are a System One decision model...`) y el autor advierte de que no debe modificarse, ya que el modelo fue entrenado con ese formato exacto.

## Capacidades

- Clasificación de texto con opciones múltiples (`choice`): elegir una opción entre N alternativas con probabilidades calibradas.
- Decisiones binarias (`noul`): evaluar si una afirmación se cumple (sí/no).
- Puntuación ordinal (`score`): asignar un nivel de una rúbrica ordenada de menor a mayor.
- Clasificación zero-shot: el modelo no requiere ejemplos previos en el prompt.
- Calibración de probabilidades: temperaturas por tipo de pregunta definidas en `decision_config.json`.
- Procesamiento de estado en texto libre o JSON estructurado.
- Multilingüe en inglés, español y portugués.
- Inferencia en una sola pasada por pregunta, sin generación de texto (menor latencia que un modelo generativo equivalente).
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Moderación de contenido: el modelo puede clasificar comentarios o mensajes en categorías de seguridad (`choice`) o decidir si un texto infringe una política (`noul`), aprovechando que fue entrenado con datasets de seguridad como Aegis y Nemotron Safety Guard. La calibración de 88,7 en `noul` lo hace adecuado para umbrales ajustables en producción.
- Enrutamiento de tickets de soporte: dado el texto de una incidencia, el modelo elige entre N colas o departamentos (`choice`) en una sola pasada, con latencia de ~100–150 ms por pregunta en una RTX 3060.
- Evaluación automática de respuestas: con preguntas de tipo `score` sobre una rúbrica ordenada (por ejemplo, calidad de una respuesta de un chatbot), el modelo devuelve un nivel con probabilidad calibrada, útil para pipelines de evaluación de LLM.
- Clasificación de intenciones en asistentes conversacionales: sobre el estado en JSON (historial, metadatos del usuario), el modelo decide la siguiente acción o intención entre opciones predefinidas, en inglés, español o portugués.
- Filtrado de datos para entrenamiento: decidir si un par de textos es una paráfrasis (`noul`) o asignar una puntuación de calidad (`score`) a muestras de un dataset, usando el modelo como juez ligero.
- Sistemas de decisión con estado estructurado: en agentes o workflows donde el estado es un JSON con campos conocidos, el modelo responde preguntas tipadas sobre ese estado sin necesidad de generar texto, lo que simplifica el parseo y reduce errores.
- Análisis de sentimiento ordinal: con una rúbrica de cinco niveles (`score`), clasificar reseñas o comentarios en una escala ordenada con probabilidades calibradas.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| OpenDecisions (scorer oficial) | Capability 66,7 (Intelligence 45,6; Calibration 87,8); 2352 de 2352 ítems predichos |
| OpenDecisions — choice | accuracy 71,2 %; competence 62,1; calibration 86,3 |
| OpenDecisions — noul | accuracy 76,3 %; competence 49,4; calibration 88,7 |
| OpenDecisions — score | accuracy 56,3 %; competence 25,4; calibration 88,2 |
| Heldout de eikos-decisions (1.191 ítems, familias no vistas) | 86,1 % (en 86,0 %, es 85,7 %, pt 87,6 %) |
| Holdout de Nimble (324 ítems) | 67,6 % |

Referencia de la tabla de OpenDecisions (2026-10-15): Jev 1.13.0 80,1 · Wald-4B 77,1 · Jeff-1.0-Qwen-4B 67,7 · SemIf (4B, sin entrenar) 58,9.

## Requisitos de hardware

- VRAM estimada: ~6 GB en bf16 (según la model card).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM; el autor cita una RTX 3060 como referencia.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB) o superiores; no se documenta soporte en GPUs de menos de 6 GB ni en CPU.
- Opciones de despliegue: `transformers` + `peft` (ejemplo oficial autocontenido en `example.py`); también existe el modelo fusionado `simg-un/semillero-systemone-2b-merged` que no requiere PEFT. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~100–150 ms por pregunta en una RTX 3060 (dato del autor). No se documenta throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | OpenDecisions Capability | Licencia | Disponibilidad |
|---|---|---|---|---|
| semillero-systemone-2b | ~1,9 B + 16,8 M LoRA | 66,7 | Apache-2.0 | Hugging Face |
| Jev 1.13.0 | No disponible | 80,1 | No disponible | No disponible |
| Wald-4B | 4 B | 77,1 | No disponible | No disponible |
| Jeff-1.0-Qwen-4B | 4 B | 67,7 | No disponible | No disponible |
| SemIf (4B, sin entrenar) | 4 B | 58,9 | No disponible | No disponible |

El modelo es la única entrada de 2B en la tabla de referencia de OpenDecisions y supera a SemIf (4B sin entrenar) pese a tener la mitad de parámetros. Queda por debajo de Jeff-1.0-Qwen-4B (67,7) y de los modelos de 4B entrenados (Wald-4B 77,1) y de Jev 1.13.0 (80,1).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, aunque el entrenamiento incluye `google/civil_comments` y datasets de seguridad, lo que puede introducir sesgos de moderación en las respuestas.
- Riesgo de alucinación: bajo en el sentido generativo (no genera texto), pero las probabilidades calibradas pueden estar mal calibradas en dominios fuera de la distribución de entrenamiento; el holdout de Nimble (67,6 %) sugiere degradación en datos no vistos.
- Limitaciones de contexto: la longitud de contexto no está documentada; el prompt de sistema está fijado y no debe modificarse, lo que restringe la personalización.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial; el modelo base Qwen3.5-2B también es Apache-2.0.
- Caveat de producción: el formato de petición es compatible con las APIs "System One" pero el autor declara no estar afiliado a TypeSafe AI ni a Jev; no se debe asumir compatibilidad total con esas APIs.
- El modelo no genera texto ni soporta tool calling, agentes, visión o audio; su uso está restringido a decisiones tipadas.
- La inferencia requiere GPU con bf16 (~6 GB de VRAM); no se documenta soporte en CPU ni en cuantizaciones de menor precisión.
- El rendimiento en `score` es notablemente inferior (accuracy 56,3 %, competence 25,4) respecto a `choice` y `noul`, por lo que las rúbricas ordinales deben usarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simg-un/semillero-systemone-2b
- Modelo fusionado: https://huggingface.co/simg-un/semillero-systemone-2b-merged
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset OpenDecisions: https://huggingface.co/datasets/jgeuter/OpenDecisions
- Dataset eikos-decisions: https://huggingface.co/datasets/caiovicentino1/eikos-decisions
- Dataset MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
- Dataset PAWS-X: https://huggingface.co/datasets/google-research-datasets/paws-x
- Dataset Civil Comments: https://huggingface.co/datasets/google/civil_comments
- Dataset HelpSteer2: https://huggingface.co/datasets/nvidia/HelpSteer2
- Dataset Aegis AI Content Safety: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Dataset Nemotron Safety Guard: https://huggingface.co/datasets/nvidia/Nemotron-Safety-Guard-Dataset-v3
