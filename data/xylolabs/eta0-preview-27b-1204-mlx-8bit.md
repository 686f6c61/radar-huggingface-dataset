# Xylolabs/ETA0-preview-27B-1204-MLX-8bit

## Resumen

ETA0-preview-27B-1204-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo multimodal OpenMOSS-Team/ETA0-preview-27B-1204, publicada por Xylolabs. El modelo base es un derivado de Qwen3.8-27B que continuó el entrenamiento durante 1.575 pasos adicionales sobre datos de entrenamiento de tool calling en XML, partiendo del checkpoint step6000 del modelo ETA0-preview-27B. La arquitectura es `Qwen3_5ForConditionalGeneration`, un transformer multimodal que acepta imagen y texto como entrada y genera texto.

El modelo original tiene 27.356.728.560 parámetros (unos 27,36 mil millones) y declara una longitud de contexto de 262.144 tokens. La relevancia de esta versión concreta reside en que permite ejecutar un modelo multimodal de 27B en Apple Silicon con `mlx-lm` 0.32.2 o superior, manteniendo la torre de visión en BF16 sin pérdida (333 tensores de 27 capas `qwen3_5_vision`) mientras el resto de pesos se cuantiza a 8 bits con una técnica de cuantización Full-Hessian OBS más refit de escalas y sesgos por Gauss-Seidel.

El resultado es un repositorio de 29,7 GB (29.704 GB de pesos) que, según la model card, conserva un 98,47% de acuerdo top-1 en WikiText-2 y un 97,48% en un conjunto de chat respecto a la referencia BF16 completa en GPU, con una KL de 0,000521 y 0,033274 respectivamente. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `Qwen3_5ForConditionalGeneration` (image-text-to-text) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (según configuración del modelo base) |
| Tipos de cuantizacion | 8 bits (esta versión); el autor publica también 3, 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (cuantizado), 29,7 GB de repo |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia Qwen3.5 con 27,36 mil millones de parámetros, configurado como `Qwen3_5ForConditionalGeneration` con Transformers 5.12.1. Procesa entradas de imagen y texto y genera texto. Incluye una torre de visión identificada como `qwen3_5_vision` con 333 tensores distribuidos en 27 capas. El checkpoint base es un derivado afinado de Qwen3.8-27B a través de ETA0-preview-27B, con pesos modificados mediante entrenamiento adicional.

El entrenamiento del modelo base consistió en 1.575 pasos adicionales sobre el checkpoint step6000 de ETA0-preview-27B, utilizando datos de entrenamiento de tool calling en XML. El checkpoint publicado corresponde a `hf-step-0001575` de esa ejecución de continuación. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

La innovación técnica de esta versión concreta es la cuantización: Full-Hessian OBS (Optimal Brain Surgeon) combinado con refit de escalas y sesgos por Gauss-Seidel, aplicado en MLX a 8 bits, preservando la torre de visión en BF16 sin pérdida. Según la model card, la validación incluye una comprobación de tool calling en XML que funciona correctamente.

## Capacidades

- Generación de texto y conversación multi-turno.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text).
- Tool calling / function calling, con entrenamiento específico en formato XML.
- Razonamiento multi-paso y uso en agentes (heredado del modelo base y reforzado por el entrenamiento de tool calling).
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan modos especiales como thinking mode, audio u otras modalidades más allá de imagen y texto.

## Casos de uso

- Asistentes con tool calling en producción: el entrenamiento específico en XML tool-call y la comprobación de la model card (XML tool-call OK) lo hacen adecuado para integrarse en pipelines donde el modelo debe invocar funciones externas y devolver llamadas estructuradas.
- Análisis de documentos con imagen: al aceptar image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con instrucciones textuales en una sola petición.
- Despliegue local en Apple Silicon: la versión MLX 8-bit permite ejecutar un modelo de 27B multimodal en equipos Mac con memoria unificada suficiente, sin GPU dedicada, usando `mlx-lm` 0.32.2 o superior.
- Atención al cliente automatizada: la ventana de contexto de 262.144 tokens permite mantener conversaciones largas con historial extenso, aunque la capacidad real de servicio depende del runtime y la memoria disponible.
- Agentes autónomos multi-paso: combinando tool calling y contexto largo, puede encadenar llamadas a herramientas y mantener el estado de la tarea a lo largo de muchas iteraciones.
- Prototipado e investigación en multimodalidad: al ser una cuantización con métricas de fidelidad publicadas (KL y top-1 frente a BF16), sirve para experimentar con un modelo de 27B en hardware de consumo sin perder la torre de visión.
- Evaluación comparativa de cuantizaciones: el autor publica variantes de 3, 4, 6 y 8 bits con métricas de KL y top-1, lo que permite elegir el equilibrio entre tamaño y fidelidad para un despliegue concreto.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización frente a la referencia BF16 completa en GPU (control self-KL de 0,000000), no benchmarks de capacidad del modelo:

