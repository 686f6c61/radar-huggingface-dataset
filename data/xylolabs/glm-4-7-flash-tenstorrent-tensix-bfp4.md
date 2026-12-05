# Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix-BFP4

## Resumen

GLM-4.7-Flash-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo zai-org/GLM-4.7-Flash realizada por Xylolabs para su ejecucion en aceleradores NPU de Tenstorrent con arquitectura Tensix. No se trata de un modelo nuevo, sino de una distribucion de pesos optimizada: el modelo original de Zhipu AI (zai-org) se ha reempaquetado en formato block floating point de 4 bits (bfloat4_b) para las proyecciones MLA, densas, enrutadas y compartidas del MLP, manteniendo el resto en bf16/float32. El resultado ocupa 17,764 GB empaquetado frente a los 59,89 GB del BF16 original.

El modelo base es un transformer de tipo MoE ligero (arquitectura glm4_moe_lite) con 31.221.488.576 parametros totales, especializado en generacion de texto, razonamiento agentico y codigo. Esta version cuantizada mantiene una divergencia KL media de 0,093059 frente al BF16 original, medida sobre 16.288 posiciones de texto en ingles y coreano. La relevancia actual radica en que permite desplegar un modelo de 31B parametros en hardware NPU de Tenstorrent con un footprint de memoria reducido, algo critico para entornos de inferencia con restricciones de VRAM o para plataformas de aceleracion no-GPU.

La licencia es MIT, heredada del modelo original, lo que facilita su uso comercial. El repo incluye scripts de empaquetado y verificacion (pack_tensix.py, verify_grid.py) bajo Apache-2.0, y requiere Transformers 5.22.2 o superior para el quickstart de decodificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE ligero (glm4_moe_lite) |
| Parametros totales | 31.221.488.576 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en MLA, dense, routed y shared MLP; resto bf16/float32 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (empaquetado para tt-metal/ttnn) |

## Arquitectura y entrenamiento

El modelo base GLM-4.7-Flash emplea una arquitectura transformer con mezcla de expertos (MoE) de tipo ligero, identificada en los tags como glm4_moe_lite. La cuantizacion de Xylolabs aplica block floating point de 4 bits (bfloat4_b) a las proyecciones de atencion multi-cabeza latente (MLA), a las capas densas y a las proyecciones enrutadas y compartidas del MLP, mientras que el resto de tensores se conservan en bf16 o float32. El proceso de empaquetado requiere reordenar q_b_proj y kv_a_proj_with_mqa en cada una de las 47 capas del decodificador: para cada cabeza de q_b_proj se conservan las primeras 192 filas y se reordenan las ultimas 64 en filas pares seguidas de impares; para kv_a_proj_with_mqa se conservan las primeras 512 filas y se aplica la misma permutacion par/impar a las ultimas 64.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original dentro de la informacion proporcionada. La model card cita el paper GLM-4.5: Agentic, Reasoning, and Coding (ARC) Foundation Models (arXiv:2508.06471), que documenta la familia GLM-4.5, pero no se detallan los hiperparametros de entrenamiento de esta variante Flash. La innovacion tecnica destacable es el formato bfloat4_b para Tensix, que permite almacenar pesos en 4 bits con un exponente compartido por bloque, logrando una compresion de aproximadamente 3,4x respecto a BF16 con una perdida de calidad medida (KL 0,093).

## Capacidades

