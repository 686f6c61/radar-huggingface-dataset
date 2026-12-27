# Xylolabs/Ornith-1.5-9B-MLX-3bit

## Resumen
Ornith-1.5-9B-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo Ornith-1.5-9B, un modelo denso de 9.000 millones de parametros desarrollado por ornith-ai para despliegue en una sola GPU. La cuantizacion la firma Xylolabs mediante una combinacion de OBS/GPTQ y precision mixta (mapa de precision por grupo de capas) que reduce el peso total a 4,126 GB, un 33 % menos que la variante de 4 bits (5,431 GB) y un 58 % menos que la de 8 bits (9,805 GB).

El modelo base pertenece a una familia disenada para despliegue en Apple Silicon mediante mlx-lm y, segun la model card, tambien en dispositivos moviles a traves de la variante Ornith-1.5-9B-Mobile. El modelo hereda el backbone de la arquitectura Qwen3.5 con capas de atencion lineal del tipo GatedDeltaNet, y se entrena con un bucle de auto-mejora que genera tareas, construye scaffolds y optimiza rollouts mediante refuerzo. Es relevante ahora porque la cuantizacion de 3 bits hace viable ejecutar un modelo de 9B en equipos Apple con 8 GB unificados manteniendo un 81,87 % de acuerdo top-1 frente a la referencia BF16 en WikiText-2.

Tags declarados: mlx, safetensors, qwen3_5, quantized, text-generation, conversational. Licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con capas de atencion lineal GatedDeltaNet (backbone Qwen3.5) |
| Parametros totales | 9B (segun nombre y model card; recuento no verificado) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit affine (grupos de 64 y 128); lm_head en 4-bit; capas in_proj_a/in_proj_b en 8-bit; normas y parametros de GatedDeltaNet en BF16/FP32 |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |
| Tamano del repo | 4,1 GB (4,126 GB segun tabla de exactitud) |
| Libreria | mlx (mlx-lm >= 0.8.6rc1 para MTP) |
| Modelo base | ornith-ai/Ornith-1.5-9B (commit 489cb97981b8) |
| Fecha de creacion | 2026-12-11 |
| Ultima actualizacion | 2026-12-26 |
| Descargas | 669 |
| Likes | 0 |

## Arquitectura y entrenamiento
El modelo base es un transformer denso de 9.000 millones de parametros con backbone Qwen3.5 que incorpora capas de atencion lineal GatedDeltaNet. El mapa de precision de la cuantizacion muestra que estas capas lineales tienen parametros sensibles (A_log, dt_bias, conv1d) que se mantienen en BF16/FP32, mientras que las proyecciones in_proj_a e in_proj_b se cuantizan a 8 bits con group_size=64 y las proyecciones self_attn y linear_attn.{in_proj_qkv,in_proj_z,out_proj} a 3 bits con group_size=64. La mlp (gate, up, down) usa 3-bit affine con group_size=128, embed_tokens 3-bit con group_size=128 y lm_head (untied) 4-bit con group_size=128.

Segun la model card del modelo base, Ornith-1.5 extiende Ornith-1.0 (entrenado sobre Qwen3.5 y Gemma4 con preentrenamiento continuado y post-entrenamiento) ampliando el bucle de auto-mejora para optimizar conjuntamente la generacion de tareas, la construccion de scaffolds y los rollouts de solucion. El entrenamiento es end-to-end con reinforcement learning sobre tareas generadas, sin un conjunto fijo de tareas humanas. No se detallan el numero de tokens de entrenamiento ni la composicion del dataset en la informacion disponible. La cuantizacion incorpora MTP speculative decoding (drafter en `model-mtp.safetensors`, 290 MB, 29 tensores `language_model.mtp.*`) para acelerar inferencia en oMLX >= 0.8.6rc1 con `mtp_enabled = true`.

## Capacidades
- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y resolucion de tareas generadas en el bucle de auto-mejora (entrenado con RL sobre tareas y rollouts).
- Codigo y agentes: la model card incluye un quickstart pensado para agentes de programacion que ejecutan el modelo via mlx-lm.
- Decodificacion especulativa mediante MTP (multi-token prediction) cuando se sirve con oMLX >= 0.8.6rc1.
- Idiomas: no disponibles en la informacion proporcionada.
- Capacidades de tool calling, vision o audio: no disponibles.
- Capas de atencion lineal GatedDeltaNet integradas en la arquitectura.

## Casos de uso
- Inferencia local en macOS sobre Apple Silicon: gracias a los 4,126 GB de peso cuantizado, el modelo se ejecuta con mlx-lm en equipos con 8 GB de memoria unificada, ideal para prototipar agentes conversacionales sin enviar datos a la nube.
- Agentes de programacion integrados en un IDE local: el modelo base esta orientado a agentes (quickstart para agentes de coding) y se puede invocar como backend en mlx-lm u oMLX para tareas de completado, edicion y refactorizacion.
- Experimentacion academica con modelos cuantizados: la model card publica KL divergence, top-1 agreement y answer check frente a la referencia BF16, lo que permite evaluar el impacto de la cuantizacion de 3 bits en investigacion reproducible.
- Despliegue en dispositivos con recursos restringidos (portatiles, mini-PC Apple) en los que 9B en BF16 no caben, aprovechando que la variante de 3 bits ocupa menos de 4,2 GB.
- Evaluacion comparativa de precision de cuantizacion: sirve como referencia para medir perdidas de calidad entre 3, 4, 6 y 8 bits dentro del ecosistema MLX.
- Servidor local con oMLX y MTP: se puede levantar un endpoint con `omlx serve --model-dir ./models` y activar `mtp_enabled = true` para decodificacion especulativa en entornos de desarrollo internos.
- Pruebas de razonamiento en tareas generadas: el entrenamiento RL de Ornith-1.5 sobre tareas auto-generadas lo hace adecuado para experimentar en entornos de auto-mejora.

