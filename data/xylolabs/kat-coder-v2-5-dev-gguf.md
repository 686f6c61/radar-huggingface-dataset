# Xylolabs/KAT-Coder-V2.5-Dev-GGUF

## Resumen

KAT-Coder-V2.5-Dev-GGUF es la versión cuantizada en formato GGUF del modelo Kwaipilot/KAT-Coder-V2.5-Dev, un modelo de lenguaje especializado en código y agentes con arquitectura MoE de 34.660.610.688 parámetros totales y 3B activos por token, desarrollado por Kwaipilot y entrenado a partir de Qwen3.6-35B-A3B. Esta publicación corre a cargo de Xylolabs, que distribuye los pesos en múltiples niveles de cuantización (Q8_0, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS) usando imatrix, orientados a su ejecución en llama.cpp.

El modelo resuelve el problema de ejecutar un LLM de 35B en hardware con memoria limitada manteniendo una degradación de calidad medida y documentada frente al modelo BF16 original. Incluye modo de razonamiento mediante etiquetas think y está orientado a generación de código, tool calling y flujos agénticos multi-paso. Es relevante porque ofrece pesos abiertos bajo licencia Apache-2.0 con métricas de fidelidad de cuantización publicadas (KL divergence y top-1 agreement sobre WikiText-2, chat, coreano y código).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), derivada de Qwen3.6-35B-A3B |
| Parametros totales | 34.660.610.688 (35B) |
| Parametros activos | 3B por token |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de ejecución usa -c 32768) |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS (con imatrix) |
| Idiomas soportados | en, zh (la evaluación de cuantización incluye texto en coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base en safetensors/Transformers |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 35B parámetros totales y 3B activos por token, entrenado a partir de Qwen3.6-35B-A3B. Según la model card del modelo base, el entrenamiento incluyó fases de SFT y RL orientadas a agentic coding, con mejoras declaradas en la reducción de comportamientos anómalos: etiquetas de herramienta anómalas reducidas en 9 puntos porcentuales (de 9,34% a 0,28%) y repetición continua en un solo turno reducida en 0,34 pp (de 0,34% a 0%). El modelo opera en modo texto únicamente: los componentes de visión/multimodalidad no están incluidos.

La versión GGUF de Xylolabs aplica cuantización con imatrix y publica métricas de fidelidad frente al BF16 (KL divergence media y top-1 agreement) evaluadas en WikiText-2, chat en el formato propio del modelo, coreano y código, ejecutando llama.cpp sobre una NVIDIA H200 con todas las capas en GPU. El modelo base piensa mediante etiquetas think antes de responder.

## Capacidades

- Generación de texto y código en inglés y chino.
- Razonamiento con modo de pensamiento (etiquetas think).
- Tool calling / function calling, con optimización específica de etiquetas de herramienta tras el RL.
- Flujos agénticos y razonamiento multi-paso (agentic coding).
- Conversación multi-turno (pipeline conversational).
- Evaluación de cuantización con texto en coreano, aunque el soporte oficial declarado es en y zh.
- No incluye capacidades de visión ni audio (modelo text-only).

## Casos de uso

- Asistente de programación en IDE: el modelo puede completar y revisar código en inglés o chino con modo de pensamiento activado, ejecutándose localmente en llama.cpp con la cuantización Q4_K_M (22,12 GB) en una GPU de 24 GB.
- Agentes de codificación autónomos: su entrenamiento en agentic coding y tool calling permite orquestar ediciones de ficheros, ejecución de comandos y bucles de corrección multi-paso.
- Integración en pipelines de CI/CD: puede generar parches, tests y revisiones de código mediante function calling, con la ventaja de la licencia Apache-2.0 para uso comercial.
- Despliegue en entornos con memoria limitada: las variantes Q3_K_M (16,84 GB) e IQ3_XXS (13,21 GB) permiten ejecutar el modelo en GPUs de 16 GB o incluso 12 GB con degradación de calidad conocida (top-1 de 91,62% y 87,56% respectivamente).
- Atención al cliente técnica bilingüe (en/zh): conversaciones multi-turno sobre documentación técnica o código con contexto configurable (el ejemplo oficial usa 32768 tokens).
- Evaluación e investigación de cuantización: el repositorio publica KL divergence y top-1 agreement por tamaño de fichero, útil para estudiar el compromiso calidad/memoria en modelos MoE.
- Generación de código en producción con vLLM/SGLang: el modelo base es compatible con Transformers, vLLM, SGLang y KTransformers; la versión GGUF cubre el caso de llama.cpp.

## Benchmarks y rendimiento

La model card del modelo base menciona resultados SOTA en agentic coding entre modelos de escala similar, pero la tabla de benchmarks aparece truncada en la información proporcionada (solo se ven las cabeceras de KAT-Coder-V2.5-Dev y Qwen3.5-27B, sin valores). No se han publicado resultados numéricos completos de benchmarks en la información disponible.

Métricas de fidelidad de cuantización publicadas (frente a BF16, llama.cpp en H200):

| Cuantizacion | Tamano | KL media | Top-1 | Respuestas correctas |
|---|---:|---:|---:|---:|
| Q8_0 | 36,85 GB | 0,0055 | 97,46% | 7/7 |
| Q5_K_M | 26,46 GB | 0,0110 | 96,19% | 7/7 |
| Q4_K_M | 22,12 GB | 0,0183 | 95,21% | 7/7 |
| IQ4_XS | 19,54 GB | 0,0261 | 94,21% | 7/7 |
| Q3_K_M | 16,84 GB | 0,0509 | 91,62% | 7/7 |
| IQ3_XXS | 13,21 GB | 0,1133 | 87,56% | 7/7 |

Nota del autor: un cambio de batch size en BF16 produce una KL media de aproximadamente 0,003, por lo que los ficheros con una brecha menor a ese valor son equivalentes.

## Requisitos de hardware

- VRAM estimada según cuantización: de 13,21 GB (IQ3_XXS) a 36,85 GB (Q8_0); Q4_K_M ocupa 22,12 GB.
- GPU recomendadas: H200 (usada en la evaluación oficial), A100 40/80 GB y H100 para las cuantizaciones mayores; RTX 4090 (24 GB) puede ejecutar Q4_K_M, IQ4_XS y Q5_K_M con margen ajustado.
- Consumer GPU: cabe en RTX 4090 con Q4_K_M/IQ4_XS; Q3_K_M (16,84 GB) e IQ3_XXS (13,21 GB) están pensadas para configuraciones con poca memoria, incluidas GPUs de 16 GB.
- Opciones de despliegue: llama.cpp (llama-server, build b13435 del 17 de diciembre de 2026 o superior) para los GGUF; el modelo base soporta Transformers, vLLM, SGLang y KTransformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KAT-Coder-V2.5-Dev-GGUF | 35B totales / 3B activos (MoE) | No disponible | Apache-2.0 | GGUF en HF |
| Kwaipilot/KAT-Coder-V2.5-Dev (base) | 35B totales / 3B activos (MoE) | No disponible | Apache-2.0 | Safetensors en HF |
| Qwen3.5-27B | 27B (no MoE según la información disponible) | No disponible | No disponible | Mencionado como referencia en benchmarks del modelo base |

La model card del modelo base compara KAT-Coder-V2.5-Dev con Qwen3.5-27B, pero los valores de la comparativa no están disponibles en la información proporcionada. No se dispone de datos de otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Modelo text-only: los componentes de visión/multimodalidad no están incluidos en esta publicación.
- Idiomas oficiales limitados a inglés y chino; el rendimiento en otros idiomas no está garantizado (aunque se evaluó coreano en las métricas de cuantización).
- Las cuantizaciones Q3_K_M e IQ3_XXS están por debajo de 4,5 bpw y presentan una degradación notable (top-1 de 91,62% y 87,56%); el autor las recomienda solo para entornos con memoria limitada.
- La longitud de contexto máxima no está documentada en la información disponible; el ejemplo oficial usa 32768 tokens.
- Riesgo de alucinación no cuantificado en la información disponible; se trata de un modelo de código con modo de razonamiento, por lo que conviene validar sus salidas en producción.
- Requiere llama.cpp b13435 (17 de diciembre de 2026) o superior; versiones anteriores pueden no soportar el modelo.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse las condiciones del fichero NOTICE.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/KAT-Coder-V2.5-Dev-GGUF
- Modelo base: https://huggingface.co/Kwaipilot/KAT-Coder-V2.5-Dev
- Technical report (arXiv): https://huggingface.co/papers/2607.05471
- BENCHMARKS.md: https://huggingface.co/Xylolabs/KAT-Coder-V2.5-Dev-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/KAT-Coder-V2.5-Dev-GGUF/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/KAT-Coder-V2.5-Dev-GGUF/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/KAT-Coder-V2.5-Dev-GGUF/blob/main/NOTICE
- Repositorio Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
