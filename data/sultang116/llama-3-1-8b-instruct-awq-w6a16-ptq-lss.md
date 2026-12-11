# Sultang116/Llama-3.1-8B-Instruct-AWQ-W6A16-PTQ-LSS

## Resumen

Llama-3.1-8B-Instruct-AWQ-W6A16-PTQ-LSS es un checkpoint de investigación publicado por el usuario Sultang116 en Hugging Face: una cuantización post-entrenamiento (PTQ) del modelo meta-llama/Llama-3.1-8B-Instruct de Meta, aplicando AWQ con pesos de 6 bits y activaciones en 16 bits (weight-only). No es un modelo nuevo entrenado desde cero, sino una variante comprimida del Llama 3.1 8B Instruct original, pensada para estudiar cómo afecta la cuantización al comportamiento de modelos usados en simulación social.

El checkpoint forma parte de una rejilla controlada de experimentos (colección PTQ-LSS) donde la cuantización actúa como variable independiente: mismos datos de calibración, mismas versiones de herramientas y misma receta, variando solo el método (RTN, GPTQ, AWQ) y el ancho de bits (8, 6, 4, 3 y 2). Este ejemplar concreto corresponde a AWQ W6A16, una configuración poco habitual que busca un compromiso entre la compresión de 4 bits y la fidelidad de 8 bits.

Su relevancia es fundamentalmente metodológica: sirve como referencia reproducible para medir la degradación de calidad introducida por la cuantización, con métricas publicadas de perplejidad y MMLU frente al modelo base en bfloat16. No está pensado ni evaluado para usos distintos de la investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), pesos cuantizados con AWQ |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.1: 128.000 tokens, no confirmado en esta ficha) |
| Tipos de cuantizacion | AWQ weight-only W6A16: pesos int6, grupo de 128, simetrico, observador memoryless_minmax; activaciones bf16; lm_head en bfloat16 |
| Idiomas soportados | no disponible (heredado del modelo base, no declarado en la model card) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors con compressed-tensors (pack-quantized) |

## Arquitectura y entrenamiento

El modelo base es Llama 3.1 8B Instruct, un transformer decoder-only de Meta con 8.030 millones de parametros. Sobre ese checkpoint (revision 0e9e39f249a16976918f6564b8830bc894c89659) se aplico cuantizacion AWQ weight-only: los pesos se almacenan como enteros de 6 bits con estrategia de grupo (group size 128) y simetria, mientras que las activaciones permanecen en bfloat16. La capa lm_head se mantiene en bfloat16. La receta AWQ incluye duo_scaling activado y n_grid de 20, con los mapeos de suavizado por defecto (input_layernorm hacia q/k/v, v_proj hacia o_proj, post_attention_layernorm hacia gate/up, up_proj hacia down_proj).

La calibracion se realizo con C4 en ingles (allenai/c4, fichero en/c4-train.00000-of-01024.json.gz), usando 128 secuencias de 2048 tokens en ventanas aleatorias, siguiendo el cargador de C4 del paper de GPTQ. Las herramientas empleadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0. No hay entrenamiento adicional ni ajuste fino: es exclusivamente una compresion post-entrenamiento del modelo original. El checkpoint incluye metadatos de construccion (recipe.yaml, agent38_build.json) y un fingerprint de integridad (ckpt_sha) para verificar los ficheros.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del Llama 3.1 8B Instruct original.
- Respuesta a instrucciones y conversaciones multi-turno (modelo Instruct).
- Generacion de codigo y tareas de matematicas basicas, segun las capacidades del modelo base.
- Soporte de tool calling y function calling, heredado del modelo base (no verificado en este checkpoint).
- Capacidades multilingues del modelo base (no declaradas explicitamente en la model card de esta variante).
- No incorpora vision, audio ni modo de razonamiento explicito; es un modelo de texto puro.
- Integracion con vLLM para servir el modelo con el kernel HummingLinearKernel (compressed-tensors WNA16).

## Casos de uso

