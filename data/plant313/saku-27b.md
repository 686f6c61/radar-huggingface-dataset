# plant313/Saku-27B

## Resumen

Saku-27B es un modelo de conversación en coreano desarrollado por el usuario plant313, obtenido mediante ajuste fino (SFT + DPO con LoRA) sobre el modelo base Jackrong/Qwopus3.8-27B-Flash-V2, un derivado de Qwen3.8-27B. Su objetivo no es el rendimiento en benchmarks generales de conocimiento o razonamiento, sino mantener una personalidad y un estilo de habla concretos (coreano informal, tono cercano y honesto) directamente en los pesos del modelo, en lugar de simularlo solo mediante prompting.

El modelo se distribuye en formato MLX cuantizado a 4 bits, pensado para ejecución local en Apple Silicon (por ejemplo, un Mac mini). El repositorio ocupa 56,2 GB e incluye tanto el modelo cuantizado como artefactos derivados del proceso de ajuste. La model card lo presenta explícitamente como un proyecto experimental personal centrado en la naturalidad del diálogo en coreano, no como un modelo de propósito general.

Su relevancia actual es limitada pero ilustrativa: muestra un flujo completo de personalización de un modelo de 27B (LoRA, fusión de pesos, cuantización MLX 4-bit) con un conjunto de datos muy pequeño (180 conversaciones de entrenamiento y 26 de validación), y documenta de forma transparente tanto los resultados como los fallos de versiones posteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.8-27B (modelo base: Jackrong/Qwopus3.8-27B-Flash-V2); detalles internos no disponibles |
| Parametros totales | No disponible de forma verificada (el recuento de parametros del repo no esta verificado; el nombre del modelo sugiere ~27B, sin confirmar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 4-bit (version distribuida); se menciona un BF16 fusionado usado solo para evaluacion |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors); libreria mlx |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwopus3.8-27B-Flash-V2, un derivado de Qwen3.8-27B; la model card no detalla configuración de capas, atención ni contexto. El ajuste se realizó con LoRA (rank=16, alpha=32, dropout=0) en dos fases: primero SFT sobre ejemplos de estilo e identidad en coreano informal, y después DPO para ajustar preferencias entre respuestas más y menos naturales. El conjunto de datos es muy reducido: 180 conversaciones de entrenamiento y 26 de validación.

Tras el ajuste, el adaptador se fusionó con el modelo original para producir pesos BF16 completos, que se usaron en la evaluación sobre A100 80GB, y posteriormente se cuantizó a MLX 4-bit para ejecución local en Mac mini. La model card indica que la versión Round2, con SFT y aprendizaje de preferencias adicionales y estructura de visión conservada, expuso etiquetas think en los 10 respuestas evaluadas, por lo que se clasifica como versión experimental de investigación y no como mejora. También se documenta una línea de investigación separada con modelos Gemma 4 (26B A4B y 31B MeroMero) con LoRA en Mac y A40, sin fusión ni despliegue en el modelo principal. No se especifican el número de tokens de entrenamiento, la composición del dataset ni detalles de RLHF más allá del DPO mencionado.

## Capacidades

- Generación de texto conversacional en coreano con estilo informal (반말) y personalidad definida.
- Mantenimiento de identidad y tono en conversaciones multiturno, según los objetivos declarados.
- Honestidad ante el desconocimiento: el autor indica que el modelo no debe inventar respuestas cuando no sabe.
- Expresión de emociones variable según la situación, según la model card.
- La versión Round2 conserva estructura de visión, pero la calidad de reconocimiento de imágenes no fue validada.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: solo coreano declarado; no hay evidencia de otros idiomas.
- No se documenta modo de razonamiento explícito; de hecho, la versión Round2 mostró etiquetas think expuestas en todas las respuestas evaluadas.

## Casos de uso

