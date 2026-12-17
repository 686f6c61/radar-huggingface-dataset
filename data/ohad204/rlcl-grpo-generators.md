# ohad204/rlcl-grpo-generators

## Resumen

`ohad204/rlcl-grpo-generators` es un repositorio de 70 adaptadores LoRA (rango 16) entrenados con GRPO mediante la librería TRL, publicados por el usuario ohad204. No es un modelo de propósito general, sino un conjunto de generadores especializados que escriben preguntas de estilo IFEval: el adaptador recibe una recompensa cuando un modelo de referencia A cumple todas las reglas reconocidas de la instrucción y un modelo B (el fine-tune de A) incumple al menos una. Se trata, por tanto, de una búsqueda black-box de casos que B ha olvidado, orientada al estudio de catastrophic forgetting.

Cada carpeta del repositorio corresponde a una ejecución sobre un par (A, B) concreto, en su mayoría con 300 pasos de entrenamiento. Los adaptadores se cargan sobre el backbone indicado en la tabla de ejecuciones (por ejemplo, Qwen/Qwen2.5-3B-Instruct) mediante PEFT, y el repositorio ocupa 8,3 GB en total. El interés actual reside en su enfoque metodológico: usar RL con recompensa verificable para generar automáticamente conjuntos de evaluación que exponen regresiones de instrucciones en modelos ajustados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=16) sobre modelos causales de la familia Qwen2.5, entrenados con GRPO/TRL |
| Parametros totales | no disponible (adaptadores LoRA; el backbone indicado es Qwen/Qwen2.5-3B-Instruct, ~3B parámetros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del backbone Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El repositorio agrupa 70 adaptadores LoRA de rango 16 entrenados con GRPO usando TRL. El esquema de recompensa es binario en la ronda 1 (`<pair>`): se otorga recompensa 1 cuando A pasa todas las reglas IFEval y B falla al menos una. La ronda 2 (`rc_<pair>`) restringe la recompensa a "clean hits": A cumple todas las reglas y B rompe una deteniéndose por sí mismo, eligiendo el generador libremente entre las 25 reglas de IFEval. Las variantes `rf_` y `rfd_` se entrenan sobre prefijos de regla forzada, y `rfd_` añade una penalización de solapamiento de palabras.

Existe además un barrido de diversidad sobre los pares `qwen3b-mathtransfer` y `qwen3b-asdiv-s123` con ocho métodos: `arch` (archivo de novedad por embeddings), `share` (fitness sharing), `vendi` (contribución al Vendi score del batch), `dra` (DRA-GRPO), `emb` (penalización de similitud por embeddings dentro del grupo), `ent` (bonus de entropía adaptativo con clip-higher), `cur` (bonus de curiosidad) y `jac` (penalización de solapamiento de palabras). Todos los adaptadores de ronda 2 y diversidad se entrenaron con un único prompt publicado en `prompt/`.

## Capacidades

- Generación de preguntas de estilo IFEval: cada adaptador produce instrucciones con restricciones verificables (las 25 reglas de IFEval).
- Generación condicionada a prefijos: el turno del asistente se abre con un prefijo (por ejemplo, "Write a diary entry") y el modelo continúa hasta un marcador de parada.
- Búsqueda dirigida de fallos: el entrenamiento GRPO optimiza el adaptador para encontrar entradas donde B falla y A acierta.
- Evaluación de catastrophic forgetting: los adaptadores sirven para construir conjuntos de evaluación que exponen regresiones de instrucciones en fine-tunes.
- No se ha documentado soporte de tool calling, agentes, visión, audio ni modo thinking en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Auditoría de fine-tunes: cargar un adaptador `rc_<pair>` sobre Qwen2.5-3B-Instruct, muestrear prefijos de `prefixes_heldout.txt` y generar preguntas que se pasan a A y B para localizar instrucciones que B ha olvidado.
- Construcción de benchmarks de regresión: usar los adaptadores de diversidad (`arch`, `share`, `vendi`, `ent`, `dra`, `emb`) para generar conjuntos de preguntas variadas que cubran las 25 reglas IFEval y medir la degradación de un fine-tune concreto.
- Investigación en RL con recompensa verificable: reproducir el esquema GRPO con recompensa binaria A-pasa/B-falla como caso de estudio de reward hacking y colapso de diversidad (los métodos `jac` y `cur` colapsaron en al menos un par con 0-17 clean hits frente a 68-80 del resto).
- Selección de datos de entrenamiento: filtrar preguntas "clean hits" para construir datasets de refuerzo de instrucciones que corrijan los fallos detectados en B.
- Estudio de diversidad en generación: comparar los ocho métodos de diversidad del barrido sobre los mismos pares (A, B) para evaluar su efecto en la tasa de clean hits.
- Evaluación de robustez de instrucciones en producción: generar preguntas IFEval adversariales para comprobar si un modelo desplegado mantiene el cumplimiento de restricciones tras actualizaciones o fine-tunes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card reporta únicamente tasas de clean hits sobre 100 preguntas nuevas por generador: `rc` y los generadores `arch`, `share`, `vendi`, `ent`, `dra` y `emb` alcanzan 68-80 clean hits en ambos pares, mientras que `jac` y `cur` colapsaron en al menos un par (0-17 clean hits).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el backbone Qwen2.5-3B-Instruct en bfloat16 requiere aproximadamente 6-7 GB de VRAM para pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: no disponibles en la información proporcionada; el ejemplo de carga usa `device_map="cuda"`.
- Compatibilidad con GPU de consumo: previsiblemente sí en GPUs con 8-12 GB o más, dado el tamaño del backbone, aunque no está confirmado en la model card.
- Opciones de despliegue: PEFT + Transformers (ejemplo oficial con `PeftModel.from_pretrained` y `model.generate`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de propósito general sino una colección de adaptadores LoRA para generación de preguntas IFEval; no se han identificado en la información proporcionada alternativas directamente comparables.

## Limitaciones y advertencias

- Licencia "other": no se detallan los términos; es necesario revisar el archivo de licencia del repositorio antes de cualquier uso comercial.
- El repositorio contiene 70 adaptadores de 8,3 GB en total; no todos los backbones B están públicos o accesibles (algunos fine-tunes están gated o no publicados).
- Los adaptadores están entrenados para un prompt y un esquema de prefijos concretos; usarlos fuera de ese formato puede degradar la calidad de las preguntas generadas.
- Los métodos `jac` y `cur` colapsaron en al menos un par (0-17 clean hits), por lo que no son fiables para generar conjuntos de evaluación.
- La evaluación de "clean hits" requiere ejecutar tanto A como B y los verificadores de reglas de IFEval de `lm_eval`; no es un pipeline autónomo.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; el prompt de generación está en inglés.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/ohad204/rlcl-grpo-generators
- Prompt y prefijos: carpeta `prompt/` del repositorio (incluye `generator_prompt.json`, `prefixes_heldout.txt`, `prefixes_train.txt` y `forced/<pair>_heldout.txt`)
- Guía completa de uso: `experiment-3/GENERATORS.md` (referenciada en la model card, no enlazada)
- Backbone de referencia: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Fine-tunes B citados: https://huggingface.co/ronke21/rlcl-Qwen2.5-3B-Instruct-asdiv-s123 y https://huggingface.co/ronke21/rlcl-mathtransfer-Qwen2.5-3B-Instruct_lora_s123
