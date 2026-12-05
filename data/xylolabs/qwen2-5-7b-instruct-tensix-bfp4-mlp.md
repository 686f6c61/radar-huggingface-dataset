# Xylolabs/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP

## Resumen

Qwen2.5-7B-Instruct-Tensix-BFP4-MLP es una cuantizacion del modelo Qwen2.5-7B-Instruct de Alibaba Qwen, adaptada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (NPUs). El modelo base es un transformer decoder-only de 7.615.616.512 parametros (7,6 mil millones) entrenado por el equipo Qwen, con soporte nativo de instrucciones, tool calling y plantillas de chat. Esta version concreta aplica block floating point (BFP) de 4 y 8 bits sobre las capas MLP y de atencion, reduciendo el peso en disco de 15,23 GB (BF16) a 6,262 GB en la variante bfp4.

La relevancia de esta ficha no reside en el modelo base, ampliamente conocido, sino en el pipeline de cuantizacion orientado a hardware no-GPU. Xylolabs publica pesos en formato bfloat4_b y bfloat8_b compatibles con tt-metal y tt-forge, junto con scripts de empaquetado (`pack_tensix.py`) y verificacion (`verify_grid.py`). Esto permite desplegar un LLM de 7B en hardware Tenstorrent con una degradacion medida de 0,0470 de KL medio respecto a BF16 en la variante bfp4, y de 0,00158 en bfp8.

El modelo conserva la licencia Apache 2.0 del original y esta pensado para inferencia de texto en ingles sobre NPUs Tensix, no para entrenamiento ni fine-tuning. Su interes practico es la eficiencia energetica y la reduccion de VRAM efectiva frente a alternativas en GPU, a costa de un ecosistema de herramientas mas joven y menos maduro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantizado en block floating point |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | bfloat4_b (MLP), bfloat8_b (atencion y MLP segun carpeta), bf16 residual; tambien disponible Q4_K_M via llama.cpp como referencia |
| Idiomas soportados | en (segun model card); el modelo base soporta mas idiomas, no confirmado aqui |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con index.json), mas scripts Python de empaquetado Tensix |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct es un transformer decoder-only denso de 7,6 mil millones de parametros, entrenado por el equipo Qwen con un corpus multilingue y posteriormente alineado mediante instrucciones (SFT y preferencias). Esta version no reentrena el modelo: aplica cuantizacion post-entrenamiento de tipo block floating point sobre pesos ya entrenados. La innovacion tecnica es el formato BFP, que agrupa bloques de valores con un exponente compartido y mantiene mantisas de 4 u 8 bits, lo que encaja con la aritmetica matricial de los tensores Tensix.

La cuantizacion se distribuye en dos carpetas: `bfp4/` aplica bfloat4_b a las capas MLP y bfloat8_b a la atencion, dejando el resto en bf16 (6,262 GB empaquetados); `bfp8/` aplica bfloat8_b a atencion y MLP (9,114 GB). La evaluacion reportada usa KL divergence sobre 16.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano): 0,0470 para bfp4 y 0,00158 para bfp8, frente a 0,0369 de Q4_K_M de llama.cpp. No se documentan datos de entrenamiento adicionales, RLHF ni DPO especificos de esta version.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (`apply_chat_template`) y rol de sistema/usuario/asistente.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen2.5-7B-Instruct.
- Generacion de codigo y matematicas (capacidad del modelo base, no re-evaluada en esta cuantizacion).
- Tool calling y function calling: soportado por el modelo base; no se documenta una evaluacion especifica tras la cuantizacion.
- Capacidades de agente y razonamiento multi-paso: heredadas del base, sin garantias adicionales.
- Multilingue: la model card declara solo `en`; el modelo base soporta varios idiomas, pero esta ficha no confirma su preservacion.
- Ejecucion sobre NPU Tensix mediante ttnn, tt-metal y tt-forge, ademas de inferencia estandar en transformers con `device_map="auto"`.
- No se documentan capacidades de vision, audio ni modo thinking explicito en esta version.

## Casos de uso

