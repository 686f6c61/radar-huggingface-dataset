# Xylolabs/Apriel-Agent-26B-A4B-Preview-GGUF

## Resumen

Apriel-Agent-26B-A4B-Preview es un modelo agéntico de pesos abiertos desarrollado por ServiceNow CoreAI, obtenido mediante post-entrenamiento a partir de Gemma 4 26B-A4B-it. Emplea una arquitectura de mezcla de expertos (MoE) con aproximadamente 26.000 millones de parámetros totales y 4.000 millones activos por token, y está orientado a la ejecución de flujos de trabajo en software empresarial, el cumplimiento de políticas organizativas y la resolución de solicitudes de clientes.

El repositorio reseñado aquí es la cuantización GGUF publicada por Xylolabs, que incluye el codificador visual en Q8_0 y archivos en varios niveles de cuantización (Q8_0, Q6_K, Q5_K_M y Q4_K_M). El modelo acepta entradas de texto e imagen y produce texto, incluidas llamadas a herramientas. Se distribuye bajo licencia MIT y está pensado para ejecutarse en infraestructura propia con llama.cpp.

Su relevancia actual radica en que combina capacidades agénticas (uso de herramientas, razonamiento multi-paso, grounding en conocimiento), comprensión de imágenes y multilingüismo en un modelo MoE de tamaño medio, con una ventana de contexto configurada de 262.144 tokens y pesos abiertos bajo MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 mixture of experts (MoE) |
| Parametros totales | ~26B (25.233.142.046 según metadatos del Hub) |
| Parametros activos | ~4B por token (A4B) |
| Longitud de contexto | 262.144 tokens configurados; post-entrenado hasta 64.000 tokens |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M (imatrix); codificador visual en Q8_0 |
| Idiomas soportados | No disponible (la model card menciona pruebas en inglés y coreano) |
| Licencia | MIT (modelo base Gemma 4 bajo Apache-2.0) |
| Formato de pesos | GGUF (safetensors en el modelo base BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos basado en Gemma 4 26B-A4B-it, con aproximadamente 26.000 millones de parámetros totales y 4.000 millones activos por token. ServiceNow realizó un post-entrenamiento específico para uso de herramientas en software empresarial, con secuencias de hasta 64.000 tokens durante esa fase y un límite de contexto configurado de 262.144 tokens. Los pesos originales están en BF16.

La cuantización GGUF de Xylolabs aplica cuantización con imatrix y mantiene el codificador visual en Q8_0. Según la model card, con ese codificador el modelo de texto BF16 describe 16 imágenes de prueba igual de bien que con el codificador BF16. ServiceNow recomienda el modo de pensamiento con temperatura 1.0, top-p 0.95 y top-k 64, valores que están almacenados en los archivos GGUF. La model card menciona etiquetas think para el modo de razonamiento.

## Capacidades

- Generación de texto y razonamiento, incluido modo de pensamiento (etiquetas think).
- Comprensión de imágenes: entrada image-text-to-text con codificador visual.
- Uso de herramientas y function calling, orientado a software empresarial.
- Ejecución de flujos de trabajo entre aplicaciones y cumplimiento de políticas organizativas.
- Atención al cliente gobernada por políticas y soporte con grounding en conocimiento.
- Análisis de hojas de cálculo.
- Capacidades multilingües heredadas de Gemma (la evaluación incluye prompts en coreano).
- Razonamiento multi-paso propio de un modelo agéntico.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 262.144 tokens de ventana y aplicar políticas organizativas, con una puntuación de 40,55% en τ³-Banking (pass rate estricto).
- Ejecución de flujos de trabajo entre aplicaciones: integrado mediante tool calling para orquestar acciones en sistemas empresariales, respaldado por 38,83% en AutomationBench (Public, strict pass rate) y 58,63% en EnterpriseOps Gym v1.1.
- Soporte con grounding en conocimiento: respuestas basadas en documentación interna, aprovechando la ventana de contexto extendida para incluir manuales y registros.
- Análisis de hojas de cálculo: interpretación de datos tabulares y generación de resúmenes o acciones derivadas.
- Automatización de operaciones empresariales: entornos simulados de operaciones (EnterpriseOps Gym) para tareas repetitivas con validación de políticas.
- Asistentes multimodales: procesamiento de capturas, documentos escaneados o imágenes junto con texto, gracias al codificador visual en Q8_0.
- Despliegue en infraestructura propia: ejecución local con llama.cpp para entornos con requisitos de privacidad, al estar bajo licencia MIT.

## Benchmarks y rendimiento

Resultados de evaluación del modelo base (ServiceNow):

| Benchmark | Resultado |
|---|---|
| AutomationBench (Public, strict pass rate) | 38,83% |
| EnterpriseOps Gym v1.1 | 58,63% |
| τ³-Banking | 40,55% |

La model card indica que es competitivo o supera a modelos occidentales de pesos abiertos de tamaño similar (Inkling 2 Mini) y a modelos mucho mayores (Reflection's Beam 1.0, NVIDIA Nemotron 3.5 Super VL) en benchmarks agénticos empresariales.

Fidelidad de las cuantizaciones GGUF frente a BF16 (56 prompts retenidos: 44 generales, 6 en coreano, 6 de oficina y código; la mitad en modo de pensamiento):

| Cuantizacion | Tamano | KL | Top-1 | Answers |
|---|---:|---:|---:|---:|
| Xylolabs Q8_0 | 26,86 GB | 0,0049 | 98,44% | 7/7 |
| Xylolabs Q6_K | 23,17 GB | 0,0058 | 98,41% | 7/7 |
| Xylolabs Q5_K_M | 19,88 GB | 0,0095 | 98,02% | 7/7 |
| Xylolabs Q4_K_M | 17,72 GB | 0,0179 | 97,06% | 7/7 |
| BF16 con otro batch size (ruido del propio modelo) | — | 0,0034 | 98,43% | — |

La model card advierte que las diferencias menores que el ruido del propio modelo (por ejemplo, entre Q8_0 y Q6_K) no son significativas, y que texto crudo como WikiText-2 da valores inestables para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 17,72 GB (Q4_K_M) y 26,86 GB (Q8_0) solo para pesos, más overhead de contexto y KV cache; con 262.144 tokens de contexto el KV cache puede ser muy grande.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer de 24 GB o más para Q4_K_M/Q5_K_M con contexto moderado.
- Cabe en GPU consumer: sí, en tarjetas de 24 GB (RTX 3090, RTX 4090) con Q4_K_M y contextos reducidos; Q8_0 requiere más de 32 GB.
- Opciones de despliegue: llama.cpp (llama-server, b13599 o superior), con descarga directa vía `-hf`; el codificador visual se descarga junto con el modelo. Compatible con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apriel-Agent-26B-A4B-Preview | ~26B totales, ~4B activos | 262.144 tokens | 38,83% AutomationBench; 58,63% EnterpriseOps Gym; 40,55% τ³-Banking | MIT | Pesos abiertos (HF) |
| Inkling 2 Mini | Tamaño similar (no detallado) | No disponible | Competitivo según la model card | No disponible | No disponible |
| Reflection's Beam 1.0 | Mucho mayor | No disponible | Superado según la model card | No disponible | No disponible |
| NVIDIA Nemotron 3.5 Super VL | Mucho mayor | No disponible | Superado según la model card | No disponible | No disponible |

## Limitaciones y advertencias

- Riesgo de alucinación inherente a los modelos de lenguaje; la model card incluye secciones de limitaciones y uso responsable.
- La evaluación de cuantizaciones se basa en 56 prompts retenidos, por lo que las diferencias pequeñas de KL y Top-1 no son concluyentes.
- Texto crudo como WikiText-2 produce valores inestables para este modelo; no hay puntuación publicada con ese tipo de dato.
- Idiomas soportados no detallados; la evaluación solo cubre inglés y coreano.
- El modelo está post-entrenado hasta 64.000 tokens aunque el contexto configurado sea de 262.144; el rendimiento más allá de 64.000 tokens no está validado en la información disponible.
- Licencia MIT para el modelo, pero el modelo base Gemma 4 está bajo Apache-2.0; revisar NOTICE y LICENSE.md para obligaciones de atribución.
- Requiere llama.cpp b13599 o superior para el soporte de visión.
- El repositorio GGUF ocupa 193,8 GB en total por incluir múltiples cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Apriel-Agent-26B-A4B-Preview-GGUF
- Modelo base: https://huggingface.co/ServiceNow-AI/Apriel-Agent-26B-A4B-Preview
- Modelo Gemma 4 base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Playground: https://huggingface.co/spaces/ServiceNow-AI/apriel-playground
- Anuncio: https://huggingface.co/spaces/ServiceNow-AI/apriel-agent-preview
- Informe técnico: https://huggingface.co/spaces/ServiceNow-AI/apriel-agent-preview/resolve/main/assets/Apriel-Agent-Technical-Report.pdf
- Benchmarks de cuantización: https://huggingface.co/Xylolabs/Apriel-Agent-26B-A4B-Preview-GGUF/blob/main/BENCHMARKS.md
- CSV de precisión por tamaño: https://huggingface.co/Xylolabs/Apriel-Agent-26B-A4B-Preview-GGUF/blob/main/accuracy-by-size.csv
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- arXiv: 2612.25636
