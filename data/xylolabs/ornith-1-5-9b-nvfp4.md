# Xylolabs/Ornith-1.5-9B-NVFP4

## Resumen

Ornith-1.5-9B-NVFP4 es la version cuantizada en NVFP4 (FP4 E2M1 con grupos de 16) del modelo multimodal ornith-ai/Ornith-1.5-9B, publicada por Xylolabs. Se trata de un modelo de 9.000 millones de parametros con arquitectura qwen3_5 (pipeline image-text-to-text) que procesa imagenes y texto, y que en esta variante reduce el checkpoint a 7,91 GB manteniendo los tensores criticos en BF16 exacto.

La cuantizacion afecta a las 200 proyecciones del decodificador y a la `lm_head`, mientras que los 333 tensores del codificador de vision, `embed_tokens`, `linear_attn.in_proj_{a,b}` y los 15 tensores MTP permanecen en BF16 sin cambios. El modelo conserva la licencia MIT del original y esta pensado para despliegue en GPUs con soporte nativo de FP4 (por ejemplo, generacion Blackwell) mediante vLLM con `--quantization modelopt_fp4`.

Su relevancia radica en que ofrece una via practica de servir un modelo multimodal de 9B en un espacio de ~8 GB con perdidas de fidelidad medidas y acotadas frente al checkpoint BF16 (KL medio de 0,0405 en W4A16), lo que facilita ejecucion en una sola GPU de gama alta o media-alta con memoria limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal, image-text-to-text) |
| Parametros totales | 9B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, grupo 16) en 200 proyecciones del decodificador y `lm_head`; BF16 en vision encoder, `embed_tokens`, `linear_attn.in_proj_{a,b}` y tensores MTP. Variantes W4A16 y W4A4 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); variantes GGUF, MLX 8/6/4/3-bit y Tenstorrent-Tensix disponibles por separado |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo qwen3_5 con un codificador de vision de 333 tensores y un decodificador con 200 proyecciones lineales, ademas de atencion lineal (`linear_attn.in_proj_{a,b}`) y 15 tensores MTP (multi-token prediction). La cuantizacion NVFP4 se aplica con ModelOpt (formato E2M1, grupos de 16) y se ofrecen dos modos: W4A16 (pesos en FP4, activaciones en BF16) y W4A4 (pesos y activaciones en FP4).

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF/DPO o tecnicas de alineacion. La innovacion tecnica destacable de esta publicacion es la cuantizacion selectiva: se mantienen en BF16 los tensores sensibles (vision encoder, embeddings, proyecciones de atencion lineal y MTP) para preservar calidad, y se cuantiza solo el decodificador y la cabeza de salida. El autor publica metricas de fidelidad frente al BF16 (KL y top-1 agreement en WikiText-2, Chat y textos held-out) comparando su build con una cuantizacion RTN del mismo tamano.

## Capacidades

