# Xylolabs/Qwen3-VL-4B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen3-VL-4B-Instruct-NVFP4 es una cuantización W4A16 en formato NVFP4 del modelo Qwen/Qwen3-VL-4B-Instruct, un modelo de visión y lenguaje (image-text-to-text) de alrededor de 4.000 millones de parámetros. Lo publica Xylolabs como proyecto comunitario independiente, sin afiliación con Tenstorrent, y está pensado para servirse directamente desde vLLM con el backend `compressed-tensors`.

El problema que resuelve es el de llevar un modelo de visión y lenguaje de 4B a un espacio de memoria reducido: los pesos ocupan 3,65 GB (3,7 GB en el repositorio), frente a los alrededor de 8 GB de una versión BF16 equivalente. Las capas vision, embeddings, normas y LM head se mantienen en BF16, de modo que solo los pesos lineales del decoder se cuantizan. La licencia heredada es Apache 2.0, lo que facilita su uso comercial.

Es relevante por la combinación de tamaño y ventana de contexto: soporta hasta 32.768 tokens según la guía de despliegue, con una caché de 4,8 GB para ese contexto y un objetivo de GPU de 12 GB. La cuantización reporta una divergencia KL media de 0,03268 y una concordancia top-1 del 93,03 % frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (vision-language transformer) con cuantizacion NVFP4 en pesos lineales y capas vision, embeddings, norms y LM head en BF16 |
| Parametros totales | Aproximadamente 4.000 millones (denominacion 4B del modelo base; recuento no verificado en el repositorio) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens (segun el comando `vllm serve --max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 W4A16 con `compressed-tensors`; tambien existen versiones GGUF, MLX y para Tenstorrent Tensix de la misma familia |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-VL-4B-Instruct) |
| Formato de pesos | `safetensors` (repositorio de 3,7 GB; 3,65 GB de pesos) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint Qwen/Qwen3-VL-4B-Instruct (revision `ebb281ec70b0`), no un entrenamiento nuevo. La arquitectura es la de un vision-language model de tipo transformer: un codificador de visión que produce tokens de imagen junto con un decoder de lenguaje, y la inferencia se expone como pipeline `image-text-to-text`. El proceso de cuantización de Xylolabs aplica NVFP4 en formato W4A16 a los pesos lineales, manteniendo en BF16 las capas de visión, los embeddings, las normas y la cabeza de salida (LM head). Según la model card, las capas que vLLM fusiona comparten una única escala, detalle relevante para la exactitud del checkpoint y que obligó a reemplazar `model.safetensors` el 23 de diciembre de 2026.

No se dispone de datos sobre corpus de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO del modelo base en la información proporcionada. Sí hay una evaluación de fidelidad frente a BF16: divergencia KL y concordancia top-1 medidas sobre 80 ventanas de WikiText-2, 39 ventanas de chat y 40 ventanas reservadas, de 512 tokens cada una, usando las escalas de peso que aplica vLLM. Los resultados fueron una KL media de 0,03268 y un top-1 del 93,03 %, y la perplejidad en WikiText-2 pasó de 16,0 (BF16) a 16,6 (NVFP4) en una NVIDIA DGX Spark. La ejecución de referencia empleó vLLM `0.35.0rc1.dev499`.

## Capacidades

- Generación de texto conversacional a partir de entradas de imagen y texto (pipeline `image-text-to-text`).
- Comprensión de imágenes combinada con instrucciones en lenguaje natural, propia de la familia Qwen3-VL.
- Razonamiento multimodal con ventana de hasta 32.768 tokens, lo que permite introducir várias imágenes y contexto largo en una misma petición.
- Cuantización NVFP4 con capas sensibles preservadas en BF16 (visión, embeddings, normas y LM head) para minimizar la pérdida de calidad.
- Compatibilidad con servidores de inferencia que soportan `compressed-tensors`, en particular vLLM.
- Disponibilidad de variantes hermanas en GGUF, MLX y Tenstorrent Tensix para otros entornos de ejecución.
- No se ha documentado en la información disponible soporte de tool calling, function calling ni modos de razonamiento específicos.

## Casos de uso

- Procesamiento de documentos escaneados: el modelo recibe la imagen de una página junto con una instrucción de extracción y devuelve el texto o los campos estructurados. La ventana de 32K permite encadenar varias páginas en una sola petición.
- Asistencia visual en aplicaciones de escritorio: con pesos de 3,65 GB y un objetivo de GPU de 12 GB, se puede levantar en estaciones con una tarjeta consumer y ofrecer descripción de capturas o de elementos de interfaz.
- Moderación de contenido visual: clasifica imágenes acompañadas de texto en flujos de revisión, donde la cuantización reduce el coste por instancia frente a BF16.
- Búsqueda y etiquetado de catálogos de productos: se generan descripciones, atributos y palabras clave a partir de fotos y de un breve prompt, usando el modelo servido en vLLM para procesar lotes.
- Punto de entrada para despliegues en hardware de memoria limitada: la combinación de NVFP4 con capas en BF16 permite servir el modelo en GPUs de 12 GB o en equipos como la NVIDIA DGX Spark citada en la evaluación, sin cambiar el pipeline de aplicación.
- Prototipado de asistentes accesibles: un asistente que describe el entorno a partir de la cámara y responde preguntas del usuario, con la ventaja de que la licencia Apache 2.0 permita distribución comercial.
- Comparación de calidad de cuantizaciones: los ficheros `BENCHMARKS.md` y `accuracy-by-size.csv` permiten usar este checkpoint como referencia para decidir entre NVFP4, GGUF o MLX según el presupuesto de memoria.

## Benchmarks y rendimiento

Los únicos datos disponibles son de fidelidad frente a BF16 y de perplejidad. No hay resultados publicados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información proporcionada.

| Metrica (frente a BF16) | Xylolabs NVFP4 (W4A16) |
|---|---|
| Tamano de pesos | 3,65 GB |
| KL WikiText-2 (80 ventanas de 512 tokens) | 0,02969 |
| KL chat (39 ventanas de 512 tokens) | 0,03583 |
| KL reservado (40 ventanas de 512 tokens) | 0,03251 |
| KL media | 0,03268 |
| Concordancia top-1 | 93,03 % |

| Servido en vLLM (NVIDIA DGX Spark) | Modo | Perplejidad WikiText-2 | Perplejidad reservada |
|---|---|---:|---:|
| Xylolabs NVFP4 | solo pesos (weights only) | 16,6 | 13,2 |
| BF16 | - | 16,0 | 12,9 |

## Requisitos de hardware

- Pesos: 3,7 GB en disco/repositorio (3,65 GB de pesos NVFP4).
- Caché KV: 4,8 GB para un contexto de 32K tokens, según la model card.
- VRAM recomendada: alrededor de 12 GB de GPU, sumando pesos, caché y los búferes propios de vLLM.
- Cabe en GPUs consumer de 12 GB o superiores; con cuantizaciones GGUF o menores podría reducirse más, pero esos datos no figuran en la información disponible.
- Hardware de referencia empleado por el autor: NVIDIA DGX Spark con vLLM `0.35.0rc1.dev499`.
- Opciones de despliegue documentadas: vLLM (`vllm serve Xylolabs/Qwen3-VL-4B-Instruct-NVFP4 --quantization compressed-tensors --max-model-len 32768 --gpu-memory-utilization 0.8`). Para otros motores existen lanzamientos hermanos GGUF y MLX, aunque no se detalla aquí su compatibilidad con llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Calidad declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-4B-Instruct-NVFP4 | ~4B | 32K | NVFP4 W4A16, safetensors (3,65 GB) | KL media 0,03268, top-1 93,03 % vs BF16 | Apache 2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-VL-4B-Instruct (BF16) | ~4B | No disponible en esta informacion | BF16, safetensors (~8 GB en BF16) | Referencia | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-VL-4B-Instruct-GGUF | ~4B | No disponible en esta informacion | GGUF (cuantizaciones no detalladas) | No disponible | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-VL-4B-Instruct-MLX | No disponible | No disponible en esta informacion | MLX | No disponible | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix | No disponible | No disponible en esta informacion | Formato Tensix | No disponible | Apache 2.0 | Hugging Face |

No se dispone de benchmarks comparativos con modelos de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización de un modelo base, por lo que hereda las limitaciones de Qwen/Qwen3-VL-4B-Instruct, no documentadas en esta ficha.
- La cuantización introduce una pérdida medible: KL media de 0,03268 y top-1 del 93,03 %; en tareas sensibles conviene validar frente a BF16.
- El reparto W4A16 con visión, embeddings, normas y LM head en BF16 implica que la memoria mínima no baja solo a los 3,65 GB de pesos; hay que contar con la caché de 4,8 GB a 32K y los búferes de vLLM.
- El soporte está documentado únicamente para vLLM con `compressed-tensors`; otros motores no están probados en la model card.
- El 23 de diciembre de 2026 se reemplazó `model.safetensors` porque las capas que vLLM fusiona ahora comparten escala: las descargas anteriores producen resultados inconsistentes.
- No consta información sobre idiomas soportados ni sobre sesgos conocidos.
- Licencia Apache 2.0 con NOTICE; al redistribuir conviene conservar ambos ficheros.
- Es un proyecto comunitario independiente; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc. y el proyecto no está afiliado a esa empresa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-4b-instruct-nvfp4/
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Repositorio del toolchain de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Variante GGUF: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-GGUF
- Variantes MLX: https://huggingface.co/models?author=Xylolabs&search=Qwen3-VL-4B-Instruct-MLX
- Variante Tensix: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- Datos de exactitud por tamano: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
