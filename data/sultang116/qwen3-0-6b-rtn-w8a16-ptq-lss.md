# Sultang116/Qwen3-0.6B-RTN-W8A16-PTQ-LSS

## Resumen

Qwen3-0.6B-RTN-W8A16-PTQ-LSS es un checkpoint cuantizado derivado de Qwen/Qwen3-0.6B, el modelo denso de 0,6 mil millones de parametros de la familia Qwen3 de Alibaba. Lo publica el usuario Sultang116 como artefacto de investigacion para estudiar el impacto de la cuantizacion post-entrenamiento (PTQ) en simulaciones sociales basadas en LLM. No es un modelo nuevo: es una version con pesos de 8 bits del modelo base, generada con Round-to-Nearest (RTN) sin calibracion y con las activaciones en bfloat16 (esquema weight-only W8A16).

La relevancia del checkpoint es metodologica. Forma parte de un estudio comparativo de RTN, GPTQ y AWQ a 8 y 4 bits, midiendo como cambia el comportamiento del modelo en tareas de simulacion social (prediccion de respuestas a encuestas y de efectos de tratamiento) frente al modelo base en bfloat16. El autor reporta una perplejidad de 20,894 en WikiText-2, practicamente identica a la del base (20,950), lo que sugiere que a 8 bits la degradacion de calidad es despreciable en esa metrica.

El modelo hereda la arquitectura y capacidades de Qwen3-0.6B, con licencia Apache-2.0. El repo ocupa 0,8 GB y esta empaquetado en formato compressed-tensors, verificado para cargar y generar con vLLM 0.25.0 usando el kernel Marlin. No tiene descargas ni likes en el momento de la consulta y su uso previsto es exclusivamente de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-0.6B) |
| Tipos de cuantizacion | W8A16 weight-only: pesos int8, grupo de 128, simetrico, observer memoryless_minmax; activaciones bfloat16; lm_head en bfloat16 |
| Idiomas soportados | no disponible (heredados de Qwen3-0.6B) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors (pack-quantized) |

## Arquitectura y entrenamiento

El checkpoint no introduce arquitectura nueva: replica la de Qwen3-0.6B, un transformer denso de 0,6 mil millones de parametros. La unica transformacion es la cuantizacion de pesos a int8 mediante RTN (round-to-nearest) sin calibracion, con cuantizacion por grupos de 128 elementos, simetrica, y observer memoryless_minmax. Las activaciones permanecen en bfloat16 y la capa lm_head se excluye de la cuantizacion y se mantiene en bfloat16 para preservar la calidad de la distribucion de salida.

El proceso se ejecuto con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el artefacto se valido con vLLM 0.25.0 sobre el kernel Marlin. La model card documenta integridad mediante un fingerprint del checkpoint (ckpt_sha) y hashes SHA-256 por fichero en SHA256SUMS. No hay informacion sobre datos de entrenamiento adicionales, RLHF, DPO ni fine-tuning: el modelo solo ha pasado por PTQ a partir de la revision c1899de289a04d12100db370d81485cdf75e47ca del base.

## Capacidades

