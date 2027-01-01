# QUASAR-QAT/Qwen4-35B-A3B-QUASAR-MLX-4bit

## Resumen

Qwen4-35B-A3B-QUASAR-MLX-4bit es un checkpoint cuantizado en 4 bits para Apple Silicon (formato MLX) del modelo multimodal Qwen/Qwen4-35B-A3B, producido por QUASAR-QAT mediante entrenamiento consciente de cuantizacion (QAT, quantization-aware training) con el metodo QUASAR. El modelo base es un Mixture-of-Experts (MoE) de 35B parametros totales con aproximadamente 3B activos por token, orientado a tareas de razonamiento, agentes, codigo, vision y contexto largo. Esta version mantiene las capacidades multimodales (image-text-to-text) y anade soporte para decodificacion especulativa mediante una cabeza MTP (multi-token prediction) actualizada "Dec-7" y una tabla de embeddings n-gram PLE.

Su relevancia practica radica en que consigue un checkpoint de 34,07 GB (31,73 GiB) con precision mixta (expertos enrutados en 4 bits G64, atencion/shared expert/embeddings/lm_head en 8 bits, vision en BF16) que, segun la model card, supera en perplejidad y en error de cola (p99.9 KLD) a otras builds publicas MLX 4-bit del mismo modelo base, incluyendo la referencia BF16 en perplejidad de Wiki-2048 y Chat. Con la descarga opcional de la tabla n-gram a SSD, la RAM residente baja a 22,55 GB, lo que permite ejecutarlo en Macs de 32 GB o superiores y, con ese modo, en equipos de 24-36 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE, qwen4_moe) con vision encoder; 40 capas, 256 expertos enrutados; cabeza MTP para decodificacion especulativa |
| Parametros totales | 35B (según nomenclatura del modelo base; recuento de parametros del repo sin verificar, no disponible) |
| Parametros activos | A3B (aproximadamente 3B activos por token, segun nomenclatura) |
| Longitud de contexto | no disponible (el modelo se etiqueta como long-context, sin cifra explicita en la informacion) |
| Tipos de cuantizacion | 4-bit affine G64 en expertos enrutados y tabla n-gram; 8-bit affine G64 en atencion, shared experts, embeddings, lm_head y MTP; BF16 en vision encoder |
| Idiomas soportados | Ingles y multilingue (segun tags: en, multilingual) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX affine, group_size=64) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas de Mixture-of-Experts: 40 capas y 256 expertos enrutados por capa, con aproximadamente 3B parametros activos por token sobre un total de 35B. Incluye un encoder de vision de 27 bloques para tareas image-text-to-text, una cabeza de prediccion multi-token (MTP) para decodificacion especulativa y una tabla de embeddings n-gram PLE (probablemente "positional/long-context embedding" segun la nomenclatura del autor) para contexto largo. El checkpoint aqui descrito es una cuantizacion QAT realizada con el metodo QUASAR (paper arXiv:2608.13966) y exportada en formato MLX affine con `group_size=64`.

El entrenamiento QAT ajusta los pesos para que la cuantizacion a 4 bits no degrade las representaciones: los expertos enrutados (18,12 GB) se almacenan en 4 bits, mientras que atencion, shared experts, embeddings y lm_head (3,02 GB) se mantienen en 8 bits, la vision en BF16 (0,89 GB) y la cabeza MTP en 8/4 bits (0,51 GB). La tabla n-gram PLE ocupa 11,52 GB en 4 bits G64 y puede descargarse a SSD (SSD n-gram offload), reduciendo la RAM residente a 22,55 GB. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" (etiquetas think) para tareas de varios pasos.
- Capacidad multimodal image-text-to-text: entrada de imagenes junto con texto mediante el vision encoder de 27 bloques.
- Generacion de codigo y matematicas (segun tags y pipeline del modelo base; sin benchmarks publicados en la informacion).
- Soporte de tool calling / function calling y flujos agenticos (tag `agentic`).
- Razonamiento multi-paso y planificacion para agentes.
- Contexto largo (tag `long-context`), con soporte de tabla n-gram PLE para extender el contexto sin cargar toda la tabla en RAM.
- Multilingue (ingles y otros idiomas, segun tags `en`, `multilingual`).
- Decodificacion especulativa mediante cabeza MTP (multi-token prediction), que acelera la generacion en Apple Silicon.
- Compatibilidad con `mlx-vlm`, `mlx-lm`, oMLX y LM Studio en Apple Silicon (Metal).

