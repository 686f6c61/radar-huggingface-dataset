# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.4500.5308

## Resumen

El modelo `alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.4500.5308` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` realizado por el usuario patrickamadeus, especializado en la resolución de tareas de ALFWorld, un entorno de referencia de TextWorld que plantea tareas domésticas en lenguaje natural dentro de un bucle de interacción agente-entorno. No se trata de un modelo de propósito general, sino de un checkpoint de investigación orientado a evaluar metodologías de entrenamiento de agentes.

El entrenamiento emplea la técnica denominada MemoSim, que combina filas de experiencia experta (procedentes del conjunto `osunlp/early-experience`, concretamente 21.335 filas de `expert_sft.jsonl`) con 21.126 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de alternativas del propio modelo base y sus resultados simulados por MemoSim, filtradas posteriormente con el modelo base. El checkpoint publicado corresponde al paso 4.500 de una planificación de 5.308 pasos, es decir, un 1,70 de época sobre 42.461 filas.

La relevancia del modelo es acotada y experimental: sirve como referencia reproducible para estudiar cómo el entrenamiento supervisado con datos de reflexión sintética afecta al rendimiento agéntico en ALFWorld. Alcanza un 87,5 % de éxito en 128 episodios del split visto, una cifra notable para un modelo de 3.600 millones de parámetros, aunque debe interpretarse dentro de las condiciones específicas de evaluación descritas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento; la del modelo base no se especifica en la información disponible) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precisión de entrenamiento; no se publican versiones cuantizadas) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamaño del repositorio | 7,2 GB |
| Descargas | 39 |
| Likes | 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por grupos (GQA) y las innovaciones habituales de la familia Llama 3.2. El autor no modifica la arquitectura; realiza un ajuste fino completo de todos los parámetros con LlamaFactory en modo SFT, con learning rate 1e-5, planificador coseno con un 3 % de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

El entrenamiento se organiza en etapas identificadas en el nombre del modelo mediante bloques `LABEL.step.steps`. La etapa 1 (`ILSR.4500.5308`) mezcla y baraja filas de experiencia experta con filas de reflexión. Las filas de reflexión se generaron con Qwen3.8-27B-FP8 a partir de alternativas producidas por el propio modelo base y de sus resultados simulados por MemoSim (r2), y luego se filtraron con el modelo base. El lote efectivo es de 16 filas por paso, donde cada paso equivale a una actualización del optimizador. El checkpoint publicado es una instantánea tomada en el paso 4.500 de 5.308, por lo que los pesos no corresponden al final del plan de entrenamiento.

## Capacidades

- Generación de texto y razonamiento en el dominio de tareas domésticas de ALFWorld (TextWorld).
- Ejecución de planes de acción multi-paso dentro de un bucle agente-entorno: el modelo recibe observaciones en lenguaje natural y emite comandos de acción.
- Razonamiento reflexivo destilado: entrenado con filas de reflexión generadas por un modelo mayor, lo que favorece la reconsideración de alternativas fallidas.
- Seguimiento de instrucciones heredado de Llama-3.2-3B-Instruct.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada; el modelo está orientado a acciones en formato de texto del entorno.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en aprendizaje por refuerzo y agentes: sirve como política inicial o modelo de referencia para experimentos de planificación en entornos tipo TextWorld, gracias a su éxito del 87,5 % en el split visto de ALFWorld.
- Reproducción de experimentos de MemoSim: permite replicar y comparar la metodología de entrenamiento con datos de reflexión sintética frente a ajustes finos solo con datos expertos.
- Evaluación de destilación de reflexión: útil para estudiar cómo influyen las filas de reflexión generadas por un modelo de 27B en el comportamiento de un modelo de 3B.
- Generación de trayectorias expertas sintéticas: el modelo puede emplearse para producir rollouts de alta calidad en ALFWorld que alimenten posteriores etapas de entrenamiento o filtrado.
- Benchmarking de agentes en hardware modesto: al tratarse de un modelo de 3.600 millones de parámetros, cabe en GPUs de consumo y permite iterar rápidamente sobre entornos de evaluación agéntica.
- Estudio de robustez y alucinación en agentes: analizar cómo un modelo pequeño entrenado con reflexión sintética maneja observaciones ambiguas o fuera de distribución en el entorno doméstico.
- Base para ajustes posteriores específicos de dominio: punto de partida para fine-tunes en otros entornos de texto con estructura de acciones similar.

## Benchmarks y rendimiento

| Benchmark | Condiciones | Resultado |
|---|---|---|
| ALFWorld (split visto) | 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4, pesos en la actualización 4500 de 5308 | 87,5 % de éxito |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Tampoco se ofrecen comparaciones con modelos similares dentro de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos de 4.096 tokens.
- En cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB (aunque el autor no publica versiones cuantizadas, es posible generarlas con herramientas estándar).
- GPU recomendadas: A100, H100 o L40S para evaluación por lotes a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con LlamaFactory para evaluación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ALFWorld (visto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim (este) | 3.606 M | 4.096 (entrenamiento) | 87,5 % (128 episodios) | llama3.2 | Hugging Face, 39 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3.210 M | 128 K (modelo base) | no disponible | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos específicos de ALFWorld de la literatura | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con alternativas específicas de ALFWorld no está disponible en la información proporcionada. El modelo base Llama-3.2-3B-Instruct no publica resultados en ALFWorld, por lo que no puede establecerse una comparación directa de rendimiento.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 4.500 de 5.308, no al final del entrenamiento; el rendimiento puede diferir del modelo completamente entrenado.
- Especialización estrecha: el ajuste está orientado exclusivamente a ALFWorld; el rendimiento en tareas generales de lenguaje puede haberse degradado respecto al modelo base.
- Riesgo de alucinación: como todo modelo generativo, puede emitir acciones o razonamientos no válidos dentro del entorno; el 12,5 % de fallos en la evaluación sugiere este tipo de errores.
- Sesgos conocidos: no se documentan en la model card; hereda los sesgos de Llama-3.2-3B-Instruct y de los datos de entrenamiento (expertos y reflexiones sintéticas).
- Idiomas: no se especifican; el entrenamiento se realiza sobre texto en inglés de ALFWorld, por lo que el soporte multilingüe es incierto.
- Licencia: Llama 3.2 Community License, con restricciones de uso comercial y obligaciones de atribución; revisar los términos antes de cualquier despliegue en producción.
- Datos sintéticos: parte del entrenamiento usa reflexiones generadas por Qwen3.8-27B-FP8, lo que introduce dependencia de las características y sesgos de ese modelo.
- Sin versiones cuantizadas oficiales ni pipeline declarado: requiere convertir los pesos para su uso con llama.cpp u Ollama.
- Repositorio con muy poca tracción (39 descargas, 0 likes): no hay validación comunitaria ni reportes independientes de rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.4500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Conjunto de datos de experiencia experta: https://huggingface.co/datasets/osunlp/early-experience
- ALFWorld (entorno de referencia): no disponible en la información proporcionada
- LlamaFactory (framework de entrenamiento): no disponible en la información proporcionada
- MemoSim (metodología): no disponible en la información proporcionada
