# Xylolabs/Qwen2.5-VL-7B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-VL-7B-Instruct-NVFP4 es una cuantizacion NVFP4 del modelo multimodal Qwen2.5-VL-7B-Instruct de Alibaba Qwen, publicada por Xylolabs. Se trata de una variante de pesos de 4 bits con esquema W4A16 (pesos en FP4, activaciones en BF16) generada con NVIDIA ModelOpt, pensada para servir el modelo en vLLM, TensorRT-LLM y CUDA. El objetivo es reducir la huella de memoria del modelo base (7B parametros, vision-language) sin degradar apreciablemente la calidad: el repo ocupa 7,2 GB y la divergencia KL media frente a BF16 es de 0,02217 con un 93,27 % de acuerdo top-1.

La relevancia de esta ficha radica en que permite ejecutar un modelo vision-language de 7B en GPUs consumer de 16 GB de VRAM, algo inviable con los pesos en BF16 (que rondarian los 15 GB solo de pesos). El modelo base Qwen2.5-VL-7B-Instruct es un transformer multimodal con encoder de vision y decoder de lenguaje, con ventana de contexto de 32K tokens y soporte para entrada de imagen y texto, orientado a tareas de comprension visual, OCR, grounding y conversacion multi-turno.

Al ser una cuantizacion derivada, hereda las capacidades del modelo base: generacion de texto, razonamiento, codigo, matematicas y comprension de imagenes. La licencia es Apache 2.0, igual que el modelo original. No se dispone de datos publicados sobre idiomas soportados ni sobre benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (encoder de vision + decoder de lenguaje Qwen2.5-VL) |
| Parametros totales | 7B (modelo base Qwen2.5-VL-7B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun el comando de servicio del autor) |
| Tipos de cuantizacion | NVFP4 (W4A16, group size 16) en 196 proyecciones del decoder; encoder de vision, sesgos, embeddings, norms y lm_head en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 7,2 GB, dos shards) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-VL-7B-Instruct es un transformer multimodal compuesto por un encoder de vision y un decoder de lenguaje de 7B parametros. La cuantizacion de Xylolabs aplica NVFP4 con esquema W4A16 y group size 16 a las 196 proyecciones del decoder de lenguaje; los 390 tensores del encoder de vision, los sesgos de atencion, los token embeddings, las normas y el lm_head permanecen en BF16. Esta decision preserva la precision en las capas mas sensibles del pipeline multimodal (vision y proyeccion de salida) mientras comprime el grueso computacional del decoder.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada. La cuantizacion se realizo con NVIDIA ModelOpt y esta orientada a inferencia en vLLM, TensorRT-LLM y CUDA. El autor publica metricas de fidelidad frente a BF16: divergencia KL media de 0,02217 sobre 80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens, con un 93,27 % de acuerdo top-1. La perplejidad servida en vLLM en una DGX Spark es 14,4 en WikiText-2 y 10,6 en held-out, frente a 14,2 y 10,5 en BF16.

## Capacidades

- Generacion de texto y razonamiento en conversaciones multi-turno.
- Comprension de imagenes y texto (pipeline image-text-to-text): descripcion, VQA, OCR y analisis visual.
- Generacion de codigo y matematicas (heredadas del modelo base Qwen2.5-VL-7B-Instruct).
- Soporte de tool calling y function calling (heredado del modelo base Instruct).
- Capacidades de agente y razonamiento multi-paso (heredadas del modelo base).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, fotos de producto, documentos) gracias a la ventana de 32K tokens y al encoder de vision en BF16.
- OCR y extraccion de datos de documentos: procesar facturas, tickets o formularios escaneados y devolver campos estructurados; la cuantizacion NVFP4 mantiene el encoder de vision en BF16, lo que preserva la calidad de lectura.
- Analisis de imagenes en produccion con GPU consumer: al ocupar 7,2 GB de pesos, cabe en GPUs de 16 GB, lo que permite desplegar VQA o moderacion visual en infraestructura de bajo coste.
- Asistentes de codigo con entrada visual: interpretar diagramas, capturas de error o interfaces y generar codigo o explicaciones, aprovechando el soporte de tool calling del modelo base.
- Pipelines de agentes con vision: integrar el modelo en flujos multi-paso donde el agente recibe imagenes y texto y decide acciones mediante function calling.
- Prototipado e investigacion en vLLM: servir el modelo con `vllm serve` para evaluar calidad multimodal con una huella de memoria reducida frente a BF16.
- Clasificacion y etiquetado visual a gran escala: procesar lotes de imagenes con prompts estructurados para generar descripciones o etiquetas, con throughput superior al de BF16 gracias a la reduccion de ancho de banda de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica metricas de fidelidad de la cuantizacion frente a BF16:

