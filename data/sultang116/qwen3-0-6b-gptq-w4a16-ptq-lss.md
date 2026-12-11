# Sultang116/Qwen3-0.6B-GPTQ-W4A16-PTQ-LSS

## Resumen

Qwen3-0.6B-GPTQ-W4A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen3-0.6B desarrollado por Alibaba Qwen, publicado por el usuario Sultang116. Se trata de una cuantizacion GPTQ de solo pesos (weight-only, W4A16) que reduce los pesos del transformer a enteros de 4 bits manteniendo las activaciones en bfloat16, con el objetivo de disminuir el uso de memoria y acelerar la inferencia en vLLM. El modelo base Qwen3-0.6B es un transformer decoder-only de aproximadamente 596 millones de parametros con contexto largo y capacidades multilingues.

Este checkpoint no es un modelo de proposito general ni un lanzamiento oficial. Forma parte de un conjunto controlado de experimentos (coleccion PTQ-LSS) disenado para medir como la cuantizacion post-entrenamiento afecta al comportamiento de LLMs usados en simulacion social, concretamente en tareas de prediccion de respuestas a encuestas y de efectos de tratamiento. Todos los checkpoints del conjunto se generaron con la misma receta, datos de calibracion y versiones de herramientas, variando solo el metodo (RTN, GPTQ, AWQ), el numero de bits y el modelo base.

Su relevancia es principalmente metodologica: ofrece un punto de comparacion reproducible con huella criptografica verificable y metricas de perplejidad frente al modelo bf16. Para desarrolladores que necesiten un Qwen3-0.6B cuantizado en produccion, conviene evaluar la perdida de calidad reportada (+33,92% de perplejidad en WikiText-2) antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), pesos cuantizados con GPTQ weight-only |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-0.6B) |
| Tipos de cuantizacion | W4A16: pesos int4 simetricos, group size 128, activaciones bf16 |
| Idiomas soportados | no disponible (heredados de Qwen3-0.6B) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen/Qwen3-0.6B en la revision `c1899de289a04d12100db370d81485cdf75e47ca`. La cuantizacion se aplico con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, usando GPTQ con pesos int4 simetricos agrupados en bloques de 128, observer `memoryless_minmax`, `actorder: static`, `block_size: 128` y `dampening_frac: 0.01`. La capa `lm_head` se mantiene en bfloat16. Las activaciones no se cuantizan (A16), por lo que es una cuantizacion weight-only.