- Investigacion en cuantizacion: medir el efecto de AWQ a 6 bits sobre el comportamiento de un LLM en tareas de simulacion social, comparando con el modelo bf16 y con otras celdas de la rejilla (RTN, GPTQ a distintos bits).
- Prediccion de respuestas a encuestas: usar el modelo como simulador de encuestados en experimentos de opinion, donde la model card indica que se evaluo su comportamiento frente al modelo base.
- Estimacion de efectos de tratamiento: escenario de investigacion mencionado explicitamente en la model card, empleando el modelo para predecir resultados contrafactuales en estudios simulados.
- Reproducibilidad de experimentos: al incluir recipe.yaml, agent38_build.json y SHA256SUMS, permite replicar exactamente la construccion del checkpoint en estudios comparativos.
- Despliegue de bajo coste en vLLM: servir el modelo con `vllm serve` para prototipos que necesiten un Llama 3.1 8B con menor huella de memoria que la version bf16, aceptando el riesgo de que no este evaluado para produccion.
- Evaluacion de kernels de cuantizacion: comparar el rendimiento de HummingLinearKernel frente a Marlin en cargas de trabajo W6A16, ya que este ancho de bits no es compatible con Marlin.

## Benchmarks y rendimiento

Datos publicados en la model card (perplejidad de tokens en WikiText-2 raw test con ventanas no solapadas de 2048 tokens, y MMLU 5-shot):

| Modelo | PPL de tokens | Incremento de PPL | MMLU | Recuperacion MMLU |
|---|---|---|---|---|
| Llama-3.1-8B-Instruct (bf16) | 7,216 | — | 0,6827 | — |
| Este modelo (AWQ W6A16) | 7,248 | +0,44% | 0,6827 | 100,01% |

No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 7,5 GB, por lo que la inferencia requiere aproximadamente 8 GB de VRAM para pesos y overhead de contexto; con KV cache para contextos largos la cifra crece proporcionalmente.
- GPU recomendadas: A100, H100 o L40S para servicio en produccion con vLLM; tambien funciona en GPUs consumer con al menos 12-16 GB de VRAM (RTX 4090, RTX 4080, RTX 3090) para contextos moderados.
- Cabe en GPU consumer: si, en tarjetas con 12 GB o mas, dependiendo de la longitud de contexto y del tamano de batch.
- Opciones de despliegue: vLLM 0.25.0 (soporte oficial con HummingLinearKernel para compressed-tensors WNA16). Otros motores como llama.cpp, Ollama o TGI no estan declarados como compatibles en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | MMLU | Licencia |
|---|---|---|---|---|---|
| Este modelo (AWQ W6A16) | 8,03 B | no disponible | W6A16 weight-only | 0,6827 | Llama 3.1 Community |
| Llama-3.1-8B-Instruct (bf16) | 8,03 B | 128.000 (modelo base) | ninguna (bf16) | 0,6827 | Llama 3.1 Community |
| Otras celdas PTQ-LSS (W8A16, W4A16, W3A16, W2A16) | 8,03 B | no disponible | RTN/GPTQ/AWQ a 8, 4, 3 y 2 bits | no disponible | Llama 3.1 Community |

La comparativa directa mas relevante es con el modelo base sin cuantizar y con las demas celdas de la misma coleccion, que comparten receta y datos de calibracion. No se dispone de datos de benchmarks frente a otros modelos de 8B (p. ej. Mistral 7B o Qwen 2.5 7B) en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion: la model card indica explicitamente que no esta ajustado ni evaluado para usos distintos de la simulacion social en estudios de cuantizacion.
- Riesgo de alucinacion: heredado del modelo base Llama 3.1 8B Instruct; la cuantizacion puede ampliar ligeramente la degradacion en tareas fuera de la distribucion de calibracion.
- Sesgos: no se documentan sesgos especificos en esta variante; los sesgos del modelo base (entrenado con datos web a gran escala) persisten.
- Limitaciones de contexto e idioma: la model card no declara la longitud de contexto efectiva ni los idiomas soportados; la calibracion se hizo solo con C4 en ingles, lo que puede afectar mas al rendimiento en otros idiomas.
- Restricciones de licencia: Llama 3.1 Community License, con obligaciones de atribucion ("Built with Llama") y sujeta a la Acceptable Use Policy de Llama 3.1; el uso comercial esta permitido bajo los terminos de dicha licencia.
- Compatibilidad limitada: requiere vLLM 0.25.0 o superior con soporte de compressed-tensors WNA16 y el kernel HummingLinearKernel; el kernel Marlin no soporta 6 bits.
- Trazabilidad: la model card referencia un paper en revision y un repositorio de codigo anonimo, por lo que los resultados pueden cambiar en la version final de la publicacion.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-8B-Instruct-AWQ-W6A16-PTQ-LSS
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Politica de uso de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