- Inferencia de chat en hardware Tenstorrent: desplegar un asistente conversacional de 7B sobre NPUs Tensix usando la carpeta `bfp4/` y tt-metal v0.81.1, con un peso de 6,262 GB que encaja en memoria DRAM de aceleradores de gama media.
- Sustitucion de GPU en entornos con restricciones energeticas: usar bfp8 (9,114 GB, KL 0,00158) cuando la fidelidad respecto a BF16 es critica y el presupuesto de memoria lo permite.
- Prototipado de pipelines de cuantizacion: emplear `pack_tensix.py` y `verify_grid.py` para validar el empaquetado de matrices y comparar fidelidad antes de integrar en produccion.
- Generacion de codigo asistida en flujos de CI/CD: el modelo base soporta tool calling, por lo que puede integrarse en pipelines que invocan funciones externas, aunque la evaluacion tras cuantizacion no esta publicada.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto heredado del base, adecuado para respuestas en ingles con latencia controlada en NPU.
- Investigacion en eficiencia de LLM: comparar KL de bfp4 frente a Q4_K_M (0,0470 vs 0,0369) para estudiar el compromiso entre tamano y fidelidad en formatos BFP.
- Despliegue en edge o servidores con aceleradores Tenstorrent: usar tt-forge y torch.compile con backend `tt` para compilar el grafo y ejecutar inferencia sin GPU NVIDIA.

## Benchmarks y rendimiento

| Metrica | bfp4 | bfp8 | BF16 (base) | Q4_K_M (llama.cpp) |
|---|---|---|---|---|
| Tamano empaquetado (GB) | 6,262 | 9,114 | 15,23 | 4,683 |
| KL medio a BF16 | 0,0470 | 0,00158 | 0 | 0,0369 |

La KL se mide sobre 16.104 posiciones de WikiText-2 test y Wikipedia en coreano. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria efectiva: 6,262 GB para bfp4 y 9,114 GB para bfp8 en disco empaquetado; en ejecucion sobre Tensix la memoria DRAM del acelerador debe acomodar los tensores empaquetados mas activaciones.
- GPU recomendadas: no se especifican; el modelo esta orientado a NPUs Tenstorrent Tensix. Para inferencia en GPU se puede usar la variante BF16 (15,23 GB) o Q4_K_M (4,683 GB) con llama.cpp.
- Cabe en GPU consumer: la variante bfp4 (6,262 GB) es compatible en teoria con GPUs de 8 GB o mas si se convierte a un formato estandar; no se documenta conversion directa.
- Opciones de despliegue: transformers con `device_map="auto"`, ttnn/tt-metal v0.81.1, tt-forge con `torch.compile(backend="tt")`, y llama.cpp para la variante Q4_K_M de referencia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/hardware |
|---|---|---|---|---|
| Qwen2.5-7B-Instruct-Tensix-BFP4-MLP (este) | 7,6B | no disponible | Apache 2.0 | safetensors BFP para Tensix |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,6B | no disponible | Apache 2.0 | safetensors BF16 |
| Qwen2.5-7B-Instruct Q4_K_M (llama.cpp) | 7,6B | no disponible | Apache 2.0 | GGUF, CPU/GPU |
| Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP8 | 7,6B | no disponible | Apache 2.0 | safetensors BFP8 para Tensix |

La comparativa se limita al mismo modelo base en distintos formatos; no se dispone de datos de rendimiento frente a otros modelos de 7B en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion: KL 0,0470 en bfp4, superior al 0,0369 de Q4_K_M, lo que sugiere mayor perdida de fidelidad que una cuantizacion GGUF de referencia.
- La model card declara solo ingles; no se confirma el soporte multilingue del base tras la cuantizacion.
- No se publican benchmarks de tareas (MMLU, HumanEval, GSM8K), por lo que el impacto real en calidad no esta cuantificado mas alla de la KL.
- El ecosistema Tensix (tt-metal v0.81.1, tt-forge, pjrt-plugin-tt) es joven y requiere versiones especificas; la reproducibilidad puede verse afectada.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- Sesgos conocidos del modelo base Qwen2.5, no reevaluados en esta version.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias; revisar `NOTICE` para cambios respecto al original.
- No apta para entrenamiento ni fine-tuning en este formato; solo inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Paper de referencia (arxiv:2407.10671): https://arxiv.org/abs/2407.10671
- Blog Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Licencia: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix/blob/main/LICENSE
