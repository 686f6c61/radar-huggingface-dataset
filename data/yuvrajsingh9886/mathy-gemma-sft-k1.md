# YuvrajSingh9886/mathy-gemma-sft-k1

## Resumen
Mathy-gemma-sft-k1 es un modelo de lenguaje de 268 millones de parámetros derivado de HuggingFaceTB/SmolLM2-360M-Instruct mediante un ajuste fino completo (full fine-tuning) orientado a tareas matemáticas, en particular al conjunto GSM8K. Lo publica el usuario YuvrajSingh9886 bajo licencia Apache 2.0 y se distribuye en formato safetensors con la arquitectura `gemma3_text` declarada en las etiquetas del Hub. A pesar del nombre "gemma" del identificador, el modelo base real es SmolLM2-360M-Instruct, por lo que su tamaño efectivo de pesos es de aproximadamente 268 millones de parámetros, no el de un Gemma completo.

El modelo está pensado como checkpoint experimental de un pipeline de ajuste fino supervisado (SFT) con evaluación en GSM8K test usando tres semillas y decodificación con k=1. La model card es mínima y no documenta datos de entrenamiento, composición del dataset ni hiperparámetros más allá de la referencia a los artefactos del dataset en el Hub (`YuvrajSingh9886/Mathy/sft/full-k1/`). Por su tamaño reducido y su enfoque, resulta relevante como caso de estudio de fine-tuning de bajo coste sobre SmolLM2 y como posible componente ligero para razonamiento aritmético en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma3_text` (según etiquetas del Hub); modelo base SmolLM2-360M-Instruct (transformer decoder-only) |
| Parametros totales | 268.098.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base SmolLM2-360M-Instruct, no documentada en la ficha) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/INT8 no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura transformer decoder-only heredada de SmolLM2-360M-Instruct, con 268 millones de parámetros en los tensores publicados. La etiqueta `gemma3_text` aparece en los metadatos del Hub, lo que sugiere que el config de arquitectura se ha etiquetado con esa familia, aunque el backbone real procede de SmolLM2. No se dispone de información sobre número de capas, dimensión de atención, cabezas o mecanismos de atención específicos más allá de lo que define el modelo base.

El entrenamiento consiste en un fine-tuning completo (`full-ft`) supervisado sobre un dataset matemático propio referenciado como `YuvrajSingh9886/Mathy/sft/full-k1/`. La model card indica que solo se publica el checkpoint final del entrenador (`final/`, sin checkpoints intermedios) y que la evaluación se realizó sobre GSM8K test con tres semillas a `eval-k=1`. No se documentan el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades
- Generación de texto en inglés (idiomas no documentados explícitamente).
- Razonamiento aritmético y resolución de problemas matemáticos de tipo GSM8K, objetivo principal del ajuste fino.
- Capacidad de seguir instrucciones heredada del modelo base SmolLM2-360M-Instruct.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso
- Evaluación de pipelines de fine-tuning matemático: el checkpoint sirve como referencia para reproducir experimentos de SFT completo sobre SmolLM2-360M-Instruct con evaluación GSM8K a tres semillas.
- Prototipado de asistentes aritméticos ligeros: puede integrarse en aplicaciones de resolución de problemas de primaria o secundaria en entornos con muy pocos recursos, dado su tamaño de 268 M de parámetros.
- Generación de datos sintéticos matemáticos: el modelo puede producir soluciones paso a paso para aumentar datasets de entrenamiento de modelos mayores, siempre que se valide la corrección.
- Investigación académica sobre modelos pequeños: útil para estudiar el efecto del SFT completo frente a LoRA en tareas de razonamiento con presupuestos de cómputo reducidos.
- Inferencia en CPU o dispositivos de borde: al caber en unos pocos cientos de MB en cuantización de 8 bits, es viable en portátiles, Raspberry Pi o entornos sin GPU.
- Educación y demostraciones: permite mostrar en talleres cómo un modelo de menos de 300 M de parámetros puede abordar problemas GSM8K tras un ajuste específico.
- Componente de un sistema mayor como generador de borradores: puede actuar como modelo de decodificación especulativa para un modelo matemático más grande, aunque esta capacidad no está documentada por el autor.

## Benchmarks y rendimiento
No se han publicado resultados numéricos de benchmarks en la información disponible. La model card menciona evaluación en GSM8K test con tres semillas a `eval-k=1`, pero no incluye las métricas obtenidas.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,55 GB en FP16 (268 M de parámetros × 2 bytes), unos 0,3 GB en INT8 y alrededor de 0,2 GB en cuantización de 4 bits, más el overhead de activaciones y contexto.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; también funciona en GPU integradas y en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con más de 1 GB de VRAM.
- Opciones de despliegue: transformers (PyTorch), llama.cpp con conversión a GGUF, Ollama si se genera el Modelfile, y vLLM o TGI para servir en producción con batching.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, en una RTX 4090 se esperaría un throughput alto, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mathy-gemma-sft-k1 | 268 M | no disponible | SFT matemático sobre SmolLM2-360M-Instruct | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct | 360 M | no disponible | Instrucciones generales | Apache 2.0 | Hugging Face |
| Qwen2.5-Math-1.5B-Instruct | 1,5 B | no disponible | Matemáticas | Apache 2.0 | Hugging Face |
| DeepSeek-Math-7B-Instruct | 7 B | no disponible | Matemáticas | Licencia propia | Hugging Face |

La comparativa se limita a parámetros, licencia y disponibilidad porque no hay datos de benchmarks publicados para el modelo evaluado.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados; al derivar de SmolLM2-360M-Instruct, hereda los sesgos del modelo base, que tampoco están descritos en la ficha.
- Riesgo de alucinación: elevado en un modelo de 268 M de parámetros ajustado específicamente en matemáticas; las soluciones generadas deben validarse.
- Limitaciones de contexto o idioma: no documentadas; el modelo base SmolLM2-360M-Instruct tiene una ventana de contexto limitada y está entrenado principalmente en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios.
- Caveats para producción: la model card es mínima, no hay métricas publicadas, el autor tiene 0 descargas y 0 likes, y el identificador del modelo ("gemma") puede inducir a confusión sobre su arquitectura real. No se recomienda su uso en producción sin una evaluación propia en GSM8K y en el dominio objetivo.
- El checkpoint publicado es solo el final del entrenador, sin checkpoints intermedios, lo que dificulta reproducir la curva de entrenamiento.

## Enlaces
- Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-k1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset de entrenamiento referenciado: https://huggingface.co/YuvrajSingh9886/Mathy/sft/full-k1/
