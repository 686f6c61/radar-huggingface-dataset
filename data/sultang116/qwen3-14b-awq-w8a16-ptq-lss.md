# Sultang116/Qwen3-14B-AWQ-W8A16-PTQ-LSS

## Resumen

Qwen3-14B-AWQ-W8A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-14B, publicado por el usuario Sultang116 en Hugging Face. No se trata de un modelo nuevo, sino de una derivacion del Qwen3-14B original de Alibaba, sometida a cuantizacion post-entrenamiento (PTQ) mediante el metodo AWQ en modo weight-only (pesos a 8 bits, activaciones en bfloat16, W8A16). El objetivo declarado por el autor es puramente de investigacion: medir como la cuantizacion afecta al comportamiento de modelos usados en simulacion social (prediccion de respuestas a encuestas y efectos de tratamiento).

El checkpoint forma parte de una coleccion controlada de experimentos (PTQ-LSS) en la que todos los modelos se generan con la misma receta, datos de calibracion y versiones de herramientas, variando unicamente el metodo (RTN, GPTQ, AWQ) y el numero de bits. Esto lo convierte en una pieza util para quien estudie el impacto de la cuantizacion, no necesariamente para despliegue en produccion.

La relevancia practica es limitada pero concreta: ofrece una version de 8 bits del Qwen3-14B que, segun la model card, apenas degrada la perplejidad respecto al modelo en bfloat16 (+0,10% en WikiText-2), lo que permite ejecutar un modelo de 14.768 millones de parametros con menor huella de memoria en vLLM usando el kernel Marlin.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-14B, no detallada en la model card) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-14B; no se especifica en la model card) |
| Tipos de cuantizacion | AWQ weight-only W8A16: pesos int8, grupo de 128, simetrico, observador memoryless_minmax; activaciones en bfloat16; lm_head en bfloat16 |
| Idiomas soportados | no disponible (la model card no los declara; el modelo base Qwen3-14B es multilingue, pero no se detalla) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-14B) |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized`; compatible con vLLM y kernel Marlin |

## Arquitectura y entrenamiento

El checkpoint no introduce cambios arquitectonicos: es una cuantizacion del Qwen3-14B, un transformer decoder-only de 14.768 millones de parametros. La model card no detalla la arquitectura interna (numero de capas, dimensiones, tipo de atencion), por lo que esos datos deben consultarse en la model card del modelo base.

El proceso de cuantizacion se realizo con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, aplicando AWQ con `duo_scaling: true` y `n_grid: 20`, sobre datos de calibracion C4 en ingles (128 secuencias de 2048 tokens, ventanas aleatorias al estilo del cargador de GPTQ). Se excluyo `lm_head` de la cuantizacion y se mantuvo en bfloat16. La receta exacta esta en `recipe.yaml` y los metadatos de construccion en `agent30_build.json`. Durante la calibracion se aplico un cambio solo en memoria (`AWQModifier._run_samples` conserva solo `output[0]`), sin alterar los valores de retorno. El checkpoint se valido cargando y generando con vLLM 0.25.0 usando el kernel Marlin.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del Qwen3-14B base, aunque la model card no las enumera ni las evalua.
- Codigo y matematicas: no se documentan explicitamente en esta ficha; dependen del modelo base.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la model card no declara idiomas; el modelo base Qwen3 es multilingue, pero no se confirma aqui.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Inferencia optimizada: compatible con vLLM y kernel Marlin, lo que permite servir el modelo con pesos de 8 bits.

## Casos de uso

- Investigacion sobre cuantizacion: usar este checkpoint como celda de control en experimentos que midan el efecto de AWQ W8A16 frente a RTN, GPTQ y bfloat16 sobre tareas de simulacion social, tal como propone el autor.
- Simulacion social y prediccion de encuestas: el autor lo disena para tareas de prediccion de respuestas a encuestas y efectos de tratamiento, comparando la salida del modelo cuantizado con la del bf16.
- Despliegue con memoria reducida: servir Qwen3-14B en vLLM con pesos int8 para reducir la huella de VRAM respecto al bf16, usando `vllm serve Sultang116/Qwen3-14B-AWQ-W8A16-PTQ-LSS`.
- Reproducibilidad de experimentos: al incluir fingerprint (`ckpt_sha`) y hashes SHA-256 por fichero, sirve para replicar resultados en estudios de PTQ.
- Evaluacion de perplejidad: usar el checkpoint para medir PPL en WikiText-2 y comparar con el bf16 (8,652 frente a 8,643).
- Pruebas de integracion con vLLM: validar pipelines de inferencia que requieran compressed-tensors y kernel Marlin antes de adoptar el modelo en un entorno mayor.
- Docencia y formacion: ilustrar en cursos el flujo completo de cuantizacion AWQ con llm-compressor y su validacion en vLLM.

## Benchmarks y rendimiento

La unica metrica publicada es la perplejidad de tokens en WikiText-2 raw test (ventanas no solapadas de 2048 tokens):

| Modelo | Token PPL | Incremento de PPL |
|---|---|---|
| Qwen3-14B (bf16) | 8,643 | — |
| Este modelo (AWQ W8A16) | 8,652 | +0,10% |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos int8 (W8A16) el checkpoint ocupa aproximadamente 16,5 GB en disco; en VRAM se estima un rango similar mas el coste de activaciones y cache KV, no cuantificado en la model card.
- GPU recomendadas: no especificadas por el autor; por tamano, GPUs con al menos 24-32 GB de VRAM (A100 40/80 GB, H100, L40S, RTX 4090 24 GB con margen ajustado).
- Cabe en consumer GPU: probablemente en RTX 4090 (24 GB) con contexto moderado, aunque no hay confirmacion oficial.
- Opciones de despliegue: vLLM (validado con la version 0.25.0 y kernel Marlin); llama.cpp, Ollama y TGI no se mencionan en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-14B-AWQ-W8A16-PTQ-LSS (este) | 14,77 B | no disponible | AWQ W8A16 | Apache-2.0 | Hugging Face (25 descargas) |
| Qwen/Qwen3-14B (bf16) | 14,77 B | no disponible | ninguna | Apache-2.0 | Hugging Face (oficial) |
| Otros checkpoints de la coleccion PTQ-LSS (RTN, GPTQ) | 14,77 B | no disponible | RTN / GPTQ, 4 y 8 bits | Apache-2.0 | Hugging Face (misma coleccion) |

No se dispone de datos de rendimiento comparativo mas alla de la perplejidad frente al bf16.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica explicitamente que no esta ajustado ni evaluado para otros usos distintos de la simulacion social.
- Sin evaluacion de capacidades: no hay benchmarks de razonamiento, codigo o matematicas, por lo que su rendimiento funcional mas alla de la PPL es desconocido.
- Riesgo de alucinacion: inherente al modelo base; no se ha medido en esta version cuantizada.
- Sesgos: no documentados en la model card; los datos de calibracion son C4 en ingles, lo que puede introducir sesgo linguistico.
- Idiomas: no declarados; la calibracion en ingles no garantiza un comportamiento equivalente en castellano.
- Contexto: no se especifica la longitud de contexto soportada en esta ficha.
- Licencia: Apache-2.0 permite uso comercial, pero el autor no garantiza idoneidad para produccion.
- Trazabilidad: incluye fingerprint y hashes, pero el codigo del experimento apunta a un repositorio anonimo (anonymous.4open.science), lo que limita la verificacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Qwen3-14B-AWQ-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del experimento: https://anonymous.4open.science/r/ptq-lss-6112
