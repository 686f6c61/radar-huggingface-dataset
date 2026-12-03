# Xylolabs/Qwen3.5-2B-GGUF

## Resumen

Xylolabs/Qwen3.5-2B-GGUF es una colección de cuantizaciones GGUF del modelo Qwen3.5-2B, desarrollado originalmente por el equipo Qwen (Alibaba) y empaquetado por Xylolabs para su uso con llama.cpp. El modelo base es un decodificador de texto de aproximadamente 1.880 millones de parámetros (1,88 B) bajo licencia Apache 2.0, orientado a generación de texto conversacional. Esta ficha describe el paquete cuantizado, no los pesos originales en safetensors.

El interés de este repositorio reside en la variedad y granularidad de las cuantizaciones ofrecidas: desde BF16 (3,78 GB) hasta IQ2_XXS (0,77 GB), pasando por las familias K-quant e I-quant, además de matrices de importancia (imatrix) para las variantes IQ. Esto permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta CPUs, manteniendo en las cuantizaciones altas una fidelidad casi idéntica al BF16 (KL de 0,0006 y top-1 superior al 98 % en Q8_K_XL).

La relevancia actual del paquete es doble: por un lado, ofrece una ruta práctica para ejecutar un modelo de la familia Qwen3.5 en local con llama.cpp; por otro, la model card documenta explícitamente una migración de tensores (fusión a división de `ssm_beta`, `ssm_alpha` y `attn_qkv`) que obliga a usar versiones concretas de llama.cpp (b7990 o b12343 según el fichero), un detalle crítico para pipelines de despliegue reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador (detalles no disponibles; los tensores `ssm_*` sugieren componentes de estado espacial híbridos) |
| Parametros totales | 1.881.825.088 (1,88 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `-c 32768`) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q4_0, Q3_K_M, Q3_K_L, Q3_K_S, Q2_K, IQ4_XS, IQ4_NL, IQ3_M/S/XS/XXS, IQ2_M/S/XS/XXS (con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen3.5-2B. La model card del paquete GGUF indica que se trata de un "text decoder" y que los pesos excluyen el *vision tower* y el bloque MTP (multi-token prediction), lo que implica que el modelo original Qwen3.5-2B incorpora capacidades multimodales y decodificación especulativa mediante MTP, pero esta conversión GGUF solo conserva la parte textual. La presencia de tensores `ssm_beta`, `ssm_alpha` y `attn_qkv` (y sus variantes fusionadas `ssm_beta_alpha` y `attn_qkv_gate`) sugiere una arquitectura híbrida con componentes de espacio de estados (SSM) junto con atención, aunque no se confirma en la información proporcionada.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La model card únicamente documenta el proceso de cuantización: los pesos de referencia eran BF16 y la evaluación de fidelidad se realizó sobre WikiText-2, datos de chat y texto reservado (40/20/20 fragmentos de 512 tokens). Tampoco se detalla ninguna innovación técnica de entrenamiento más allá de la mencionada exclusión del bloque MTP.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta multi-turno: el ejemplo de la model card arranca el servidor con 32.768 tokens de contexto, lo que sugiere soporte para conversaciones largas.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su integración en servicios HTTP.
- Ejecución en llama.cpp sobre CUDA, Metal o CPU, según la model card.
- No incluye capacidades de visión en esta conversión (el *vision tower* fue excluido).
- No incluye decodificación especulativa MTP en esta conversión (el bloque MTP fue excluido).
- Soporte de *tool calling* / *function calling*: no disponible en la información.
- Capacidades multilingües: no disponibles en la información.

## Casos de uso

- Asistente conversacional local: desplegar la cuantización Q4_K_M (1,29 GB) en un portátil con GPU integrada o CPU para un chatbot de escritorio con llama.cpp, gracias al reducido tamaño y a la licencia Apache 2.0.
- Prototipado rápido en CI/CD: usar Q8_0 o Q6_K en runners con GPU modesta para validar prompts y flujos conversacionales antes de escalar a modelos mayores, aprovechando la compatibilidad con `llama-server` y endpoints.
- Servicio de atención al cliente de bajo coste: con `-c 32768` y la variante Q5_K_M (1,45 GB) se puede mantener contexto multi-turno en una sola GPU de consumo, adecuado para volúmenes moderados.
- Generación de texto en dispositivos edge: la variante IQ2_XXS (0,77 GB) permite ejecutar el modelo en hardware con menos de 1 GB de VRAM o en CPU, útil para aplicaciones empotradas con requisitos de latencia laxos.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas KL y top-1 por cuantización, lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantización en la calidad de salida.
- Filtrado y clasificación de texto por lotes: procesar grandes volúmenes de documentos con la variante Q4_0 (1,22 GB) en CPU, priorizando throughput sobre calidad máxima.
- Base para fine-tuning ligero: partir del BF16 GGUF (3,78 GB) o del modelo base original para adaptaciones con LoRA, dado que la licencia Apache 2.0 permite uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye métricas de fidelidad de cuantización respecto al BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 | 3,78 GB | referencia | referencia | referencia | referencia | referencia | referencia |
| Unsloth UD-Q8_K_XL | 2,83 GB | 0,000624 | 98,29 % | 0,000683 | 98,45 % | 0,000703 | 98,25 % |
| Q8_0 | 2,01 GB | 0,000994 | 98,13 % | 0,001150 | 98,10 % | 0,001549 | 96,94 % |
| Q6_K | 1,57 GB | 0,003009 | 96,81 % | 0,003536 | 96,92 % | 0,004490 | 95,61 % |
| Q5_K_M | 1,45 GB | 0,006627 | 95,60 % | 0,007707 | 95,22 % | 0,008852 | 93,98 % |
| Unsloth UD-Q4_K_XL | 1,34 GB | 0,015937 | 93,21 % | no disponible | no disponible | no disponible | no disponible |

Las métricas de las cuantizaciones inferiores a Q4_K_XL no están completas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del fichero GGUF más el contexto. Con Q4_K_M (1,29 GB) y 32.768 tokens de contexto se puede operar en torno a 2-3 GB de VRAM; con Q8_0 (2,01 GB) en torno a 3-4 GB.
- GPU recomendadas: cualquier GPU con soporte CUDA o Metal. Para Q8_0, una RTX 3060 de 12 GB o superior es holgada; para Q4_K_M basta una GTX 1650 de 4 GB o una GPU integrada con memoria compartida.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones. Las variantes IQ2 (0,77-0,86 GB) caben incluso en iGPU y en CPU.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), y por extensión cualquier frontend compatible con GGUF (Ollama, LM Studio, text-generation-webui). La model card solo documenta llama.cpp.
- Versiones mínimas de llama.cpp: los ficheros del 2026-12-01 usan tensores divididos (`ssm_beta`, `ssm_alpha`, `attn_qkv`) y requieren b7990 o superior; los ficheros anteriores usan tensores fusionados (`ssm_beta_alpha`, `attn_qkv_gate`) y requieren b12343 o superior.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de tareas para comparar directamente. A continuación se comparan características estructurales con alternativas de tamaño similar:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-GGUF | 1,88 B | no disponible | Apache 2.0 | GGUF | Solo decodificador de texto; sin vision ni MTP |
| Qwen/Qwen3.5-2B (base) | 1,88 B | no disponible | Apache 2.0 | safetensors | Incluye vision tower y bloque MTP |
| Alternativas de ~2 B | no disponible | no disponible | no disponible | no disponible | No se han identificado en la información proporcionada |