| Cuantización | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Xylolabs MLX 8-bit | 29,704 GB | 0,000521 | 98,47% | 0,033274 | 97,48% | 0,000532 | 98,68% | 33/33, 6/7 | XML tool-call OK |
| Xylolabs MLX 6-bit | 23,419 GB | 0,001779 | 97,98% | 0,057379 | 96,24% | 0,002524 | 98,19% | 33/33, 6/7 | - |
| Xylolabs MLX 4-bit | 17,382 GB | 0,016096 | 94,54% | 0,216285 | 91,34% | 0,027406 | 93,90% | 32/33, 7/7 | - |
| Xylolabs MLX 3-bit | 14,573 GB | 0,060999 | 89,34% | 0,409673 | 85,56% | 0,093208 | 88,63% | 32/33, 7/7 | por debajo de 4,5 bits por peso: para uso con memoria limitada |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card del modelo base advierte explícitamente que las puntuaciones del step6000 original no deben atribuirse a este checkpoint sin una evaluación separada.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos de esta versión ocupan 29,704 GB; el repo completo son 29,7 GB. Se necesita memoria unificada suficiente para pesos más overhead de inferencia (KV cache y activaciones), por encima de los 30 GB en la práctica.
- Plataforma: exclusivamente Apple Silicon mediante `mlx-lm` 0.32.2 o superior; el formato MLX no es compatible con CUDA.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables a esta versión MLX; para esas GPU habría que usar el modelo base BF16 o generar otra cuantización.
- Cabe en equipos Mac con memoria unificada de 32 GB o más, con margen ajustado en 32 GB y más holgado en 64 GB o superiores.
- Opciones de despliegue: `mlx-lm` (versión mínima indicada). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ETA0-preview-27B-1204-MLX-8bit (esta ficha) | 27,36B | 262.144 | MLX safetensors 8-bit | Apache-2.0 | Multimodal, tool calling XML, solo Apple Silicon |
| OpenMOSS-Team/ETA0-preview-27B-1204 (base) | 27,36B | 262.144 | safetensors BF16 (18 shards) | Apache-2.0 | Referencia sin cuantizar; requiere GPU o memoria unificada amplia |
| Xylolabs/ETA0-preview-27B-1204-MLX-6bit | 27,36B | 262.144 | MLX safetensors 6-bit | Apache-2.0 | 23,419 GB; top-1 97,98% en WikiText-2 |
| Xylolabs/ETA0-preview-27B-1204-MLX-4bit | 27,36B | 262.144 | MLX safetensors 4-bit | Apache-2.0 | 17,382 GB; top-1 94,54% en WikiText-2 |

No se dispone de datos de benchmarks de capacidad para comparar con modelos de otras familias; la comparación disponible se limita a variantes de cuantización del mismo modelo.

## Limitaciones y advertencias

- Es una cuantización de 8 bits: introduce una divergencia medible respecto a BF16 (KL de 0,000521 en WikiText-2 y 0,033274 en chat), mayor en los conjuntos de conversación que en texto plano.
- La model card del modelo base advierte que es una release de entrenamiento continuado y que las evaluaciones del step6000 no deben atribuirse a este checkpoint sin una evaluación separada.
- El límite de contexto de 262.144 tokens es una configuración, no una evaluación del comportamiento en todas las longitudes; la capacidad real depende del runtime, la memoria y la configuración de despliegue.
- Solo funciona en Apple Silicon con `mlx-lm`; no es desplegable en GPUs NVIDIA ni en entornos CUDA estándar.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos específicos de alucinación en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero se hereda del modelo base y se debe conservar el aviso de licencia incluido en el repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de las métricas publicadas.
- El modelo base es un derivado de Qwen3.8-27B; conviene revisar las condiciones del linaje completo antes de un despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-8bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-1204
- Checkpoint previo del mismo equipo: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-3bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-6bit
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del autor: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-8bit/blob/main/BENCHMARKS.md