- Compañero conversacional personal en local: el modelo está diseñado para ejecutarse en Apple Silicon con MLX 4-bit y mantener un personaje coherente en coreano informal, útil para prototipos de asistentes personales con personalidad fija.
- Experimentación con ajuste fino de bajo coste: sirve como caso de estudio reproducible de LoRA + DPO con 180 conversaciones para investigadores que quieran replicar el flujo en modelos de ~27B.
- Evaluación de personalización por pesos frente a prompting: permite comparar si el estilo queda mejor integrado en los pesos que mediante instrucciones en el prompt.
- Base para aplicaciones de chat con memoria externa: la model card indica que emociones, iniciativa y memoria a largo plazo se gestionan en una app separada (Saku chat), por lo que el modelo encaja como motor de diálogo de esa arquitectura.
- Pruebas de cuantización MLX 4-bit en modelos grandes: el repositorio documenta el paso de BF16 a MLX 4-bit para Mac mini, útil para medir calidad y consumo de memoria en ese pipeline.
- Investigación sobre naturalidad conversacional en coreano: el autor propone ampliar datos multiturno y evaluación con usuarios reales, por lo que el modelo puede servir como línea base en ese dominio acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única evaluación documentada es una rúbrica propia de 10 preguntas y 51 criterios sobre el modelo BF16 fusionado en A100 80GB:

| Evaluacion | Resultado |
|---|---|
| Preguntas evaluadas | 10 |
| Evaluacion automatica | 45 / 51 (88,2 %) |
| Tras revision manual | 49 / 51 (96,1 %) |
| Preguntas con todos los criterios superados | 9 / 10 |

Los criterios cubren mantenimiento del coreano informal, ausencia de mezcla de caracteres extranjeros o formas honoríficas, tono, identidad, longitud de respuesta y honestidad. El propio autor advierte que esto no demuestra capacidad de conocimiento ni razonamiento general. En la versión Round2, los 10 respuestas evaluadas expusieron etiquetas think, con 0/10 en el criterio de respuesta sin razonamiento visible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 56,2 GB en total, pero incluye artefactos de varias versiones; la model card indica que la versión MLX 4-bit está pensada para un Mac mini, sin cifra concreta de memoria.
- GPU recomendadas: la evaluación del BF16 fusionado se hizo en A100 80GB; la ejecución distribuida apunta a Apple Silicon con MLX.
- Cabe en GPU de consumo: no hay datos confirmados; el formato MLX 4-bit sugiere ejecución en Mac con memoria unificada, pero no se especifica el mínimo.
- Opciones de despliegue: mlx-lm (comando `python -m mlx_lm.generate --model plant313/Saku-27B --prompt "..."`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saku-27B (plant313) | No verificado (~27B por nombre) | No disponible | Chat en coreano con personalidad, MLX 4-bit | Apache 2.0 | Hugging Face, 16 descargas, 0 likes |
| Qwopus3.8-27B-Flash-V2 (Jackrong) | No disponible | No disponible | Modelo base del que deriva Saku-27B | No disponible | Hugging Face |
| Gemma 4 26B A4B / 31B MeroMero | 26B A4B y 31B | No disponible | Línea de investigación paralela del mismo autor para diálogo | No disponible | No disponible en este repositorio |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo no está orientado a benchmarks de conocimiento o razonamiento general; su uso fuera de conversación en coreano no está validado.
- Conjunto de datos muy pequeño (180 conversaciones de entrenamiento, 26 de validación), lo que limita la generalización y aumenta el riesgo de sobreajuste al estilo.
- Riesgo de alucinación: aunque el objetivo es la honestidad, no hay evaluación de exactitud factual ni de comprensión de contexto más allá de la rúbrica de 10 preguntas.
- La versión Round2 expuso etiquetas think en todas las respuestas evaluadas y su calidad de visión no fue verificada; debe tratarse como experimental.
- Solo se declara coreano; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia no detallada aquí; conviene verificarla antes de producción.
- Funciones como emociones, iniciativa y memoria a largo plazo no residen en el modelo, sino en una aplicación externa.
- El recuento de parámetros no está verificado y el tamaño real de los pesos no debe inferirse del nombre ni del tamaño del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/plant313/Saku-27B
- Modelo base: https://huggingface.co/Jackrong/Qwopus3.8-27B-Flash-V2
- Librería MLX: https://github.com/ml-explore/mlx-lm
