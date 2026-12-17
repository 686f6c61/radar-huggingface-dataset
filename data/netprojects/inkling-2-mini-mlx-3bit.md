# netprojects/Inkling-2-Mini-MLX-3bit

## Resumen

Inkling-2-Mini-MLX-3bit es una cuantización de precisión mixta de 3 bits, optimizada para Apple Silicon mediante MLX, del modelo multimodal Inkling-2-Mini de Thinking Machines. El modelo original es un mixture-of-experts (MoE) en bucle con 26.400 millones de parámetros totales y aproximadamente 3.400 millones activos por token, capaz de procesar texto e imagen con una ventana de contexto de hasta 1 millón de tokens. Esta versión reduce el peso a 14,1 GB (más 0,64 GB del borrador de decodificación especulativa DSpark), pensada para Macs con 32 GB de memoria unificada.

La relevancia de esta build radica en su técnica de cuantización LayerFit: en lugar de aplicar el mismo formato a todas las capas, mide la sensibilidad de cada grupo de capas y asigna bits de forma no uniforme, manteniendo los expertos enrutados de las capas 0-17 en NVFP4 nativo sin pérdida y comprimiendo a 3 bits las capas 18-23. El resultado, a igual tamaño que una cuantización estándar de 3 bits, reduce la divergencia KL frente a la implementación original de Thinking Machines de 0,0424 a 0,0157 (un 63 % menos) y conserva el 95,9 % de los siguientes tokens idénticos.

Se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors y cuantización MLX, e incluye el codificador de visión. Es compatible con MLX-VLM 0.8.1+ desde PyPI y con LM Studio, con soporte de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE en bucle (looped mixture-of-experts) con 24 capas, de las cuales las 12 centrales se ejecutan tres veces (48 pasadas de capa por token); codificador de visión incluido |
| Parametros totales | 26,4 B (modelo base Inkling-2-Mini) |
| Parametros activos | ~3,4 B por token |
| Longitud de contexto | Hasta 1 M tokens |
| Tipos de cuantizacion | 3 bits con receta de precisión mixta LayerFit: expertos enrutados de capas 0-17 en NVFP4 nativo (salvo gate y down de capa 14 y up de capa 15, en 3 bits afín grupo 64); expertos de capas 18-23 en 3 bits afín grupo 128; atención en 8 bits (grupo 64) en capas 6, 8 y 12, 5 bits en capas 19-22 y 6 bits en el resto; embeddings y capa de salida en 5 bits; codificador de visión en 4 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), más borrador DSpark en `mtp.safetensors` (0,64 GB) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini de Thinking Machines emplea una arquitectura MoE en bucle: 24 capas en total, de las cuales las doce centrales se aplican tres veces, sumando 48 pasadas de capa por token. Con 26,4 B de parámetros totales y unos 3,4 B activos, el diseño busca mantener capacidad de representación con un coste de cómputo por token reducido. Acepta entrada de texto e imagen y soporta contextos de hasta 1 M de tokens. El modelo base incluye un borrador de decodificación especulativa DSpark, empaquetado en esta build como `mtp.safetensors`, que acelera la generación.

Esta cuantización concreta es obra de netprojects y aplica la metodología LayerFit (versión v0.7, actualizada el 29 de noviembre de 2026). LayerFit mide de forma independiente el impacto de cada decisión de cuantización en cada parte de cada capa y busca, a tamaño fijo, la receta que minimiza la divergencia respecto al modelo original. La receta completa por capa está en `quant-recipe.json`. Los expertos NVFP4 que se conservan como nativos son idénticos byte a byte a los pesos publicados por Thinking Machines en el formato nvfp4 de MLX, por lo que no añaden error. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes: pipeline image-text-to-text con codificador de visión cuantizado a 4 bits.
- Soporte de tool calling y function calling (incluido en MLX-VLM 0.8.1+).
- Contexto largo de hasta 1 M tokens, apto para documentos extensos y conversaciones prolongadas.
- Decodificación especulativa mediante el borrador DSpark incluido (`mtp.safetensors`), con la librería opcional `inkling2-mlx` v0.2.9.
- Capacidades multilingües: no disponible.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente local en Mac con 32 GB: el modelo cabe en memoria unificada (14,1 GB de pesos más 0,64 GB de borrador) y permite conversaciones privadas sin conexión, con tool calling para consultar APIs locales o ejecutar acciones.
- Análisis de documentos largos: la ventana de 1 M tokens permite resumir, extraer datos o responder preguntas sobre contratos, informes o bases de código extensas en una sola pasada.
- Procesamiento de documentos con imágenes: el pipeline image-text-to-text permite extraer información de capturas, escaneos o diagramas combinados con texto, por ejemplo para clasificar facturas o revisar formularios.
- Automatización de agentes en local: con soporte de tool calling y contexto largo, se puede usar como cerebro de agentes que encadenan varias herramientas en flujos multi-paso sobre datos locales.
- Prototipado de aplicaciones multimodales en Apple Silicon: los desarrolladores pueden integrar el modelo con MLX-VLM o LM Studio para validar funcionalidades de visión y lenguaje antes de pasar a despliegues en servidor.
- Generación asistida en entornos de desarrollo: integrado en editores o scripts mediante MLX, puede completar código o explicar fragmentos, aunque sin benchmarks de código publicados conviene validar su calidad en la tarea concreta.
- Evaluación de cuantizaciones: útil como referencia para comparar la pérdida de calidad de distintas recetas LayerFit (2, 2,5, 3 y 4 bits) frente a la implementación original en Transformers.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a métricas de fidelidad de la cuantización frente a la implementación en Transformers de Thinking Machines y a GSM8K con 50 preguntas:

| Build | Tamano | Mismo siguiente token que el codigo original | KL frente al codigo original | GSM8K (50 preguntas) | Memoria pico con prompt de 8K tokens |
|---|---|---|---|---|---|
| MLX-4-8bit (64 GB+) | 19,5 GB + 0,64 GB | 98,4 % | 0,0018 | 47/50 | 27,8 GB |
| LayerFit 3bit (esta build) | 14,1 GB + 0,64 GB | 95,9 % | 0,0157 | 48/50 | 21,4 GB |
| LayerFit 2.5bit | 10,8 GB + 0,64 GB | 91,0 % | 0,0656 | 46/50 | 18,25 GB |
| LayerFit 2bit | 9,5 GB + 0,64 GB | 90,2 % | 0,1066 | 47/50 | 17,05 GB |
| LayerFit 4bit | 16,5 GB + 0,64 GB | 98,6 % | 0,0023 | 48/50 | 23,6 GB |

Comparación a igual tamaño (14,1 GB) entre cuantización estándar y LayerFit:

| Build | Mismo siguiente token | KL |
|---|---|---|
| 3 bits estándar | 95,5 % | 0,0424 |
| LayerFit 3 bits (esta build) | 95,9 % | 0,0157 (63 % menor) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval u otros) del modelo base en la información disponible.

## Requisitos de hardware

- Memoria: diseñado para Macs con 32 GB de memoria unificada; memoria pico de 21,4 GB con un prompt de 8.000 tokens.
- Tamaño en disco: 14,1 GB de pesos más 0,64 GB del borrador DSpark.
- GPU recomendadas: Apple Silicon con 32 GB o más (por ejemplo, Mac con chip M-series de 32 GB). Para 16 GB existe la build de 2 bits (9,5 GB); para 24 GB, la de 2,5 bits (10,8 GB); para 64 GB o más, la de 4/8 bits (19,5 GB).
- GPU NVIDIA (A100, H100, RTX 4090): no disponible; esta build usa el formato MLX, específico de Apple Silicon.
- Despliegue: MLX-VLM 0.8.1+ desde PyPI, LM Studio, y la librería opcional `inkling2-mlx` v0.2.9 para decodificación más rápida con el borrador DSpark.
- Latencia y throughput: no disponibles.
- Ajuste opcional de memoria: `sudo sysctl iogpu.wired_limit_mb=12800` para permitir que la GPU use más memoria (efectivo hasta reiniciar).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-MLX-3bit (esta build) | 26,4 B totales, ~3,4 B activos | 1 M tokens | MLX safetensors, 3 bits LayerFit | Apache 2.0 | 14,1 GB, KL 0,0157 frente al original |
| Inkling-2-Mini LayerFit 4bit (netprojects) | 26,4 B totales, ~3,4 B activos | 1 M tokens | MLX safetensors, 4 bits LayerFit | Apache 2.0 | 16,5 GB, KL 0,0023, recomendado para 32/48 GB |
| Inkling-2-Mini MLX-4-8bit (netprojects) | 26,4 B totales, ~3,4 B activos | 1 M tokens | MLX safetensors, 4/8 bits | Apache 2.0 | 19,5 GB, KL 0,0018, para 64 GB o más |
| thinkingmachines/Inkling-2-Mini (original) | 26,4 B totales, ~3,4 B activos | 1 M tokens | Pesos originales (Transformers) | Apache 2.0 | Referencia de calidad; requiere más memoria y no está optimizado para MLX |

No se dispone de datos de otros modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- Al ser una cuantización de 3 bits, existe una pérdida medible de fidelidad: el 95,9 % de siguientes tokens coinciden con el original y la KL es 0,0157; en tareas sensibles a la precisión conviene usar la build de 4 bits o la de 4/8 bits.
- El borrador DSpark añade 0,64 GB de memoria y requiere la librería opcional `inkling2-mlx` para aprovecharse; sin ella se usa MLX-VLM estándar.
- Los pesos están en formato MLX y solo funcionan en Apple Silicon; no son directamente utilizables en GPUs NVIDIA ni en servidores x86 convencionales.
- En Macs de 32 GB con prompts muy largos puede ser necesario cerrar aplicaciones y limitar el prompt a unos miles de tokens; la memoria pico con 8K tokens es de 21,4 GB.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo base.
- Los benchmarks publicados se limitan a GSM8K con 50 preguntas y a métricas de fidelidad de cuantización; no hay evaluación exhaustiva de razonamiento, código o visión.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Thinking Machines, también Apache 2.0 según la model card.
- La model card indica que los archivos se reemplazaron el 29 de noviembre de 2026 por una nueva build LayerFit v0.7; las métricas corresponden a esa revisión.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-3bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Librería opcional inkling2-mlx: https://github.com/internet-projects/inkling2-mlx
- Build LayerFit 4bit: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-4bit
- Build LayerFit 2.5bit: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2.5bit
- Build LayerFit 2bit: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2bit
- Build MLX-4-8bit: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4-8bit
- Perfil del autor: https://huggingface.co/netprojects
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
