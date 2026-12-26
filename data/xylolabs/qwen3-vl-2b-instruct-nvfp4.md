# Xylolabs/Qwen3-VL-2B-Instruct-NVFP4

## Resumen

Qwen3-VL-2B-Instruct-NVFP4 es una cuantizacion en formato NVFP4 del modelo multimodal Qwen3-VL-2B-Instruct de Qwen (Alibaba), publicada por Xylolabs. Se trata de un modelo vision-language de 2B de parametros que acepta imagen y texto como entrada y genera texto, cuantizado a 4 bits con esquema W4A16 (pesos en 4 bits, activaciones en 16 bits) mediante OBS/GPTQ y el formato `compressed-tensors` de vLLM.

La relevancia de esta version esta en el ahorro de memoria: el checkpoint completo ocupa 2.30 GB en un unico shard, frente al modelo original en BF16, lo que permite servir un modelo multimodal con ventana de 32 768 tokens en GPUs de gama media o en equipos con memoria unificada como el NVIDIA DGX Spark. Ademas, el autor publica metricas de degradacion respecto a BF16 (KL media de 0.03602 y 91.56 % de acuerdo top-1 sobre 159 ventanas de 512 tokens), algo poco habitual en checkpoints cuantizados.

La cuantizacion solo afecta a las capas del decodificador 1 a 27. Los pesos de vision (`model.visual.*`), la capa 0, embeddings, normas y `lm_head` se mantienen en BF16, lo que preserva la fidelidad del encoder visual. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language Qwen3-VL (encoder visual + decodificador) con cuantizacion NVFP4 W4A16 en capas 1-27 |
| Parametros totales | 2B (heredados del modelo base Qwen3-VL-2B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens (en la configuracion de servicio recomendada con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 W4A16 (`compressed-tensors`, `nvfp4-pack-quantized`); pesos de vision, capa 0, embeddings, normas y `lm_head` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`compressed-tensors`), 1 shard, 2.30 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-2B-Instruct es un transformer multimodal de la familia Qwen3-VL: un encoder visual que procesa imagenes junto a un decodificador de lenguaje que atiende sobre los tokens visuales y de texto. Esta publicacion no reentrena el modelo, sino que aplica cuantizacion post-entrenamiento con observacion/OBS y GPTQ sobre las capas del decodificador 1 a 27, empaquetando los pesos en NVFP4 con escalas por bloque.

Segun la model card, la cuantizacion usa escalas compartidas entre las capas que vLLM fusiona (actualizacion de 2026-12-22), de modo que las metricas reportadas corresponden a las escalas que vLLM aplica realmente. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, numero de tokens, composicion ni si hubo RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno con entrada de imagen y texto (pipeline `image-text-to-text`).
- Comprension de imagenes: descripcion, respuesta a preguntas visuales y extraccion de informacion de capturas o documentos.
- Razonamiento visual y seguir instrucciones complejas en el contexto visual.
- Generacion de codigo y respuestas de estilo instructivo, dado que es la variante Instruct del modelo.
- Capacidad multilingue: no disponible (los idiomas no estan declarados en la model card).
- Tool calling / function calling y comportamiento de agente: no disponible como dato verificado; depende de las capacidades del modelo base Qwen3-VL-2B-Instruct y no se documenta en esta ficha.
- Ventana de contexto de 32 768 tokens para prompts largos o multiples imagenes.

## Casos de uso

- Atencion al cliente con entrada de imagen: el modelo puede recibir capturas de pantalla, fotos de tickets o errores de aplicacion y responder en conversacion multi-turno aprovechando una ventana de 32 768 tokens para mantener el historial.
- Extraccion de datos de documentos escaneados: OCR semantico de facturas, formularios y recibos con salida estructurada, ejecutado en local sobre una GPU de gama media gracias a los 2.30 GB del checkpoint.
- Accesibilidad y descripcion de imagenes: generacion de descripciones en castellano para catalogo de producto o redes sociales en un pipeline por lotes.
- Asistente visual en el borde: despliegue en equipos con memoria unificada (DGX Spark) o GPUs consumer para prototipos de asistente de camara o de escritorio.
- Soporte de QA sobre manuales tecnicos: ingesta de paginas de manual con diagramas y preguntas del operario sobre componentes, con el modelo como componente de un RAG multimodal.
- Automatizacion de tareas de QA visual: clasificacion y verificacion de capturas de UI en pipelines de CI/CD para detectar regresiones visuales y describir la diferencia.

## Benchmarks y rendimiento

Las metricas publicadas comparan la cuantizacion NVFP4 con el modelo BF16 sobre 80 ventanas de WikiText-2, 39 de chat y 40 held-out, todas de 512 tokens, usando las escalas que aplica vLLM.

| Metrica | Xylolabs NVFP4 (W4A16) |
|---|---|
| Tamano | 2.30 GB |
| WikiText-2 KL | 0.03197 |
| Chat KL | 0.03720 |
| Held-out KL | 0.03888 |
| Mean KL | 0.03602 |
| Top-1 agreement | 91.56 % |
| Answers | 6/7 (BF16: 6/7) |

| Servido en vLLM | Precision | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 19.3 | 15.7 |
| BF16, NVIDIA DGX Spark | - | 18.8 | 15.0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 2.30 GB; con KV cache y overhead de vLLM se recomienda reservar al menos 4-6 GB para contexto moderado y mas para los 32 768 tokens completos.
- GPU recomendadas: NVIDIA DGX Spark (unico entorno verificado en la model card, con `--gpu-memory-utilization 0.8` para compartir memoria con la CPU); GPUs NVIDIA con soporte de NVFP4 y vLLM 0.35.0rc1.dev1031 o superior.
- Cabe en GPU consumer: si, en GPUs NVIDIA con suficiente memoria (8 GB o mas) y soporte del backend `compressed-tensors`; no se ha verificado en la informacion proporcionada.
- Opciones de despliegue: vLLM con `--quantization compressed-tensors` (verificado en la model card). Otras opciones como llama.cpp, Ollama o TGI no estan documentadas para este formato.
- Latencia y throughput: no disponible. No se publican cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3-VL-2B-Instruct-NVFP4 | 2B | 32 768 | NVFP4 W4A16 (2.30 GB) | Apache 2.0 | Hugging Face, 255 descargas |
| Qwen/Qwen3-VL-2B-Instruct (base) | 2B | no disponible en esta ficha | BF16 | Apache 2.0 | Hugging Face (modelo base oficial) |
| Otros VP4 / cuantizados de la misma familia | no disponible | no disponible | NVFP4, GPTQ | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida medible de calidad: perplejidad 19.3 frente a 18.8 en WikiText-2, KL media 0.03602 y 91.56 % de acuerdo top-1 con BF16. Para tareas sensibles a la precision, conviene validar con el BF16.
- El modelo tiene 2B de parametros: es un modelo pequeno, con una capacidad limitada de razonamiento complejo frente a modelos mucho mayores. Riesgo de alucinacion en preguntas factuales y sobre detalles finos de imagenes.
- Los idiomas soportados no estan declarados en la model card; no hay garantia documentada de cobertura multilingue en la cuantizacion.
- La cuantizacion solo cubre las capas 1-27 del decodificador y depende de vLLM y `compressed-tensors`; puede no ser portable a otros motores de inferencia.
- El unico entorno verificado es NVIDIA DGX Spark con vLLM 0.35.0rc1.dev1031; no hay datos de funcionamiento en otros backends ni en GPU consumer.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE. El modelo base es de Qwen (Alibaba).
- Los pesos se sustituyeron el 2026-12-22 (escalas compartidas en capas fusionadas por vLLM); checkpoints descargados antes de esa fecha pueden dar resultados distintos.
- La model card advierte de que el recuento de parametros no esta verificado y que no se debe inferir el tamano de los pesos ni la VRAM a partir de el; las cifras de memoria indicadas aqui proceden del tamano real del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-2b-instruct-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- Grafica de KL media: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-NVFP4/blob/main/accuracy-mean-kl-dark.png
- Grafica de acuerdo top-1: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-NVFP4/blob/main/accuracy-top1-dark.png
