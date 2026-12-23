# Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4

## Resumen

Qwen3-VL-30B-A3B-Instruct-NVFP4 es una cuantizacion en formato NVFP4 (W4A16) del modelo multimodal Qwen/Qwen3-VL-30B-A3B-Instruct, publicada por Xylolabs. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con capacidad vision-language, pensado para tareas de image-text-to-text conversacionales. La cuantizacion reduce el peso del repositorio a 19,173 GB en 4 shards, aplicando OBS/GPTQ sobre las 48 capas decoder MoE (192 lineales de atencion y 18.432 lineales de expertos), mientras que los pesos de vision, los routers MoE, embeddings, norms y `lm_head` permanecen en BF16.

El modelo es relevante porque permite ejecutar un MoE vision-language de gran tamano con pesos de 4 bits en hardware NVIDIA moderno compatible con NVFP4, manteniendo una divergencia KL media de 0,019257 frente a BF16 y un 94,51 % de acuerdo top-1 en las pruebas del autor. Sin embargo, la propia model card advierte de que esta build puede perder mucha precision en vLLM y SGLang debido a escalas guardadas por separado que vLLM fusiona, y recomienda usar el modelo original hasta que se publique una version corregida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL MoE (vision-language, transformer con mezcla de expertos) |
| Parametros totales | No disponible de forma verificada (el ID indica 30B-A3B, dato sin verificar) |
| Parametros activos | No disponible de forma verificada (el ID indica A3B, dato sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (W4A16, `nvfp4-pack-quantized`, `compressed-tensors`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 19,173 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-30B-A3B-Instruct, un modelo vision-language con arquitectura MoE. La cuantizacion de Xylolabs aplica OBS/GPTQ a todas las capas decoder MoE del modelo (48 capas, con 192 lineales de atencion y 18.432 lineales de expertos) en formato NVFP4 con activaciones en 16 bits (W4A16). Los pesos del modulo de vision (`model.visual.*`), los 48 routers MoE (`mlp.gate`), los embeddings, las normas y el `lm_head` se mantienen en BF16, lo que preserva la precision en las partes mas sensibles del modelo.

No se proporcionan datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre innovaciones tecnicas especificas mas alla de la propia cuantizacion. La evaluacion de precision se realizo en NVIDIA H200 con PyTorch y `transformers` en modo W4A16, comparando frente a BF16 sobre WikiText-2, chat y texto held-out.

## Capacidades

- Generacion de texto e image-text-to-text conversacional (pipeline `image-text-to-text`).
- Procesamiento de imagenes y texto combinados (vision-language).
- Razonamiento y conversacion multi-turno (etiqueta `conversational`).
- Arquitectura MoE con activacion dispersa de expertos.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Descripcion y analisis de imagenes en produccion: el modelo puede recibir imagenes y texto para generar descripciones, responder preguntas sobre el contenido visual o extraer informacion, aprovechando su naturaleza vision-language.
- Asistentes conversacionales multimodales: integrable en interfaces de chat que combinan texto e imagenes, con soporte de conversacion multi-turno.
- Procesamiento de documentos con imagenes: extraccion de informacion de capturas, graficos o figuras dentro de flujos de automatizacion documental.
- Evaluacion de modelos cuantizados: util como referencia para medir el impacto de NVFP4 frente a BF16 en tareas de vision-language, dado que el autor publica metricas de divergencia KL y acuerdo top-1.
- Despliegue con ahorro de memoria en GPUs NVIDIA compatibles con NVFP4: permite servir un MoE vision-language de gran tamano con un peso de 19,173 GB, reduciendo requisitos de VRAM frente a BF16.
- Investigacion en cuantizacion W4A16 con `compressed-tensors`: el repositorio incluye `BENCHMARKS.md`, `accuracy-by-size.csv` y `MANIFEST`, utiles para estudios comparativos de cuantizacion.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Metrica | Valor |
|---|---|
| Tamano | 19,173 GB |
| WikiText-2 KL | 0,022472 |
| Chat KL | 0,017271 |
| Held-out KL | 0,018028 |
| Mean KL | 0,019257 |
| Mean top-1 | 94,51 % |
| Answer check | 31/33 |

Medido en NVIDIA H200 con PyTorch y `transformers` en modo W4A16. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 19,173 GB en 4 shards; se requiere al menos esa cantidad de memoria para cargar los pesos, mas overhead de activaciones y KV cache (no disponible de forma exacta).
- GPU recomendadas: NVIDIA H200 (usada por el autor para las mediciones); hardware NVIDIA compatible con NVFP4.
- Cabe en GPU consumer: no disponible en la informacion proporcionada.
- Opciones de despliegue: el autor menciona vLLM y SGLang, pero advierte de que esta build puede perder mucha precision en ambos; tambien se evaluo con PyTorch y `transformers` (W4A16). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4 | No disponible verificado (ID: 30B-A3B) | No disponible | NVFP4 W4A16 | Apache 2.0 | Build cuantizada; advierte de perdida de precision en vLLM/SGLang |
| Qwen/Qwen3-VL-30B-A3B-Instruct | No disponible verificado (ID: 30B-A3B) | No disponible | BF16 (original) | Apache 2.0 | Modelo base recomendado por el autor mientras no haya build corregida |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte explicitamente de que esta build puede perder mucha precision en vLLM y SGLang porque algunas capas se guardaron con escalas separadas que vLLM fusiona; recomienda usar el modelo original hasta que se publique una build corregida.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible.
- Longitud de contexto: no disponible.
- Licencia Apache 2.0 (heredada del modelo base), permisiva para uso comercial con las obligaciones de atribucion correspondientes.
- El recuento de parametros del ID (30B-A3B) no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- La cuantizacion introduce divergencia frente a BF16 (Mean KL 0,019257, Mean top-1 94,51 %), lo que puede afectar tareas sensibles a la precision.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Instruct
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- MANIFEST: https://huggingface.co/Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4/blob/main/MANIFEST
- LICENSE: https://huggingface.co/Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4/blob/main/NOTICE
