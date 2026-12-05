# Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix-BFP4

## Resumen

Ornith 1.5 35B A3B Tenstorrent Tensix BFP4 es una version cuantizada del modelo de lenguaje Ornith-1.5-35B-A3B (desarrollado por ornith-ai), publicada por Xylolabs y optimizada especificamente para su ejecucion en aceleradores NPU de Tenstorrent con arquitectura Tensix mediante la pila de software tt-metal y ttnn. Se trata de una conversion de pesos, no de un modelo nuevo: el trabajo de Xylolabs consiste en aplicar cuantizacion de bloque en coma flotante (block floating point, BFP) para reducir el peso de los pesos y permitir su despliegue en hardware Tensix.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con aproximadamente 34.660 millones de parametros totales en el checkpoint safetensors (34,66 B), del que solo se conserva la parte de decodificacion de texto: los pesos de vision y de prediccion multi-token (MTP) se han omitido y el drafting especulativo esta deshabilitado. La cuantizacion resultante ocupa 21,218 GB empaquetados, frente a los aproximadamente 69,3 GB del repositorio completo, y emplea bfloat4_b para los expertos enrutados, bfloat8_b para atencion, expertos compartidos y cabeza LM, y bf16 para el resto.

La relevancia de esta ficha radica en que demuestra el flujo de despliegue de un MoE de ~35 B en silicio no-GPU (Tenstorrent Tensix) con una perdida de fidelidad medible: la divergencia KL media frente a la referencia BF16 es de 0,058006 sobre 8.188 posiciones de texto en ingles y coreano, mejor que un Q4_K_M equivalente (0,079161). La licencia es MIT, lo que facilita su uso comercial, aunque hereda componentes de Qwen3.5 bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Ornith-1.5-35B-A3B, con componentes heredados de Qwen3.5) |
| Parametros totales | 34.660.610.688 (~34,66 B) |
| Parametros activos | no disponible (el modelo base es A3B, pero la model card no detalla el numero de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4: bfloat4_b (expertos enrutados), bfloat8_b (atencion, expertos compartidos, LM head), bf16 (resto); referencia Q4_K_M comparada |
| Idiomas soportados | en, ko (ingles y coreano) |
| Licencia | MIT (componentes Qwen3.5 heredados bajo Apache 2.0) |
| Formato de pesos | safetensors (carpeta text-bfp4/), empaquetado con pack_tensix.py para ttnn |
| Tamano empaquetado | 21,218 GB (text-bfp4/); repo completo 69,3 GB |
| Hardware objetivo | Tenstorrent Tensix (tt-metal, ttnn) |
| Libreria | transformers (version 5.23.0 indicada), PyTorch |
| Descargas / likes | 196 / 0 |

## Arquitectura y entrenamiento

El modelo parte de Ornith-1.5-35B-A3B, un transformer de mezcla de expertos (MoE). Xylolabs no reentrena ni hace ajuste fino: aplica cuantizacion post-entrenamiento de tipo block floating point (BFP) con su herramienta tensix-bfp-gptq v0.1.0. La estrategia de cuantizacion es selectiva por tipo de tensor: los expertos enrutados (routed experts) se cuantizan a bfloat4_b, mientras que las proyecciones de atencion, los expertos compartidos y la cabeza LM se mantienen en bfloat8_b, y el resto de pesos permanece en bf16. Esta asignacion busca preservar la precision en las capas mas sensibles (atencion y salida) mientras comprime el grueso de los parametros, que en un MoE son los expertos.

La validacion de fidelidad se realiza mediante divergencia KL frente al modelo BF16 original sobre 8.188 posiciones de texto crudo en ingles y coreano. El resultado (KL media 0,058006) se compara con un Q4_K_M emparejado (0,079161), lo que indica que la cuantizacion BFP4 de Xylolabs es mas fiel que esa referencia de 4 bits en el conjunto evaluado. La model card no detalla el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF/DPO; esa informacion corresponde al release original de ornith-ai. Tampoco se documentan innovaciones de decodificacion especulativa: de hecho, los pesos MTP se omiten y el drafting se desactiva en esta conversion.

## Capacidades

- Generacion de texto autoregresiva en ingles y coreano (unico par de idiomas declarado).
- Razonamiento y respuesta a instrucciones mediante plantilla de chat (apply_chat_template), con soporte de modo thinking desactivable (enable_thinking=False).
- Ejecucion en hardware Tenstorrent Tensix mediante ttnn, con empaquetado de matrices de expertos en bfloat4_b y verificacion de round-trip.
- Inferencia estandar en Transformers/PyTorch con dtype bfloat16 y device_map="auto".
- Capacidad de vision: no disponible en esta conversion (pesos de vision omitidos).
- Prediccion multi-token (MTP) y decodificacion especulativa: no disponibles (pesos omitidos, drafting deshabilitado).
- Tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal es ejecutar un MoE de ~35 B en NPU Tensix usando tt-metal y ttnn, aprovechando la cuantizacion BFP4 para reducir el footprint a 21,2 GB y encajar en la memoria DRAM del dispositivo. Es adecuado porque los pesos ya estan empaquetados y verificados para ese backend.
- Investigacion en cuantizacion BFP: el checkpoint sirve para reproducir y auditar el flujo de tensix-bfp-gptq, comparando la KL de 0,058006 frente a Q4_K_M (0,079161) y midiendo el impacto de bfloat4_b en los expertos frente a bfloat8_b en atencion.
- Generacion de texto en ingles y coreano: chat multi-turno con plantilla de chat y modo thinking desactivable, util para asistentes en esos dos idiomas. La ventana de contexto no esta documentada, por lo que conviene validarla antes de usos con contexto largo.
- Prototipado en Transformers: cargar text-bfp4/ con transformers 5.23.0 y PyTorch para validar respuestas antes de portar el modelo a ttnn, reduciendo el ciclo de iteracion entre desarrollo y hardware.
- Benchmarking de hardware NPU: medir latencia y throughput de un MoE cuantizado en Tensix frente a GPU, usando el checkpoint como carga de trabajo representativa de un modelo de ~35 B.
- Evaluacion de fidelidad de cuantizacion: usar el modelo como referencia para estudiar como afecta bfloat4_b a la calidad en tareas de texto en ingles y coreano, con la metrica KL ya publicada como linea base.
- Integracion en pipelines de generacion de texto: al ser text-generation puro y licencia MIT, puede integrarse en servicios de generacion de texto donde el hardware objetivo sea Tensix o donde se requiera un checkpoint compacto de 21,2 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica publicada es la divergencia KL frente a la referencia BF16:

| Modelo / formato | Tamano empaquetado (GB) | KL media a BF16 (8.188 posiciones, en/ko) |
|---|---|---|
| Original BF16 (referencia) | no disponible | 0 |
| text-bfp4/ (esta conversion) | 21,218 | 0,058006 |
| Q4_K_M emparejado | no disponible | 0,079161 |

## Requisitos de hardware

- VRAM / memoria: el checkpoint empaquetado ocupa 21,218 GB; la carga en Transformers con dtype bfloat16 requiere espacio para pesos y activaciones, por lo que se recomienda al menos ~24 GB de memoria de acelerador para inferencia basica.
- GPU recomendadas: no especificadas en la model card; por tamano, encaja en A100 40/80 GB, H100 y, con cuantizacion adicional o offload, en RTX 4090 (24 GB) de forma ajustada.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) de forma ajustada; en GPUs de 16 GB no cabria sin offload o cuantizacion adicional.
- Hardware objetivo principal: Tenstorrent Tensix (NPU), con pila tt-metal y ttnn; la model card incluye scripts pack_tensix.py y verify_grid.py para empaquetado y verificacion.
- Opciones de despliegue: Transformers 5.23.0 + PyTorch (device_map="auto"); ttnn para Tensix. No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B (base, BF16) | ~34,66 B | no disponible | BF16 safetensors | MIT | Hugging Face (ornith-ai) |
| Esta conversion (BFP4 Tenstix) | ~34,66 B | no disponible | BFP4 (bfloat4_b / bfloat8_b) | MIT | Hugging Face (Xylolabs) |
| Q4_K_M emparejado (referencia de cuantizacion) | ~34,66 B | no disponible | Q4_K_M | no disponible | no disponible |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento cualitativo frente a alternativas; la unica comparacion publicada es la KL frente a BF16 y Q4_K_M recogida en la seccion anterior.