## Limitaciones y advertencias

- Esta conversión excluye el *vision tower* y el bloque MTP del modelo original: no esperar capacidades multimodales ni decodificación especulativa.
- La model card no documenta sesgos conocidos ni tasas de alucinación; al ser un modelo de 1,88 B, la fiabilidad en razonamiento complejo y matemáticas es previsiblemente inferior a la de modelos mayores, aunque no hay datos que lo confirmen.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado fuera del inglés sin evaluación previa.
- Longitud de contexto oficial no documentada; el valor de 32.768 del ejemplo es una configuración de servidor, no una especificación garantizada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-2B y las condiciones de atribución.
- Dependencia estricta de la versión de llama.cpp: usar una versión anterior a la indicada provocará fallos de carga por el cambio de tensores fusionados a divididos.
- El repositorio ocupa 29,1 GB por incluir todas las cuantizaciones; descargar solo el fichero necesario para evitar consumo de disco y ancho de banda.
- Las cuantizaciones por debajo de Q4 muestran degradación medible (KL creciente, top-1 descendente); para producción se recomienda Q5_K_M o superior.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- llama.cpp (commit de referencia para tensores divididos): https://github.com/ggml-org/llama.cpp/blob/fc0fe4004985d6749a7a05e250d161f9dbe41d65/src/llama-model.cpp#L7274-L7280
- llama.cpp (commit de referencia para tensores fusionados): https://github.com/ggml-org/llama.cpp/blob/3ba1ce0e28d991800e1585b7d3533f77213939d6/src/models/qwen35.cpp#L81-L94
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