- Generacion de texto y razonamiento conversacional (pipeline image-text-to-text, tags `conversational`).
- Comprension de imagenes y texto combinados (entrada multimodal).
- Capacidades de atencion lineal y multi-token prediction (tensores MTP presentes en el checkpoint).
- Soporte de cuantizacion NVFP4 para inferencia acelerada en hardware compatible.
- Idiomas soportados: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede procesar capturas de pantalla o fotos enviadas por el usuario junto con texto para resolver incidencias, siempre que la ventana de contexto del modelo base sea suficiente (no disponible en la ficha).
- Analisis de documentos e imagenes en produccion: extraccion de informacion de tickets, facturas o formularios escaneados combinando el codificador de vision con el decodificador cuantizado, con un footprint de ~8 GB que cabe en una sola GPU.
- Despliegue en GPU con FP4 nativo: servir el modelo con vLLM (`--quantization modelopt_fp4`) en hardware Blackwell para reducir memoria y aumentar throughput frente al BF16.
- Prototipado en estaciones de trabajo con VRAM limitada: usar la variante NVFP4 o las variantes MLX/GGUF para pruebas locales de modelos multimodales de 9B sin necesidad de un cluster.
- Evaluacion comparativa de cuantizaciones: el propio autor publica metricas KL y top-1 frente a BF16, lo que permite usar este checkpoint como referencia para medir el impacto de NVFP4 en tareas propias.
- Integracion en pipelines de transformers: al estar en formato safetensors y libreria transformers, puede cargarse directamente en aplicaciones Python existentes que ya usen el modelo base.
- Generacion de descripciones y etiquetado de imagenes a escala: el pipeline image-text-to-text permite tareas de captioning y clasificacion visual con un modelo de 9B cuantizado.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente al checkpoint BF16 (posiciones 256..510) en WikiText-2, Chat y textos held-out:

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 7,91 GB | 0,054187 | 90,35% | 0,022467 | 94,34% | 0,044970 | 91,27% | 0,040541 | 6/7 |
| Xylolabs NVFP4 (W4A4) | 7,91 GB | 0,124456 | 84,61% | 0,066961 | 90,33% | 0,110759 | 85,79% | 0,100726 | 6/7 |
| RTN NVFP4 (W4A16) mismo tamano | 7,91 GB | 0,114000 | 85,32% | 0,061199 | 90,49% | 0,095199 | 85,85% | 0,090133 | - |
| RTN NVFP4 (W4A4) mismo tamano | 7,91 GB | 0,181258 | 81,39% | 0,102968 | 87,05% | 0,166126 | 81,74% | 0,150117 | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 7,91 GB en disco; en inferencia hay que sumar activaciones, KV cache y overhead de runtime. Con cuantizacion NVFP4 y ventana de contexto moderada, cabe en GPUs de 12-16 GB; para contextos largos se recomienda 24 GB o mas.
- GPU recomendadas: hardware con soporte nativo de FP4 (generacion Blackwell, como B200/RTX 50) para aprovechar `modelopt_fp4`; en GPUs sin FP4 nativo la cuantizacion puede no ejecutarse a pleno rendimiento.
- Cabe en consumer GPU: si, en GPUs de 16 GB o superiores con soporte FP4; en GPUs Ampere/Ada sin FP4 nativo conviene usar las variantes GGUF o MLX publicadas por el mismo autor.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (comando indicado en la model card); variantes GGUF para llama.cpp/Ollama; variantes MLX para Apple Silicon; variante Tenstorrent-Tensix para hardware Tenstorrent.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-NVFP4 (este) | 9B | no disponible | NVFP4 (W4A16 / W4A4) | MIT | Hugging Face, safetensors; GGUF, MLX y Tenstorrent por separado |
| Ornith-1.5-9B (base, BF16) | 9B | no disponible | BF16 | MIT | Hugging Face |
| Ornith-1.5-9B-GGUF (Xylolabs) | 9B | no disponible | GGUF (multiples bit depths) | MIT | Hugging Face |
| Ornith-1.5-9B-MLX-8bit / 6bit / 4bit / 3bit (Xylolabs) | 9B | no disponible | MLX 8/6/4/3-bit | MIT | Hugging Face |

No se dispone de datos de benchmarks de modelos de terceros comparables en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de fidelidad medible frente al BF16: KL medio de 0,0405 en W4A16 y 0,1007 en W4A4, con top-1 agreement de 90,35% y 84,61% respectivamente en WikiText-2. En tareas sensibles a precision conviene validar con datos propios.
- El modo W4A4 degrada mas la calidad que W4A16; para produccion con requisitos de exactitud es preferible W4A16 salvo que el throughput sea critico.
- Requiere hardware con soporte FP4 para el camino `modelopt_fp4`; en GPUs sin FP4 nativo el rendimiento o la compatibilidad pueden verse comprometidos.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo base en la informacion proporcionada.
- El recuento de parametros (9B) proviene del nombre del modelo y no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Licencia MIT: permite uso comercial, pero se recomienda revisar LICENSE y NOTICE del repositorio por las modificaciones introducidas por Xylolabs.
- El modelo tiene un uso muy bajo en Hugging Face (99 descargas, 1 like) en el momento de la consulta; la validacion en produccion es limitada.
- No se dispone de informacion sobre la longitud de contexto del modelo base, lo que limita planificar casos de uso con contexto largo.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/Ornith-1.5-9B-NVFP4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Revision upstream: https://huggingface.co/ornith-ai/Ornith-1.5-9B/tree/489cb97981b8654bcfcf30ce1f94ed1b62e07b53
- Variante GGUF: https://huggingface.co/Xylolabs/Ornith-1.5-9B-GGUF
- Variante MLX-8bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-8bit
- Variante MLX-6bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-6bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-3bit
- Variante Tenstorrent-Tensix: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