Los datos de calibracion proceden de C4 en ingles (`allenai/c4`, `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens extraidas como ventanas aleatorias, siguiendo el cargador de C4 del paper de GPTQ. No hubo entrenamiento adicional ni ajuste fino: es una cuantizacion post-entrenamiento (PTQ) sobre el modelo base. El checkpoint se verifico cargando y generando con vLLM 0.25.0 usando el kernel Marlin. La integridad se documenta con una huella `ckpt_sha` (`ab13595a58a0777975a4c19719884359203476b1a3dd5543fc34eb450bebe871`) y hashes SHA-256 por fichero en `SHA256SUMS`.

## Capacidades

- Generacion de texto y razonamiento heredados de Qwen3-0.6B, sujetos a la degradacion introducida por la cuantizacion.
- Capacidades multilingues del modelo base (no verificadas especificamente en este checkpoint).
- Inferencia optimizada en vLLM con kernel Marlin para pesos int4.
- Carga mediante la libreria vLLM y el formato compressed-tensors.
- No se documenta soporte verificado de tool calling, agentes, vision ni modo thinking en esta ficha; se asume lo del modelo base pero no esta evaluado aqui.
- Uso previsto: experimentacion controlada en simulacion social (respuestas a encuestas y prediccion de efectos de tratamiento).

## Casos de uso

- Estudio de cuantizacion: comparar el comportamiento de este checkpoint GPTQ W4A16 frente al Qwen3-0.6B bf16 en tareas de simulacion social, usando la misma receta y datos de calibracion que el resto de la coleccion PTQ-LSS.
- Prediccion de respuestas a encuestas: emplear el modelo para generar respuestas sinteticas de agentes simulados y medir el sesgo introducido por la cuantizacion respecto al modelo completo.
- Estimacion de efectos de tratamiento: usar el modelo como componente de un pipeline de simulacion contrafactual, comparando resultados entre variantes de cuantizacion para aislar el efecto del metodo.
- Despliegue de bajo coste en vLLM: servir el modelo con `vllm serve` en entornos con memoria limitada, aprovechando que los pesos int4 reducen el footprint del repo a 0,5 GB.
- Prototipado rapido: validar pipelines de inferencia con un Qwen3-0.6B cuantizado antes de escalar a variantes mayores o a otros metodos (RTN, AWQ).
- Reproducibilidad de experimentos: verificar la integridad del checkpoint mediante `ckpt_sha` y `SHA256SUMS` en estudios que requieran trazabilidad de artefactos.
- Benchmarking de kernels: evaluar el rendimiento del kernel Marlin con pesos int4 en vLLM 0.25.0 sobre GPUs consumer.

## Benchmarks y rendimiento

| Modelo | Perplejidad de tokens (WikiText-2 raw test) | Incremento de PPL |
|---|---|---|
| Qwen3-0.6B (bf16) | 20,950 | — |
| Este modelo (GPTQ W4A16) | 28,057 | +33,92% |

Medicion sobre ventanas no solapadas de 2048 tokens, segun la metodologia de los papers de GPTQ y AWQ. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,5 GB en disco; con pesos int4 y activaciones bf16, el modelo cabe holgadamente en GPUs con 4-8 GB de VRAM, aunque el consumo real depende de la longitud de contexto y del batch.
- GPU recomendadas: cualquier GPU compatible con el kernel Marlin de vLLM (Ampere o superior), incluyendo A100, H100, L40S y RTX 3090/4090.
- Cabe en GPU consumer: si, incluidas RTX 3060 (12 GB), RTX 4060 Ti y superiores.
- Opciones de despliegue: vLLM (verificado con 0.25.0 y kernel Marlin). No se documenta compatibilidad con llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-0.6B GPTQ W4A16) | 596 M | no disponible | int4 W4A16 GPTQ | Apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-0.6B (bf16) | 596 M | no disponible | ninguna | Apache-2.0 | Hugging Face |
| Otras variantes PTQ-LSS (RTN, AWQ) | 596 M | no disponible | int8/int4 segun variante | Apache-2.0 | Coleccion PTQ-LSS |

La comparativa mas directa es contra el modelo base bf16 y contra las demas celdas de la misma coleccion (RTN y AWQ a 8 y 4 bits), que comparten receta y calibracion. No se dispone de datos de benchmarks frente a modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad significativa: +33,92% de perplejidad en WikiText-2 respecto al modelo bf16, lo que puede degradar tareas generativas y de razonamiento.
- Checkpoint de investigacion: el autor indica explicitamente que no esta ajustado ni evaluado para usos distintos de la simulacion social.
- Calibracion solo en ingles (C4 English): el comportamiento en otros idiomas puede verse mas afectado por la cuantizacion.
- No se documentan sesgos especificos de este checkpoint; hereda los del modelo base Qwen3-0.6B.
- Riesgo de alucinacion inherente a modelos de 0,6 B, agravado por la cuantizacion.
- Licencia Apache-2.0 heredada del modelo base, permisiva para uso comercial, pero sin garantias del autor del checkpoint.
- Compatibilidad de despliegue limitada a vLLM segun la documentacion; no se garantiza funcionamiento en otros runtimes.
- No usar como sustituto directo del modelo bf16 en produccion sin una evaluacion propia de la tarea objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Qwen3-0.6B-GPTQ-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibracion (C4): https://huggingface.co/datasets/allenai/c4
- Herramienta de cuantizacion (llm-compressor): https://github.com/vllm-project/llm-compressor
- Runtime de inferencia (vLLM): https://github.com/vllm-project/vllm
