# Xylolabs/ETA0-preview-27B-1204-MLX-3bit

## Resumen

ETA0-preview-27B-1204-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo multimodal OpenMOSS-Team/ETA0-preview-27B-1204, publicada por Xylolabs para ejecución en Apple Silicon. El modelo base es un derivado de Qwen3.8-27B afinado por el equipo OpenMOSS que continúa el entrenamiento desde su checkpoint step6000 durante 1.575 pasos adicionales con datos de entrenamiento de tool calling en XML. Está configurado con la clase `Qwen3_5ForConditionalGeneration` y un límite de contexto de 262.144 tokens.

Esta variante concreta aplica cuantización OBS/GPTQ a 3 bits sobre los pesos del transformer, manteniendo la torre de visión `qwen3_5_vision` en BF16 sin pérdida (333 tensores de 27 capas). El resultado ocupa 14,573 GB en disco, lo que permite ejecutar un modelo de 27B parámetros multimodales en equipos con memoria unificada limitada, a costa de una degradación medible en calidad respecto a las variantes de 4, 6 y 8 bits.

Es relevante para desarrolladores que trabajan en Mac con Apple Silicon y necesitan un modelo image-text-to-text con capacidades de tool calling y contexto largo sin disponer de GPUs dedicadas de gran VRAM. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3_5ForConditionalGeneration) con torre de visión qwen3_5_vision de 27 capas |
| Parametros totales | 27B (según nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (límite configurado) |
| Tipos de cuantizacion | 3 bits (OBS/GPTQ) para el transformer; torre de visión en BF16 sin pérdida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 14,573 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal derivado de Qwen3.8-27B mediante el linaje ETA0-preview-27B. Utiliza la clase `Qwen3_5ForConditionalGeneration` con Transformers 5.12.1 y combina un decodificador de lenguaje con una torre de visión `qwen3_5_vision` de 27 capas y 333 tensores. El entrenamiento del checkpoint 1204 continúa desde el step6000 del modelo ETA0-preview-27B original durante 1.575 pasos adicionales, empleando exclusivamente datos de tool calling en formato XML. El checkpoint publicado corresponde a `hf-step-0001575` de esa ejecución de continuación.

La cuantización aplicada por Xylolabs usa OBS/GPTQ para reducir los pesos a 3 bits, situándose por debajo de 4,5 bits por peso. La torre de visión se preserva íntegramente en BF16, de modo que las capacidades de percepción visual no sufren degradación por la cuantización. No se detalla en la información disponible la composición del dataset de entrenamiento, el uso de RLHF/DPO ni innovaciones de decodificación específicas.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text).
- Tool calling / function calling, con entrenamiento específico en formato XML.
- Contexto largo de hasta 262.144 tokens configurados.
- Capacidades multimodales de visión heredadas de la torre `qwen3_5_vision` en BF16.
- Formato de chat y processor incluidos en el repositorio base para formatear peticiones.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar diálogos multi-turno con contexto largo (hasta 262.144 tokens) ejecutándose íntegramente en Apple Silicon gracias al formato MLX de 3 bits, sin necesidad de GPUs dedicadas.
- Automatización de tool calling en agentes: el entrenamiento específico en XML tool-call y la verificación de "XML tool-call OK" en la model card lo hacen adecuado para pipelines de agentes que invocan funciones externas en entornos con memoria limitada.
- Análisis de documentos e imágenes: al conservar la torre de visión en BF16, puede procesar capturas, diagramas o documentos escaneados junto con instrucciones de texto para extracción de información.
- Prototipado de asistentes multimodales en portátiles: con 14,573 GB de pesos, cabe en equipos con 16-24 GB de memoria unificada, permitiendo desarrollo y pruebas sin infraestructura en la nube.
- Procesamiento de conversaciones largas: para tareas de resumen o análisis de hilos extensos donde el contexto de 262.144 tokens evita truncamientos.
- Evaluación de trade-offs de cuantización: útil como referencia para comparar la degradación de calidad frente a las variantes de 4, 6 y 8 bits del mismo modelo antes de decidir el despliegue en producción.

## Benchmarks y rendimiento

Los datos de la model card son métricas de fidelidad de cuantización medidas contra la referencia BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K).

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| MLX 3-bit | 14,573 GB | 0,060999 | 89,34% | 0,409673 | 85,56% | 0,093208 | 88,63% | 32/33, 7/7 |
| MLX 4-bit | 17,382 GB | 0,016096 | 94,54% | 0,216285 | 91,34% | 0,027406 | 93,90% | 32/33, 7/7 |
| MLX 6-bit | 23,419 GB | 0,001779 | 97,98% | 0,057379 | 96,24% | 0,002524 | 98,19% | 33/33, 6/7 |
| MLX 8-bit | 29,704 GB | 0,000521 | 98,47% | 0,033274 | 97,48% | 0,000532 | 98,68% | 33/33, 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 14,573 GB; se necesita margen adicional para el contexto KV cache, que con 262.144 tokens de ventana puede ser considerable según la configuración de servicio.
- Hardware objetivo: Apple Silicon (formato MLX), ejecutable con `mlx-lm` 0.32.2 o superior.
- Cabe en equipos Apple con memoria unificada de 16-24 GB o superior, dependiendo de la longitud de contexto utilizada.
- No está pensado para GPUs NVIDIA/AMD en este formato; para CUDA habría que usar el modelo base BF16 o convertir los pesos.
- Opciones de despliegue: `mlx-lm` es la vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Notas |
|---|---|---:|---|---:|---|---|
| ETA0-preview-27B-1204-MLX-3bit | 27B | 262.144 | 3 bits MLX | 14,573 GB | Apache 2.0 | Menor huella, mayor degradación (top-1 85,56% en chat) |
| ETA0-preview-27B-1204-MLX-4bit | 27B | 262.144 | 4 bits MLX | 17,382 GB | Apache 2.0 | Mejor equilibrio calidad/tamano (top-1 91,34% en chat) |
| ETA0-preview-27B-1204-MLX-6bit | 27B | 262.144 | 6 bits MLX | 23,419 GB | Apache 2.0 | Calidad casi BF16 (top-1 96,24% en chat) |
| ETA0-preview-27B-1204 (BF16) | 27B | 262.144 | BF16 | no disponible | Apache 2.0 | Referencia completa, requiere más memoria |

No se dispone de datos de benchmarks de tareas para comparar con modelos de otros autores.

## Limitaciones y advertencias

- La cuantización a 3 bits introduce una degradación notable: el KL en chat (0,409673) y el top-1 (85,56%) son claramente peores que en las variantes de 4, 6 y 8 bits, lo que puede afectar a tareas sensibles a la precisión.
- El recuento de parámetros (27B) no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.
- El límite de contexto de 262.144 tokens es una configuración; la capacidad real de servicio depende del runtime, la memoria disponible y los ajustes de despliegue, y no constituye una evaluación del comportamiento a todas las longitudes.
- Es un release de entrenamiento continuado: las puntuaciones de evaluación del modelo step6000 original no deben atribuirse a este checkpoint sin una evaluación separada.
- No se han publicado evaluaciones de sesgos, alucinación ni rendimiento multilingüe en la información disponible.
- Solo es ejecutable en Apple Silicon con `mlx-lm` 0.32.2 o superior; no hay soporte documentado para CUDA u otras plataformas en esta variante.
- La licencia Apache 2.0 permite uso comercial, pero al ser un derivado de Qwen3.8-27B conviene revisar las condiciones heredadas del linaje original.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-3bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-1204
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-8bit
- Repositorio de herramientas de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-3bit/blob/main/BENCHMARKS.md