## Benchmarks y rendimiento
Datos publicados por el autor de la cuantizacion (KL divergence vs. referencia BF16 de PyTorch, 8-bit evaluado en fp16; WikiText-2 80x512, chat 37x512, prosa held-out 40x512; answer check greedy en mlx-lm con BF16 = 6/7):

| Variante | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit (esta) | 4,126 | 0,171576 | 81,87 % | 0,137884 | 85,07 % | 0,176864 | 82,12 % | 6/7 |
| Xylolabs MLX 4-bit | 5,431 | 0,046265 | 90,18 % | 0,032751 | 92,47 % | 0,046145 | 90,61 % | 6/7 |
| Xylolabs MLX 6-bit | 7,566 | 0,005471 | 96,83 % | 0,003193 | 97,86 % | 0,004809 | 97,25 % | 6/7 |
| Xylolabs MLX 8-bit | 9,805 | 0,002737 | 97,41 % | 0,001107 | 98,42 % | 0,001484 | 98,12 % | no disponible |

La model card del modelo base menciona una imagen de resultados de benchmarks (Ornith 9B eval) y una comparativa con Ornith-1.0-9B, pero los valores numericos concretos no estan en la informacion textual disponible; se pueden consultar en la imagen enlazada. No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en el texto disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: 4,1 GB solo para los pesos en 3 bits; en la practica, reservar entre 6 y 8 GB de memoria unificada o VRAM para cache KV, activaciones y overhead del runtime MLX.
- Apto para Apple Silicon con 8 GB o mas de memoria unificada (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No esta pensado para GPU NVIDIA/CUDA: el formato es MLX y requiere el stack de Apple.
- Despliegue mediante `mlx-lm` (`mlx_lm.generate`) y `oMLX >= 0.8.6rc1` con soporte de MTP (`mtp_enabled = true`) para decodificacion especulativa. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el MTP speculative decoding se describe como aceleracion, pero sin numeros.
- Existe un drafter MTP separado de 290 MB (`model-mtp.safetensors`) que anade un pequeno coste de memoria adicional.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano en disco | Licencia | Runtime |
|---|---|---|---|---|---|
| Xylolabs Ornith-1.5-9B-MLX-3bit (esta) | 9B | 3-bit (mezcla 3/4/8-bit) | 4,126 GB | MIT | mlx-lm, oMLX |
| Xylolabs Ornith-1.5-9B-MLX-4bit | 9B | 4-bit | 5,431 GB | MIT | mlx-lm, oMLX |
| Xylolabs Ornith-1.5-9B-MLX-6bit | 9B | 6-bit | 7,566 GB | MIT | mlx-lm, oMLX |
| Xylolabs Ornith-1.5-9B-MLX-8bit | 9B | 8-bit | 9,805 GB | MIT | mlx-lm, oMLX |
| ornith-ai/Ornith-1.5-9B (base) | 9B | BF16 | no disponible | MIT | no disponible |

La comparativa natural son las otras precisiones cuantizadas del mismo modelo: la de 3 bits es la mas pequena (4,126 GB) a costa de un top-1 de 81,87 % frente al 90,18 % de la de 4 bits y el 97,41 % de la de 8 bits. El base BF16 no tiene tamano publicado en la informacion disponible. No se dispone de comparativas con modelos de otros proves (Llama, Gemma, Qwen) en el material proporcionado.

## Limitaciones y advertencias
- Perdida notable de precision frente a la referencia: KL de 0,17 y top-1 de ~82 % en WikiText-2, ~8 puntos porcentuales por debajo de la variante de 4 bits. No recomendado para tareas donde la fidelidad al BF16 sea critica.
- Solo compatible con el stack MLX (Apple Silicon); no usable en GPU NVIDIA/CUDA sin conversion previa.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingue mas alla de la del modelo base.
- Longitud de contexto no disponible: no planificar despliegues con contexto largo sin verificar en la ficha del modelo base.
- Riesgo de alucinacion inherente a modelos generativos y acentuado por la cuantizacion agresiva; verificar salidas en produccion.
- Sesgos del modelo base no documentados en la informacion disponible; el entrenamiento con RL sobre tareas auto-generadas puede sesgar distribuciones hacia los dominios del generador de tareas.
- Licencia MIT: permite uso comercial y modificacion; conservar el aviso de copyright. Verificar los avisos de ornith-ai/Ornith-1.5-9B por si el base anade condiciones adicionales (no documentadas aqui).
- El answer check greedy es 6/7 tanto en 3 bits como en 4 y 6 bits, pero es una evaluacion reducida (7 preguntas) y no sustituye pruebas exhaustivas.
- El recuento de 9B parametros no esta verificado en el repo cuantizado; no inferir VRAM exacta a partir de la etiqueta.

## Enlaces
- Hugging Face de la cuantizacion: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-3bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Variante 8-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-4bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/ornith-1.5-9b-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Ornith-1.5: https://ornith.ai/ornith_1_5.html
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md de la cuantizacion: ./BENCHMARKS.md (relativo al repo de Hugging Face)
