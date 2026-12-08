# Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix

## Resumen

Qwen2.5-7B-Instruct-Tenstorrent-Tensix es una distribucion cuantizada del modelo Qwen2.5-7B-Instruct de Alibaba Qwen, publicada por Xylolabs y especificamente empaquetada para su ejecucion sobre las NPU Tensix de Tenstorrent. El modelo base es un transformer decoder-only denso de 7.610 millones de parametros con una ventana de contexto nativa de 32.768 tokens (extensible a 131.072), entrenado para instrucciones y conversacion multirritmo. Esta version no modifica la arquitectura: lo que cambia es el formato numerico de los pesos, que pasa a block floating point (bfloat4_b y bfloat8_b) para encajar en el modelo de memoria y el motor de matrices de los aceleradores Tensix.

La relevancia de esta ficha es doble. Por un lado, permite ejecutar un modelo de 7B en hardware no-GPU con un coste de memoria muy contenido: el paquete BFP4 ocupa 6,262 GB y el BFP8 9,114 GB, frente a los aproximadamente 15 GB que requeriria el modelo en bf16. Por otro, Xylolabs publica la degradacion medida en terminos de divergencia KL respecto a bf16 (0,0470 para BFP4 y 0,00158 para BFP8) sobre 16.104 posiciones de texto en ingles y coreano, lo que permite tomar decisiones informadas sobre el compromiso entre tamano y fidelidad.

El modelo hereda la licencia Apache 2.0 del original y se distribuye en safetensors con metadatos de cuantizacion por capa. No es un modelo nuevo ni un fine-tune: es un artefacto de despliegue orientado a quienes trabajan con tt-metal, ttnn o tt-forge y necesitan un modelo conversacional de referencia que quepa en la DRAM de una tarjeta Tensix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen2.5) |
| Parametros totales | 7.610 millones (7,61B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos; hasta 131.072 con configuracion extendida (heredado del modelo base) |
| Tipos de cuantizacion | Block floating point: bfloat4_b (MLP) + bfloat8_b (atencion) en el paquete BFP4; bfloat8_b (atencion y MLP) en el paquete BFP8; resto de tensores en bf16 |
| Idiomas soportados | Ingles declarado en la model card; el modelo base Qwen2.5 soporta ademas chino, coreano, arabe, japones y otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con indexado JSON de cuantizacion por capa (`quant4.json`, `model.safetensors.index.json`) |

Datos adicionales de interes:

| Parametro | Valor |
|---|---|
| Tamano del repositorio | 28,3 GB (incluye ambos paquetes y utilidades) |
| Tamano empaquetado BFP4 | 6,262 GB |
| Tamano empaquetado BFP8 | 9,114 GB |
| KL medio a BF16 (BFP4) | 0,0470 |
| KL medio a BF16 (BFP8) | 0,00158 |
| Corpus de evaluacion KL | 16.104 posiciones (WikiText-2 test + Wikipedia en coreano) |
| Descargas | 194 |
| Likes | 0 |
| Fecha de creacion | 2026-11-10 |
| Ultima actualizacion | 2026-12-08 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only denso con atencion por grupos (GQA, 28 cabezas de consulta y 4 de clave/valor), activacion SwiGLU en el MLP, normalizacion RMSNorm con pre-norm y embeddings rotatorios (RoPE). El modelo base fue entrenado por el equipo Qwen sobre un corpus multilingue de aproximadamente 18 billones de tokens, seguido de una fase de alineacion con supervision de instrucciones y optimizacion por preferencias (DPO/RLHF). No se dispone en la informacion proporcionada del desglose exacto del dataset ni de los hiperparametros de alineacion.

La innovacion de esta publicacion no esta en el entrenamiento sino en la cuantizacion. Xylolabs aplica un esquema de block floating point compatible con el motor de matrices Tensix: cada bloque de pesos comparte un exponente y los elementos se almacenan con mantisa reducida (4 u 8 bits). El paquete BFP4 combina bfloat4_b en las proyecciones del MLP con bfloat8_b en la atencion, manteniendo el resto de tensores (embeddings, normas, cabezas) en bf16; el paquete BFP8 usa bfloat8_b en atencion y MLP. El repositorio incluye scripts `pack_tensix.py` y `verify_grid.py` que empaquetan las matrices en el layout TILE de ttnn y verifican la ida y vuelta de valores contra el tensor original. La ejecucion sobre Tensix requiere tt-metal v0.81.1, la opcion `--use_hf_rope` en tt-transformers y el plugin `pjrt-plugin-tt` 1.4.0 para el backend de `torch.compile`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat (`apply_chat_template`) y soporte de roles system/user/assistant.
- Razonamiento y resolucion de problemas de complejidad media, incluyendo matematicas y logica paso a paso.
- Generacion y explicacion de codigo en lenguajes populares (Python, JavaScript, Java, C++, entre otros), con capacidad de completar funciones y depurar errores.
- Comprension y generacion multilingue: el modelo base cubre mas de 29 idiomas, aunque la model card de esta distribucion solo declara ingles.
- Soporte de tool calling y function calling estructurado, heredado de Qwen2.5-Instruct, con salida JSON para integracion en pipelines de agentes.
- Capacidad de seguir instrucciones con formato estricto (JSON, tablas, listas) y de mantener coherencia en contextos largos de hasta 32K tokens.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking mode); es un modelo exclusivamente de texto.
- No se declara soporte de decodificacion especulativa ni de atencion lineal en esta distribucion.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal. Un equipo con una tarjeta Tensix puede cargar el paquete BFP4 (6,26 GB) en DRAM y servir un modelo conversacional de 7B sin GPU dedicada, usando tt-metal y tt-transformers.
- Evaluacion de cuantizacion en produccion: el paquete BFP8 ofrece una divergencia KL de 0,00158, practicamente indistinguible de bf16, lo que lo hace adecuado para validar pipelines de inferencia antes de bajar a BFP4.
- Asistente de codigo en entornos con restricciones de memoria: con 7,6B parametros y contexto de 32K, el modelo puede completar funciones, explicar fragmentos y generar tests dentro de un IDE o un bot de revision de codigo.
- Atencion al cliente automatizada: la ventana de 32K tokens permite gestionar conversaciones multi-turno con historial largo y documentacion de soporte adjunta, manteniendo el contexto sin truncamientos agresivos.
- Procesamiento por lotes de textos en ingles: clasificacion, resumen y extraccion de entidades sobre grandes volumenes de documentos, aprovechando el throughput de las NPU Tensix y el reducido espacio de memoria del paquete BFP4.
- Generacion aumentada por recuperacion (RAG): el modelo puede recibir varios pasajes recuperados en el prompt y sintetizar respuestas citando el contexto, gracias a la ventana de 32K y a la capacidad de seguir instrucciones de formato.
- Experimentacion academica con block floating point: el repositorio incluye scripts de empaquetado y verificacion que permiten reproducir la cuantizacion y medir el impacto de bfloat4_b frente a bfloat8_b en tareas concretas.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad. El unico dato de rendimiento proporcionado es la divergencia KL respecto a bf16 sobre 16.104 posiciones de texto en ingles y coreano:

