# Xylolabs/gemma-4-E4B-MLX-3bit

## Resumen

`Xylolabs/gemma-4-E4B-MLX-3bit` es una cuantizacion en 3 bits del modelo multimodal `google/gemma-4-E4B` de Google DeepMind, publicada por Xylolabs para ejecucion en Apple Silicon mediante la libreria MLX. El modelo base pertenece a la familia Gemma 4, que combina arquitecturas densas y MoE, soporta entrada de texto, imagen, video y audio (audio nativo en E2B, E4B y 12B), y esta disenada para despliegue en dispositivos locales como portatiles y moviles.

La cuantizacion emplea OBS/GPTQ con un mapa de precision heterogeneo: capas de atencion en 6 bits, proyecciones MLP en 4 y 3 bits, embeddings en 6 bits y proyecciones por capa en 8 bits, lo que reduce el tamano del repositorio a 3,7 GB. Es relevante porque permite ejecutar un modelo de la familia Gemma 4 en equipos con memoria unificada limitada, manteniendo una fidelidad medida frente a la referencia BF16 en WikiText-2 y texto held-out.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4; densa/MoE segun variante) |
| Parametros totales | no disponible (el recuento del hub no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens (modelos pequenos de Gemma 4) |
| Tipos de cuantizacion | 3-bit OBS/GPTQ con precision mixta (3/4/6/8-bit affine) |
| Idiomas soportados | mas de 140 idiomas (segun el modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E4B` es un transformer multimodal de Google DeepMind que procesa texto, imagen con soporte de relacion de aspecto y resolucion variable, video y audio (audio nativo en E2B, E4B y 12B), y genera texto. La familia Gemma 4 incluye variantes densas y MoE en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B), con ventana de contexto de 128K en los modelos pequenos y 256K en los medianos, y soporte nativo del rol `system` para conversaciones estructuradas.

Esta version concreta es una cuantizacion post-entrenamiento realizada por Xylolabs con OBS/GPTQ y precision heterogenea: `embed_tokens` (lm_head atado) en 6 bits con group_size=128; `embed_tokens_per_layer` en 3 bits con group_size=128 (reduccion de MSE del 29,6%); proyecciones por capa (`per_layer_model_projection`, `per_layer_input_gate`, `per_layer_projection`) en 8 bits con group_size=64; proyecciones de atencion (`q,k,v,o`) en 6 bits con group_size=64; `mlp.down_proj` en 4 bits con group_size=128; `mlp.gate` y `mlp.up_proj` en 3 bits con group_size=128; y pesos RMSNorm y `layer_scalar` en BF16. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Procesamiento multimodal: texto, imagen, video y audio (audio nativo en la variante E4B).
- Generacion de codigo y capacidades agenticas mejoradas segun la familia Gemma 4.
- Soporte nativo de function calling para agentes autonomos.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Multilingue en mas de 140 idiomas.
- Inferencia local en Apple Silicon mediante MLX (`mlx_lm`).

## Casos de uso

- Asistente local en portatil Apple Silicon: con 3,7 GB de pesos, el modelo cabe en memoria unificada de 8-16 GB y permite conversaciones multimodales sin conexion, aprovechando el soporte de audio e imagen del modelo base.
- Atencion al cliente automatizada: el contexto de 128K tokens permite gestionar conversaciones multi-turno largas con historial extenso y documentos adjuntos.
- Generacion de codigo asistida en local: el soporte de function calling y el modo de razonamiento configurable lo hacen adecuado para asistentes de programacion integrados en el IDE que no envian codigo a la nube.
- Agentes autonomos de proposito general: el soporte nativo de system prompt y tool calling permite construir pipelines multi-paso con herramientas externas.
- Analisis de imagenes y audio en el dispositivo: la variante E4B procesa audio nativamente, lo que sirve para transcripcion y resumen de reuniones en local sin servicios externos.
- Prototipado rapido de aplicaciones MLX: el formato safetensors y la integracion con `mlx_lm.generate` permiten pruebas inmediatas en macOS con un solo comando.
- Clasificacion y extraccion de informacion multilingue: los mas de 140 idiomas del modelo base cubren tareas de procesamiento documental en entornos con recursos limitados.

## Benchmarks y rendimiento

Metricas de fidelidad frente a la referencia BF16 (bos=2) medidas en `mlx-lm` sobre WikiText-2 (80x512) y texto held-out (40x512), con decodificacion greedy para la comprobacion de respuestas (BF16 = 7/7):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 3,715 | 0,126246 | 84,71% | 0,106294 | 85,57% | 7/7 |
| Xylolabs MLX 4-bit | 5,282 | 0,029642 | 92,34% | 0,023972 | 93,23% | 7/7 |
| Xylolabs MLX 6-bit | 6,400 | 0,008834 | 95,50% | 0,007882 | 95,87% | 7/7 |
| Xylolabs MLX 8-bit | 7,930 | 0,007998 | 95,64% | 0,007503 | 95,92% | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 3,7 GB para los pesos en 3 bits; con overhead de MLX y cache KV, se recomienda al menos 8 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no esta pensado para GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 8 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx_lm.generate` y `mlx_lm` en general; no es compatible directamente con vLLM, llama.cpp o TGI al estar en formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano (GB) | Cuantizacion | WikiText-2 top-1 | Licencia |
|---|---:|---|---:|---|
| Xylolabs MLX 3-bit | 3,715 | 3-bit mixta | 84,71% | apache-2.0 |
| Xylolabs MLX 4-bit | 5,282 | 4-bit mixta | 92,34% | apache-2.0 |
| Xylolabs MLX 6-bit | 6,400 | 6-bit mixta | 95,50% | apache-2.0 |
| Xylolabs MLX 8-bit | 7,930 | 8-bit mixta | 95,64% | apache-2.0 |

No se dispone de comparativas frente a cuantizaciones de otros autores ni frente a modelos de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la fidelidad: la KL en WikiText-2 es de 0,126 frente a 0,008 en 8 bits, y el top-1 baja al 84,71%. Adecuada para uso con memoria limitada, no para maxima precision.
- El modelo esta en formato MLX y solo es ejecutable en Apple Silicon; no hay pesos GGUF ni safetensors estandar para otros runtimes.
- El recuento de parametros del hub no esta verificado; no debe inferirse el tamano del modelo base a partir de el.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni restricciones adicionales del modelo base en la informacion proporcionada.
- La licencia declarada es apache-2.0, pero el modelo base de Google puede tener terminos adicionales; conviene revisar la licencia de Gemma 4 antes de uso comercial.
- El modelo tiene 52 descargas y 0 likes en el momento de la consulta; es una publicacion reciente con validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Cuantizacion 4-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-4bit
- Cuantizacion 6-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-6bit
- Cuantizacion 8-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-8bit
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Repositorio GitHub: https://github.com/google-gemma
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