## Casos de uso

- Asistente multimodal en local para Macs de 32 GB o superiores: analisis de capturas, diagramas o documentos escaneados combinados con preguntas en texto, aprovechando el vision encoder BF16 y el contexto largo.
- Agente de codigo en estacion de trabajo Apple Silicon: integracion via `mlx-vlm` o LM Studio para generar, revisar y refactorizar codigo con tool calling, usando la cabeza MTP para reducir latencia en generaciones largas.
- Razonamiento multi-paso con modo thinking: resolucion de problemas tecnicos o matematicos donde el modelo emite etiquetas think antes de la respuesta final, util en entornos sin conexion.
- Procesamiento de documentos largos (long-context): resumen y extraccion de informacion de contratos, informes o articulos extensos gracias al soporte de contexto largo y la tabla n-gram PLE.
- Atencion al cliente automatizada en local: conversaciones multi-turno con contexto largo y capacidad multilingue, sin enviar datos a la nube.
- Desarrollo de prototipos de agentes con function calling: pruebas de pipelines agenticos en Mac antes de desplegar en infraestructura GPU, gracias a la compatibilidad con mlx-lm/mlx-vlm y a la licencia Apache-2.0.
- Evaluacion comparativa de cuantizaciones: uso del checkpoint como referencia QAT 4-bit para medir KLD y perplejidad frente a otras builds MLX del mismo modelo base.

## Benchmarks y rendimiento

La model card publica evaluaciones de fidelidad frente al modelo base BF16 (Qwen/Qwen4-35B-A3B) con forward passes de vocabulario completo sobre WikiText-2 (48 x 2.048 = 98.304 tokens) y Chat multi-turno (32 x 2.048 = 65.536 tokens). No hay benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Modelo | Tamano | Chat p99.9 Tail KLD (menor mejor) | Wiki-2048 PPL | Chat PPL |
|---|---:|---:|---:|---:|
| QUASAR-MLX-4bit (este modelo) | 34,07 GB | 4,72 | 6,90 | 3,44 |
| mlx-community oQ4e-mtp (G32 n-gram) | 35,22 GB | 6,35 | 7,20 | 3,90 |
| Unsloth MLX-4bit (5-bit down_proj) | 35,44 GB | 6,47 | 7,20 | 3,88 |
| lmstudio-community MLX-4bit | 32,14 GB | 11,51 | 8,72 | 4,37 |
| BF16 original (referencia) | 67,40 GB | 0,00 | 7,19 | 3,86 |

Frente a lmstudio-community MLX-4bit, la model card reporta Wiki-2048 mean KLD de 0,0604 frente a 0,3329 (-81,9%), Chat mean KLD de 0,1106 frente a 0,3645 (-69,6%) y Top-1 agreement en Wiki-2048 de 89,85% frente a 76,45% (+13,4 pp). Frente a Unsloth MLX-4bit y mlx-community oQ4e-mtp, el error de cola p99.9 se reduce un 27,1% y un 25,7% respectivamente, con 1,15-1,37 GB menos de tamano.

## Requisitos de hardware

