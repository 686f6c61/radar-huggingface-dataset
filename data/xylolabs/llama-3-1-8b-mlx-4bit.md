# Xylolabs/Llama-3.1-8B-MLX-4bit

## Resumen

Llama-3.1-8B-MLX-4bit es una cuantización de los pesos base (no instruction-tuned) de meta-llama/Llama-3.1-8B, publicada por Xylolabs y empaquetada en formato MLX para su ejecución en Apple Silicon mediante la librería mlx-lm. El modelo conserva la arquitectura original de Llama 3.1 de 8.000 millones de parámetros y una ventana de contexto de 128.000 tokens, pero reduce el repositorio a 4,64 GB mediante una cuantización afín mixta de 4 y 6 bits.

La relevancia de esta ficha es práctica: permite ejecutar un Llama 3.1 8B en Macs con memoria unificada modesta sin salir del ecosistema MLX, manteniendo una divergencia KL de 0,037686 frente al BF16 de referencia en WikiText-2 y un 90,66% de acuerdo top-1 en la misma prueba. Frente a otras cuantizaciones genéricas, Xylolabs aplica una optimización de pesos de segundo orden (OBS/GPTQ) capa por capa, lo que explica la calidad medida.

El modelo es un artefacto de cuantización, no un modelo nuevo: no aporta capacidades adicionales sobre el Llama 3.1 8B base, y su licencia es la Llama 3.1 Community License heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), pesos cuantizados en formato MLX |
| Parametros totales | 8.000 millones (modelo base); recuento de parámetros del repo sin verificar |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1 8B) |
| Tipos de cuantizacion | Afín mixta 4/6 bits, group size 64; 6 bits en 8 capas `mlp.down_proj` y 8 `self_attn.v_proj`, 4 bits en el resto de lineales, embeddings y `lm_head`; escalas, sesgos y norms en bfloat16 |
| Idiomas soportados | no disponible en la información proporcionada (el modelo base Llama 3.1 soporta oficialmente 8 idiomas: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés) |
| Licencia | Llama 3.1 Community License + Acceptable Use Policy |
| Formato de pesos | safetensors en formato MLX (librería mlx-lm 0.32.2) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B sin modificaciones estructurales: transformer decoder-only con atención por grupos (GQA), RoPE y normalización RMSNorm. Xylolabs no ha reentrenado el modelo; ha convertido los pesos a MLX y los ha cuantizado con una mezcla de 4 y 6 bits y tamaño de grupo 64. Las capas más sensibles a la cuantización (`mlp.down_proj` y `self_attn.v_proj`) se mantienen en 6 bits, mientras que el resto de lineales, los embeddings y `lm_head` pasan a 4 bits.

La innovación técnica está en el procedimiento de cuantización: optimización de pesos de segundo orden en dos pasadas por capas (OBS, incluyendo `lm_head`), calibrada sobre 192 secuencias de texto de 1.024 tokens. Según la model card, esto reduce la degradación respecto a una cuantización naive. No se documentan datos de entrenamiento propios ni fases de RLHF/DPO, ya que el modelo es un artefacto derivado del base de Meta.

## Capacidades

- Generación de texto autoregresiva en inglés y otros idiomas del modelo base (no se enumeran idiomas en la model card).
- Razonamiento y respuesta a preguntas de conocimiento general, heredados del Llama 3.1 8B base.
- Generación de código y matemáticas a nivel del modelo base (sin ajuste específico).
- Capacidad de continuación de texto y few-shot prompting, al tratarse de pesos base y no de un modelo instruction-tuned.
- No incluye modo thinking, visión, audio ni tool calling nativo; esas capacidades corresponden a variantes instruidas o a modelos posteriores.
- Al ser pesos base, no está alineado para seguir instrucciones de forma fiable; requiere prompting few-shot o fine-tuning posterior.

## Casos de uso