## Limitaciones y advertencias

- Es una conversion cuantizada, no un modelo nuevo: hereda los sesgos y limitaciones del modelo base Ornith-1.5-35B-A3B, no documentados en esta model card.
- Riesgo de alucinacion: inherente al modelo base; la cuantizacion BFP4 introduce una divergencia adicional (KL 0,058006) que puede degradar la fidelidad en tareas sensibles.
- Solo texto: los pesos de vision y MTP se han omitido y el drafting esta deshabilitado, por lo que no hay capacidades multimodales ni decodificacion especulativa.
- Idiomas limitados a ingles y coreano; no se declara soporte de castellano ni de otros idiomas.
- Longitud de contexto no documentada; conviene verificarla antes de usos con contexto largo.
- Dependencia de hardware: el checkpoint esta pensado para Tenstorrent Tensix (tt-metal/ttnn); su uso en GPU requiere la ruta de Transformers y no se garantiza el mismo rendimiento.
- Requiere transformers 5.23.0 segun la model card; versiones distintas pueden no cargar los pesos correctamente.
- Licencia MIT para el checkpoint, pero los componentes Qwen3.5 heredados mantienen Apache 2.0 y copyright de Alibaba Cloud; revisar NOTICE y UPSTREAM_QWEN_LICENSE antes de uso comercial.
- No se documentan tool calling, soporte de agentes ni datos de entrenamiento (tokens, dataset, RLHF/DPO) en esta conversion.

## Enlaces

- Hugging Face (esta conversion): https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Codigo tensix-bfp-gptq v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas (pack_tensix.py, verify_grid.py): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia del checkpoint: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix/blob/main/LICENSE
