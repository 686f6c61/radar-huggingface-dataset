# Sultang116/Qwen3-0.6B-GPTQ-W8A16-PTQ-LSS

## Resumen

Qwen3-0.6B-GPTQ-W8A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-0.6B (596.049.920 parámetros) publicado por el usuario Sultang116. Se trata de una cuantización de solo pesos en 8 bits (W8A16) mediante GPTQ, empaquetada en formato compressed-tensors y pensada para su carga en vLLM. No es un modelo nuevo ni un ajuste fino: es un derivado directo del base en bfloat16, con las activaciones sin cuantizar.

El checkpoint forma parte de una rejilla experimental controlada (colección PTQ-LSS) cuyo objetivo es medir cómo la cuantización post-entrenamiento afecta al comportamiento de modelos usados en simulación social, concretamente en tareas de predicción de respuestas a encuestas y de efectos de tratamiento. Todos los checkpoints de la rejilla se generaron con la misma receta, los mismos datos de calibración y las mismas versiones de herramientas, variando únicamente el método (RTN, GPTQ, AWQ), el número de bits y el modelo base.

Su relevancia es metodológica más que de producto: ofrece un punto de comparación reproducible con métricas de perplejidad, huellas de integridad y receta publicada. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), derivado cuantizado |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GPTQ weight-only W8A16: enteros de 8 bits, grupo de 128, simetrico, observer memoryless_minmax; activaciones en bfloat16; lm_head excluido y mantenido en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors (pack-quantized) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-0.6B, un transformer decoder-only de la familia Qwen3. Sobre ese base en bfloat16 (revision c1899de289a04d12100db370d81485cdf75e47ca) se aplico una cuantizacion GPTQ de solo pesos: los pesos se almacenan como enteros de 8 bits con estrategia de grupo de tamano 128 y simetria activada, mientras que las activaciones permanecen en bfloat16. La capa lm_head se excluye de la cuantizacion y se conserva en bfloat16. Los ajustes GPTQ empleados son actorder static, block_size 128 y dampening_frac 0.01.

La calibracion se realizo con C4 en ingles (allenai/c4, en/c4-train.00000-of-01024.json.gz), usando 128 secuencias de 2048 tokens extraidas como ventanas aleatorias, siguiendo el cargador de C4 del paper de GPTQ. El proceso se ejecuto con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el checkpoint se verifico con vLLM 0.25.0 usando el kernel Marlin. No hay entrenamiento adicional, RLHF ni DPO: es exclusivamente una transformacion post-entrenamiento.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Qwen3-0.6B.
- Razonamiento basico y respuesta a instrucciones en la medida en que lo soporte el base de 0,6 mil millones de parametros.
- Generacion de codigo y matematicas simples, limitadas por el tamano del modelo.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para este checkpoint; depende del base y no se ha validado tras la cuantizacion.
- Capacidades de agente y razonamiento multi-paso: no evaluadas en este checkpoint.
- Capacidades multilingues: no disponibles; la calibracion se hizo solo con datos en ingles.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no soportados (modelo de texto).

## Casos de uso

- Simulacion social basada en LLM: el caso de uso declarado por el autor. El checkpoint sirve para generar respuestas sinteticas a encuestas y estimar efectos de tratamiento, comparando los resultados con el base en bfloat16 para aislar el efecto de la cuantizacion.
- Estudios de cuantizacion controlados: al compartir receta, calibracion y versiones de herramientas con el resto de la coleccion PTQ-LSS, permite comparar GPTQ W8A16 frente a RTN y AWQ en 8 y 4 bits sobre el mismo base.
- Despliegue de bajo coste en vLLM: al ocupar aproximadamente 0,8 GB en reposo y requerir poca VRAM, es adecuado para prototipos y pruebas de integracion en pipelines que ya usen vLLM con el kernel Marlin.
- Generacion de texto a gran escala con requisitos de memoria ajustados: util para tareas de etiquetado, resumen corto o clasificacion generativa donde el throughput importe mas que la calidad punta.
- Evaluacion de robustez de metricas: permite comprobar si las conclusiones de un experimento con LLM se mantienen al cambiar la precision de los pesos, un control de sensibilidad habitual en trabajos empiricos.
- Docencia y reproducibilidad: el checkpoint incluye huella ckpt_sha y hashes SHA-256 por fichero, lo que facilita replicar experimentos y verificar la integridad de los artefactos.

