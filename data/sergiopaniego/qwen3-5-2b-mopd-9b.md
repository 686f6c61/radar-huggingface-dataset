# sergiopaniego/Qwen3.5-2B-MOPD-9B

## Resumen

Qwen3.5-2B-MOPD-9B es un ajuste fino del modelo base Qwen/Qwen3.5-2B, publicado por el usuario sergiopaniego en Hugging Face. Se trata de un experimento de destilación on-policy (MOPD, Multi-Objective Policy Distillation) en el que un modelo profesor de mayor tamano, Qwen/Qwen3.5-9B, puntua cada token generado por el alumno mientras este ejecuta episodios completos de agente en dos entornos distintos. El resultado es un modelo de 2.213 millones de parametros que hereda el formato multimodal image-text-to-text del Qwen3.5 base, pero que se ha especializado en tareas de razonamiento agentico y uso de herramientas.

La relevancia de esta ficha radica en que demuestra una tecnica de destilacion aplicada sobre entornos OpenEnv concretos: analisis de datos y generacion de codigo. Segun la model card, el modelo supera de forma clara a su base y a variantes entrenadas con GRPO o con expertos independientes, lo que lo convierte en un caso de estudio util para quienes investigan destilacion on-policy y entrenamiento de agentes con TRL. El repositorio ocupa 4,4 GB y se distribuye bajo licencia Apache 2.0.

El modelo fue creado el 2 de diciembre de 2026 y actualizado el 8 de diciembre de 2026. Cuenta con 34 descargas y ningun "like" en el momento de redactar esta ficha, lo que sugiere que es un artefacto de investigacion mas que un modelo de produccion consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), pipeline image-text-to-text |
| Parametros totales | 2.213.241.664 (2,21 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan GGUF ni otros formatos) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-2B |
| Tamano del repositorio | 4,4 GB |
| Libreria | transformers |
| Etiquetas | trl, openenv, agent, tool-use, distillation, mopd, conversational |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer multimodal de la familia Qwen3.5 con capacidad image-text-to-text. Sobre esa base se aplica una destilacion on-policy denominada MOPD: el alumno ejecuta episodios completos de agente en dos entornos (analisis de datos y generacion de codigo) y el profesor Qwen/Qwen3.5-9B puntua cada token generado por el alumno. El entrenamiento se realizo con el ejemplo de TRL `mopd_environments`, que entrena un experto RL por entorno OpenEnv y los fusiona en un unico agente mediante MOPD. La mezcla de datos es equilibrada: la mitad de las filas de entrenamiento pertenecen a cada dominio, con 56 pasos de 32 filas.

Un detalle tecnico relevante es que el entrenamiento se hizo con el modo de razonamiento desactivado (`enable_thinking=False`), por lo que el modelo no fue optimizado para generar cadenas de pensamiento explicitas. Los prompts, las herramientas y el limite de turnos empleados estan definidos en los scripts del ejemplo. La evaluacion se realizo con el script `evaluate.py` del mismo repositorio de TRL, sobre las 61 tareas de SmolDataEnvs `eval_verified` (16 ejecuciones por tarea) y los 257 problemas de MBPP `sanitized` (2 ejecuciones por problema), sin usar ninguno de esos conjuntos durante el entrenamiento.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Razonamiento agentico multi-turno: el modelo fue entrenado ejecutando episodios completos de agente, no solo respuestas aisladas.
- Uso de herramientas (tool calling / function calling), segun las etiquetas `agent` y `tool-use`.
- Analisis de datos: resolucion de tareas del conjunto SmolDataEnvs.
- Generacion de codigo: resolucion de problemas tipo MBPP.
- Capacidad multimodal image-text-to-text heredada del pipeline del modelo base (aunque las tareas de entrenamiento son solo de texto).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Modo de razonamiento: entrenado con thinking desactivado; no se documenta un modo "thinking" activable.

## Casos de uso

- Agente de analisis de datos: el modelo puede recibir un conjunto de datos y ejecutar pasos de inspeccion, transformacion y respuesta a preguntas sobre el mismo, gracias al entrenamiento especifico sobre SmolDataEnvs.
- Generacion de codigo asistida en pipelines: puede resolver problemas de programacion tipo MBPP e integrarse en flujos de generacion y validacion de fragmentos de codigo.
- Automatizacion de tareas con herramientas: al estar entrenado con tool calling, encaja en orquestadores de agentes que necesitan invocar funciones externas de forma iterativa.
- Prototipado de agentes en entornos OpenEnv: sirve como alumno de referencia para experimentos de destilacion y comparacion con GRPO.
- Asistente conversacional tecnico de bajo coste: con 2,21 mil millones de parametros, puede desplegarse en hardware modesto para tareas de soporte acotadas.
- Evaluacion de tecnicas de destilacion: util como baseline reproducible para investigadores que quieran replicar MOPD con otros profesores o entornos.
- Educacion y demostraciones: ejemplo didactico de como fusionar expertos RL en un unico agente mediante TRL.