- Generacion de texto en ingles y chino, con soporte de plantilla de chat (chat template).
- Razonamiento agentico y multi-step reasoning, segun la orientacion del modelo base GLM-4.5/4.7 (ARC: Agentic, Reasoning, Coding).
- Generacion de codigo y matematicas, capacidades heredadas del modelo base.
- Soporte de tool calling / function calling, implícito en la orientacion agentica del modelo base.
- Capacidades multilingues limitadas a en y zh segun la model card.
- Ejecucion en hardware Tenstorrent Tensix mediante ttnn (bfloat4_b, bfloat8_b) y empaquetado con tt-metal/tt-forge.
- No se documentan capacidades de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Inferencia en NPU Tenstorrent: el modelo esta empaquetado especificamente para Tensix, por lo que se usa en despliegues con aceleradores Tenstorrent donde no hay GPU disponible, aprovechando el formato bfloat4_b para reducir el footprint de DRAM.
- Generacion de codigo en pipelines internos: con 31B parametros y capacidades de codigo del modelo base, se puede integrar en herramientas de autocompletado o revision de codigo en entornos con hardware Tenstorrent.
- Razonamiento agentico multi-paso: el modelo base esta orientado a tareas ARC (Agentic, Reasoning, Coding), por lo que sirve para orquestar agentes que requieren planificacion y uso de herramientas.
- Atencion al cliente bilingue en y zh: el soporte de ingles y chino permite desplegar asistentes conversacionales en esos dos idiomas con la plantilla de chat incluida.
- Prototipado en investigacion de cuantizacion: el repo incluye scripts de verificacion (verify_grid.py) y empaquetado (pack_tensix.py) que permiten validar el round-trip de pesos BFP4, util para estudiar el impacto de la cuantizacion de 4 bits en modelos MoE.
- Despliegue con Transformers: el quickstart con AutoModelForCausalLM y dtype bfloat16 permite ejecutar el modelo en entornos estandar para pruebas de calidad antes de pasar a Tensix.
- Evaluacion comparativa de formatos: la tabla de la model card compara BFP4 (KL 0,093) con Q4_K_M de llama.cpp (KL 0,0758), lo que permite usar el modelo para estudios de trade-off entre compresion y fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente proporciona metricas de divergencia KL respecto al BF16 original:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4 (Tensix) | 17,764 | 0,093059 |
| BF16 (original) | 59,89 | 0 |
| Q4_K_M (llama.cpp) | 18,123 | 0,075853 |

La KL se midio sobre 16.288 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat.

## Requisitos de hardware

- VRAM/DRAM estimada: 17,764 GB empaquetado en bfp4; el BF16 original requiere 59,89 GB.
- Hardware objetivo: NPU Tenstorrent con arquitectura Tensix (tt-metal, ttnn, tt-forge).
- No se documenta compatibilidad con GPU consumer (RTX 4090, etc.) en la informacion disponible; el quickstart de Transformers usa device_map="auto" y dtype bfloat16, lo que requeriria memoria suficiente para los pesos en bf16.
- Opciones de despliegue: ttnn (bfloat4_b, bfloat8_b) en Tensix; Transformers 5.22.2+ para el quickstart de decodificacion; scripts pack_tensix.py y verify_grid.py para empaquetado y verificacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GLM-4.7-Flash-Tenstorrent-Tensix-BFP4 | 31,22B | no disponible | MIT | safetensors BFP4 | Cuantizado para Tensix, KL 0,093 |
| GLM-4.7-Flash (BF16 original) | 31,22B | no disponible | MIT | safetensors BF16 | Referencia sin cuantizar, 59,89 GB |
| GLM-4.7-Flash Q4_K_M (llama.cpp) | 31,22B | no disponible | MIT | GGUF Q4_K_M | 18,123 GB, KL 0,0758 |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL de 0,093059 frente a BF16, superior a la de Q4_K_M (0,075853); puede degradar la calidad en tareas sensibles.
- Idiomas limitados a ingles y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- No se dispone de datos sobre longitud de contexto, parametros activos ni benchmarks de tareas, lo que dificulta evaluar su idoneidad para contextos largos.
- El modelo esta empaquetado especificamente para Tensix; su uso en GPU estandar requiere verificar la compatibilidad del formato bfloat4_b con el stack de inferencia.
- El proceso de empaquetado exige reordenar q_b_proj y kv_a_proj_with_mqa en las 47 capas; una implementacion incorrecta del orden de los pares rotatorios puede producir resultados erroneos.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- La licencia MIT permite uso comercial, pero el NOTICE identifica la revision fuente y los cambios; se debe conservar la atribucion.
- Solo 200 descargas y 0 likes en el momento de la consulta, lo que indica validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Paper citado: arXiv:2508.06471 (GLM-4.5: Agentic, Reasoning, and Coding (ARC) Foundation Models)
- Revision del modelo base referenciada: https://huggingface.co/zai-org/GLM-4.7-Flash/tree/7dd20894a642a0aa287e9827cb1a1f7f91386b67
