# Sultang116/Qwen3-0.6B-AWQ-W8A16-PTQ-LSS

## Resumen

Qwen3-0.6B-AWQ-W8A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-0.6B, desarrollado por el usuario Sultang116 como parte de un estudio controlado sobre el impacto de la cuantizacion post-entrenamiento (PTQ) en simulacion social basada en LLM. No se trata de un modelo nuevo, sino de una derivacion cuantizada con AWQ en modo weight-only (W8A16): pesos en enteros de 8 bits y activaciones en bfloat16, manteniendo `lm_head` en bf16.

El modelo hereda la arquitectura y capacidades del Qwen3-0.6B original (transformer denso de aproximadamente 596 millones de parametros), pero su proposito declarado es servir como una celda experimental dentro de una rejilla que compara metodos de cuantizacion (RTN, GPTQ, AWQ) a 8 y 4 bits frente al modelo base en bfloat16. La calidad medida es practicamente identica al original: un incremento de perplejidad de solo +0,06% en WikiText-2 raw test.

Es relevante para investigadores que necesiten reproducir estudios de cuantizacion con recetas documentadas, huellas de integridad verificables y compatibilidad con vLLM. No esta pensado ni evaluado para usos en produccion distintos de la investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | AWQ weight-only W8A16 (int8, grupo 128, simetrico, observer memoryless_minmax) |
| Idiomas soportados | no disponible (calibracion en ingles C4) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` |
| Modelo base | Qwen/Qwen3-0.6B (revision c1899de289a04d12100db370d81485cdf75e47ca) |
| Herramientas | llm-compressor 0.14.0.1, compressed-tensors 0.19.0, vLLM 0.25.0 (kernel Marlin) |
| Tamano del repo | 0,8 GB |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion AWQ del Qwen3-0.6B original, un transformer denso de aproximadamente 596 millones de parametros. La cuantizacion aplica pesos int8 con estrategia de grupo (group size 128) y simetria, dejando las activaciones en bfloat16 (A16). Se excluye `lm_head` de la cuantizacion, manteniendolo en bf16. La configuracion AWQ usa `duo_scaling: true` y `n_grid: 20`, con los mapeos de suavizado por defecto (input_layernorm a q/k/v, v_proj a o_proj, post_attention_layernorm a gate/up, up_proj a down_proj).

La calibracion se realizo con 128 secuencias de 2048 tokens extraidas de C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), usando ventanas aleatorias de 2048 tokens segun el cargador C4 del paper de GPTQ. Durante la calibracion se aplico un cambio solo en memoria en `AWQModifier._run_samples` (conservar unicamente `output[0]`, sin alterar valores de retorno), documentado en `agent30_build.json`. No se menciona entrenamiento adicional, RLHF ni DPO: es exclusivamente un proceso de cuantizacion post-entrenamiento.

## Capacidades

- Generacion de texto y razonamiento heredados del Qwen3-0.6B base (no re-evaluados en esta ficha).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para este checkpoint.
- Razonamiento multi-paso y uso como agente: no evaluado en este checkpoint.
- Capacidades multilingues: no disponibles; la calibracion se hizo solo con datos en ingles.
- Modo thinking (etiquetas think): no confirmado en la informacion proporcionada.
- Vision o audio: no disponible.
- Inferencia optimizada con vLLM mediante kernel Marlin para pesos int8.

## Casos de uso

- Estudio de cuantizacion controlada: usar este checkpoint como celda experimental para medir el efecto de AWQ W8A16 frente a bf16 en tareas de simulacion social, comparando con las otras celdas de la coleccion PTQ-LSS.
- Prediccion de respuestas a encuestas: el modelo puede emplearse como agente simulador en tareas de survey-response dentro de experimentos academicos, que es precisamente el escenario para el que se construyo.
- Estimacion de efectos de tratamiento: util en disenos experimentales simulados donde se necesita un LLM pequeno y reproducible con calidad cercana a bf16.
- Reproduccion de resultados: gracias a la huella `ckpt_sha` y a `SHA256SUMS`, sirve para replicar pipelines de evaluacion con verificacion de integridad de los ficheros.
- Despliegue ligero en vLLM: con 0,8 GB de repo y cuantizacion int8, es adecuado para entornos con VRAM limitada donde se requiera servir un Qwen3-0.6B con menor huella de memoria.
- Pruebas de infraestructura de inferencia: util como modelo de juguete para validar configuraciones de vLLM 0.25.0 con kernel Marlin antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Modelo | Token PPL (WikiText-2 raw test) | Incremento de PPL |
|---|---|---|
| Qwen3-0.6B (bf16) | 20,950 | — |
| Este modelo (AWQ W8A16) | 20,962 | +0,06% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB para pesos int8 (596M parametros a 8 bits) mas overhead de activaciones y KV cache en bf16; en la practica, unos 2-3 GB dependiendo de la longitud de contexto y el batch.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en A100, H100, L4, T4 y GPUs consumer modernas.
- Cabe en GPU consumer: si, en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: vLLM 0.25.0 (verificado, kernel Marlin). Otros backends no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (AWQ W8A16) | 596M | no disponible | 20,962 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (bf16) | 596M | no disponible | 20,950 | Apache-2.0 | Hugging Face |
| Otras celdas PTQ-LSS (RTN/GPTQ, 8/4 bits) | 596M | no disponible | no disponible | Apache-2.0 | Coleccion PTQ-LSS |

No se dispone de datos de benchmarks comparativos con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica explicitamente que no esta ajustado ni evaluado para usos distintos de la simulacion social.
- Riesgo de alucinacion: inherente a un modelo de 0,6B; no se han publicado evaluaciones de fidelidad factual.
- Idiomas: la calibracion se realizo solo con C4 en ingles, por lo que el comportamiento multilingue no esta validado.
- Contexto: la longitud de contexto del modelo base no se detalla en la informacion disponible; conviene consultar la model card de Qwen3-0.6B.
- Licencia: Apache-2.0 permite uso comercial, pero el autor no garantiza idoneidad para produccion.
- Integridad: verificar `ckpt_sha` y `SHA256SUMS` antes de usar el checkpoint en experimentos reproducibles.
- Compatibilidad: solo se ha verificado la carga y generacion con vLLM 0.25.0 y kernel Marlin; otros backends pueden no soportar el formato `pack-quantized` de compressed-tensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-0.6B-AWQ-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
