# Sultang116/Qwen3-14B-RTN-W8A16-PTQ-LSS

## Resumen

Qwen3-14B-RTN-W8A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen3-14B de Alibaba Qwen, publicado por el usuario Sultang116 en Hugging Face. Se trata de una cuantizacion de solo pesos (weight-only) en 8 bits mediante RTN (round-to-nearest), sin calibracion, que mantiene las activaciones en bfloat16. El resultado es un modelo de aproximadamente 14.770 millones de parametros con pesos int8 agrupados en bloques de 128, pensado para reducir el espacio en disco y la memoria de inferencia con una perdida de calidad minima.

El modelo no es un lanzamiento de proposito general, sino una celda dentro de un conjunto controlado de checkpoints (coleccion PTQ-LSS) construido para estudiar como la cuantizacion post-entrenamiento afecta al comportamiento de modelos de lenguaje en tareas de simulacion social, como la prediccion de respuestas a encuestas y de efectos de tratamiento. Todos los checkpoints de la coleccion se generaron desde los modelos base en bfloat16 con la misma receta, datos de calibracion y versiones de herramientas, variando unicamente el metodo (RTN, GPTQ, AWQ), el numero de bits y el modelo base.

Su relevancia actual es doble: por un lado, demuestra que la cuantizacion RTN W8A16 de Qwen3-14B practicamente no degrada la perplejidad (un incremento del 0,28 % en WikiText-2), lo que lo convierte en un sustituto viable del modelo original; por otro, su valor principal es metodologico, al ofrecer un artefacto reproducible y verificable (con huella criptografica) para investigacion sobre cuantizacion. La licencia Apache-2.0 heredada del modelo base facilita su reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-14B); pesos cuantizados con compressed-tensors |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-14B) |
| Tipos de cuantizacion | W8A16: pesos int8 simetricos, group size 128, observer memoryless_minmax; activaciones bfloat16; `lm_head` en bfloat16 |
| Idiomas soportados | no disponible en la informacion proporcionada (heredados de Qwen3-14B) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-14B, un transformer decoder-only de 14.770 millones de parametros. Este checkpoint no introduce cambios arquitectonicos: aplica cuantizacion post-entrenamiento de solo pesos con RTN (round-to-nearest), sin calibracion, sobre los pesos en bfloat16 del modelo base en la revision `40c069824f4251a91eefaf281ebe4c544efd3e18`. Los pesos se almacenan como enteros de 8 bits con cuantizacion simetrica por grupos de 128 elementos, usando un observer `memoryless_minmax`; las activaciones permanecen en bfloat16 y la capa `lm_head` se mantiene en bfloat16 para preservar la calidad de la proyeccion final.

El proceso se realizo con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y se verifico su carga y generacion con vLLM 0.25.0 usando el kernel Marlin. No hay entrenamiento adicional ni ajuste fino: es exclusivamente un proceso de compresion de pesos. La model card documenta la receta exacta (`recipe.yaml`), los metadatos de construccion (`agent30_build.json`) y una huella del checkpoint (`ckpt_sha`) junto con hashes SHA-256 por fichero en `SHA256SUMS`, lo que permite verificar la integridad y reproducibilidad de los artefactos. No se dispone de informacion sobre el dataset de entrenamiento original de Qwen3-14B ni sobre procesos de RLHF o DPO en esta ficha.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen3-14B, aunque la model card no las detalla ni las evalua.
- Razonamiento multi-paso: no documentado especificamente en este checkpoint; depende de las capacidades del base.
- Codigo y matematicas: no evaluado en la informacion proporcionada.
- Tool calling / function calling: no documentado en esta ficha.
- Soporte de agentes: no documentado.
- Capacidades multilingues: no disponibles en la informacion proporcionada (heredadas de Qwen3-14B).
- Modo thinking: la model card no menciona etiquetas think para este checkpoint.
- Vision o audio: no disponible.
- Uso previsto especifico: investigacion sobre cuantizacion en simulacion social (prediccion de respuestas a encuestas y efectos de tratamiento).

## Casos de uso

