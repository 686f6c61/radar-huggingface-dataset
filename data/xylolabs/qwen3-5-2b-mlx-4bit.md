# Xylolabs/Qwen3.5-2B-MLX-4bit

## Resumen

Qwen3.5-2B-MLX-4bit es una cuantización de 4 bits del modelo Qwen/Qwen3.5-2B, publicada por Xylolabs para su ejecución sobre MLX, el framework de Apple para aceleración en silicio de la compañía (chips M-series). El modelo conserva únicamente los pesos de texto del modelo base: el torre de visión y el bloque MTP (multi-token prediction) han sido eliminados, por lo que el artefacto resultante es un modelo puramente de generación de texto y conversación.

El interés de esta ficha radica en que se trata de una cuantización con métricas de fidelidad publicadas frente a la referencia BF16, algo poco habitual en el ecosistema. El autor reporta divergencia KL y acuerdo top-1 sobre WikiText-2, un conjunto de chat y un conjunto held-out, lo que permite evaluar la pérdida de calidad de forma cuantitativa antes de desplegar. Con 1.881.825.088 parámetros reales en safetensors y un repositorio de 1,1 GB, el modelo está pensado para ejecutarse en equipos Apple con memoria unificada.

La licencia Apache 2.0 y el formato MLX lo sitúan como una opción para prototipado local en Mac, no para despliegue en GPUs NVIDIA. No se dispone de información sobre idiomas soportados ni sobre benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5; pesos de texto únicamente, sin torre de visión ni bloque MTP) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (según tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit (esta variante); el autor publica también 3-bit, 6-bit y 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 1,1 GB |

## Arquitectura y entrenamiento

El modelo es una cuantización de 4 bits de los pesos de texto de Qwen/Qwen3.5-2B, ejecutable con `mlx-lm` (versión 0.32.2 según la model card) sobre MLX. El autor indica explícitamente que la torre de visión y el bloque MTP del modelo base se han dejado fuera, de modo que la arquitectura efectiva es la del decoder transformer de texto de Qwen3.5 sin las cabeceras multimodales ni el módulo de predicción multi-token. No se detalla en la información disponible el número de capas, dimensión oculta ni configuración de atención.

No se proporcionan datos sobre el corpus de entrenamiento del modelo base (número de tokens, composición, fases de RLHF/DPO) ni sobre el proceso de cuantización más allá de los resultados de fidelidad. La model card documenta una actualización el 2026-12-01 en la que se reemplazaron los pesos de 4 bits, mejorando la divergencia KL en WikiText-2 de 0,097054 a 0,044418, en el conjunto de chat de 0,130638 a 0,044917 y en held-out de 0,136542 a 0,056776. Esa es la única innovación técnica documentada: una recalibración de la cuantización orientada a reducir la degradación respecto a BF16.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado (`text-generation`, `conversational`).
- Razonamiento y respuesta a preguntas generales, heredado del modelo base Qwen3.5-2B.
- Contexto de hasta 32K tokens según la tabla de hardware de la model card.
- Ejecución local en Apple silicon mediante `mlx-lm`.
- No incluye visión: la torre de visión fue eliminada en esta cuantización.
- No incluye predicción multi-token (bloque MTP eliminado).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Prototipado local en Mac: un desarrollador puede clonar el repositorio y ejecutar `mlx_lm.generate` con el modelo en un Apple silicon con memoria unificada, sin necesidad de GPU dedicada, para validar prompts y flujos conversacionales antes de pasar a un modelo mayor.
- Asistentes conversacionales de escritorio: con 32K de contexto y pesos de 1,1 GB, el modelo cabe holgadamente en memoria unificada y permite mantener conversaciones largas en una aplicación nativa de macOS sin llamadas a la nube.
- Generación de texto en herramientas de línea de comandos: la integración con `mlx-lm` facilita incorporar el modelo a scripts de procesamiento de texto, resumen o reescritura que se ejecutan en local.
- Evaluación de cuantizaciones: las métricas de divergencia KL y acuerdo top-1 publicadas permiten usar este artefacto como referencia para comparar el impacto de distintas precisiones (3, 4, 6 y 8 bits) en una tarea concreta antes de elegir el tamaño de despliegue.
- Filtrado y clasificación de texto a pequeña escala: para tareas de etiquetado o moderación con volumen moderado, un modelo de 2B en 4 bits ofrece latencia baja en hardware Apple sin coste de API.
- Educación e investigación: sirve como banco de pruebas reproducible para estudiar el efecto de la cuantización de 4 bits en la fidelidad de un transformer pequeño, gracias a las tablas de accuracy incluidas en el repositorio.
- Desarrollo offline y privacidad: al ejecutarse íntegramente en local, es adecuado para entornos donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Sí publica métricas de fidelidad de la cuantización frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (esta) | 1,08 GB | 0,044418 | 87,91% | 0,044917 | 88,22% | 0,056776 | 86,12% |
| MLX 8-bit | 1,999954 GB | 0,000400 | 98,765% | 0,000457 | 98,882% | 0,000563 | 98,216% |
| MLX 6-bit | 1,530 GB | 0,003406 | 95,65% | 0,003778 | 96,65% | 0,004244 | 95,57% |
| MLX 3-bit | 0,824 GB | 0,202989 | 75,69% | 0,234034 | 75,14% | 0,286883 | 69,39% |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 1,1 GB de pesos en 4 bits; la model card recomienda Apple silicon con memoria unificada de 128 GB, 256 GB o 512 GB para contexto de 32K.
- GPU recomendadas: exclusivamente Apple silicon (M-series); no se documenta soporte para A100, H100 ni RTX 4090, ya que el formato es MLX.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada; no aplica a GPUs NVIDIA de consumo en este formato.
- Opciones de despliegue: `mlx-lm` (versión 0.32.2 indicada por el autor). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-MLX-4bit | 1.881.825.088 | 32K | MLX safetensors 4-bit | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-2B-MLX-8bit | no disponible | 32K (segun model card) | MLX safetensors 8-bit | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-2B-MLX-6bit | no disponible | 32K (segun model card) | MLX safetensors 6-bit | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-2B-MLX-3bit | no disponible | 32K (segun model card) | MLX safetensors 3-bit | Apache 2.0 | Hugging Face |

Las alternativas directas son las otras cuantizaciones del mismo autor, que comparten modelo base y licencia pero difieren en tamaño y fidelidad. No se dispone de información sobre modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización de 4 bits introduce una degradación medible: divergencia KL de 0,044418 en WikiText-2 y acuerdo top-1 del 87,91%, frente al 98,765% del 8-bit. Para tareas sensibles a la fidelidad, la variante de 8 bits es preferible.
- El modelo no incluye visión ni predicción multi-token: cualquier caso de uso que dependa de estas capacidades del Qwen3.5-2B original no funcionará.
- Solo se ejecuta en MLX sobre Apple silicon; no es portable a GPUs NVIDIA ni a CPU genérica sin conversión, que no está documentada.
- No se documentan idiomas soportados; no se debe asumir cobertura multilingüe sin verificación.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo de 2B, es esperable una fiabilidad limitada en razonamiento complejo, pero no hay datos que lo cuantifiquen en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los ficheros `LICENSE` y `NOTICE` del repositorio por si el modelo base impone condiciones adicionales.
- El repositorio tiene pocas descargas (248) y ningún "like", lo que sugiere poca validación por parte de la comunidad.
- Las fechas de creación y actualización (noviembre y diciembre de 2026) deben contrastarse con el estado real del modelo base Qwen3.5-2B antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-3bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
