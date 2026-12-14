# Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4 es una cuantizacion de pesos en formato NVFP4 (4 bits de punto flotante con escalado por bloques) del modelo Qwen2.5-Coder-32B-Instruct, desarrollado por Alibaba Qwen. La ficha corresponde al checkpoint publicado por Xylolabs, que aplica la herramienta ModelOpt de NVIDIA en la variante W4A16_NVFP4: pesos en 4 bits y activaciones en 16 bits, manteniendo en BF16 los modulos `embed_tokens`, `lm_head` y las capas de normalizacion.

El modelo base es un transformer decoder-only de 32 mil millones de parametros especializado en generacion de codigo, con capacidad conversacional (sufijo Instruct) y entrenado sobre un corpus que Qwen describe como amplio y multilingue en su model card original. Esta version cuantizada ocupa 20,670 GB repartidos en 5 shards, lo que reduce de forma significativa el peso en disco y en memoria frente al checkpoint BF16 original.

El interes practico de esta ficha reside en que permite desplegar un modelo de 32B en hardware con menos VRAM que la version sin cuantizar, con una degradacion medida muy contenida: en la evaluacion del autor, la divergencia KL media frente a BF16 en WikiText-2 es de 0,011607 y el top-1 de coincidencia es del 95,13%, con 32 de 33 respuestas correctas en una prueba de respuesta y cero regresiones frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantizado con ModelOpt W4A16_NVFP4 |
| Parametros totales | 32B (modelo base Qwen2.5-Coder-32B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | NVFP4 (W4A16): pesos 4 bits, activaciones 16 bits; embed_tokens, lm_head y layer norms en BF16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (5 shards, 20,670 GB), libreria transformers |
| Relacion con el modelo base | quantized (base_model_relation) |
| Revision del modelo base | 381fc969f78efac66bc87ff7ddeadb7e73c218a7 |
| Tags adicionales | nvfp4, modelopt, quantized, qwen2.5, coder, conversational, text-generation-inference, endpoints_compatible, 8-bit, region:us |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-Coder-32B-Instruct: un transformer decoder-only de 32B parametros con atencion causal estandar, entrenado por Alibaba Qwen para tareas de codigo y conversacion. La model card de esta ficha no detalla la composicion del dataset de entrenamiento ni el numero de tokens, y remite expresamente a la model card del modelo original para esa informacion. Tampoco se documentan en la informacion proporcionada las fases de RLHF o DPO del modelo base.

La innovacion tecnica de este checkpoint es la cuantizacion NVFP4 realizada con ModelOpt de NVIDIA en la variante W4A16_NVFP4. Los pesos se almacenan en 4 bits con escalado por bloques, mientras que las activaciones se mantienen en 16 bits; los modulos `embed_tokens`, `lm_head` y las capas de normalizacion quedan en BF16. El autor reporta mediciones de fidelidad frente a BF16 en NVIDIA H200 con PyTorch y transformers 5.27.0: divergencia KL de 0,011607 en WikiText-2 (top-1 95,13%), 0,012343 en chat (top-1 95,71%) y 0,010401 en texto held-out (top-1 95,33%), con una prueba de respuesta de 32/33 frente a 31/33 de BF16 y cero regresiones.

## Capacidades

- Generacion de texto y codigo en multiples lenguajes de programacion, heredadas del modelo base Qwen2.5-Coder-32B-Instruct.
- Razonamiento sobre codigo: explicacion, refactorizacion, depuracion y generacion de tests.
- Capacidad conversacional (sufijo Instruct) para interacciones multi-turno.
- Soporte de tool calling y function calling segun las capacidades del modelo base (no verificado en esta ficha).
- Capacidades multilingues: no disponibles en la informacion proporcionada para esta ficha; consultar la model card del modelo base.
- No se documenta vision, audio ni modo thinking en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en IDE: el modelo puede completar, explicar y refactorizar codigo con la calidad del Qwen2.5-Coder-32B-Instruct, y el checkpoint NVFP4 reduce la huella de memoria para servirlo en un endpoint dedicado.
- Generacion de tests unitarios en pipelines de CI: se puede invocar el modelo para producir tests a partir de diffs o ficheros, con la ventaja de que el formato NVFP4 permite desplegarlo en GPUs con menos VRAM que el BF16.
- Revision de codigo automatizada: dado un fragmento de codigo y una guia de estilo, el modelo genera comentarios de revision y parches; el contexto conversacional del modelo base permite iterar sobre la revision.
- Migracion de codigo entre lenguajes o frameworks: el modelo puede traducir fragmentos y explicar las diferencias, con salida validable por tests.
- Documentacion tecnica generada: a partir de firmas de funciones y comentarios, el modelo redacta docstrings y documentacion de API.
- Despliegue en entornos con VRAM limitada: al ocupar 20,670 GB en disco en 5 shards, el checkpoint es adecuado para servidores con GPUs de gama alta pero por debajo de lo que exige el BF16 de 32B, siempre que el runtime soporte NVFP4.
- Evaluacion de cuantizacion: util como referencia para comparar la fidelidad de NVFP4 frente a BF16 en tareas de codigo, dado que el autor publica metricas de KL y top-1.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion proporcionada son las metricas de fidelidad de la cuantizacion frente a BF16, medidas en NVIDIA H200 con PyTorch y transformers 5.27.0 (W4A16):

| Metrica | WikiText-2 | Chat | Held-out | Answer check |
|---|---:|---:|---:|---:|
| KL divergence | 0,011607 | 0,012343 | 0,010401 | — |
| Top-1 agreement | 95,13% | 95,71% | 95,33% | 32/33 (BF16: 31/33, 0 regresiones) |
| Tamano del checkpoint | 20,670 GB | | | |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta ficha. Para esos datos debe consultarse la model card de Qwen/Qwen2.5-Coder-32B-Instruct.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint ocupa 20,670 GB en disco (5 shards), por lo que la VRAM necesaria sera del orden de esa cifra mas el overhead de activaciones y KV cache, dependiendo de la longitud de contexto.
- GPU recomendadas: el autor mide en NVIDIA H200; NVFP4 requiere soporte de hardware adecuado (arquitecturas NVIDIA recientes). No se especifican otras GPUs en la informacion proporcionada.
- Cabe en consumer GPU: no disponible en la informacion proporcionada; el tamano del checkpoint (20,670 GB) sugiere que no cabe en GPUs de consumo de 8-16 GB.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`); no se documentan otras opciones como llama.cpp, Ollama o vLLM en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4 | 32B | no disponible | NVFP4 W4A16 | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-32B-Instruct (BF16) | 32B | no disponible | BF16 | apache-2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GPTQ, AWQ, GGUF) | 32B | no disponible | 4-8 bits | apache-2.0 (segun variante) | Hugging Face |

La comparativa se limita al modelo base y a otras cuantizaciones del mismo, ya que la informacion proporcionada no incluye datos de modelos alternativos de otros desarrolladores. No se dispone de cifras de rendimiento de tareas para comparar mas alla de las metricas de fidelidad del propio autor.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una degradacion medible frente a BF16 (KL de ~0,011-0,012 y top-1 de ~95%), aceptable para la mayoria de usos pero no identica al modelo original.
- El checkpoint depende del soporte de NVFP4 en el runtime y en el hardware; no es un formato universal como GGUF o safetensors BF16.
- No se documentan en esta ficha los sesgos del modelo base; deben consultarse en la model card de Qwen/Qwen2.5-Coder-32B-Instruct.
- Riesgo de alucinacion inherente al modelo base, especialmente en generacion de codigo y APIs poco frecuentes; se recomienda validacion con tests.
- Los idiomas soportados no estan documentados en esta ficha; verificar en la model card del modelo base antes de desplegar en produccion multilingue.
- La licencia es apache-2.0, lo que permite uso comercial, pero debe revisarse el fichero NOTICE y la licencia del modelo base.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
