# Xylolabs/Qwen3-8B-MLX-6bit

## Resumen

Xylolabs/Qwen3-8B-MLX-6bit es una cuantizacion en formato MLX de 6 bits del modelo Qwen/Qwen3-8B, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria mlx-lm. El modelo base es un transformer causal denso de 8.2B parametros (6.95B sin embeddings) desarrollado por el equipo Qwen (Alibaba), con 36 capas y atencion con GQA (32 cabezas de query y 8 de KV). La cuantizacion se ha realizado con el metodo OBS/GPTQ y produce un checkpoint de 6.655 GB con una media de 6.50 bits por peso.

El interes de esta ficha es practico: permite ejecutar un modelo de la gama de 8B con calidad cercana al BF16 (97.91% de top-1 agreement en WikiText-2 y KL de 0.002370) en equipos Apple con memoria unificada, reduciendo el peso de los pesos originales a una fraccion del tamano en BF16. Xylolabs publica ademas variantes de 8, 4 y 3 bits para ajustar el compromiso entre memoria y precision.

El modelo conserva las capacidades del Qwen3-8B original: modo thinking y non-thinking conmutables, soporte multilingue de mas de 100 idiomas, agent capabilities con tool calling y una ventana nativa de 32.768 tokens ampliable a 131.072 con YaRN. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA 32Q/8KV |
| Parametros totales | 8.2B (6.95B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | MLX affine 6 bits (group size 64), OBS/GPTQ; embeddings y LM head en 8 bits; RMSNorms en BF16 |
| Idiomas soportados | Mas de 100 idiomas y dialectos (segun model card upstream) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 2 shards, 6.655 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-8B es un transformer causal denso con 36 capas, atencion por cabezas agrupadas (32 cabezas de query y 8 de KV) y 8.2B parametros totales. Fue entrenado en dos fases por el equipo Qwen: pretraining y post-training, con soporte nativo de dos modos de operacion (thinking mode y non-thinking mode) en un mismo conjunto de pesos. El modelo upstream soporta ademas extension de contexto mediante YaRN hasta 131.072 tokens.

Sobre esa base, Xylolabs aplica una cuantizacion MLX en formato affine de 6 bits con group size 64, optimizada con OBS/GPTQ. La precision no es uniforme: las proyecciones de atencion y de MLP usan 6 bits, los token embeddings y el LM head se mantienen en 8 bits, y las RMSNorms en BF16. El resultado es un checkpoint de 6.655 GB (6.50 bpw) que alcanza 97.91% de top-1 agreement y KL de 0.002370 en WikiText-2 frente al BF16 de referencia, con 98.27% top-1 en el conjunto held-out.

## Capacidades

- Generacion de texto con dos modos conmutables: thinking mode (razonamiento complejo, matematicas, codigo) y non-thinking mode (dialogo general).
- Razonamiento matematico y logico en thinking mode; el modelo upstream supera a QwQ en estas tareas segun la model card.
- Generacion de codigo e instrucciones tecnicas.
- Agent capabilities y tool calling: integracion con herramientas externas en ambos modos.
- Razonamiento multi-paso para tareas de agentes.
- Soporte multilingue de mas de 100 idiomas y dialectos, con traduccion e instruction following.
- Alineacion para escritura creativa, role-playing y conversacion multi-turno.
- Contexto extendido hasta 131.072 tokens mediante YaRN.
- Ejecucion en Apple Silicon via mlx-lm.

## Casos de uso

- Asistente local en Mac para desarrolladores: ejecutar el modelo con mlx-lm en un MacBook con memoria unificada de 16 GB o superior, usando el contexto de 32.768 tokens para mantener conversaciones tecnicas largas sin depender de la nube.
- Generacion de codigo en local: integrar el modelo en editores o scripts de CLI mediante tool calling para refactorizaciones, tests y explicaciones de codigo, aprovechando el modo thinking en tareas complejas.
- Atencion al cliente multilingue: gestionar conversaciones multi-turno en mas de 100 idiomas y dialectos, con la ventana de contexto nativa para conservar historial de la sesion.
- Agentes con herramientas: construir flujos agenticos multi-paso donde el modelo decide cuando invocar funciones externas, en modo thinking o non-thinking segun la latencia objetivo.
- Procesamiento de documentos largos: analisis de contratos, informes o repositorios completos usando la extension YaRN hasta 131.072 tokens, con un footprint de 6.655 GB en disco y memoria unificada.
- Prototipado de investigacion en Apple Silicon: evaluar el comportamiento de Qwen3-8B cerca de BF16 (97.91% de top-1 agreement) sin necesidad de GPUs dedicadas.
- Generacion de contenido creativo y role-playing: aprovechar el ajuste de alineacion del Qwen3-8B upstream para dialogos y narrativa en castellano u otros idiomas.

## Benchmarks y rendimiento

Resultados de fidelidad frente a Qwen/Qwen3-8B BF16 (step=1024), publicados por Xylolabs:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Xylolabs MLX 8-bit | 8.703 | 0.000602 | 98.82 | 0.000502 | 99.06 |
| Xylolabs MLX 6-bit | 6.655 | 0.002370 | 97.91 | 0.001966 | 98.27 |
| Xylolabs MLX 4-bit | 4.717 | 0.051408 | 89.49 | 0.041108 | 91.87 |
| Xylolabs MLX 3-bit | 4.419 | 0.115225 | 86.42 | 0.096281 | 87.94 |

No se han publicado resultados en esta informacion de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para esta cuantizacion; los datos disponibles miden fidelidad frente al modelo base BF16.

## Requisitos de hardware

- Memoria recomendada: 6.655 GB solo para pesos; con overhead de runtime y KV cache para contexto de 32.768 tokens, un equipo con 16 GB de memoria unificada es el minimo comodo. Para contexto extendido a 131.072 tokens conviene 32 GB o mas.
- Plataforma: Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra); la libreria mlx no soporta GPUs NVIDIA ni CPU x86.
- Cabe en consumer hardware Apple: si, en cualquier Mac con 16 GB o mas de memoria unificada; la variante 4-bit (4.717 GB) reduce el requisito a equipos de 12-16 GB.
- Despliegue: mlx-lm (libreria oficial), con comando `mlx_lm.generate --model Xylolabs/Qwen3-8B-MLX-6bit --prompt "..."`. No aplica a vLLM, llama.cpp, Ollama ni TGI, que requieren otros formatos (GGUF, safetensors estandar).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia |
|---|---|---|---|---|
| Xylolabs/Qwen3-8B-MLX-6bit | 8.2B | 32.768 nativo / 131.072 YaRN | MLX safetensors, Apple Silicon | Apache 2.0 |
| Xylolabs/Qwen3-8B-MLX-8bit | 8.2B | 32.768 / 131.072 | MLX, 8.703 GB | Apache 2.0 |
| Xylolabs/Qwen3-8B-MLX-4bit | 8.2B | 32.768 / 131.072 | MLX, 4.717 GB | Apache 2.0 |
| Qwen/Qwen3-8B (BF16 original) | 8.2B | 32.768 / 131.072 | safetensors estandar, GPU/CPU | Apache 2.0 |

