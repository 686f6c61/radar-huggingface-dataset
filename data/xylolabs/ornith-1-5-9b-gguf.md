# Xylolabs/Ornith-1.5-9B-GGUF

## Resumen

Ornith-1.5-9B-GGUF es la colección de cuantizaciones GGUF publicada por Xylolabs para el modelo base ornith-ai/Ornith-1.5-9B, un transformer de 8.953.803.264 parámetros (aproximadamente 9B) orientado a generación de texto conversacional. El repositorio ofrece una escalera completa de cuantizaciones, desde Q2_K hasta Q8_0, además de variantes IQ propias de Xylolabs (IQ1_S a IQ4_NL) calibradas con imatrix y evaluadas frente a una referencia BF16 mediante divergencia KL sobre WikiText-2 y prosa reservada.

La relevancia de esta ficha reside en que el artefacto publicado no es el modelo original, sino su destilado en formato llama.cpp: permite ejecutar un modelo de casi 9B parámetros en hardware de consumo con pérdidas de fidelidad medibles y documentadas. La model card reporta métricas de divergencia KL y acuerdo top-1 por cada nivel de cuantización, lo que facilita elegir el compromiso tamaño/calidad según la VRAM disponible.

La licencia MIT del repositorio y del modelo base facilita su uso comercial, aunque la información disponible no detalla la composición del dataset de entrenamiento, los idiomas soportados ni los resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K). Esta ficha distingue explícitamente entre los datos verificados del artefacto GGUF y los aspectos del modelo base que no se han publicado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalles internos no disponibles) |
| Parámetros totales | 8.953.803.264 (aproximadamente 9B) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 32K tokens (según la tabla de hardware de la model card) |
| Tipos de cuantización | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; variantes Xylolabs: IQ1_S, IQ1_M, IQ2_XXS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, IQ3_M, IQ4_NL |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (para llama.cpp); el modelo base en safetensors |
| Tamaño del repositorio | 85,9 GB |
| Calibración | Imatrix |
| Compatibilidad | llama.cpp, endpoints compatibles |

## Arquitectura y entrenamiento

El repositorio documenta únicamente el proceso de cuantización, no la arquitectura interna del modelo base. Se sabe que Ornith-1.5-9B es un transformer decoder-only de 9B parámetros con una ventana de contexto de 32K tokens, según la tabla de hardware incluida en la model card. No se dispone de información sobre el número de capas, dimensiones ocultas, mecanismo de atención (si emplea atención lineal, decodificación especulativa u otras innovaciones) ni sobre la composición del dataset de entrenamiento.

En cuanto al proceso de cuantización, Xylolabs aplica calibración imatrix y evalúa cada nivel frente a una referencia BF16 completa en GPU. La evaluación se realizó el 2026-12-09 sobre referencias KL BF16 exactas, confirmando una escalera estrictamente monótona de calidad. Las variantes IQ por debajo de 4,5 bits por peso están marcadas como "pending" y orientadas a entornos con memoria limitada; algunas fueron ajustadas en tipos de tensor para coincidir con el tamaño de cuantizaciones públicas de referencia. No se documenta si el modelo base recibió RLHF, DPO u otras etapas de alineamiento.

## Capacidades

- Generación de texto conversacional (pipeline_tag: text-generation, tag "conversational").
- Ejecución local mediante llama.cpp con CLI (`llama-cli -hf Xylolabs/Ornith-1.5-9B-GGUF:Q4_K_M`).
- Compatibilidad con endpoints compatibles (tag `endpoints_compatible`).
- Ventana de contexto de 32K tokens para conversaciones multi-turno y documentos largos.
- Escalera de cuantización que permite ajustar calidad frente a memoria disponible.
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes, visión o audio: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local: con 32K tokens de contexto y cuantización Q4_K_M (5,78 GB), el modelo puede mantener conversaciones multi-turno con historial extenso en un portátil con GPU de 8-12 GB de VRAM, sin depender de servicios en la nube.
- Despliegue en estaciones de trabajo con RTX 4090/3090: la model card indica que Q8_0 (9,79 GB) cabe en 24 GB de VRAM con contexto de 32K, lo que permite servir el modelo con la máxima fidelidad (KL de 0,005353 y 97,90% de acuerdo top-1) en hardware de consumo de gama alta.
- Prototipado rápido en Mac Studio: la tabla de hardware confirma compatibilidad con Mac Studio M5 Max de 128 GB usando Q8_0 a 32K de contexto, útil para equipos de investigación que trabajan en Apple Silicon.
- Evaluación comparativa de cuantizaciones: las métricas KL y top-1 publicadas por rung permiten a un equipo elegir el nivel de cuantización óptimo para su presupuesto de memoria sin necesidad de re-evaluar, usando los CSV y gráficas incluidas en el repo.
- Entornos con memoria muy limitada: las variantes IQ1_S (2,743 GB) e IQ2_XXS (2,812 GB) permiten ejecutar un modelo de 9B en GPUs de 4 GB o en sistemas embebidos, aceptando la degradación de fidelidad documentada.
- Integración en pipelines de generación de texto por lotes: al ser GGUF compatible con llama.cpp y endpoints compatibles, puede incorporarse en servicios de procesamiento de documentos o resumen donde el coste por token sea crítico.
- Investigación sobre cuantización: el repositorio sirve como referencia reproducible para estudiar el impacto de imatrix y de distintos esquemas de cuantización (K-quants frente a I-quants) sobre la divergencia KL.