- Generacion de texto y razonamiento general, heredados de Qwen3-0.6B.
- Generacion de codigo y resolucion de problemas matematicos basicos, segun las capacidades del base.
- Soporte de tool calling y function calling heredado del modelo base (no re-evaluado tras la cuantizacion).
- Capacidades multilingues heredadas del base (no documentadas en esta ficha).
- Modo de razonamiento con etiquetas think, propio de la familia Qwen3 (no verificado en este checkpoint).
- Inferencia optimizada en vLLM con kernel Marlin para pesos int8.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Estudio de cuantizacion en simulacion social: usar el checkpoint como una de las condiciones experimentales (RTN W8A16) frente al base bf16 y a variantes GPTQ/AWQ para medir el efecto de la PTQ en predicciones de encuestas y efectos de tratamiento.
- Reproducibilidad de experimentos: el fingerprint ckpt_sha y los hashes SHA256SUMS permiten verificar que el artefacto usado en un paper o pipeline es exactamente el publicado.
- Inferencia de bajo coste en entornos con VRAM limitada: al ocupar 0,8 GB en disco y requerir muy poca memoria, cabe en GPUs consumer modestas para tareas de generacion de texto sin requisitos de calidad alta.
- Pruebas de integracion con vLLM: servir el modelo con `vllm serve` sirve como caso de prueba de la ruta compressed-tensors + Marlin en pipelines de despliegue.
- Prototipado rapido de agentes conversacionales: el tamano reducido permite iterar en local sobre flujos multi-turno y tool calling antes de escalar a modelos mayores.
- Docencia y experimentacion: modelo de juguete realista para explicar cuantizacion weight-only, diferencias W8A16 frente a W4A16 y el impacto en perplejidad.
- Baseline en evaluaciones de simulacion social: comparar el comportamiento del modelo cuantizado con el base para aislar el efecto de la precision numerica.

## Benchmarks y rendimiento

| Modelo | Perplejidad de token en WikiText-2 (raw test, ventanas de 2048) | Incremento de PPL |
|---|---|---|
| Qwen3-0.6B (bf16) | 20,950 | — |
| Qwen3-0.6B-RTN-W8A16-PTQ-LSS | 20,894 | -0,27% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es la perplejidad de WikiText-2, que ademas mejora ligeramente respecto al base, algo atribuible a ruido de medicion mas que a una mejora real.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,6-0,8 GB para los pesos int8 mas overhead de activaciones bfloat16 y cache KV; en la practica, menos de 2 GB en configuraciones tipicas.
- GPU recomendadas: cualquier GPU con soporte de kernels int8, incluidas A100, H100, L40S y RTX 4090; el kernel Marlin esta verificado con vLLM 0.25.0.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con al menos 4 GB de VRAM (RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: vLLM (verificado, con `vllm serve`), y en principio cualquier runtime compatible con compressed-tensors; no se documenta soporte de llama.cpp u Ollama en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-RTN-W8A16-PTQ-LSS | 596 M | no disponible | W8A16 RTN | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-0.6B (base) | 596 M | no disponible | bf16 | Apache-2.0 | Hugging Face (oficial) |
| Otras variantes PTQ del mismo base (GPTQ, AWQ) | 596 M | no disponible | W8/W4 | Apache-2.0 | Referenciadas en el estudio, no listadas aqui |

La comparativa directa mas relevante es con el modelo base sin cuantizar: misma arquitectura y licencia, pero el checkpoint cuantizado reduce el espacio en disco y los requisitos de VRAM a costa de una perdida de calidad practicamente nula en perplejidad. No se dispone de datos para comparar con alternativas de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica explicitamente que no esta ajustado ni evaluado para usos distintos de la simulacion social, por lo que su uso en produccion no esta validado.
- Sin evaluacion de tareas: no hay benchmarks de MMLU, HumanEval ni similares, ni evaluacion del impacto de la cuantizacion en tool calling o razonamiento multi-paso.
- Sesgos: hereda los sesgos del modelo base Qwen3-0.6B, no documentados ni mitigados en este checkpoint.
- Riesgo de alucinacion: propio de un modelo de 0,6 mil millones de parametros; el tamano reducido limita la fiabilidad en tareas de conocimiento factual.
- Idiomas: no se documenta que idiomas conserva tras la cuantizacion; se asume herencia del base, pero sin verificacion.
- Licencia: Apache-2.0 permite uso comercial, pero el autor desaconseja usos no investigados y no ofrece garantias.
- Integridad: conviene verificar ckpt_sha y SHA256SUMS antes de usar el checkpoint en experimentos reproducibles.
- Adopcion: cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Qwen3-0.6B-RTN-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
