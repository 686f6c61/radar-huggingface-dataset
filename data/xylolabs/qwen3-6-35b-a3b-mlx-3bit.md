# Xylolabs/Qwen3.6-35B-A3B-MLX-3bit

## Resumen

Qwen3.6-35B-A3B-MLX-3bit es una cuantizacion en 3 bits del modelo Qwen3.6-35B-A3B de Alibaba Qwen, publicada por Xylolabs en formato MLX para su ejecucion en hardware Apple Silicon. El modelo base es un transformer causal de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, disenado para generacion de texto y cargas de trabajo agenticas de codigo. Esta version cuantizada ocupa 17,5 GB en disco, lo que permite ejecutarlo en equipos con memoria unificada limitada donde el modelo en BF16 no cabria.

La relevancia de esta ficha radica en que la cuantizacion a 3 bits reduce el peso del modelo a menos de la mitad respecto al 8-bit, a costa de una perdida medible de precision: segun la model card, la concordancia top-1 con BF16 en WikiText-2 baja del 97,48 % (8-bit) al 90,91 % (3-bit). Es una opcion orientada a entornos con restricciones de memoria, no a maxima fidelidad. El modelo base incorpora arquitectura hibrida con Gated DeltaNet (atencion lineal) y Gated Attention, 256 expertos con 8 enrutados mas 1 compartido, y una ventana de contexto nativa de 262.144 tokens extensible hasta 1.010.000.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE hibrido: Gated DeltaNet (atencion lineal) + Gated Attention, con capa MTP |
| Parametros totales | 35B (modelo base) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | 3-bit affine (g64) en expertos enrutados; 6-bit en atencion/GDN/shared_expert; 8-bit en embeddings y lm_head; bfloat16 en normas y router gates |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer causal con vision encoder, preentrenado y postentrenado. Su layout de 40 capas sigue el patron 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Gated Attention -> MoE)), combinando atencion lineal Gated DeltaNet (32 cabezas para V, 16 para QK, dimension 128) con atencion completa Gated Attention (16 cabezas Q, 2 KV, dimension 256, RoPE de 64). La dimension oculta es 2048 y el embedding de tokens es 248.320 (con padding). El bloque MoE tiene 256 expertos con dimension intermedia 512, de los que se activan 8 enrutados mas 1 compartido. Incluye MTP (multi-token prediction) entrenado con multi-steps, lo que habilita decodificacion especulativa.

La cuantizacion de Xylolabs aplica un mapa de precision diferenciado: embeddings y lm_head en 8-bit affine (g64), atencion, GDN, shared_expert y proyecciones sensibles en 6-bit affine (g64), expertos enrutados en 3-bit affine (g64, con OBS en dos pasadas para MoE), y normas y gates del router en bfloat16. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento y resolucion de problemas en modo thinking (etiquetas think).
- Codigo y flujos de trabajo agenticos, con enfasis declarado en frontend y razonamiento a nivel de repositorio.
- Preservacion de razonamiento: opcion para retener contexto de razonamiento de mensajes historicos en desarrollo iterativo.
- Soporte de tool calling y function calling (heredado del modelo base y su integracion con Transformers/vLLM/SGLang).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: el modelo base declara vision encoder, pero esta cuantizacion MLX se describe como "text-only".
- Decodificacion especulativa MTP (en oMLX >= 0.8.6rc1 con `mtp_enabled = true`).
- Contexto largo de hasta 262.144 tokens nativos, extensible a 1.010.000.

## Casos de uso

- Asistente de codigo en local sobre Apple Silicon: con 17,5 GB de pesos, el modelo cabe en Mac con 32 GB o 64 GB de memoria unificada y permite autocompletado, refactorizacion y explicacion de codigo sin enviar datos a la nube.
- Razonamiento a nivel de repositorio: la ventana de 262.144 tokens permite cargar varios archivos y mantener contexto de proyecto en tareas de analisis y generacion de parches.
- Agentes de desarrollo iterativo: la preservacion de razonamiento y el soporte de tool calling lo hacen adecuado para bucles de edicion-ejecucion-prueba dentro de un IDE o CLI.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo y bajo coste de activacion (3B parametros activos) para despliegues con presupuesto de memoria ajustado.
- Procesamiento de documentos extensos: resumen y extraccion sobre contratos, informes o expedientes que superan la ventana tipica de 32K-128K, aprovechando la extension hasta 1M tokens.
- Generacion de codigo en pipelines CI/CD: integracion via mlx-lm o servidor oMLX para revisiones automaticas, generacion de tests y explicaciones de fallos.
- Prototipado de investigacion en MLX: evaluacion de modelos MoE cuantizados en hardware Apple sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

