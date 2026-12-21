# Xylolabs/gemma-4-E2B-it-MLX-3bit

## Resumen

`Xylolabs/gemma-4-E2B-it-MLX-3bit` es una cuantizacion de 3 bits en formato MLX del modelo `google/gemma-4-E2B-it`, la variante pequena de la familia Gemma 4 de Google DeepMind. La ficha corresponde al trabajo de cuantizacion publicado por Xylolabs, no al modelo original: el repositorio contiene pesos convertidos con OBS/GPTQ para ejecucion en Apple Silicon mediante `mlx-lm`, con un tamano de 2,0 GB en disco.

El interes practico de esta version es el compromiso entre huella de memoria y fidelidad. Frente a las variantes de 4 y 8 bits del mismo autor, la de 3 bits reduce el peso a 2,017 GB a costa de una divergencia KL notablemente mayor respecto a la referencia BF16 (0,49 en WikiText-2 frente a 0,065 en 4 bits y 0,0087 en 8 bits), manteniendo aun asi una tasa de acuerdo top-1 del 73,08% en WikiText-2 y una puntuacion de 6/7 en las comprobaciones de respuesta.

El modelo base pertenece a la familia Gemma 4, con arquitectura multimodal (texto, imagen y audio en las variantes E2B, E4B y 12B), ventana de contexto de 128K tokens en los modelos pequenos y soporte de mas de 140 idiomas. Esta cuantizacion concreta solo expone la ruta de generacion de texto en `mlx-lm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4; variante E2B) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible (no se indica si E2B es MoE o denso) |
| Longitud de contexto | 128K tokens (modelo base, modelos pequenos de Gemma 4) |
| Tipos de cuantizacion | 3 bits con mapa de precision mixta (2, 3, 4, 6 y 8 bits segun grupo de capas) |
| Idiomas soportados | mas de 140 (modelo base); lista concreta no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Gemma 4 de Google DeepMind, disenado para ejecucion en dispositivo y con soporte multimodal nativo de texto, imagen, video y audio en las variantes E2B, E4B y 12B. Gemma 4 introduce modos de razonamiento configurables, soporte nativo del rol `system` y function calling. La familia combina arquitecturas densas y MoE, aunque la informacion disponible no especifica a cual corresponde E2B.

Esta ficha no documenta el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si detalla es el proceso de cuantizacion: pesos obtenidos mediante OBS/GPTQ con un mapa de precision por grupos de capas. Los embeddings y el `lm_head` atado se guardan en 6 bits afines con `group_size=128`; `embed_tokens_per_layer` en 2 bits con `group_size=64`; las proyecciones `per_layer_model_projection`, `per_layer_input_gate` y `per_layer_projection` en 8 bits con `group_size=64`; las proyecciones `q, k, v, o` de atencion en 6 bits con `group_size=64`; `mlp.down_proj` en 4 bits con `group_size=128`; y `mlp.gate_proj` y `mlp.up_proj` en 3 bits con `group_size=128`. Los pesos de `RMSNorm` y `layer_scalar` se mantienen en BF16.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo instruct (`-it`).
- Razonamiento con modos de pensamiento configurables (etiquetas think); las metricas del autor se midieron con `enable_thinking=False`.
- Capacidades multimodales del modelo base: imagen con aspect ratio y resolucion variables, video y audio (audio nativo en E2B, E4B y 12B). Esta cuantizacion solo documenta la ruta de texto en `mlx-lm`.
- Soporte multilingue en mas de 140 idiomas.
- Function calling nativo y capacidades agenticas segun la documentacion de Gemma 4.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Generacion de codigo y resolucion de tareas matematicas (familia Gemma 4).

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta con `mlx_lm.generate` sobre Apple Silicon con un peso de 2,017 GB, adecuado para prototipos y demos en portatiles con memoria unificada limitada.
- Clasificacion y resumen de documentos largos: la ventana de 128K tokens del modelo base permite procesar contratos, informes o hilos extensos, aunque la cuantizacion de 3 bits degrada la fidelidad y conviene validar las salidas.
- Generacion de codigo asistida en editor: el modelo base soporta function calling y tareas de codigo; esta variante sirve para entornos con restricciones de memoria donde no cabe la version de 4 u 8 bits.
- Agentes con llamadas a herramientas en local: el soporte nativo de `system` y function calling de Gemma 4 permite construir flujos multi-paso, con la advertencia de que la precision reducida puede aumentar errores en los argumentos de las herramientas.
- Traduccion y atencion multilingue: mas de 140 idiomas en el modelo base, util para pipelines de traduccion o moderacion en dispositivos sin conexion.
- Evaluacion comparativa de cuantizaciones: el repositorio publica metricas KL y top-1 frente a BF16, lo que permite usar esta variante como referencia en estudios de compresion de modelos.
- Prototipado de aplicaciones multimodales en local: aunque la cuantizacion documenta solo texto, el modelo base admite imagen, video y audio, por lo que sirve para validar ideas antes de pasar a la version BF16.

## Benchmarks y rendimiento

Metricas publicadas por el autor en `mlx-lm` frente a la referencia BF16 (`bos=2`), con decodificacion greedy para las comprobaciones de respuesta:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 2,017 | 0,489960 | 73,08% | 0,423991 | 79,16% | 0,451081 | 77,40% | 6/7 |
| Xylolabs MLX 4-bit | 3,160 | 0,064860 | 89,93% | 0,056787 | 92,69% | 0,062832 | 91,54% | 6/7 |
| Xylolabs MLX 8-bit | 4,918 | 0,008656 | 96,49% | 0,010666 | 97,23% | 0,007009 | 97,31% | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,0 GB de peso en disco para los pesos de 3 bits; la memoria en ejecucion es algo superior por el estado KV y los buffers de calculo, no cuantificada en la informacion disponible.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada, ya que el formato es MLX y la libreria es `mlx-lm`. No hay soporte documentado para CUDA en esta ficha.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 8 GB o superior; no se documenta compatibilidad con GPU NVIDIA consumer.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/gemma-4-E2B-it-MLX-3bit --prompt "Hello"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/gemma-4-E2B-it-MLX-3bit | 2,017 GB | 128K (base) | apache-2.0 | MLX safetensors | Mayor divergencia KL (0,49 en WikiText-2) |
| Xylolabs/gemma-4-E2B-it-MLX-4bit | 3,160 GB | 128K (base) | apache-2.0 | MLX safetensors | KL 0,065; top-1 89,93% |
| Xylolabs/gemma-4-E2B-it-MLX-8bit | 4,918 GB | 128K (base) | apache-2.0 | MLX safetensors | KL 0,0087; top-1 96,49% |
| google/gemma-4-E2B-it (BF16) | no disponible | 128K | apache-2.0 | safetensors | Referencia de fidelidad |

## Limitaciones y advertencias

- La cuantizacion de 3 bits introduce una divergencia KL alta (0,49 en WikiText-2) y una tasa de acuerdo top-1 del 73,08%; es adecuada para uso con memoria limitada, no para tareas que exijan maxima fidelidad.
- Riesgo de alucinacion incrementado respecto a las versiones de 4 y 8 bits y al modelo BF16.
- El modelo base es multimodal, pero esta cuantizacion solo documenta la ruta de generacion de texto en `mlx-lm`; no se garantiza el funcionamiento de imagen, video o audio.
- La lista de idiomas del modelo base no se detalla en la ficha; el soporte multilingue se hereda de Gemma 4 (mas de 140 idiomas) sin verificacion especifica tras la cuantizacion.
- Licencia apache-2.0 segun el repositorio; el modelo base de Google tambien se distribuye bajo Apache 2.0, pero conviene revisar los terminos de Gemma 4 antes de uso comercial.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Dependencia exclusiva del ecosistema MLX y Apple Silicon; no hay soporte documentado para CUDA ni para otros runners.
- Las metricas de respuesta (6/7) se midieron con decodificacion greedy y `enable_thinking=False`; el comportamiento con modo de razonamiento activado no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Variante 4 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-8bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/gemma-4-e2b-it-mlx-3bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico Gemma 4: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license
- GitHub de Google Gemma: https://github.com/google-gemma
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
