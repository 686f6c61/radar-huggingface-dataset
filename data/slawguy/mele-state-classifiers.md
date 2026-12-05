# slawguy/MELE-state-classifiers

## Resumen

MELE-state-classifiers es una coleccion de clasificadores de texto desarrollada por Maximilian Khan (@slawguy) en el marco del proyecto MELE (CSEN 346, NLP, Santa Clara University). Su funcion es sustituir el consultor basado en un LLM que utiliza KELE, un marco de ensenanza socratica presentado en Findings of EMNLP 2025, por clasificadores ligeros que predicen directamente la etapa de ensenanza socratica (5 clases) o el estado del dialogo (34 clases mas una clase `none`) a partir del historial de conversacion.

El repositorio agrupa ocho variantes entrenadas sobre distintas bases: adaptadores LoRA sobre Qwen3.5-0.8B y Qwen3-Embedding-0.6B, versiones con backbone congelado, y clasificadores BERT (v1, v2 y una reproduccion). La mejor variante, `state-clf-qwen3.5-0.8b-lora`, alcanza un 67,57% de exactitud en la tarea de estado sobre 4.304 turnos de test, mientras que el clasificador de etapa basado en BERT llega al 86,55%.

El modelo es relevante porque demuestra que un clasificador de menos de mil millones de parametros puede reemplazar una llamada a un LLM consultor en un pipeline de dialogo educativo, reduciendo coste y latencia. Esta orientado exclusivamente al chino (`zh`), se distribuye con licencia MIT y el repositorio ocupa 11,2 GB, lo que sugiere que incluye los pesos completos de todas las variantes junto con los artefactos de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT) y adaptadores LoRA sobre Qwen3.5-0.8B y Qwen3-Embedding-0.6B |
| Parametros totales | no disponible (la variante mayor se basa en un modelo de 0,8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (`zh`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio contiene ocho clasificadores organizados en dos tareas. La tarea de estado es una clasificacion de 34 clases mas una clase `none`; la tarea de etapa es una clasificacion de 5 clases que corresponde a las fases de la ensenanza socratica. Las variantes superiores usan adaptadores LoRA sobre Qwen3.5-0.8B y Qwen3-Embedding-0.6B, con configuraciones LoRA y de backbone congelado (`frozen`). Las variantes mas antiguas son clasificadores BERT, incluida una version con ponderacion de clases (`class-weighted`) y una reproduccion (`v1_repro`).

El entrenamiento se realizo sobre el corpus SocratDataset (y su version en ingles SocratDataset-EN), construido a partir del marco KELE. Cada carpeta de modelo incluye `test_eval.json` y, cuando esta disponible, `train.log` y `training_metrics.json`, lo que permite reproducir la evaluacion. El autor indica que solo se publican los pesos finales. El entrenamiento y la mayoria de las evaluaciones se ejecutaron en una NVIDIA RTX 5090 de 32 GB; una ejecucion (`R9700_Mac-M4`) se hizo en una AMD Radeon AI PRO R9700 junto a un Mac mini M4. La atribucion por ejecucion queda registrada en las columnas `contributor`, `contributor_hf` y `hardware` de `manifest.parquet`.

## Capacidades

- Clasificacion de texto multietiqueta: prediccion de la etapa socratica (5 clases) o del estado del dialogo (34 clases mas `none`) a partir del historial de conversacion.
- Deteccion de estado conversacional en dialogos educativos multi-turno.
- Sustitucion de un LLM consultor dentro de un pipeline de ensenanza socratica, con menor coste computacional.
- Procesamiento en chino exclusivamente.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un modelo discriminativo, no generativo.
- No dispone de modo de razonamiento explicito ni de etiquetas think.

## Casos de uso

- Tutoria socratica automatizada: el clasificador de etapa predice en que fase del metodo socratico se encuentra el alumno (por ejemplo, formulacion de hipotesis o refutacion) y el sistema elige la siguiente intervencion sin invocar un LLM consultor.
- Enrutado de dialogos educativos: la salida de 34 estados permite dirigir cada turno a la politica o plantilla de respuesta adecuada en un sistema de ensenanza conversacional en chino.
- Reduccion de coste en produccion: al sustituir la llamada a un LLM por un clasificador de 0,8B o BERT, se elimina el coste por token del consultor y se reduce la latencia por turno.
- Analisis de corpus docentes: clasificar miles de turnos de SocratDataset o de transcripciones reales para medir la distribucion de etapas socraticas y evaluar la calidad de un tutor humano o automatico.
- Filtrado y anotacion previa: etiquetar grandes volumenes de dialogos en chino antes de un entrenamiento posterior o de una revision humana, usando la clase `none` para descartar turnos sin estado relevante.
- Investigacion en NLP educativa: servir de linea base reproducible (con `test_eval.json` y `train.log`) para comparar nuevas arquitecturas de clasificacion de estados en dialogos socraticos.
- Despliegue en hardware de consumo: las variantes BERT y los adaptadores LoRA caben en GPUs de consumo, lo que permite ejecutar el clasificador en local o en el borde.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 4.304 turnos de test:

| Modelo | Tarea | Exactitud en test |
|---|---|---:|
| `state-clf-qwen3.5-0.8b-lora` | estado | 67,57% |
| `state-clf-qwen3-emb-0.6b-lora` | estado | 66,66% |
| `state-clf-qwen3.5-0.8b-frozen` | estado | 63,73% |
| `state_classifier_v1` (BERT) | estado | 61,64% |
| `state_classifier_v2` (BERT, class-weighted) | estado | 59,94% |
| `state-clf-qwen3-emb-0.6b-frozen` | estado | 58,32% |
| `state_classifier_v1_repro` (BERT) | estado | 55,65% |
| `stage_classifier_v1` (BERT) | etapa | 86,55% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Las variantes BERT y los adaptadores LoRA sobre modelos de 0,6B y 0,8B son ligeros y caben holgadamente en GPUs de consumo; el backbone congelado de 0,8B en precision completa requiere del orden de 2 GB solo para pesos, mas activaciones.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para las variantes LoRA y BERT; el autor entreno en una NVIDIA RTX 5090 de 32 GB y una ejecucion de evaluacion se hizo en una AMD Radeon AI PRO R9700.
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 4060, RTX 4090 y equivalentes.
- Opciones de despliegue: al ser un modelo de clasificacion con pesos safetensors, se puede servir con Transformers, Text Embeddings Inference (TEI) o un servidor HTTP propio; no aplica llama.cpp/Ollama por no ser generativo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud (estado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `state-clf-qwen3.5-0.8b-lora` (este repo) | 0,8B + LoRA | no disponible | 67,57% | MIT | Hugging Face |
| `state-clf-qwen3-emb-0.6b-lora` (este repo) | 0,6B + LoRA | no disponible | 66,66% | MIT | Hugging Face |
| `state_classifier_v1` (BERT, este repo) | BERT base | no disponible | 61,64% | MIT | Hugging Face |
| Consultor LLM de KELE (referencia) | no disponible | no disponible | no disponible | MIT (KELE) | Findings of EMNLP 2025 |

No se dispone de datos de rendimiento del consultor LLM original de KELE en la informacion proporcionada, por lo que no es posible cuantificar la perdida de exactitud al sustituirlo.

## Limitaciones y advertencias

- Solo admite chino (`zh`); no se ha validado en otros idiomas.
- Es un modelo discriminativo: no genera texto ni mantiene conversaciones por si mismo.
- La exactitud en la tarea de estado es moderada (67,57% en el mejor caso), lo que implica un tercio de predicciones incorrectas sobre 34 clases; conviene calibrar el umbral o combinar con reglas.
- Riesgo de sesgo heredado del corpus SocratDataset y de KELE, no documentado en la informacion disponible.
- No se han publicado analisis de alucinacion ni de robustez fuera de dominio.
- El repositorio ocupa 11,2 GB porque incluye todas las variantes; el despliegue en produccion debe seleccionar unicamente los pesos necesarios.
- Licencia MIT: permite uso comercial, pero se recomienda conservar el aviso de copyright y citar el proyecto KELE y SocratDataset.
- Sin descargas ni likes en el momento de la consulta: proyecto academico reciente, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/slawguy/MELE-state-classifiers
- Dataset de experimentos: https://huggingface.co/datasets/slawguy/MELE-experiments
- Dataset SocratDataset: https://huggingface.co/datasets/ulises-c/SocratDataset
- Dataset SocratDataset-EN: https://huggingface.co/datasets/ulises-c/SocratDataset-EN
- Codigo del proyecto: https://github.com/ulises-c/csen-346
- Perfil del autor: https://huggingface.co/slawguy
- Perfil del colaborador: https://huggingface.co/ulises-c
- KELE (Peng et al., Findings of EMNLP 2025): no disponible enlace directo en la informacion proporcionada.