## Benchmarks y rendimiento

| Modelo | Token PPL (WikiText-2 raw) | Incremento de PPL |
|---|---|---|
| Qwen3-0.6B (bf16) | 20.950 | — |
| Este modelo (GPTQ W8A16) | 20.900 | -0.24% |

La perplejidad se mide sobre el test raw de WikiText-2 con ventanas no solapadas de 2048 tokens, siguiendo la metodologia de los papers de GPTQ y AWQ. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1 GB o menos para los pesos cuantizados (repo de 0,8 GB) mas el coste de activaciones y cache KV en bfloat16, que depende de la longitud de contexto y del tamano de lote.
- GPU recomendadas: cualquier GPU con soporte del kernel Marlin en vLLM 0.25.0; el modelo se valido en esa configuracion. Para produccion, GPU de datacenter tipo A100 o H100 no son necesarias por tamano, pero si se busca throughput alto conviene una GPU con buena capacidad de computo en bfloat16.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna con varios GB de VRAM puede alojarlo; el cuello de botella sera la longitud de contexto y el tamano de lote, no los pesos.
- Opciones de despliegue: vLLM (via `vllm serve Sultang116/Qwen3-0.6B-GPTQ-W8A16-PTQ-LSS` o la API `LLM` de Python) es la ruta validada. Otros motores compatibles con compressed-tensors o GPTQ no se han verificado en la informacion disponible; llama.cpp, Ollama y TGI no estan confirmados.
- Latencia y throughput: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo | 596 M | no disponible | GPTQ W8A16 | 20.900 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (bf16) | 596 M | no disponible | ninguna | 20.950 | Apache-2.0 | Hugging Face |
| Otros checkpoints de la coleccion PTQ-LSS | 596 M y otros bases | no disponible | RTN / GPTQ / AWQ, 8 y 4 bits | no disponible en esta ficha | Apache-2.0 | Hugging Face |

La comparacion natural es contra el propio base en bfloat16, del que apenas se diferencia en perplejidad (-0,24%). Frente a las variantes de 4 bits de la misma coleccion, este checkpoint conserva mas precision a cambio de mayor tamano; no se dispone de sus cifras de perplejidad en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica explicitamente que no esta ajustado ni evaluado para usos distintos de la simulacion social y el estudio de cuantizacion.
- Calibracion solo en ingles (C4 en): el comportamiento en otros idiomas puede degradarse respecto al base y no se ha medido.
- Riesgo de alucinacion: inherente a un modelo de 0,6 mil millones de parametros; la cuantizacion puede ampliar ligeramente la varianza, aunque la perplejidad medida no lo refleje.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad para este checkpoint; hereda los del base Qwen3-0.6B.
- Sin datos de contexto: la longitud de contexto no aparece en la informacion proporcionada; conviene consultar la model card del base antes de usarlo en tareas de contexto largo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar la licencia y las condiciones del modelo base Qwen3-0.6B, de la que este checkpoint es derivado.
- Compatibilidad de motores: validado solo con vLLM 0.25.0 y kernel Marlin; otros motores o versiones pueden no cargar el formato compressed-tensors pack-quantized.
- Integridad: para produccion conviene verificar ckpt_sha y SHA256SUMS antes de desplegar, dado que es un artefacto de terceros con pocas descargas.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Qwen3-0.6B-GPTQ-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibracion: https://huggingface.co/datasets/allenai/c4