- RAM unificada: 34,07 GB (31,73 GiB) con todos los componentes en memoria; 22,55 GB (21,00 GiB) con SSD n-gram offload activado.
- Macs recomendados: 48 GB o superiores para ejecucion 100% en memoria unificada; 32 GB o superiores en modo normal; 24-36 GB con SSD n-gram offload (oMLX o Unsloth Desktop).
- No esta disenado para GPUs NVIDIA/AMD: el formato es MLX affine para Apple Silicon (Metal), por lo que no cabe en GPU consumer tipo RTX 4090 ni se ejecuta con vLLM/TGI estandar.
- Opciones de despliegue: oMLX (recomendado para Macs de 24-36 GB), LM Studio (Apple Silicon MLX), `mlx-vlm` / Python (con `--trust-remote-code`), y `mlx-lm`.
- Latencia y throughput: no disponible en la informacion proporcionada; la decodificacion especulativa via MTP y el SSD n-gram offload estan orientados a mejorar la velocidad y reducir la presion de memoria, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tamano | Rendimiento relativo (PPL Wiki/Chat) |
|---|---|---|---|---|---|
| QUASAR-QAT Qwen4-35B-A3B-QUASAR-MLX-4bit | 35B totales / ~3B activos | no disponible (long-context) | Apache-2.0 | 34,07 GB | 6,90 / 3,44 |
| mlx-community Qwen4-35B-A3B-oQ4e-mtp | 35B / ~3B activos | no disponible | Apache-2.0 (base) | 35,22 GB | 7,20 / 3,90 |
| unsloth Qwen4-35B-A3B-MLX-4bit | 35B / ~3B activos | no disponible | Apache-2.0 (base) | 35,44 GB | 7,20 / 3,88 |
| lmstudio-community Qwen4-35B-A3B-MLX-4bit | 35B / ~3B activos | no disponible | Apache-2.0 (base) | 32,14 GB | 8,72 / 4,37 |

Las cuatro builds derivan del mismo modelo base Qwen/Qwen4-35B-A3B y comparten arquitectura y licencia; la diferencia esta en el esquema de cuantizacion (QAT 4-bit G64 con 8-bit en atencion y MTP frente a 4-bit mixto con 5-bit down_proj en Unsloth o G32 en mlx-community). El modelo QUASAR es el de menor tamano entre los de mejor fidelidad y el de menor PPL en ambas metricas.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce degradacion respecto al BF16 original (p99.9 KLD de 4,72 frente a 0,00), aunque la model card reporta que la perplejidad de Wiki-2048 y Chat es incluso inferior a la del BF16 de referencia, lo que debe interpretarse con cautela.
- Solo se distribuye en formato MLX para Apple Silicon; no es directamente utilizable en GPUs NVIDIA/AMD ni con vLLM, TGI o llama.cpp sin reconversion (existen otras builds GGUF, NVFP4 y W4A16 del mismo autor).
- Requiere `--trust-remote-code` al cargar, lo que implica ejecutar codigo del repositorio; conviene revisar el tokenizador y la plantilla de chat antes de usarlo en produccion.
- La tabla n-gram PLE ocupa 11,52 GB; sin SSD offload no cabe en Macs de 24-32 GB.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al ser una cuantizacion del modelo base, hereda los sesgos y limitaciones de Qwen4-35B-A3B.
- Idiomas: la model card solo declara ingles y "multilingual" sin lista cerrada; el rendimiento en castellano no esta verificado en la informacion disponible.
- No hay benchmarks de tareas (MMLU, HumanEval, GSM8K) publicados en la informacion, solo metricas de fidelidad de cuantizacion.
- El recuento de parametros del repositorio esta sin verificar; el tamano de 35B proviene de la nomenclatura del modelo base.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B y de los componentes de vision y tokenizador.

## Enlaces

- Hugging Face: https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-QUASAR-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Project page: https://quasar-qat.github.io/
- Paper (arXiv:2608.13966): https://arxiv.org/abs/2608.13966
- Codigo: https://github.com/vincentcounathe/quasar-qat
- GGUF (12 tiers): https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-GGUF
- NVFP4 (Blackwell): https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-QUASAR-NVFP4
- W4A16-G128 (vLLM): https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-QUASAR-W4A16-G128
- Swift-Qwen4 GGUF: https://huggingface.co/QUASAR-QAT/Swift-Qwen4-35B-A3B-GGUF
- Builds comparadas: https://huggingface.co/unsloth/Qwen4-35B-A3B-MLX-4bit, https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp, https://huggingface.co/lmstudio-community/Qwen4-35B-A3B-MLX-4bit