- Prototipado local en Mac: ejecutar un Llama 3.1 8B en un MacBook con Apple Silicon usando `mlx_lm.generate`, sin GPU dedicada, gracias al repositorio de 4,64 GB y al backend MLX.
- Fine-tuning ligero sobre pesos base: partir de esta cuantización para experimentos de adaptación con LoRA en entornos Apple, aunque para producción conviene partir del BF16 y cuantizar después.
- Evaluación comparativa de cuantizaciones: usar el CSV de accuracy-by-size y las gráficas KL/top-1 para decidir entre 4 y 8 bits según el presupuesto de memoria.
- Generación de texto por lotes en local: tareas de continuación, resumen o extracción con prompts few-shot en un portátil, sin depender de la nube.
- Investigación en eficiencia de inferencia: reproducir los experimentos de divergencia KL frente al BF16 con las mismas 80 particiones de WikiText-2 y 40 de texto held-out.
- Base para pipelines de evaluación de alucinación: al ser pesos base, sirve para estudiar el comportamiento del modelo sin sesgo de alineación instruccional.
- Demos educativas de Llama 3.1: mostrar el modelo en talleres o cursos donde no hay GPUs disponibles.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos frente al mismo modelo en BF16 (`meta-llama/Llama-3.1-8B@d04e592b`), con WikiText-2 (80 chunks de 512) y texto held-out (40 chunks de 512):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 4,64 GB | 0,037686 | 90,66% | 0,025261 | 91,38% |
| Xylolabs MLX 8-bit | 8,54 GB | 0,000610 | 98,19% | 0,000529 | 98,39% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 4,64 GB, por lo que se recomienda al menos 8 GB de memoria unificada libre en Apple Silicon; con overhead de mlx-lm, 16 GB es un entorno cómodo.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no está pensado para CUDA.
- Cabe en GPU consumer: sí, en cualquier Mac con 8 GB o más de memoria unificada; no aplica a GPUs NVIDIA/AMD por el formato MLX.
- Opciones de despliegue: `mlx-lm` 0.32.2 (`mlx_lm.generate`), integración con scripts MLX propios; no es compatible directamente con vLLM, llama.cpp, Ollama o TGI. Para esos entornos existe la variante GGUF del mismo autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Llama-3.1-8B-MLX-4bit | 8B | 128k | MLX safetensors | Llama 3.1 Community | 4,64 GB, KL 0,0377 en WikiText-2 |
| Xylolabs Llama-3.1-8B-MLX-8bit | 8B | 128k | MLX safetensors | Llama 3.1 Community | 8,54 GB, KL 0,00061 |
| Xylolabs Llama-3.1-8B-GGUF | 8B | 128k | GGUF | Llama 3.1 Community | Para llama.cpp/Ollama; sin datos de KL en la información disponible |
| meta-llama/Llama-3.1-8B (BF16) | 8B | 128k | safetensors | Llama 3.1 Community | Referencia de calidad; ~16 GB |

## Limitaciones y advertencias

- Es un modelo base, no instruction-tuned: no sigue instrucciones de forma fiable y puede producir continuaciones incoherentes en formato chat.
- La cuantización introduce degradación medible: 0,037686 de KL y 90,66% de top-1 en WikiText-2, inferior al 8-bit del mismo autor.
- Riesgo de alucinación propio de Llama 3.1 8B, sin mitigaciones adicionales por parte del cuantizador.
- Idiomas soportados no documentados en la model card; se asume el conjunto del modelo base, pero no está verificado para esta cuantización.
- Licencia Llama 3.1 Community: restricciones de uso comercial, obligación de atribución "Built with Llama" y sujeción a la Acceptable Use Policy.
- Formato MLX: no ejecutable en CUDA ni en la mayoría de stacks de servidor; requiere Apple Silicon y mlx-lm 0.32.2 o compatible.
- El recuento de parámetros del repositorio está sin verificar; no debe inferirse el tamaño real de pesos ni la VRAM a partir de él.
- Fecha de creación del repositorio (2026-12-01) y actualizaciones posteriores; conviene revisar el MANIFEST y el CSV de precisión antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-4bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Variante 8-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-8bit
- Variante GGUF: https://huggingface.co/Xylolabs/Llama-3.1-8B-GGUF
- Repositorio del método de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- CSV de precisión por tamaño: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-4bit/blob/main/accuracy-by-size.csv
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-4bit/blob/main/BENCHMARKS.md
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
