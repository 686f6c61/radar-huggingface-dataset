# RockTheBoat/DataDecide-300M-OPRD-D51-G-procrustes-50

## Resumen

DataDecide-300M-OPRD-D51-G-procrustes-50 es un modelo de lenguaje de tipo Llama con 371,49 millones de parametros, publicado por el usuario RockTheBoat en Hugging Face. Se trata de un experimento de destilacion de conocimiento (knowledge distillation) realizado sobre el modelo base allenai/DataDecide-dolma1_7-300M, con pesos convertidos a la arquitectura Llama. El modelo pertenece a la familia DataDecide de AI2, un conjunto de modelos de escala reducida disenados para estudiar el efecto de las decisiones de datos de preentrenamiento.

El modelo es una ablacion experimental etiquetada como "d51_ablation_procrustes", entrenada desde el checkpoint step42500-seed-default con un profesor (teacher) step45787-seed-default. El entrenamiento uso un batch de 64 y un pico de learning rate de 2e-05. La metrica final de NLL en el conjunto de validacion Dolma fue de 2,3600311, frente a 2,3606719 del modelo de partida, lo que indica una mejora marginal.

Es relevante en el contexto de investigacion sobre destilacion y seleccion de datos, no como modelo de produccion: su tamano reducido, su caracter experimental y la ausencia de licencia e idiomas declarados lo orientan a estudios de ablacion y reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only, pesos convertidos desde el modelo base) |
| Parametros totales | 371.491.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Llama, un transformer decoder-only, con los pesos convertidos desde allenai/DataDecide-dolma1_7-300M. El entrenamiento se realizo como una ablacion de destilacion de conocimiento con la variante denominada "procrustes" (alineacion de representaciones entre alumno y profesor). El profesor fue el checkpoint step45787-seed-default y el alumno partio del checkpoint step42500-seed-default, ambos de la familia DataDecide.

Los hiperparametros documentados son batch de 64 y pico de learning rate de 2e-05. El resultado en validacion Dolma fue una NLL de 2,3600311 frente a 2,3606719 del modelo inicial, una diferencia de aproximadamente 0,00064, coherente con un ajuste fino de corta duracion (step 50). No se documentan datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva basica, propia de un modelo base de 300M de parametros.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles (idiomas no declarados).
- No se documenta modo de razonamiento (thinking), vision ni audio.
- El modelo es un checkpoint base experimental, no ajustado para instrucciones.

## Casos de uso

- Estudio de ablaciones de destilacion: comparar el efecto de la variante procrustes frente a otras variantes de destilacion sobre el mismo modelo base, usando la NLL de validacion Dolma como metrica.
- Reproducibilidad de experimentos de seleccion de datos: servir como punto de partida para replicar el pipeline OPRD-Link documentado en el repositorio de entrenamiento.
- Investigacion academica sobre alineacion de representaciones: analizar como la transformacion procrustes afecta a las representaciones internas de un transformer pequeno.
- Evaluacion comparativa de checkpoints intermedios: usar el step 50 como referencia de corta duracion frente a checkpoints mas avanzados de la misma familia DataDecide.
- Prototipado de pipelines de destilacion en entornos con recursos limitados: su tamano de 0,7 GB permite iterar rapidamente en una sola GPU consumer.
- Generacion de texto de bajo coste en entornos de investigacion: inferencia basica con llama.cpp o transformers para tareas de completado sin requisitos de instruccion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| NLL de validacion Dolma (modelo final) | 2,3600311 |
| NLL de validacion Dolma (modelo inicial) | 2,3606719 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,75 GB para los pesos, mas overhead de activaciones y KV cache.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,4 GB; en 4 bits: aproximadamente 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien A100 o H100 para lotes grandes.
- Cabe en GPU consumer de forma holgada, incluso en GPUs integradas con suficiente memoria.
- Opciones de despliegue: transformers, llama.cpp, Ollama, vLLM y TGI, al estar en formato safetensors con arquitectura Llama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DataDecide-300M-OPRD-D51-G-procrustes-50 | 371,49M | no disponible | no disponible | Hugging Face |
| allenai/DataDecide-dolma1_7-300M (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| Otros checkpoints DataDecide 300M | ~300M | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigacion, no destinado a uso en produccion.
- Licencia no declarada: no se puede asumir uso comercial sin verificar los terminos del modelo base allenai/DataDecide-dolma1_7-300M.
- Idiomas soportados no declarados; el entrenamiento se asocia al corpus Dolma, de composicion no documentada aqui.
- Riesgo de alucinacion propio de un modelo base de 300M sin ajuste de instrucciones.
- Longitud de contexto no documentada.
- La mejora de NLL es marginal (0,00064), por lo que el checkpoint puede no aportar ventajas practicas sobre el modelo de partida.
- No hay soporte documentado de tool calling, agentes ni modo de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D51-G-procrustes-50
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Codigo de entrenamiento: https://github.com/adamo1139/OPRD-Link/tree/62fa848/olmicro