| Formato | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| BFP4 (MLP bfloat4_b, atencion bfloat8_b) | 6,262 | 0,0470 |
| BFP8 (atencion y MLP bfloat8_b) | 9,114 | 0,00158 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Para consultar la comparacion completa con otros formatos, la model card remite a `BENCHMARKS.md` en el repositorio, cuyo contenido no se ha proporcionado.

## Requisitos de hardware

- VRAM/DRAM estimada para inferencia: 6,26 GB para el paquete BFP4 y 9,11 GB para el BFP8, mas el espacio de activaciones y cache KV, que depende de la longitud de contexto.
- Hardware objetivo: NPU Tenstorrent Tensix con soporte de tt-metal v0.81.1; no esta pensado para GPU convencional, aunque los pesos pueden cargarse en PyTorch con `device_map="auto"` en bf16 (aproximadamente 15 GB de VRAM).
- GPU consumer: en su formato original bf16 el modelo cabe en una RTX 4090 (24 GB) o RTX 3090 (24 GB); en cuantizaciones GGUF de 4 bits cabria en GPUs de 8-12 GB, aunque esta distribucion no incluye esos formatos.
- Opciones de despliegue: tt-transformers con tt-metal, `torch.compile` con backend `tt` via `pjrt-plugin-tt`, y carga directa en PyTorch/Transformers para inspeccion o evaluacion. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen de la tarjeta Tensix concreta y del formato elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-Tenstorrent-Tensix (BFP4/BFP8) | 7,61B | 32K (131K extendido) | Apache 2.0 | Hugging Face, pesos safetensors para Tensix | Cuantizacion block floating point; KL 0,0470 (BFP4) y 0,00158 (BFP8) |
| Qwen/Qwen2.5-7B-Instruct (original) | 7,61B | 32K (131K extendido) | Apache 2.0 | Hugging Face, safetensors bf16 | Referencia de fidelidad; requiere ~15 GB en bf16 |
| Meta Llama-3.1-8B-Instruct | 8,03B | 128K | Llama 3.1 Community License | Hugging Face, safetensors | Contexto mayor; licencia con restricciones de uso comercial a gran escala |
| Mistral-7B-Instruct-v0.3 | 7,25B | 32K | Apache 2.0 | Hugging Face, safetensors | Alternativa densa de tamano similar con licencia permisiva |

La comparacion de rendimiento en benchmarks no esta disponible en la informacion proporcionada; los datos de la tabla se limitan a parametros, contexto y licencia.

## Limitaciones y advertencias

- La model card declara unicamente ingles como idioma soportado, aunque el modelo base es multilingue; el rendimiento en otros idiomas no esta validado en esta distribucion.
- El paquete BFP4 introduce una divergencia KL de 0,0470 respecto a bf16, considerablemente mayor que la del BFP8 (0,00158); en tareas sensibles a la precision (matematicas, codigo, extraccion estructurada) conviene validar el impacto antes de usarlo en produccion.
- Riesgo de alucinacion inherente a los modelos de 7B: puede inventar hechos, citas o APIs; se recomienda verificacion externa y RAG en dominios factuales.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen2.5; el repositorio incluye un archivo NOTICE con los cambios realizados por Xylolabs que debe conservarse.
- Los pesos estan empaquetados para el layout TILE de ttnn; no son directamente compatibles con llama.cpp, Ollama ni vLLM sin conversion adicional.
- La fecha de creacion (2026-11-10) y el reducido numero de descargas (194) indican un artefacto reciente y poco validado por la comunidad; no hay reportes independientes de calidad.
- No se documentan sesgos especificos de esta cuantizacion; los sesgos del modelo base Qwen2.5 no han sido auditados en esta distribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper Qwen2 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix/blob/main/LICENSE
