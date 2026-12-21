# Xylolabs/Arete-27B-MLX-4bit

## Resumen

Arete-27B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo NousResearch/Arete-27B, publicada por Xylolabs para ejecutar inferencia en Apple Silicon. El modelo base pertenece a la familia Qwen3.5 (según las etiquetas del repositorio) y está orientado a generación de texto y conversación, con un tamaño de repositorio de 15,5 GB que lo hace viable en equipos Mac con memoria unificada moderada.

La relevancia de esta ficha radica en que se trata de una cuantización mixta (4-bit/6-bit/8-bit con calibración OBS basada en Hessiano) que busca preservar la fidelidad del modelo BF16 original reduciendo el peso a algo menos de la mitad. El autor reporta métricas de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite evaluar el coste de precisión de la cuantización antes de desplegar.

El modelo se distribuye bajo licencia Apache 2.0 y se ejecuta con la librería `mlx-lm` de Apple. No se dispone de información sobre el número de parámetros totales, la longitud de contexto nativa ni los idiomas soportados más allá de lo indicado en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, según etiquetas del repo); detalles de capas no disponibles |
| Parámetros totales | No disponible (el nombre indica 27B, pero el recuento no está verificado) |
| Parámetros activos | No disponible |
| Longitud de contexto | Hasta 32K en configuraciones de 36 GB o más; 8K en 24 GB (según tabla de hardware del autor) |
| Tipos de cuantización | MLX 4-bit mixta (4-bit/6-bit/8-bit, affine g=64, normas/escalas/sesgos en BF16) con calibración OBS |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), librería `mlx` |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base NousResearch/Arete-27B. Las etiquetas del repositorio lo asocian a `qwen3_5`, lo que sugiere una arquitectura transformer de la familia Qwen3.5, pero no se especifican número de capas, dimensiones de atención, mecanismos de atención ni si emplea Mixture of Experts. Tampoco se documentan los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica destacable de esta publicación es el proceso de cuantización: Xylolabs aplica una cuantización mixta de 4, 6 y 8 bits con grupos affine de tamaño 64, manteniendo normas, escalas y sesgos en BF16, y calibra los pesos mediante OBS (Optimal Brain Surgeon) basado en Hessiano. El autor reporta métricas de fidelidad frente a la referencia BF16: divergencia KL media de 0,019636 y acuerdo top-1 del 93,39 % en WikiText-2, y KL de 0,034444 con acuerdo top-1 del 93,48 % en prosa reservada. Existe también una variante de 8 bits (28,58 GB) con KL de 0,001099 y acuerdo top-1 del 98,30 % en WikiText-2.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generación de código: capacidades inferidas del modelo base Qwen3.5, no verificadas en la documentación disponible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución optimizada en Apple Silicon mediante MLX, con decodificación compatible con `mlx_lm.generate`.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse en un MacBook Pro o Mac mini con 24 GB de memoria unificada para conversaciones de hasta 8K tokens de contexto, sin depender de servicios en la nube.
- Prototipado de aplicaciones de texto en desarrollo: con `mlx_lm.generate` o la API de `mlx-lm`, un desarrollador puede integrar el modelo en scripts y notebooks para pruebas de generación y evaluación de prompts en local.
- Evaluación de cuantizaciones: investigadores pueden comparar esta versión de 4 bits con la de 8 bits y con la referencia BF16 usando las métricas KL y top-1 publicadas, para decidir el equilibrio entre tamaño y fidelidad.
- Despliegue en estaciones de trabajo Apple con 36-64 GB: permite contextos de hasta 32K tokens, adecuado para resumen de documentos largos o análisis de código en local.
- Generación de contenido en entornos sin conectividad: al ser un modelo de pesos abiertos con licencia Apache 2.0, puede usarse en escenarios con requisitos de privacidad o aislamiento de red.
- Base para fine-tuning o adaptación posterior: al derivar de un modelo base abierto, puede servir como punto de partida para ajustes con LoRA o cuantizaciones adicionales, siempre que se respete la licencia Apache 2.0.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a la referencia BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K, etc.):

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 15,49 GB | 0,019636 | 93,39 % | 0,034444 | 93,48 % |
| Xylolabs MLX 8-bit | 28,58 GB | 0,001099 | 98,30 % | 0,001382 | 98,72 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 15,49 GB de pesos en 4 bits; el autor indica que cabe en Mac con 24 GB de memoria unificada (contexto 8K) y con 36, 48, 64, 128 o 256 GB (contexto 32K).
- GPU recomendadas: Apple Silicon (MacBook Pro, Mac mini, Mac Studio, Mac Studio Ultra). No se documenta soporte para GPU NVIDIA.
- Cabe en GPU consumer: no aplica directamente; está diseñado para memoria unificada de Apple Silicon. No se indica compatibilidad con RTX 4090 u otras GPU NVIDIA.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), librería `mlx`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arete-27B-MLX-4bit | 27B (según nombre, no verificado) | Hasta 32K (según hardware) | MLX 4-bit | Apache 2.0 | Hugging Face (Xylolabs) |
| Arete-27B-MLX-8bit | 27B (según nombre, no verificado) | No disponible | MLX 8-bit | Apache 2.0 | Hugging Face (Xylolabs) |
| NousResearch/Arete-27B | 27B (según nombre, no verificado) | No disponible | BF16 (presumible) | No disponible | Hugging Face (NousResearch) |

No se dispone de datos de rendimiento en tareas comparables para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización de 4 bits introduce pérdida de fidelidad: el acuerdo top-1 frente a BF16 es del 93,39 % en WikiText-2, frente al 98,30 % de la versión de 8 bits. Para tareas sensibles a la precisión puede ser preferible la variante de 8 bits.
- El contexto máximo práctico depende de la memoria unificada disponible: 8K en equipos de 24 GB y 32K en equipos de 36 GB o más.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base NousResearch/Arete-27B, cuya licencia no está documentada en la información disponible.
- El recuento de parámetros no está verificado; el tamaño de 27B procede únicamente del nombre del modelo.
- El modelo está orientado a Apple Silicon con MLX; no se documenta compatibilidad con otros runtimes o aceleradores.
- No se han publicado benchmarks de tareas estándar que permitan validar el rendimiento en razonamiento, código o matemáticas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-MLX-4bit
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Variante 8 bits: https://huggingface.co/Xylolabs/Arete-27B-MLX-8bit
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/arete-27b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
