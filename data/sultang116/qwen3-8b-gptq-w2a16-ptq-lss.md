# Sultang116/Qwen3-8B-GPTQ-W2A16-PTQ-LSS

## Resumen

Qwen3-8B-GPTQ-W2A16-PTQ-LSS es una cuantizacion post-entrenamiento (PTQ) del modelo Qwen/Qwen3-8B, publicada por el usuario Sultang116. Concretamente, aplica GPTQ con pesos de 2 bits (W2A16: pesos enteros de 2 bits, activaciones en bfloat16) sobre el checkpoint bfloat16 original, manteniendo el `lm_head` en bfloat16. El resultado es un checkpoint de 8.190.735.360 parametros almacenado en 4,3 GB, empaquetado con `compressed-tensors` en formato `pack-quantized` y pensado para ejecutarse con vLLM.

El modelo no es un modelo de proposito general: forma parte de una rejilla experimental controlada (coleccion PTQ-LSS) disenada para medir como la cuantizacion weight-only afecta al comportamiento de LLMs en tareas de simulacion social, como prediccion de respuestas a encuestas y estimacion de efectos de tratamiento. La rejilla incluye metodos RTN, GPTQ y AWQ a 8, 6, 4, 3 y 2 bits, todos construidos con la misma receta, datos de calibracion y versiones de herramientas.

La relevancia de esta ficha es doble. Por un lado, documenta un punto de referencia util sobre los limites de la cuantizacion extrema a 2 bits: el autor reporta una perplejidad de 117,934 en WikiText-2 (un aumento del 1113 % respecto al base) y una precision MMLU 5-shot de 0,2355, practicamente al nivel del azar (0,25) en eleccion multiple de cuatro opciones. Por otro lado, el propio autor advierte explicitamente de que es un registro de investigacion y no debe usarse en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B, no reentrenada) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | GPTQ weight-only, pesos int2 (group size 128, simetrico), activaciones bfloat16 (W2A16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-8B) |
| Formato de pesos | safetensors con `compressed-tensors` (`pack-quantized`); libreria vLLM |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B, un transformer decoder-only de aproximadamente 8,2 mil millones de parametros. Esta publicacion no modifica ni reentrena la arquitectura: solo sustituye los pesos bfloat16 por pesos cuantizados a 2 bits mediante GPTQ. La revision exacta del modelo base es `b968826d9c46dd6066d109eabc6255188de91218`.

El proceso de cuantizacion uso llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, con los siguientes ajustes GPTQ: `actorder: static`, `block_size: 128`, `dampening_frac: 0.01`, observer `memoryless_minmax` y grupo simetrico de tamano 128. La capa `lm_head` se excluyo de la cuantizacion y se mantiene en bfloat16. Los datos de calibracion fueron C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens extraidas como ventanas aleatorias, siguiendo el cargador de C4 del paper de GPTQ. No se aplico RLHF, DPO ni ajuste fino adicional sobre el checkpoint cuantizado. El autor no documenta innovaciones tecnicas propias mas alla de la rejilla experimental controlada.

## Capacidades

- Generacion de texto: teoricamente hereda las capacidades de Qwen3-8B, pero la degradacion medida (PPL 117,934 frente a 9,722) hace que la generacion sea practicamente inutilizable en la mayoria de tareas.
- Razonamiento y matematicas: no evaluado de forma especifica; MMLU 5-shot cae a 0,2355, al nivel del azar.
- Codigo: no evaluado en la informacion proporcionada.
- Tool calling / function calling: no evaluado; no se garantiza que el formato de llamadas a herramientas sobreviva a la cuantizacion a 2 bits.
- Agentes y razonamiento multi-paso: no evaluado; el autor no lo recomienda para ningun uso practico.
- Capacidades multilingues: no disponibles; la calibracion se hizo solo con C4 en ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Trazabilidad: incluye huella `ckpt_sha` y fichero `SHA256SUMS` con hashes por fichero, lo que permite verificar la integridad de los pesos.

## Casos de uso