## Benchmarks y rendimiento

Resultados publicados en la model card. La recompensa media por dominio se presenta con intervalo de confianza bootstrap del 95 % sobre las tareas. El conjunto de analisis de datos son las 61 tareas de SmolDataEnvs `eval_verified` (16 ejecuciones cada una, proporcion de respuestas correctas) y MBPP son los 257 problemas de `sanitized` (2 ejecuciones cada uno, proporcion de tests ocultos superados).

| Modelo | Analisis de datos | MBPP |
|---|---|---|
| Qwen3.5-2B (base) | 0,191 [0,130; 0,256] | 0,387 [0,342; 0,432] |
| Experto en datos | 0,247 [0,173; 0,322] | 0,512 [0,464; 0,560] |
| Experto en codigo | 0,201 [0,136; 0,273] | 0,548 [0,498; 0,600] |
| GRPO en ambos entornos | 0,241 [0,169; 0,315] | 0,576 [0,527; 0,622] |
| MOPD con ambos expertos como profesores | 0,253 [0,178; 0,333] | 0,575 [0,524; 0,624] |
| MOPD con Qwen3.5-9B como profesor (este modelo) | 0,323 [0,227; 0,421] | 0,687 [0,641; 0,732] |

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,21 mil millones de parametros en safetensors (aproximadamente 4,4 GB en el repo), la inferencia en fp16 requiere del orden de 4,5 a 5 GB de VRAM; en cuantizacion de 8 bits, alrededor de 2,5 a 3 GB; en 4 bits, alrededor de 1,5 a 2 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: cabe en GPUs de consumo como RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090; para servicio de produccion se recomienda A100 o H100 por throughput.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas en fp16, y en tarjetas de 4 a 6 GB con cuantizacion.
- Opciones de despliegue: vLLM (el autor indica `vllm serve sergiopaniego/Qwen3.5-2B-MOPD-9B --language-model-only`), transformers, y potencialmente llama.cpp u Ollama si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MBPP (segun model card) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-MOPD-9B (este) | 2,21 B | no disponible | 0,687 | Apache 2.0 | Hugging Face |
| Qwen3.5-2B (base) | 2,21 B | no disponible | 0,387 | Apache 2.0 (heredada) | Hugging Face |
| GRPO en ambos entornos | no disponible | no disponible | 0,576 | no disponible | artefacto del ejemplo TRL |
| MOPD con ambos expertos | no disponible | no disponible | 0,575 | no disponible | artefacto del ejemplo TRL |

Las alternativas de la misma categoria (modelos de aproximadamente 2 mil millones de parametros orientados a agentes y codigo) no se detallan en la informacion proporcionada; solo se dispone de las variantes del propio experimento.

## Limitaciones y advertencias

- Modelo de investigacion con muy poca adopcion (34 descargas, 0 likes): no hay evidencia de uso en produccion.
- Entrenado con thinking desactivado: no se debe esperar razonamiento explicito ni cadenas de pensamiento.
- El pipeline declarado es image-text-to-text, pero las tareas de entrenamiento son solo de texto; el rendimiento multimodal no esta validado.
- Idiomas soportados no documentados: no se garantiza un comportamiento multilingue fiable.
- Longitud de contexto no documentada: no se debe asumir la del modelo base sin verificacion.
- Riesgo de alucinacion inherente a modelos de este tamano, especialmente en tareas fuera de los dos dominios de entrenamiento.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Los benchmarks se limitan a dos conjuntos (SmolDataEnvs y MBPP) y no cubren tareas generales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sergiopaniego/Qwen3.5-2B-MOPD-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Profesor: https://huggingface.co/Qwen/Qwen3.5-9B
- Ejemplo TRL `mopd_environments`: https://github.com/huggingface/trl/tree/main/examples/mopd_environments
- Script de evaluacion: https://github.com/huggingface/trl/tree/main/examples/mopd_environments/evaluate.py
