# Sultang116/Qwen3-8B-RTN-W4A16-PTQ-LSS

## Resumen

Qwen3-8B-RTN-W4A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-8B, publicado por el usuario Sultang116. Se trata de una cuantizacion post-entrenamiento (PTQ) de solo pesos con redondeo al mas cercano (RTN), a 4 bits en los pesos y 16 bits en las activaciones (W4A16). El objetivo declarado no es ofrecer un modelo listo para produccion, sino servir como una celda de un experimento controlado sobre como la cuantizacion afecta al comportamiento de modelos de lenguaje usados en simulacion social (prediccion de respuestas a encuestas y de efectos de tratamiento).

El checkpoint forma parte de la coleccion PTQ-LSS, un conjunto de variantes generadas a partir de los mismos modelos base en bfloat16, con la misma receta, datos de calibracion y versiones de herramientas; solo cambian el metodo (RTN, GPTQ, AWQ), el numero de bits de los pesos y el modelo base. Esto permite aislar la cuantizacion como variable independiente en los experimentos.

El modelo hereda la arquitectura y capacidades de Qwen3-8B, con 8.190.735.360 parametros totales y un repositorio de 6,1 GB en formato safetensors compatible con compressed-tensors. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | W4A16: pesos int4 simetricos, grupo de tamano 128, observer memoryless_minmax; activaciones en bfloat16; lm_head excluida y mantenida en bfloat16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, pack-quantized) |

## Arquitectura y entrenamiento

El checkpoint es una derivacion cuantizada de Qwen/Qwen3-8B en la revision `b968826d9c46dd6066d109eabc6255188de91218`. No se ha reentrenado: la cuantizacion se aplica mediante llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, con la receta RTN (round-to-nearest), que no requiere datos de calibracion. Los pesos se almacenan como enteros de 4 bits con cuantizacion simetrica por grupos de 128 elementos, usando un observer memoryless_minmax; las activaciones permanecen en bfloat16 y la capa lm_head se excluye de la cuantizacion.

La model card indica que la receta exacta esta en `recipe.yaml` y que los metadatos de construccion estan en `agent30_build.json`. El checkpoint se ha verificado para cargar y generar con vLLM 0.25.0. Se incluye una huella de integridad (`ckpt_sha`) y hashes SHA-256 por fichero en `SHA256SUMS`. No se proporcionan detalles sobre los datos de entrenamiento del modelo base ni sobre procesos de RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del Qwen3-8B base, aunque la model card no las detalla.
- Codigo y matematicas: presumiblemente disponibles por herencia del modelo base, sin evaluacion especifica en este checkpoint.
- Tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion proporcionada.
- Capacidades multilingues: no documentadas en la informacion proporcionada.
- Modo thinking: no documentado en la informacion proporcionada.
- Vision y audio: no soportados (modelo de texto).

## Casos de uso

- Investigacion sobre cuantizacion: el uso principal declarado es medir el impacto de la cuantizacion W4A16 RTN frente al modelo bf16 en tareas de simulacion social, como prediccion de respuestas a encuestas.
- Experimentos controlados de PTQ: al formar parte de una rejilla con GPTQ y AWQ a 8 y 4 bits, permite comparar metodos manteniendo constantes la receta y los datos de calibracion.
- Prediccion de efectos de tratamiento: la model card menciona explicitamente tareas de treatment-effect prediction dentro del estudio de simulacion social.
- Evaluacion de degradacion de calidad: util para estudiar la caida de perplejidad y la recuperacion de MMLU en funcion del metodo de cuantizacion.
- Despliegue de bajo coste en vLLM: al ocupar 6,1 GB, puede servirse con `vllm serve` en GPUs con menos memoria que el modelo bf16, aunque su uso previsto es de investigacion.
- Reproducibilidad de resultados: los hashes SHA-256 y la huella del checkpoint permiten verificar que los experimentos se ejecutan sobre los mismos ficheros.

## Benchmarks y rendimiento

Datos publicados en la model card (perplejidad de tokens en WikiText-2 raw test, ventanas no solapadas de 2048 tokens; MMLU 5-shot):

| Modelo | Token PPL | Aumento de PPL | MMLU | Recuperacion MMLU |
|---|---|---|---|---|
| Qwen3-8B (bf16) | 9,722 | — | 0,7494 | — |
| Este modelo | 10,287 | +5,81% | 0,7216 | 96,29% |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 6,1 GB en pesos cuantizados; con overhead de activaciones y cache KV, se estima un uso algo superior, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no especificadas en la informacion disponible; al ser un modelo de 8B en W4A16, cabe previsiblemente en GPUs de consumo con 8-12 GB de VRAM.
- GPU de consumo: probablemente compatible con RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090, aunque no se confirma en la model card.
- Opciones de despliegue: vLLM 0.25.0 (verificado); el formato compressed-tensors pack-quantized esta pensado para vLLM. No se documenta soporte para llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | MMLU | Licencia |
|---|---|---|---|---|---|
| Este modelo (RTN W4A16) | 8,19B | no disponible | int4 pesos / bf16 activaciones | 0,7216 | Apache-2.0 |
| Qwen3-8B (bf16) | 8,19B | no disponible | ninguna | 0,7494 | Apache-2.0 |
| Otras celdas de la coleccion PTQ-LSS (GPTQ, AWQ) | 8,19B | no disponible | 8 y 4 bits | no disponible en esta ficha | Apache-2.0 |

La comparativa con modelos de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion: la model card indica explicitamente que no esta ajustado ni evaluado para otros usos distintos de la simulacion social.
- Perdida de calidad medible: aumento de perplejidad del +5,81% y recuperacion de MMLU del 96,29% respecto al bf16, lo que implica una degradacion no despreciable.
- Sesgos: no documentados en la informacion proporcionada; se heredan los del modelo base Qwen3-8B.
- Riesgo de alucinacion: no evaluado especificamente en este checkpoint.
- Limitaciones de contexto e idioma: no documentadas en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero al ser un checkpoint de investigacion conviene validar su comportamiento antes de cualquier despliegue en produccion.
- Compatibilidad: verificado solo con vLLM 0.25.0 y compressed-tensors 0.19.0; otras herramientas pueden no cargar el formato pack-quantized.
- Metodo RTN sin calibracion: al no usar datos de calibracion, la calidad puede ser inferior a la de GPTQ o AWQ en el mismo numero de bits.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-8B-RTN-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
