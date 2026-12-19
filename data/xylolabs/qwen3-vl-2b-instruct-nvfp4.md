# Xylolabs/Qwen3-VL-2B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen3-VL-2B-Instruct-NVFP4 es una version cuantizada en NVFP4 del modelo multimodal Qwen3-VL-2B-Instruct de Qwen (Alibaba). Se trata de un modelo vision-language de 2.000 millones de parametros que procesa entradas de imagen y texto y genera respuestas de texto, orientado a tareas conversacionales con soporte de imagenes. La cuantizacion la ha realizado Xylolabs mediante GPTQ/OBS en formato `compressed-tensors` con esquema NVFP4 (W4A16), reduciendo el peso del repositorio a 2,302 GB.

El modelo base pertenece a la familia Qwen3-VL, disenada para tareas de comprension visual, razonamiento multimodal y generacion de texto asistida por imagenes. Esta variante cuantizada mantiene en BF16 las capas criticas (pesos de vision `model.visual.*`, capa 0 del decoder, embeddings, normas y `lm_head`), mientras que las capas 1 a 27 del decoder se cuantizan a 4 bits con escalas en FP4. El resultado es un checkpoint de ~2,3 GB pensado para despliegue en GPU con soporte de NVFP4, con una degradacion medida de KL media de 0,0258 frente al modelo BF16.

Su relevancia actual radica en que permite ejecutar un modelo vision-language de 2B en hardware con capacidad FP4 (por ejemplo, GPUs Blackwell o H200 con kernels compatibles), reduciendo la huella de memoria y facilitando el despliegue en entornos con restricciones de VRAM sin renunciar a las capacidades multimodales del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (qwen3_vl) |
| Parametros totales | 2B (modelo base Qwen3-VL-2B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16, `compressed-tensors`, `nvfp4-pack-quantized`); vision, capa 0, embeddings, normas y `lm_head` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1 shard, 2,302 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-VL del checkpoint Qwen/Qwen3-VL-2B-Instruct (commit `89644892e4d8`), un transformer multimodal con un encoder de vision (`model.visual.*`) y un decoder de lenguaje de 28 capas (capas 0 a 27). La cuantizacion aplicada por Xylolabs emplea GPTQ con optimizacion OBS sobre las capas 1 a 27 del decoder, en esquema NVFP4 con pesos de 4 bits y activaciones de 16 bits (W4A16), empaquetados mediante `compressed-tensors`. Las capas de vision, la capa 0, los embeddings, las normas y la cabeza de salida (`lm_head`) permanecen en BF16 para preservar la calidad en las partes mas sensibles del modelo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. La model card de esta variante solo documenta el proceso de cuantizacion y las metricas de degradacion frente al BF16, no el entrenamiento del modelo original.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `image-text-to-text`).
- Comprension de imagenes y respuesta a preguntas visuales (VQA).
- Razonamiento multimodal combinando texto e imagen como entrada.
- Capacidades de codigo y matematicas heredadas del modelo base Qwen3-VL-2B-Instruct (no verificadas en esta variante cuantizada).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, audio, etc.): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente visual para atencion al cliente: el modelo puede recibir capturas de pantalla o fotos de productos junto con texto del usuario y generar respuestas contextuales, aprovechando su naturaleza image-text-to-text y su tamano reducido para despliegues de bajo coste.
- Extraccion de informacion de documentos escaneados: al procesar imagenes de facturas, tickets o formularios, el modelo puede transcribir y estructurar los datos en texto, integrándose en pipelines de automatizacion documental.
- Accesibilidad: descripcion automatica de imagenes para usuarios con discapacidad visual, generando texto alternativo en aplicaciones web o moviles con latencia baja gracias al tamano de 2B.
- Moderacion de contenido visual: clasificacion y descripcion de imagenes subidas por usuarios para detectar contenido no permitido, con la ventaja de un checkpoint de 2,3 GB desplegable en GPUs modestas con soporte NVFP4.
- Asistente de compras o e-commerce: analisis de fotos de productos para responder preguntas sobre caracteristicas, compatibilidad o comparativas, integrado en chatbots de tienda.
- Prototipado de aplicaciones multimodales en investigacion: servir como modelo de referencia cuantizado para experimentar con tecnicas de inferencia FP4 en GPUs Blackwell/H200 sin necesidad de un modelo de mayor tamano.
- Analisis de imagenes medicas o tecnicas de baja complejidad: apoyo en la descripcion de imagenes y generacion de informes preliminares en entornos donde el modelo base BF16 no cabe por restricciones de memoria.

## Benchmarks y rendimiento

La model card proporciona metricas de degradacion de la cuantizacion frente al modelo BF16, medidas en NVIDIA H200 con PyTorch y `transformers` (W4A16):

| Metrica | Valor |
|---|---|
| Tamano | 2,302 GB |
| WikiText-2 KL | 0,022926 |
| Chat KL | 0,025818 |
| Held-out KL | 0,028749 |
| Mean KL | 0,025831 |
| Mean top-1 | 93,01% |
| Answer check | 29/33 |

La model card menciona tambien una comparacion con el baseline `Q4_K_M` estandar (0,43x mean KL) y detalles de W4A4 en `BENCHMARKS.md`, pero no se incluyen en la informacion disponible los numeros completos de esa comparativa. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 2,302 GB en disco; en inferencia W4A16 se requiere ademas memoria para activaciones, cache KV y overhead de runtime, aunque no se proporciona una cifra exacta en la informacion disponible.
- GPU recomendadas: NVIDIA H200 (utilizada para las mediciones de precision de la model card). El esquema NVFP4 requiere GPUs con soporte de operaciones FP4, tipicamente arquitectura Blackwell (B100/B200) o kernels compatibles en H200.
- Compatibilidad con GPU de consumo: no disponible; el formato NVFP4 no es ejecutable de forma nativa en GPUs consumer convencionales (RTX 4090, etc.) sin kernels especificos, y la model card no documenta soporte para ellas.
- Opciones de despliegue: `transformers` con `compressed-tensors` (documentado en la model card). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-2B-Instruct-NVFP4 | 2B | no disponible | NVFP4 (W4A16) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-2B-Instruct (base) | 2B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Baseline Q4_K_M citado en la model card | 2B | no disponible | Q4_K_M | Apache 2.0 | no disponible |

La comparativa se limita al modelo base y al baseline Q4_K_M mencionado en la model card, ya que no se dispone de datos de rendimiento de otros modelos de la misma categoria en la informacion proporcionada. La ventaja documentada de esta variante es un mean KL de 0,025831 frente al BF16, con un tamano de 2,302 GB.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: mean KL de 0,025831 y mean top-1 de 93,01% frente al BF16; el answer check es 29/33, lo que indica que algunas respuestas difieren del modelo original.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion en la model card; al ser un modelo de 2B, la tendencia a alucinar puede ser mayor que en modelos de mayor tamano.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0, heredada del modelo base, permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El formato NVFP4 requiere hardware y kernels especificos (documentado en H200); no hay evidencia de soporte en GPUs consumer ni en runtimes como llama.cpp u Ollama, lo que limita su portabilidad.
- El alcance del recuento de parametros no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.
- La model card no documenta el entrenamiento del modelo base ni sus datos, por lo que no se puede evaluar la composicion del dataset original.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- MANIFEST: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-NVFP4/blob/main/MANIFEST
- LICENSE: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-NVFP4/blob/main/NOTICE
