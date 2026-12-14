# prithivMLmods/Qwen4-35B-A3B-abliterated-NVFP4

## Resumen

Qwen4-35B-A3B-abliterated-NVFP4 es una variante cuantizada en NVFP4 del modelo Huihui-Qwen4-35B-A3B-abliterated, que a su vez es un derivado "abliterated" (con las direcciones de rechazo ortogonalizadas) del Qwen4-35B-A3B de Alibaba. El trabajo de abliteration lo realizo el usuario `huihui-ai` sin emplear TransformerLens, ortogonalizando las direcciones de rechazo en las capas 3 a 31 (indexadas desde 0) y preservando la arquitectura multimodal image-text-to-text de tipo Mixture-of-Experts del modelo original. La cuantizacion la firma `prithivMLmods` usando NVIDIA Model-Optimizer (modelopt v0.49.0).

El modelo conserva la arquitectura MoE del original: 35B parametros nucleares con 3B activos por token, 20B de embeddings n-gram, una capa MTP (multi-token prediction) de 2B y una ventana de contexto nativa de 1M tokens. La cuantizacion NVFP4 reduce el peso en disco de aproximadamente 113,7 GB (BF16) a 46,9 GB, un 58,8% menos, manteniendo la arquitectura y capacidades del modelo base.

Es relevante porque permite desplegar un modelo multimodal MoE de gran contexto en hardware NVIDIA Blackwell (SM120, GB202, B200, B300, RTX Pro 6000) con requisitos de VRAM mucho menores que la version BF16, y porque la variante abliterated elimina parte de los rechazos del modelo original, algo que interesa a quienes investigan comportamiento de modelos sin censura. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, con atencion dispersa Qwen (QSA) y capa MTP |
| Parametros totales | 35B nucleares + 20B embeddings n-gram + 2B capa MTP (recuento sin verificar) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.000.000 tokens (nativa) |
| Tipos de cuantizacion | NVFP4 (grupo de 16) en expertos MoE; FP8 en embeddings n-gram; KV cache sin cuantizar; BF16 original disponible en el modelo base |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y GGUF NVFP4 (~46 GB) para llama.cpp |

## Arquitectura y entrenamiento

El modelo es un transformer MoE multimodal con vision encoder y pipeline image-text-to-text. Los detalles estructurales que aporta la model card son: 40 capas de transformer (0 a 39), 35B parametros nucleares con 3B activos por token, 20B de embeddings n-gram en la capa 1 y una capa MTP de 2B para decodificacion especulativa. Incorpora atencion dispersa Qwen (QSA) y soporte de multi-token prediction (MTP), lo que permite generar varios tokens por paso de decodificacion. La ventana de contexto nativa es de 1M tokens.

Sobre el entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF/DPO) la informacion proporcionada no incluye datos. Lo que si se documenta es el proceso de abliteration: `huihui-ai` ortogonalizo las direcciones de rechazo en las capas 3 a 31 sin usar TransformerLens, lo que reduce la tendencia del modelo a negarse a responder. La cuantizacion posterior aplica precision mixta: NVFP4 con grupo de 16 en los expertos MoE (`mlp.experts`) de las 40 capas y FP8 en el embedding n-gram de la capa 1, dejando el KV cache sin cuantizar. El productor es modelopt v0.49.0 con algoritmo MIXED_PRECISION.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Comprension de imagenes (image-text-to-text) mediante vision encoder: descripcion, VQA y razonamiento sobre imagenes.
- Razonamiento multi-paso y modo de decodificacion especulativa via MTP.
- Generacion de codigo y matematicas (capacidades heredadas del modelo base Qwen4, aunque la model card no las detalla explicitamente).
- Comportamiento "abliterated": menor tasa de rechazos ante peticiones que el modelo original rechazaria.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Capacidades de agente: no documentadas explicitamente en la informacion disponible.
- Multilingue: la model card solo declara ingles.
- Despliegue en `llama-server` (llama.cpp) y entornos compatibles con GGUF NVFP4.

