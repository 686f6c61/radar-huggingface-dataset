# Sultang116/Qwen3-32B-RTN-W4A16-PTQ-LSS

## Resumen

Qwen3-32B-RTN-W4A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-32B, publicado por el usuario Sultang116. Se trata de una cuantizacion post-entrenamiento de solo pesos (weight-only) en formato W4A16: los pesos se almacenan en enteros de 4 bits con tamano de grupo 128 y simetria, mientras que las activaciones permanecen en bfloat16. El metodo empleado es RTN (round-to-nearest) sin calibracion, una tecnica simple que no requiere conjunto de datos de calibracion pero que introduce un error de redondeo mayor que tecnicas como GPTQ o AWQ.

El modelo no se ha creado como un artefacto de proposito general, sino como parte de un estudio academico sobre como la cuantizacion post-entrenamiento afecta al comportamiento de modelos de lenguaje usados en simulacion social (prediccion de respuestas a encuestas y estimacion de efectos de tratamiento). El autor lo describe explicitamente como un checkpoint de investigacion, no evaluado ni ajustado para otros usos.

La relevancia de esta ficha es doble: por un lado, documenta un derivado cuantizado de Qwen3-32B con licencia Apache-2.0 y compatible con vLLM mediante el kernel Marlin; por otro, sirve como referencia de la penalizacion de calidad que cabe esperar de una cuantizacion RTN W4A16 agresiva, con un incremento de perplejidad del 45,24 % sobre el modelo base en bfloat16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-32B), pesos cuantizados con compressed-tensors |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-32B) |
| Tipos de cuantizacion | W4A16: pesos int4, grupo de tamano 128, simetrico, observer memoryless_minmax; activaciones bfloat16; lm_head excluido en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-32B) |
| Formato de pesos | safetensors con compressed-tensors en formato pack-quantized; tamano del repo 19,2 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-32B, un transformer decoder-only de aproximadamente 32,7 mil millones de parametros. Este checkpoint no reentrena el modelo: aplica cuantizacion post-entrenamiento de solo pesos sobre la revision `9216db5781bf21249d130ec9da846c4624c16137` del modelo base. Los pesos se cuantizan a enteros de 4 bits con granularidad de grupo de 128 elementos y simetria, usando el observer `memoryless_minmax` y el metodo RTN, que redondea cada peso al nivel de cuantizacion mas cercano sin calibrar con datos reales. La capa `lm_head` se mantiene en bfloat16 para preservar la fidelidad de la distribucion de logits.

La receta exacta esta documentada en `recipe.yaml` y los metadatos de construccion en `agent30_build.json`. Las herramientas empleadas son llm-compressor 0.14.0.1 y compressed-tensors 0.19.0. El autor verifico la carga y generacion con vLLM 0.25.0 usando el kernel Marlin. No se menciona en la informacion disponible ningun proceso de RLHF, DPO ni ajuste fino adicional sobre el modelo cuantizado: es una transformacion puramente de compresion.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del Qwen3-32B base, aunque degradadas por el error de cuantizacion (perplejidad +45,24 % sobre bf16 en WikiText-2).
- Codigo y matematicas: presumiblemente presentes por herencia del modelo base; no evaluadas en este checkpoint.
- Tool calling y function calling: no evaluado en esta version cuantizada; no disponible.
- Razonamiento multi-paso y uso como agente: no evaluado; el autor advierte que no esta ajustado ni evaluado para usos distintos de la simulacion social.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no confirmado para este derivado; no disponible.
- Vision o audio: no disponible (el modelo base Qwen3-32B es solo texto).

## Casos de uso

- Estudio de cuantizacion en simulacion social: el proposito declarado del checkpoint es medir como RTN W4A16 altera tareas de prediccion de respuestas a encuestas y estimacion de efectos de tratamiento, comparando contra el modelo en bfloat16. Es el caso de uso principal y el unico validado por el autor.
- Reproducibilidad de experimentos de PTQ: el checkpoint incluye huellas SHA-256 y `ckpt_sha`, lo que permite reproducir exactamente los resultados de un estudio de cuantizacion con trazabilidad criptografica.
- Comparativa de metodos de cuantizacion: sirve como punto de referencia RTN frente a GPTQ y AWQ a 4 y 8 bits en el mismo modelo base, dentro del diseno experimental del autor.
- Despliegue de bajo coste en vLLM: con 19,2 GB de pesos y kernel Marlin, permite servir un modelo de 32B en GPUs con menos VRAM que la version bf16, util para prototipado interno donde la fidelidad no sea critica.
- Pruebas de regresion de pipelines de inferencia: util para verificar que una infraestructura vLLM 0.25.0 carga correctamente checkpoints compressed-tensors pack-quantized.
- Docencia sobre cuantizacion: ejemplo concreto del coste de calidad de una cuantizacion agresiva sin calibracion, con metrica de perplejidad publicada.

## Benchmarks y rendimiento

El autor solo publica perplejidad de token en WikiText-2 raw test (ventanas no solapadas de 2048 tokens, criterio de los papers de GPTQ y AWQ):

| Modelo | Perplejidad de token | Incremento de perplejidad |
|---|---|---|
| Qwen3-32B (bf16) | 7,608 | — |
| Qwen3-32B-RTN-W4A16-PTQ-LSS | 11,050 | +45,24 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan aproximadamente 19,2 GB en el repositorio; en vLLM con kernel Marlin se necesita ademas espacio para cache KV y overhead, por lo que cabe esperar un consumo practico en torno a 22-26 GB segun longitud de contexto y tamano de lote.
- GPU recomendadas: A100 40 GB, H100 80 GB, L40S 48 GB para produccion; una RTX 4090 de 24 GB puede quedar al limite y depender del contexto configurado.
- Cabe en GPU de consumo: si, en RTX 4090/3090 de 24 GB con contexto reducido; en GPUs de 16 GB no cabe en esta cuantizacion.
- Opciones de despliegue: vLLM 0.25.0 con kernel Marlin (verificado por el autor). No se confirma soporte en llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-32B (bf16) | 32,7 B | ninguna (bf16) | 7,608 | Apache-2.0 | Hugging Face |
| Qwen3-32B-RTN-W4A16-PTQ-LSS | 32,7 B | RTN W4A16 | 11,050 | Apache-2.0 | Hugging Face (este repo) |
| Alternativas GPTQ/AWQ 4 bits sobre Qwen3-32B | 32,7 B | GPTQ/AWQ W4 | no disponible en la informacion | Apache-2.0 | no disponible |

No se dispone de datos de benchmarks de tareas para comparar rendimiento funcional con alternativas; la unica metrica publicada es la perplejidad.

## Limitaciones y advertencias

- Degradacion de calidad significativa: un incremento de perplejidad del 45,24 % sobre bf16 es alto para estandares de cuantizacion W4; RTN sin calibracion suele quedar por detras de GPTQ y AWQ.
- Checkpoint de investigacion: el autor indica explicitamente que no esta ajustado ni evaluado para usos distintos de la simulacion social; no debe asumirse su calidad en produccion general.
- Riesgo de alucinacion: no medido en este derivado; la cuantizacion puede ampliar desviaciones respecto al modelo base.
- Sesgos: no documentados en la informacion disponible; se heredan los del Qwen3-32B base.
- Idiomas: no se especifica que idiomas conservan calidad tras la cuantizacion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen/Qwen3-32B.
- Compatibilidad: solo verificada con vLLM 0.25.0 y kernel Marlin; otros runtimes no estan confirmados.
- Popularidad nula: 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-32B-RTN-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
