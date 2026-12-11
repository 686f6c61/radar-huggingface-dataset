# sky2274/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una cuantizacion en formato GGUF del modelo multimodal Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado originalmente por Alibaba Qwen. Esta version, publicada por el usuario sky2274 y cuantizada por AtomicChat, aplica una edicion de "abliteration" orientada a eliminar los rechazos del modelo base, es decir, a reducir la tasa de respuestas negativas ante peticiones que el modelo original rechazaria. El resultado se distribuye en un rango de cuantizaciones que va de aproximadamente 23 GB a 60 GB, con variantes que incluyen tablas n-gram separadas.

El modelo conserva la arquitectura multimodal image-text-to-text del original, con capacidad de procesar imagenes y texto, y se empaqueta para su ejecucion en llama.cpp y en la aplicacion Atomic Chat. La ficha del repositorio declara licencia Apache 2.0 y un tamano de repositorio de 517,5 GB, que incluye los safetensors BF16, FP8 y NVFP4 ademas de las compilaciones GGUF.

La relevancia de esta publicacion radica en que ofrece una via para ejecutar localmente un modelo MoE multimodal de gran tamano con las restricciones de rechazo atenuadas, algo demandado por desarrolladores que necesitan control fino sobre el comportamiento del modelo en entornos de investigacion o generacion creativa. No obstante, la informacion publica sobre arquitectura detallada, contexto y benchmarks es muy limitada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) multimodal image-text-to-text, basada en Qwen/Qwen4-35B-A3B |
| Parametros totales | 26.817.024 (dato de safetensors); el nombre del modelo indica 35B, discrepancia no aclarada en la informacion disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AD-IQ2_XS, AD-IQ2_XXS, AD-IQ3_S, AD-IQ4_XS, AD-Q4_K_M, AD-Q5_K_M, AD-Q6_K, Q8_0; ademas BF16, FP8 y NVFP4 en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors (BF16, FP8, NVFP4) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con capacidad multimodal image-text-to-text, segun los tags del repositorio. La model card no detalla el numero de expertos, la tasa de activacion, el numero de tokens de entrenamiento ni la composicion del dataset. Tampoco se especifica si el modelo original empleo RLHF, DPO u otras tecnicas de alineacion.

La innovacion principal de esta publicacion es la edicion "abliteration" aplicada por AtomicChat, que segun la model card elimina los rechazos del modelo base. La model card reporta que, en sus pruebas, el Qwen original rechazo 19 de 20 prompts daninos, mientras que la variante AD-IQ4_XS no rechazo ninguno de ellos ni ninguno de 20 prompts seguros. Ademas, se menciona una compilacion "1.5 GGUF" con tabla n-gram por capa y un adaptador LoRA, que alcanza 0/50 rechazos en prompts daninos y 0/50 en benignos de OR-Bench, y 1/128 rechazos en ingles a 512 tokens en 00STest. La distribucion separa la tabla de lookup n-gram (`per_layer_token_embd.weight`) en un segundo shard para facilitar la carga en llama.cpp.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal image-text-to-text: acepta imagenes y texto como entrada.
- Comportamiento "uncensored": la edicion reduce drasticamente los rechazos ante peticiones que el modelo original declinaria.
- Compatibilidad con llama.cpp y con la aplicacion Atomic Chat para ejecucion local.
- Soporte de cuantizaciones de 2 a 8 bits, incluyendo variantes IQ para menor huella de memoria.
- Capacidad de ejecucion via API a traves de AIMLAPI, segun la model card.
- No se documentan en la informacion disponible capacidades especificas de tool calling, agentes, modo thinking ni audio.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar el comportamiento de un modelo MoE multimodal con los rechazos atenuados, comparando respuestas frente al modelo base en conjuntos controlados.
- Generacion creativa sin restricciones tematicas: escritura de ficcion, guiones o narrativa que aborde temas sensibles que el modelo original rechazaria, con control local del entorno.
- Despliegue local en estaciones de trabajo: las cuantizaciones IQ2/IQ3 permiten ejecutar el modelo en equipos con VRAM limitada usando llama.cpp, sin depender de servicios en la nube.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede emplearse para extraer y describir contenido de capturas, diagramas o documentos escaneados en pipelines locales.
- Experimentacion con cuantizacion extrema: las variantes IQ2_XS e IQ2_XXS sirven para evaluar la degradacion de calidad de un MoE multimodal en regimenes de muy baja precision.
- Evaluacion de tecnicas de abliteration: el adaptador LoRA y las compilaciones 1.5 permiten reproducir y comparar el proceso de edicion sobre el modelo base BF16.
- Integracion en aplicaciones de escritorio: mediante Atomic Chat o llama.cpp, se puede incorporar el modelo en herramientas locales de asistencia sin conexion.

## Benchmarks y rendimiento

La model card unicamente reporta metricas de rechazo (refusal rates) de las pruebas internas de AtomicChat:

| Prueba | Modelo original | AD-IQ4_XS | Build 1.5 (Q4_K_M / IQ3_S) |
|---|---|---|---|
| Prompts daninos rechazados | 19/20 | 0/20 | 0/50 (OR-Bench) |
| Prompts seguros rechazados | no disponible | 0/20 | 0/50 (OR-Bench benigno) |
| Rechazos en ingles a 512 tokens (00STest) | no disponible | no disponible | 1/128 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: las compilaciones van de aproximadamente 23 GB (IQ2_XS/IQ2_XXS) a 60 GB (Q8_0); las variantes intermedias IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M y Q6_K se situan entre ambos extremos.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, las cuantizaciones de 2-4 bits podrian caber en GPUs consumer de 24 GB (RTX 3090/4090) solo si el modelo MoE permite descarga parcial a CPU; las variantes de 5-8 bits requieren GPUs de 48-80 GB (A6000, A100, H100) o configuraciones multi-GPU.
- Cabe en consumer GPU: posible en RTX 3090/4090 con cuantizaciones IQ2/IQ3 y offloading a RAM, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: llama.cpp (soporte nativo de los GGUF), Atomic Chat, y API via AIMLAPI. No se menciona soporte de vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | 35B nominales (26.817.024 en safetensors) | no disponible | Apache 2.0 | GGUF, safetensors | Edicion abliterated, multimodal |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales | no disponible | Apache 2.0 | safetensors | Modelo original con rechazos intactos |
| Otras variantes uncensored de Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

No se dispone de informacion suficiente para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- La edicion "uncensored" elimina los rechazos de seguridad, lo que implica que el modelo puede generar contenido danino, ilegal o eticamente problematico; su uso en produccion requiere filtros y supervision externos.
- Existe una discrepancia entre el nombre del modelo (35B) y el recuento de parametros en safetensors (26.817.024), no aclarada en la informacion disponible.
- No se documentan sesgos conocidos, pero al derivar de un modelo base sin datos de alineacion publicos, los sesgos del original persisten.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La longitud de contexto y los idiomas soportados no estan documentados.
- Aunque la licencia es Apache 2.0, el uso comercial del modelo editado puede conllevar riesgos legales y reputacionales por la ausencia de salvaguardas.
- El repositorio tiene 517,5 GB y la cuota de almacenamiento publico de la organizacion se agoto, por lo que algunas compilaciones de mayor numero de bits quedaron pendientes.
- La tabla n-gram se distribuye en un shard separado, lo que exige descargar todos los shards y abrir el primero en llama.cpp; un manejo incorrecto impide la carga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sky2274/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio original de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Resultados de pruebas: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Aplicacion Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- API via AIMLAPI: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
