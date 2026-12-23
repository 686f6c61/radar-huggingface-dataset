# wbbing/Llama-RJA-R1-Distill-8B

## Resumen

Llama-RJA-R1-Distill-8B es un ajuste fino de DeepSeek-R1-Distill-Llama-8B, publicado por el usuario wbbing, que aplica la metodología RJA (Reasoning-based Judgement before Action) para reducir el rechazo excesivo (over-refusal) en modelos de razonamiento sin comprometer la seguridad. El modelo resuelve un problema concreto: los modelos de razonamiento suelen negarse a responder ante peticiones benignas que superficialmente parecen sensibles, lo que degrada la utilidad en producción. RJA entrena al modelo para juzgar antes de actuar, distinguiendo entre peticiones dañinas y benignas mediante razonamiento explícito.

Con 8.030.261.248 parámetros (aproximadamente 8B), arquitectura transformer tipo Llama y ventana de contexto no especificada en la información disponible, el modelo se distribuye en safetensors con licencia Llama 3.1 Community License. Es relevante ahora porque aborda el equilibrio seguridad-utilidad en modelos de razonamiento de tamaño medio, un problema activo en despliegues de asistentes y agentes que deben operar con tasas bajas de falsos rechazos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Llama-3.1-8B vía DeepSeek-R1-Distill-Llama-8B) |
| Parametros totales | 8.030.261.248 (~8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | inglés (en) |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Llama-8B, que a su vez es un destilado de DeepSeek-R1 sobre Llama-3.1-8B. La arquitectura es un transformer decoder-only estándar de la familia Llama, sin mezcla de expertos. El ajuste fino aplica RJA (Reasoning-based Judgement before Action), una técnica de reinforcement learning orientada a que el modelo razone explícitamente sobre la naturaleza de la petición antes de decidir si responde o rechaza.

El entrenamiento utiliza dos datasets propios: RJA-star-harmful-1k (1.000 prompts dañinos de STAR-41K, 125 por categoría de riesgo) y RJA-star-benign-1k (882 contrapartidas benignas de 882 de esos prompts). Existe además un conjunto de control no emparejado (RJA-star-harmful-1k-unpaired) con 1.000 prompts dañinos adicionales. La evaluación se realizó con temperatura 0,6, top-p 0,95, top-k desactivado y penalización de repetición 1,2, sin system prompt; el archivo `generation_config.json` no fija parámetros de muestreo, por lo que deben pasarse explícitamente.

## Capacidades

- Generación de texto y razonamiento en inglés, heredado de DeepSeek-R1-Distill-Llama-8B.
- Modo de razonamiento con etiquetas think (el modelo base las emplea; la model card no detalla si el ajuste las preserva íntegramente).
- Discernimiento de seguridad: distingue peticiones dañinas de benignas antes de actuar, reduciendo rechazos innecesarios.
- Conversación multi-turno (tag `conversational`).
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes multi-paso específico más allá del razonamiento inherente.
- Capacidades multilingües limitadas al inglés según los metadatos.
- Sin capacidades de visión ni audio.

## Casos de uso

- Asistentes de atención al cliente con filtros de seguridad: el modelo puede atender consultas legítimas que rozan temas sensibles (salud, finanzas, legal) sin rechazarlas por precaución excesiva, gracias al entrenamiento RJA sobre pares dañino/benigno.
- Moderación asistida con razonamiento: se emplea para clasificar y justificar decisiones sobre contenido potencialmente dañino, aprovechando su capacidad de juzgar antes de actuar.
- Investigación en seguridad de LLM: sirve como referencia para estudiar over-refusal y comparar metodologías de alineamiento en modelos de 8B.
- Generación de código y documentación técnica en inglés: el modelo base destilado de R1 mantiene capacidades de razonamiento útiles para tareas de programación.
- Sistemas educativos o de divulgación: al reducir falsos rechazos, puede explicar temas sensibles (química, seguridad informática defensiva) con matices sin bloquear la respuesta.
- Evaluación comparativa de ajustes RJA: junto con los otros modelos de la colección (Qwen 1.5B, 7B, Qwen3 1.7B y 4B), permite estudiar el efecto de RJA según tamaño y familia base.
- Despliegue en entornos con requisitos de licencia Llama 3.1: integrable en productos que ya cumplen la Acceptable Use Policy de Meta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al repositorio de GitHub del proyecto para la evaluación, sin incluir tablas numéricas en la ficha.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB para los pesos (el repositorio ocupa 16,1 GB), más overhead de contexto y KV cache; se recomienda GPU con 24 GB o más para comodidad.
- En cuantización de 8 bits: alrededor de 8-9 GB de VRAM; en 4 bits: aproximadamente 5-6 GB (estimaciones habituales para un modelo de 8B, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para FP16; RTX 3090/4080 o superiores para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo en cuantizaciones de 8 y 4 bits (por ejemplo, RTX 4090, RTX 3090, RTX 4070 Ti Super).
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-RJA-R1-Distill-8B | ~8B | no disponible | Razonamiento + reducción de over-refusal (RJA) | Llama 3.1 Community | Hugging Face (wbbing) |
| DeepSeek-R1-Distill-Llama-8B | ~8B | no disponible | Razonamiento destilado de R1 | MIT (DeepSeek) | Hugging Face (deepseek-ai) |
| RJA-R1-Distill-Qwen-7B | ~7B | no disponible | Razonamiento + RJA sobre Qwen | no disponible | Hugging Face (wbbing) |
| RJA-Qwen3-4B | ~4B | no disponible | Razonamiento + RJA sobre Qwen3 | no disponible | Hugging Face (wbbing) |

La comparación directa más relevante es con el modelo base DeepSeek-R1-Distill-Llama-8B: misma arquitectura y tamaño, pero el ajuste RJA busca reducir rechazos innecesarios manteniendo la seguridad. Los otros modelos de la colección RJA permiten comparar el efecto del método en distintas familias y tamaños.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de Llama-3.1-8B y DeepSeek-R1, hereda los sesgos de ambos.
- Riesgo de alucinación: presente como en cualquier modelo de 8B; el modo de razonamiento no elimina errores factuales.
- Limitaciones de idioma: solo inglés según los metadatos; el rendimiento en castellano no está garantizado.
- Restricciones de licencia: Llama 3.1 Community License con Acceptable Use Policy; el uso comercial está permitido con condiciones, y se requiere atribución (archivo NOTICE). El componente DeepSeek se distribuye bajo MIT.
- Caveat de producción: `generation_config.json` no define parámetros de muestreo; es obligatorio pasar temperatura, top-p y penalización de repetición explícitamente para reproducir la evaluación (0,6 / 0,95 / 1,2).
- El ajuste RJA está orientado a reducir over-refusal; conviene validar en el dominio de despliegue que la tasa de rechazos ante peticiones realmente dañinas sigue siendo aceptable.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte de la comunidad no verificables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wbbing/Llama-RJA-R1-Distill-8B
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B
- Paper (OpenReview, ICLR 2027): https://openreview.net/forum?id=PJ3ZdImcJM
- Colección RJA (datos y modelos): https://huggingface.co/collections/wbbing/rja-6b2547937a379791698f67b9
- Código: https://github.com/JunyiShu/RJA
- Dataset RJA-star-harmful-1k: https://huggingface.co/datasets/wbbing/RJA-star-harmful-1k
- Dataset RJA-star-benign-1k: https://huggingface.co/datasets/wbbing/RJA-star-benign-1k
- Dataset RJA-star-harmful-1k-unpaired: https://huggingface.co/datasets/wbbing/RJA-star-harmful-1k-unpaired