- Estudio de cuantizacion extrema: usar este checkpoint como celda de 2 bits en una rejilla experimental que compare RTN, GPTQ y AWQ a 8, 6, 4, 3 y 2 bits sobre el mismo modelo base, midiendo el efecto en perplejidad y en tareas downstream.
- Simulacion social controlada: emplearlo en la replicacion de experimentos de prediccion de respuestas a encuestas o de efectos de tratamiento, donde la variable independiente es precisamente el nivel de cuantizacion.
- Analisis de degradacion: comparar las salidas de este checkpoint con las del bfloat16 base para caracterizar que tipos de tokens o estructuras linguisticas se pierden primero a 2 bits.
- Verificacion de pipelines de cuantizacion: servir de caso de prueba para validar que vLLM 0.25.0 selecciona `HummingLinearKernel` para WNA16 de 2 bits y que el kernel produce resultados coherentes con la receta.
- Reproducibilidad de resultados: al incluir `recipe.yaml`, `agent38_build.json` y hashes SHA-256, permite reconstruir exactamente el checkpoint y auditar el proceso.
- Docencia sobre limites de la cuantizacion: ilustrar en un curso o articulo por que la cuantizacion weight-only a 2 bits con calibracion limitada (128 secuencias) no es viable para modelos de 8B en tareas de razonamiento.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (WikiText-2 raw test, ventanas no solapadas de 2048 tokens; MMLU 5-shot):

| Modelo | Token PPL | Aumento de PPL | MMLU | Recuperacion MMLU |
|---|---|---|---|---|
| Qwen3-8B (bf16) | 9,722 | — | 0,7494 | — |
| Qwen3-8B-GPTQ-W2A16-PTQ-LSS | 117,934 | +1113,02 % | 0,2355 | 31,43 % |

No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,3 GB en disco; en vLLM la VRAM necesaria sera algo superior por el cache KV y los buffers de activacion, pero previsiblemente por debajo de 8 GB para contextos moderados.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para contextos cortos; se ha validado con vLLM 0.25.0, que selecciona `HummingLinearKernel` para WNA16 de 2 bits.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, siempre que el contexto no sea muy largo.
- Opciones de despliegue: vLLM 0.25.0 es la via documentada (`vllm serve Sultang116/Qwen3-8B-GPTQ-W2A16-PTQ-LSS`). No se documenta soporte en llama.cpp, Ollama o TGI; el formato `pack-quantized` de compressed-tensors y el kernel Humming son especificos de vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | PPL WikiText-2 | MMLU 5-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-8B (bf16) | 8,19 B | ninguna | 9,722 | 0,7494 | Apache-2.0 | Hugging Face |
| Qwen3-8B-GPTQ-W2A16-PTQ-LSS | 8,19 B | GPTQ W2A16 | 117,934 | 0,2355 | Apache-2.0 | Hugging Face |
| Otros checkpoints de la coleccion PTQ-LSS (W8A16, W4A16, W3A16, W6A16) | 8,19 B | GPTQ/AWQ/RTN a 8, 6, 4 y 3 bits | no disponible en esta ficha | no disponible en esta ficha | Apache-2.0 | Hugging Face (coleccion PTQ-LSS) |

No se dispone de datos de benchmarks de los demas checkpoints de la rejilla en la informacion proporcionada, por lo que la comparacion cuantitativa con alternativas de 4 u 8 bits no puede completarse aqui.

## Limitaciones y advertencias

- Calidad severamente degradada: PPL de 117,934 frente a 9,722 del base (aumento del 1113 %) y MMLU al nivel del azar. El autor lo describe como "registro de investigacion, no para uso practico".
- No apto para produccion: no debe desplegarse en atencion al cliente, generacion de codigo, agentes ni ninguna tarea real sin una evaluacion previa especifica.
- Calibracion limitada: solo 128 secuencias de 2048 tokens de C4 en ingles; no se cubren otros idiomas ni dominios, lo que puede sesgar la cuantizacion hacia el ingles.
- Riesgo de alucinacion elevado: la perdida de fidelidad en los pesos a 2 bits incrementa previsiblemente la generacion de texto incoherente o inventado.
- Compatibilidad restringida: depende de vLLM 0.25.0 y del kernel `HummingLinearKernel`; no se documenta soporte en otros runtimes, lo que limita la portabilidad.
- Licencia: Apache-2.0, heredada de Qwen3-8B, permite uso comercial del artefacto, pero eso no implica que el modelo sea funcional para ello.
- Sin evaluacion multilingue ni de tool calling: no hay datos que confirmen que estas capacidades sobrevivan a la cuantizacion.
- Fecha de creacion inusual (2026-12-08): conviene verificar la procedencia y la integridad mediante `SHA256SUMS` y `ckpt_sha` antes de usarlo en cualquier experimento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-8B-GPTQ-W2A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio (anonimo, en revision): https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibracion C4: https://huggingface.co/datasets/allenai/c4
- llm-compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- vLLM: https://github.com/vllm-project/vllm