## Casos de uso

- Inferencia local en estaciones Blackwell: desplegar el modelo en una RTX Pro 6000 o GB202 con NVFP4, aprovechando el formato FP4 nativo de SM120 para reducir VRAM frente a BF16 (46,9 GB frente a 113,7 GB).
- Analisis de documentos e imagenes de gran extension: con 1M tokens de contexto, procesar contratos, informes o libros completos junto con sus figuras en una sola pasada.
- Investigacion sobre alineacion y censura: la variante abliterated permite estudiar como cambia el comportamiento del modelo al eliminar direcciones de rechazo, comparandolo con el Qwen4 original.
- Asistentes conversacionales de dominio abierto: el modelo mantiene conversaciones multi-turno largas sin perder el hilo gracias al contexto extendido y a la capa MTP para generacion rapida.
- Procesamiento batch en servidores B200/B300: usar NVFP4 para maximizar throughput por GPU en pipelines de generacion de texto e imagen-texto.
- Prototipado con llama.cpp: la conversion GGUF NVFP4 (~46 GB) permite probar el modelo en `llama-server` sin depender de transformers ni de CUDA especifico de Model-Optimizer.
- Extraccion de informacion de capturas y formularios: el pipeline image-text-to-text sirve para digitalizar y resumir documentos escaneados en flujos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint NVFP4 ocupa 46,9 GB en disco; se necesita al menos esa cantidad de VRAM mas overhead de activaciones y KV cache (no cuantizado). Para contexto largo el KV cache crecera proporcionalmente.
- GPU recomendadas: NVIDIA Blackwell con soporte FP4 nativo, es decir, SM120/GB202 (RTX Pro 6000), B200 y B300. El formato NVFP4 esta pensado para estas arquitecturas.
- GPU consumer: no se garantiza compatibilidad con GPUs consumer anteriores a Blackwell; el tag `nvidia-blackwell` y `sm120` sugieren que se requiere esa generacion. No cabe en GPUs de 24 GB.
- Opciones de despliegue: transformers (safetensors), llama.cpp / `llama-server` (GGUF NVFP4), text-generation-inference (segun tags). vLLM y Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles. La capa MTP y la decodificacion especulativa deberian mejorar el throughput, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-NVFP4 (este) | 35B (3B activos) | 1M | NVFP4 + FP8 | Apache 2.0 | Hugging Face |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B (3B activos) | 1M | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | 1M | BF16 | Apache 2.0 | Hugging Face |

La diferencia principal frente a los dos anteriores es el formato: este checkpoint pesa 46,9 GB frente a 113,7 GB del BF16, a costa de requerir hardware Blackwell para aprovechar NVFP4. El modelo base Qwen4-35B-A3B no esta abliterated, por lo que mantiene los rechazos del original. No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration reduce los rechazos del modelo, lo que aumenta el riesgo de generar contenido danino o inapropiado; no es apto para despliegues publicos sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos generativos; la cuantizacion NVFP4 puede introducir degradacion adicional respecto al BF16, aunque no hay mediciones publicadas.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta verificado.
- El KV cache no esta cuantizado, por lo que contextos cercanos a 1M tokens disparan el consumo de VRAM.
- Requiere hardware NVIDIA Blackwell para el formato NVFP4; en GPUs anteriores puede no funcionar o degradarse.
- El recuento de parametros esta sin verificar segun la metadata de Hugging Face; no debe usarse para inferir tamano de pesos o VRAM.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated en produccion.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta; es un artefacto muy reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-abliterated-NVFP4
- Modelo abliterated base: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Framework de cuantizacion NVIDIA Model-Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Conversion GGUF: https://huggingface.co/prithivMLmods/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Descarga directa del GGUF NVFP4: https://huggingface.co/prithivMLmods/Huihui-Qwen4-35B-A3B-abliterated-GGUF/blob/main/NVFP4-46GB/Huihui-Qwen4-35B-A3B-abliterated.NVFP4.gguf