La 6-bit es el punto intermedio de la familia MLX: el 8-bit ofrece mayor fidelidad (98.82% top-1) a costa de 8.703 GB y la 4-bit cae a 89.49% top-1 pero ocupa 4.717 GB. Frente al BF16 original, la 6-bit mantiene el 97.91% de acuerdo en top-1 con alrededor de un 40% menos de disco, a cambio de limitarse a Apple Silicon.

## Limitaciones y advertencias

- Solo ejecutable en Apple Silicon mediante MLX; no es compatible con vLLM, llama.cpp, Ollama ni pilas basadas en NVIDIA.
- La cuantizacion introduce perdida de precision mensurable (KL de 0.002370 y 97.91% top-1 frente a BF16), con impacto potencial en tareas de razonamiento y codigo de alta precision.
- El uso de contextos muy largos (cercanos a 131.072 tokens con YaRN) requiere mas memoria y puede degradar la calidad respecto a la ventana nativa de 32.768 tokens.
- Riesgo de alucinacion inherente a los modelos de lenguaje de la gama 8B; debe validarse en dominios criticos.
- Sesgos no evaluados en la informacion disponible; el modelo upstream se distribuye con Apache 2.0, sin filtros de contenido adicionales aplicados en esta cuantizacion.
- El checkpoint cuantizado fija el commit b968826d9c46 del modelo base; versiones posteriores de Qwen3-8B no estan cubiertas.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K) para la cuantizacion, solo metricas de fidelidad.
- En la model card se mencionan las etiquetas think del Qwen3 original; la cuantizacion no aporta cambios al respecto, pero el prompt de sistema debe ajustarse al modo thinking/non-thinking que se quiera usar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-8b-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-3bit
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Paper arxiv (tags): https://arxiv.org/abs/2505.09388
- Paper arxiv adicional (tags): https://arxiv.org/abs/2309.00071
- Repositorio inferido de la model card (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