| Metrica | Xylolabs NVFP4 (W4A16) | BF16 |
|---|---|---|
| Tamano | 7,20 GB | no disponible |
| WikiText-2 KL | 0,02004 | - |
| Chat KL | 0,03017 | - |
| Held-out KL | 0,01630 | - |
| Mean KL | 0,02217 | - |
| Top-1 agreement | 93,27 % | - |
| WikiText-2 perplexity (vLLM, DGX Spark) | 14,4 | 14,2 |
| Held-out perplexity (vLLM, DGX Spark) | 10,6 | 10,5 |

## Requisitos de hardware

- VRAM estimada: 7,2 GB de pesos mas 1,9 GB de cache para un contexto de 32K; el autor recomienda planificar una GPU de 16 GB contando con los buffers de vLLM.
- GPU recomendadas: NVIDIA DGX Spark (donde el autor verifico el arranque con vLLM 0.35.0rc1.dev499); cualquier GPU con soporte NVFP4 y al menos 16 GB de VRAM.
- Cabe en GPU consumer: si, en GPUs de 16 GB o superiores con soporte de FP4 (por ejemplo, generaciones recientes de NVIDIA con tensor cores FP4).
- Opciones de despliegue: vLLM (comando de inicio del autor: `vllm serve Xylolabs/Qwen2.5-VL-7B-Instruct-NVFP4 --dtype bfloat16 --max-model-len 32768 --gpu-memory-utilization 0.8`), TensorRT-LLM y CUDA.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-VL-7B-Instruct-NVFP4 | 7B | 32K | NVFP4 (W4A16) | Apache 2.0 | Hugging Face, 347 descargas |
| Qwen/Qwen2.5-VL-7B-Instruct (BF16) | 7B | 32K | BF16 | Apache 2.0 | Hugging Face (modelo base) |
| Otras cuantizaciones del mismo base (GPTQ, AWQ, GGUF) | 7B | 32K | 4/8 bits | Apache 2.0 | no disponible en la informacion proporcionada |

El modelo base BF16 es la referencia directa; la variante NVFP4 reduce el tamano a 7,2 GB con una degradacion de perplejidad de aproximadamente 0,1-0,2 puntos. No se dispone de datos de otras alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar el modelo base Qwen2.5-VL, arrastra los sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: presente como en cualquier LLM; las metricas de fidelidad de la cuantizacion (93,27 % top-1) indican una pequena perdida adicional frente a BF16.
- Limitaciones de contexto o idioma: la ventana es de 32K tokens; los idiomas soportados no estan documentados en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, con las obligaciones de atribucion y aviso de licencia correspondientes.
- Caveat de produccion: el autor reemplazo ambos shards de pesos el 2026-12-23 porque las capas que vLLM fusiona comparten una escala; hay que redescargar si se tiene una copia anterior.
- La cuantizacion NVFP4 requiere hardware con soporte FP4 y un runtime compatible (vLLM, TensorRT-LLM o CUDA); no es portable a runtimes que no soporten este formato.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-VL-7B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-vl-7b-instruct-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-VL-7B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-VL-7B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