## Benchmarks y rendimiento

La model card no publica benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.). Sí incluye métricas de fidelidad de cuantización frente a la referencia BF16:

| Cuantización | Tamaño | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,91 GB | 0,312257 | 76,89% | 0,303031 | 77,53% |
| Q3_K_M | 4,74 GB | 0,138756 | 84,95% | 0,128388 | 85,04% |
| IQ4_XS | 5,33 GB | 0,056063 | 91,04% | 0,046336 | 90,92% |
| Q4_K_S | 5,49 GB | 0,046676 | 91,50% | 0,038525 | 91,46% |
| Q4_K_M | 5,78 GB | 0,042200 | 92,09% | 0,033990 | 92,08% |
| Q5_K_M | 6,64 GB | 0,015203 | 95,40% | 0,010532 | 95,75% |
| Q6_K | 7,56 GB | 0,012215 | 96,14% | 0,005495 | 96,75% |
| Q8_0 | 9,79 GB | 0,005353 | 97,90% | 0,002106 | 98,13% |

Las variantes IQ de Xylolabs (IQ1_S a IQ4_NL) figuran como "pending" y no tienen métricas publicadas. No se han publicado resultados de benchmarks de capacidad en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 2,743 GB (IQ1_S) hasta 9,79 GB (Q8_0) solo para pesos; hay que sumar la memoria de la caché KV para el contexto, que con 32K tokens puede ser significativa.
- GPU recomendadas según la model card: RTX 4090/3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB), todas con Q8_0 a 32K de contexto.
- Cabe en GPU de consumo: sí. Q4_K_M (5,78 GB) es viable en GPUs de 8 GB; Q2_K (3,91 GB) en GPUs de 6 GB; las variantes IQ1/IQ2 en GPUs de 4 GB.
- Apple Silicon: Mac Studio M5 Max (128 GB) con Q8_0 a 32K.
- Opciones de despliegue: llama.cpp (CLI y servidor), endpoints compatibles; Ollama, vLLM y TGI no se mencionan explícitamente en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el propio modelo base ornith-ai/Ornith-1.5-9B en safetensors sería la alternativa de máxima fidelidad, pero no se han publicado sus benchmarks ni sus especificaciones completas en esta información.

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-GGUF | 8,95B | 32K | GGUF | MIT | Hugging Face |
| ornith-ai/Ornith-1.5-9B | 8,95B | no disponible | safetensors | MIT | Hugging Face |
| Otros modelos de 9B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La información disponible no documenta sesgos conocidos del modelo base; se recomienda evaluar el modelo en el dominio de despliegue antes de usarlo en producción.
- Riesgo de alucinación: no cuantificado en la model card; al ser un modelo generativo de 9B, es esperable, pero no hay datos que lo confirmen.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento adecuado en castellano sin evaluación previa.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ1, IQ2, IQ3) degradan notablemente la fidelidad: Q2_K baja al 76,89% de acuerdo top-1 en WikiText-2, lo que puede afectar a tareas sensibles a la precisión.
- Las variantes IQ de Xylolabs figuran como "pending" y algunas fueron ajustadas en tipos de tensor para coincidir con el tamaño de cuantizaciones públicas de referencia; su calidad no está validada con métricas publicadas.
- El contexto de 32K requiere memoria adicional para la caché KV; la tabla de hardware asume Q8_0 con 32K, pero no se detalla el consumo exacto.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del modelo base ornith-ai/Ornith-1.5-9B, que la model card declara también MIT.
- El repositorio ocupa 85,9 GB, por lo que la descarga completa no es práctica; conviene descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Ornith-1.5-9B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: no disponible en la información proporcionada
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada
