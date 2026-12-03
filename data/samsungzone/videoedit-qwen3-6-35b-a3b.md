# samsungzone/VideoEdit-Qwen3.6-35B-A3B

## Resumen

VideoEdit-Qwen3.6-35B-A3B es un ajuste fino por aprendizaje por refuerzo (RL) del modelo multimodal Qwen3.6-35B-A3B, orientado especificamente a la edicion de video de largo horizonte. Lo desarrolla el autor samsungzone a partir del modelo base de Qwen, y su proposito es que el modelo inspeccione metraje, razone sobre decisiones de montaje y utilice herramientas de edicion a lo largo de multiples turnos. Es relevante porque aborda una tarea de agente multimodal poco cubierta por los modelos genericos: la seleccion de contenido, el orden narrativo y el corte fino sobre material de video real.

El modelo se entrena sobre tareas construidas a partir de 49 peliculas reales y sus trailers, cubriendo cuatro tipos de tarea: seleccion de contenido (CS), secuenciacion narrativa (NS), rough cut (RC) y fine cut (FC). La arquitectura subyacente es la del modelo base Qwen3.6-35B-A3B, de tipo transformer con mezcla de expertos (MoE), con 35.107.181.936 parametros totales y licencia Apache 2.0.

La innovacion principal es el uso de aprendizaje por refuerzo con asignacion de credito (credit assignment) sobre trayectorias largas de edicion, en lugar de optimizar solo el resultado final. Segun la model card, el checkpoint alcanza 0,5314 global frente a 0,2923 del modelo base y 0,5079 de una variante GRPO solo de resultado, evaluados ambos en la actualizacion 50.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun tag `qwen3_5_moe` |
| Parametros totales | 35.107.181.936 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.6-35B-A3B, un transformer con mezcla de expertos de aproximadamente 35.000 millones de parametros totales. Sobre esa base se aplica un ajuste fino mediante aprendizaje por refuerzo orientado a tareas de edicion de video. La model card describe el entrenamiento como RL para edicion de video de largo horizonte, donde el modelo debe inspeccionar el material, razonar sobre las decisiones de montaje y emplear herramientas de edicion en varios turnos. El conjunto de tareas se construye a partir de 49 peliculas reales y sus trailers, organizadas en cuatro categorias: seleccion de contenido, secuenciacion narrativa, rough cut y fine cut.

La innovacion tecnica destacada es la asignacion de credito (credit assignment) sobre trayectorias largas, que contrasta con una variante GRPO que solo optimiza el resultado final. Segun la model card, el checkpoint entrenado con asignacion de credito obtiene 0,5314 global, frente a 0,5079 de la variante GRPO de solo resultado y 0,2923 del modelo base, todos evaluados en la actualizacion 50. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases adicionales de RLHF o DPO.

## Capacidades

- Edicion de video de largo horizonte: inspeccion de metraje, razonamiento sobre decisiones de montaje y ejecucion de ediciones en multiples turnos.
- Seleccion de contenido (CS): eleccion de los fragmentos relevantes del material original.
- Secuenciacion narrativa (NS): ordenacion de clips para construir una narrativa coherente.
- Rough cut (RC): montaje preliminar con orden de clips y puntos de corte.
- Fine cut (FC): ajuste fino de cortes y ritmo sobre el montaje.
- Entrada multimodal imagen-texto y video-texto, segun el pipeline `image-text-to-text`.
- Uso de herramientas de edicion (tool calling) a lo largo de varios pasos.
- Comportamiento de agente con razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Montaje automatico de trailers: el modelo puede seleccionar los fragmentos mas representativos de un largometraje y secuenciarlos para construir un trailer coherente, aprovechando su entrenamiento sobre trailers reales.
- Asistencia a montadores en rough cut: dado un conjunto de clips, el modelo propone un primer montaje con orden y puntos de corte, que el editor humano revisa y refina.
- Ajuste fino de ritmo en fine cut: el modelo puede analizar el montaje y proponer recortes o reordenaciones para mejorar el ritmo narrativo, como muestran los ejemplos de la model card.
- Previsualizacion de estructura narrativa: util para guionistas y productores que quieren evaluar rapidamente distintas ordenaciones del material antes de invertir en montaje manual.
- Generacion de variantes de montaje: a partir de un mismo material, producir varias propuestas de edicion para comparar enfoques narrativos.
- Automatizacion de tareas repetitivas de seleccion: filtrar horas de metraje para quedarse con los fragmentos relevantes segun un objetivo narrativo, reduciendo el trabajo manual previo al montaje.
- Integracion en pipelines de postproduccion: como componente de agente que invoca herramientas de edicion y devuelve un archivo de cortes (`cuts.json`) que alimenta el resto del flujo.

## Benchmarks y rendimiento

La model card proporciona una metrica global de evaluacion sobre las tareas de edicion, comparando el checkpoint con el modelo base y con una variante GRPO de solo resultado, todos en la actualizacion 50.

| Modelo | Puntuacion global |
|---|---|
| VideoEdit-Qwen3.6-35B-A3B | 0,5314 |
| GRPO solo de resultado (update 50) | 0,5079 |
| Qwen3.6-35B-A3B base | 0,2923 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 35.107 millones de parametros en safetensors, la inferencia en precision completa requiere un multiplo de esa cifra en memoria, por lo que no cabe en GPUs de consumo sin cuantizacion.
- GPU recomendadas: no disponibles de forma explicita; por tamano, el modelo encaja en GPUs de centro de datos como A100 o H100, aunque no se confirma en la model card.
- Cabe en consumer GPU: no en precision completa; se requeriria cuantizacion, cuyos formatos no se detallan.
- Opciones de despliegue: la libreria indicada es transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion global (edicion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VideoEdit-Qwen3.6-35B-A3B | 35,1 B (MoE) | no disponible | 0,5314 | Apache 2.0 | Hugging Face |
| VideoEdit-Qwen3.5-9B | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3.6-35B-A3B (base) | 35,1 B (MoE) | no disponible | 0,2923 | no disponible | Hugging Face |

La model card menciona una familia con una variante de 9B (VideoEdit-Qwen3.5-9B), pero no aporta sus especificaciones ni su rendimiento. No se dispone de otros modelos comparables de edicion de video en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado y evaluado principalmente en ingles; su soporte multilingue es limitado segun la model card.
- El dominio de entrenamiento son peliculas y trailers reales; el rendimiento en otro tipo de material (documental, corporativo, deportivo) no esta validado en la informacion disponible.
- Las metricas de rendimiento se basan en una evaluacion propia sobre tareas de edicion, no en benchmarks estandar, por lo que la comparacion con otros modelos es limitada.
- Los ejemplos de la model card son rollouts seleccionados, no una estimacion representativa del rendimiento medio.
- Riesgo de alucinacion en la descripcion del contenido del metraje y en la propuesta de cortes, no cuantificado en la informacion disponible.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3.6-35B-A3B antes de un uso comercial en produccion.
- No se detallan sesgos conocidos ni limitaciones de contexto en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samsungzone/VideoEdit-Qwen3.6-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Paper: https://arxiv.org/abs/2610.35497
- Pagina del proyecto: https://leizhao7.github.io/videoedit/
- Repositorio GitHub: https://github.com/leizhao7/video-editing-credit-assignment
- Guia de entrenamiento: https://github.com/leizhao7/video-editing-credit-assignment/blob/main/docs/training.md
- Variante 9B: https://huggingface.co/leizhao7/VideoEdit-Qwen3.5-9B
- Variante 35B-A3B (referencia del autor): https://huggingface.co/leizhao7/VideoEdit-Qwen3.6-35B-A3B