- Estudio de cuantizacion como variable independiente: el checkpoint sirve como una celda del grid experimental PTQ-LSS para medir el efecto de RTN W8A16 frente a GPTQ, AWQ y bfloat16 en tareas de simulacion social; su receta identica y huella verificable lo hacen adecuado para comparaciones controladas.
- Simulacion social y prediccion de encuestas: el modelo se emplea para generar respuestas sinteticas a encuestas y estimar efectos de tratamiento, comparando los resultados con los del modelo base en bfloat16 para aislar el impacto de la cuantizacion.
- Sustituto de Qwen3-14B con menor huella de memoria: al mantener la perplejidad practicamente intacta (+0,28 % en WikiText-2), puede desplegarse en lugar del modelo original cuando el espacio en disco o la VRAM son limitados.
- Servicio de inferencia con vLLM: la model card verifica la carga y generacion con vLLM 0.25.0 y el kernel Marlin, por lo que es adecuado para servir el modelo mediante `vllm serve` en entornos de investigacion.
- Reproducibilidad y auditoria de artefactos: los hashes por fichero y la huella `ckpt_sha` permiten integrar el checkpoint en pipelines que exigen verificacion de integridad antes de su uso.
- Experimentos de sensibilidad a la cuantizacion en produccion: util para equipos que evaluan si un modelo de 14B cuantizado a 8 bits es suficiente para sus cargas de trabajo antes de invertir en infraestructura para el modelo completo.

## Benchmarks y rendimiento

La unica metrica publicada es la perplejidad de tokens en WikiText-2 raw test (ventanas no solapadas de 2048 tokens, como en los papers de GPTQ y AWQ):

| Modelo | Perplejidad de tokens | Incremento de PPL |
|---|---|---|
| Qwen3-14B (bf16) | 8,643 | — |
| Este modelo (RTN W8A16) | 8,667 | +0,28 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser W8A16, los pesos ocupan aproximadamente 8 bits por parametro, es decir, unos 14,8 GB para los pesos cuantizados, mas las activaciones en bfloat16 y la cache KV; en la practica se recomienda reservar en torno a 18-22 GB de VRAM para contexto moderado (estimacion, no publicada por el autor).
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 6000 Ada para despliegue holgado; una RTX 4090 (24 GB) podria alojar el modelo con contexto limitado.
- Cabe en GPU de consumo: si, en GPUs con 24 GB o mas (RTX 4090, RTX 3090) para contextos moderados; en GPUs de 16 GB requeriria offload o contextos muy cortos.
- Opciones de despliegue: vLLM 0.25.0 con kernel Marlin es la opcion verificada por el autor; el formato compressed-tensors `pack-quantized` esta pensado para vLLM. No se documenta soporte para llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (RTN W8A16) | 14,77 B | no disponible | W8A16 int8, group 128 | 8,667 (+0,28 %) | Apache-2.0 | Hugging Face (vLLM) |
| Qwen3-14B (bf16) | 14,77 B | no disponible | ninguna | 8,643 | Apache-2.0 | Hugging Face |
| Otros checkpoints PTQ-LSS (GPTQ/AWQ, 8 y 4 bits) | 14,77 B y otros | no disponible | GPTQ / AWQ | no disponible en esta ficha | Apache-2.0 | Coleccion PTQ-LSS |

La comparativa se limita a los artefactos del mismo conjunto experimental; no se dispone de datos de benchmarks de tareas que permitan comparar con modelos de otros autores de la misma categoria.

## Limitaciones y advertencias

- Checkpoint de investigacion: la model card indica explicitamente que no esta ajustado ni evaluado para usos distintos de la simulacion social; su uso en produccion generalista no esta validado.
- Sesgos: no documentados en la informacion proporcionada; se heredan los del modelo base Qwen3-14B.
- Riesgo de alucinacion: no evaluado para este checkpoint; se asume el del modelo base.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 heredada de Qwen3-14B, permite uso comercial con las condiciones de dicha licencia.
- Perdida de calidad: aunque minima (+0,28 % de PPL), la cuantizacion RTN sin calibracion puede degradar mas en tareas sensibles que metodos con calibracion como GPTQ o AWQ; la model card no reporta metricas de tareas.
- Compatibilidad: el formato compressed-tensors `pack-quantized` esta orientado a vLLM; otros runtimes pueden no cargarlo directamente.
- Verificacion de integridad: conviene comprobar `ckpt_sha` y `SHA256SUMS` antes de usar el checkpoint, dado que es un artefacto de terceros.
- Fecha de creacion inusual (2026-12-08) en los metadatos de Hugging Face; conviene contrastar la procedencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-14B-RTN-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