La model card de la cuantizacion publica metricas de fidelidad frente a BF16 medidas en NVIDIA H200 con `mlx-lm` sobre WikiText-2, chat y texto held-out:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 37,734 | 0,004650 | 97,48 | 0,005061 | 98,30 | 0,006632 | 97,31 |
| Xylolabs MLX 6-bit | 29,700 | 0,005390 | 97,17 | 0,005816 | 98,02 | 0,008581 | 96,85 |
| Xylolabs MLX 4-bit | 21,627 | 0,018223 | 94,53 | 0,019602 | 96,07 | 0,033360 | 94,16 |
| Xylolabs MLX 3-bit | 17,435 | 0,049861 | 90,91 | 0,049752 | 93,47 | 0,094646 | 90,19 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion concreta; la model card del modelo base enlaza una imagen de resultados comparativos con Qwen3.5-27B y Gemma4-31B, pero los valores numericos no estan incluidos en el texto proporcionado.

## Requisitos de hardware

- VRAM/memoria estimada: 17,5 GB de pesos en disco; en ejecucion se anade overhead de KV cache y buffers, por lo que se recomienda al menos 24-32 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: hardware Apple Silicon (series M1/M2/M3/M4 con memoria unificada); la model card menciona mediciones en NVIDIA H200 con `mlx-lm`, aunque MLX esta orientado a Apple.
- Cabe en GPU consumer: si, en equipos Apple con 32 GB o mas de memoria unificada; no esta pensado para GPUs NVIDIA consumer con menos de 24 GB.
- Opciones de despliegue: `mlx-lm` (CLI y libreria), servidor `oMLX` (>= 0.8.6rc1 para MTP), y descarga via `hf download`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3.6-35B-A3B-MLX-3bit | 35B totales / 3B activos | 262.144 (ext. 1.010.000) | MLX safetensors 3-bit | Apache-2.0 | 17,5 GB; top-1 90,91 % vs BF16 |
| Xylolabs Qwen3.6-35B-A3B-MLX-4bit | 35B / 3B | 262.144 (ext. 1.010.000) | MLX safetensors 4-bit | Apache-2.0 | 21,6 GB; top-1 94,53 % vs BF16 |
| Xylolabs Qwen3.6-35B-A3B-MLX-8bit | 35B / 3B | 262.144 (ext. 1.010.000) | MLX safetensors 8-bit | Apache-2.0 | 37,7 GB; top-1 97,48 % vs BF16 |
| Qwen/Qwen3.6-35B-A3B (base) | 35B / 3B | 262.144 (ext. 1.010.000) | Transformers BF16 | Apache-2.0 | Referencia de fidelidad; requiere mas memoria |

La comparativa con modelos de otros fabricantes (Qwen3.5-27B, Gemma4-31B) aparece referenciada en la model card del base, pero sin valores numericos en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada notablemente la fidelidad: KL de 0,049861 en WikiText-2 frente a 0,004650 en 8-bit, y top-1 del 90,91 % frente al 97,48 %. La propia model card la etiqueta como "below 4.5 text bpw; intended for memory-limited setups".
- Riesgo de alucinacion incrementado respecto al modelo base por la perdida de precision en los expertos enrutados.
- Esta version MLX es text-only, aunque el modelo base declara vision encoder; no debe asumirse capacidad de vision en esta cuantizacion.
- Idiomas soportados no disponibles en la informacion; no se puede garantizar cobertura multilingue.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y de la cuantizacion.
- Dependencia de MLX y hardware Apple Silicon; no es directamente desplegable en vLLM, TGI o llama.cpp sin reconversion.
- El soporte MTP requiere oMLX >= 0.8.6rc1; en versiones anteriores no estara disponible la decodificacion especulativa.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.6-35b-a3b-mlx-3bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen3.6-35B-A3B: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Qwen Chat: https://chat.qwen.ai
