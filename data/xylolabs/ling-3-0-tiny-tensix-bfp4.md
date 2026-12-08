# Xylolabs/Ling-3.0-tiny-Tensix-BFP4

## Resumen

Ling-3.0-tiny-Tensix-BFP4 es una version cuantizada del modelo inclusionAI/Ling-3.0-tiny, preparada por Xylolabs para su ejecucion en aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole) mediante el stack tt-metal/ttnn. La cuantizacion emplea block floating point de 4 bits (bfloat4_b), aplicada a los modulos KDA y MLA, las MLP densas, los expertos y la LM head, manteniendo el resto de tensores en bf16 o float32. El resultado es un paquete de unos 4,8 GB que reduce de forma notable el peso del modelo original de 7.893.392.800 parametros.

El modelo base pertenece a la familia Ling-3.0 de inclusionAI y la etiqueta bailing_hybrid sugiere una arquitectura hibrida con atencion lineal, aunque la model card de esta version no detalla la composicion exacta del bloque transformer. Esta ficha se centra en la variante cuantizada, que hereda las capacidades del modelo original pero anade requisitos especificos de despliegue: codigo custom con trust_remote_code, Transformers 4.57.1 y flash-linear-attention 0.4.2, ademas del empaquetado en formato Tensix.

Su relevancia actual reside en que demuestra un flujo de cuantizacion BFP4 orientado a hardware no convencional (NPUs de Tenstorrent) con una perdida de calidad medida en KL respecto a BF16 de 0,0903 sobre 16.276 posiciones de texto en ingles y coreano. La licencia MIT y la publicacion de los scripts de empaquetado y verificacion facilitan su reproduccion e integracion en pipelines propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (etiqueta bailing_hybrid; detalles de capas no disponibles) |
| Parametros totales | 7.893.392.800 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en KDA, MLA, MLP densas, expertos y LM head; resto en bf16/float32 |
| Idiomas soportados | no disponible (evaluacion KL en ingles y coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors (empaquetado para Tensix/ttnn) |

## Arquitectura y entrenamiento

El modelo base Ling-3.0-tiny es un transformer de 7.893.392.800 parametros. La model card de esta variante menciona modulos KDA y MLA, lo que apunta a mecanismos de atencion con memoria latente y componentes de atencion lineal propios de la familia Ling. La etiqueta bailing_hybrid confirma una arquitectura hibrida, pero no se detalla en la informacion disponible el numero de capas, la dimension oculta ni la composicion exacta de los bloques.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La innovacion tecnica documentada en esta version es el proceso de cuantizacion: Xylolabs aplica block floating point de 4 bits a los tensores principales y publica scripts de empaquetado (pack_tensix.py) y verificacion (verify_grid.py), ademas de un mapa de cuantizacion (quant4.json) que indica el formato por capa. Se documentan excepciones de empaquetado para q_b_proj y kv_a_proj_with_mqa en las capas 3, 7, 11, 15, 19 y 23, con reordenacion de filas para alinear los pares rotatorios.

## Capacidades

- Generacion de texto autoregresiva con plantilla de chat (apply_chat_template).
- Razonamiento y respuesta a preguntas en conversaciones de un solo turno y multi-turno (sujeto a la ventana de contexto del modelo base, no documentada aqui).
- Capacidades multilingues heredadas del modelo base; la evaluacion de cuantizacion cubre ingles y coreano.
- Inferencia en GPU mediante el codigo custom del modelo original con dependencias CUDA/FLA.
- Ejecucion en NPUs Tenstorrent (Wormhole, Blackhole) mediante ttnn y tt-metal.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: el paquete bfp4 esta pensado para cargarse directamente en NPUs Wormhole o Blackhole mediante ttnn, lo que permite ejecutar un modelo de casi 8.000 millones de parametros en un acelerador de bajo consumo sin GPU dedicada.
- Investigacion en cuantizacion BFP4: los scripts de empaquetado y verificacion, junto con el mapa quant4.json, permiten reproducir y auditar el proceso de cuantizacion capa por capa y comparar la perdida KL frente a BF16.
- Evaluacion de calidad de cuantizacion: el informe de KL sobre 16.276 posiciones de WikiText-2 y Wikipedia en coreano sirve como referencia para decidir si BFP4 es aceptable en tareas de generacion en ingles y coreano.
- Prototipado de asistentes conversacionales: el ejemplo de quickstart con plantilla de chat permite montar un servicio de generacion de texto en pocas lineas, util para pruebas de concepto antes de invertir en infraestructura GPU.
- Integracion en pipelines de transformers: al cargarse con AutoModelForCausalLM y trust_remote_code, encaja en herramientas existentes de evaluacion (lm-evaluation-harness, scripts propios) sin reescribir el codigo de inferencia.
- Benchmarking de hardware: comparar latencia y throughput de la misma cuantizacion en GPU (bf16 con FLA) frente a NPU Tenstorrent permite decidir la plataforma de despliegue para cargas de generacion de texto.

## Benchmarks y rendimiento

La model card solo publica una metrica de fidelidad de cuantizacion, no resultados de tareas estandar.

| Metrica | Valor |
|---|---|
| KL medio a BF16 (BFP4) | 0,0903 |
| Posiciones evaluadas | 16.276 (WikiText-2 test + Wikipedia coreana, plantilla plana y chat) |
| Limite de referencia | 1,5x el KL de Q4_K_M |
| Tamano empaquetado | 4,794 GB |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en GPU: el paquete bfp4 ocupa 4,794 GB empaquetado; en GPU con el codigo original en bf16 el peso ronda los 15,8 GB del repo completo, por lo que se recomienda al menos 16-24 GB de VRAM para margen de activaciones y cache.
- GPU recomendadas: A100 o H100 para produccion; RTX 4090 (24 GB) para inferencia en bf16 con FLA.
- Consumer GPU: cabe en RTX 4090 y, con cuantizaciones adicionales no documentadas aqui, en GPUs de 16 GB; no se garantiza en tarjetas de 8-12 GB.
- Aceleradores objetivo: NPUs Tenstorrent Wormhole y Blackhole mediante tt-metal/ttnn.
- Opciones de despliegue: transformers con trust_remote_code (Transformers 4.57.1, flash-linear-attention 0.4.2); ttnn para Tensix. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Ling-3.0-tiny-Tensix-BFP4 | 7.893.392.800 | no disponible | BFP4 (bfloat4_b) | MIT | Tenstorrent Tensix |
| inclusionAI/Ling-3.0-tiny (base) | 7.893.392.800 | no disponible | bf16 | MIT | GPU |
| Alternativas de ~7-8B en BF16 | ~7-8B | variable | bf16/GGUF | variable | GPU/CPU |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una perdida medible (KL 0,0903 frente a BF16); en tareas sensibles a precision (matematicas, codigo) puede degradar la calidad respecto al modelo original.
- La evaluacion de calidad solo cubre ingles y coreano; el comportamiento en castellano no esta verificado.
- Requiere codigo custom con trust_remote_code y versiones concretas de Transformers y flash-linear-attention, lo que complica la reproducibilidad y la integracion en stacks estandar.
- El empaquetado Tensix exige reordenaciones especificas de filas en q_b_proj y kv_a_proj_with_mqa de varias capas; un empaquetado incorrecto produce resultados erroneos sin error evidente.
- No se documentan sesgos, tasas de alucinacion ni limites de contexto del modelo base en esta ficha.
- La licencia MIT permite uso comercial, pero el codigo de modelado original conserva cabecera Apache-2.0; conviene revisar NOTICE y LICENSE-CODE antes de redistribuir.
- El modelo es una variante de nicho para hardware Tenstorrent; en GPU no ofrece ventajas frente al modelo base en bf16.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tensix-BFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tensix-BFP4/blob/main/LICENSE
