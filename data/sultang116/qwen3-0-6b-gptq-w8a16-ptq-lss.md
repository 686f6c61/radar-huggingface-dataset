# Sultang116/Qwen3-0.6B-GPTQ-W8A16-PTQ-LSS

## Resumen

Qwen3-0.6B-GPTQ-W8A16-PTQ-LSS es un checkpoint cuantizado derivado de Qwen/Qwen3-0.6B, publicado por el usuario Sultang116. Se trata de una cuantizacion GPTQ de solo pesos (W8A16): los pesos se almacenan en enteros de 8 bits con grupo de 128 y simetria, mientras que las activaciones permanecen en bfloat16. El modelo base Qwen3-0.6B es un transformer decoder-only de la familia Qwen3 desarrollado por Alibaba Qwen, con 596.049.920 parametros y licencia Apache-2.0.

El checkpoint no es un modelo nuevo: es una herramienta de investigacion creada para estudiar como la cuantizacion post-entrenamiento (PTQ) afecta al comportamiento de LLMs usados en simulacion social, concretamente en tareas de prediccion de respuestas a encuestas y de efectos de tratamiento. El autor compara variantes RTN, GPTQ y AWQ a 8 y 4 bits frente al modelo base en bfloat16.

Su relevancia es metodologica: demuestra que una cuantizacion W8A16 con GPTQ puede mantener la perplejidad practicamente intacta (reduccion del 0,24 % en WikiText-2 frente al base) y servir como punto de referencia reproducible para estudios de PTQ. El repositorio ocupa 0,8 GB e incluye huellas SHA-256 para verificacion de integridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), cuantizacion GPTQ weight-only |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-0.6B) |
| Tipos de cuantizacion | GPTQ W8A16: pesos int8, grupo 128, simetrico, observer memoryless_minmax, activaciones bfloat16 |
| Idiomas soportados | no disponibles (el modelo base Qwen3 es multilingue, pero no se detalla en esta ficha) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El modelo base Qwen3-0.6B es un transformer decoder-only de la familia Qwen3. Sobre el se aplica una cuantizacion GPTQ de solo pesos: los pesos lineales se comprimen a int8 con group size 128, simetria y observer memoryless_minmax, mientras que las activaciones se mantienen en bfloat16 (A16). La capa `lm_head` queda excluida de la cuantizacion y se conserva en bfloat16. Los ajustes GPTQ empleados son `actorder: static`, `block_size: 128` y `dampening_frac: 0.01`.

La calibracion se realizo con C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), usando 128 secuencias de 2048 tokens en ventanas aleatorias, siguiendo el cargador de C4 del paper de GPTQ. El proceso se ejecuto con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y se verifico la carga y generacion con vLLM 0.25.0 usando el kernel Marlin. No se realizo entrenamiento adicional ni ajuste fino: es exclusivamente un proceso de cuantizacion post-entrenamiento.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Qwen3-0.6B.
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano de 0,6B parametros.
- Generacion de codigo y matematicas simples, sin garantias de calidad propias de modelos mayores.
- Compatibilidad con vLLM para servir el modelo en produccion o en pipelines de evaluacion.
- Carga mediante compressed-tensors y kernel Marlin en vLLM 0.25.0.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.
- No se documenta modo thinking ni etiquetas think en esta model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Estudio de cuantizacion post-entrenamiento: el checkpoint sirve como variante GPTQ W8A16 dentro de un banco de pruebas que compara RTN, GPTQ y AWQ a 8 y 4 bits frente al base en bfloat16, midiendo el efecto sobre tareas de simulacion social.
- Prediccion de respuestas a encuestas: el autor lo emplea para medir si la cuantizacion altera la distribucion de respuestas generadas por el modelo en escenarios de encuesta sintetica.
- Estimacion de efectos de tratamiento: se usa para evaluar si la cuantizacion cambia las predicciones contrafactuales en experimentos simulados, comparando con el modelo base.
- Reproducibilidad de experimentos: las huellas SHA-256 y el fichero `recipe.yaml` permiten reconstruir exactamente el proceso de cuantizacion en otros entornos.
- Despliegue ligero con vLLM: al ocupar 0,8 GB y cargar con el kernel Marlin, puede servirse en entornos con recursos limitados para pruebas de inferencia.
- Validacion de integridad de checkpoints: el fichero `SHA256SUMS` y el `ckpt_sha` permiten verificar que los pesos no han sido alterados en la distribucion.
- Referencia para pipelines de cuantizacion: sirve como ejemplo reproducible de receta GPTQ W8A16 con llm-compressor y compressed-tensors para otros modelos de la familia Qwen3.

## Benchmarks y rendimiento

| Modelo | Token PPL (WikiText-2 raw) | Incremento de PPL |
|---|---|---|
| Qwen3-0.6B (bf16) | 20.950 | — |
| Este modelo (GPTQ W8A16) | 20.900 | -0,24 % |

Medido sobre ventanas no solapadas de 2048 tokens en WikiText-2 raw test, siguiendo la metodologia de los papers de GPTQ y AWQ. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,8 GB para los pesos en int8, mas overhead de activaciones en bfloat16 y cache KV; el consumo real depende de la longitud de contexto y del batch.
- GPU recomendadas: cualquier GPU con soporte de kernel Marlin en vLLM 0.25.0; se ha verificado carga y generacion con esa version.
- Cabe en GPU de consumo: si, dado el tamano reducido del checkpoint (0,8 GB) y los 0,6B parametros del base.
- Opciones de despliegue: vLLM (verificado con kernel Marlin); no se documentan otras opciones como llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-0.6B GPTQ W8A16) | 596.049.920 | no disponible | GPTQ W8A16, grupo 128 | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-0.6B (base bf16) | 596.049.920 | no disponible | bf16 | Apache-2.0 | Hugging Face |
| Otras variantes PTQ del mismo base (RTN, AWQ) | 596.049.920 | no disponible | RTN/AWQ 8 y 4 bits | Apache-2.0 | Referenciadas en el estudio del autor, sin enlace directo en la informacion disponible |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica explicitamente que no esta ajustado ni evaluado para usos distintos de la simulacion social y el estudio de PTQ.
- Modelo base de 0,6B parametros: capacidad limitada de razonamiento, codigo y matematicas en comparacion con modelos mayores de la familia Qwen3.
- Riesgo de alucinacion: inherente a los LLM de este tamano; no se documentan mitigaciones especificas.
- Sesgos: la calibracion se hizo con C4 en ingles, lo que puede introducir sesgos linguisticos y culturales en la cuantizacion; no se documenta evaluacion de sesgos.
- Idiomas: no se detalla el soporte multilingue del checkpoint; el modelo base Qwen3 es multilingue, pero la cuantizacion se calibro solo en ingles.
- Contexto: la longitud de contexto no se especifica en la model card; se hereda del base, pero no se confirma.
- Licencia: Apache-2.0 heredada del base, permite uso comercial, pero el autor no garantiza idoneidad para produccion.
- Dependencia de versiones: verificado con vLLM 0.25.0, compressed-tensors 0.19.0 y llm-compressor 0.14.0.1; otras versiones pueden no cargar el checkpoint correctamente.
- Sin descargas ni likes: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Qwen3-0.6B-GPTQ-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibracion: https://huggingface.co/datasets/allenai/c4
