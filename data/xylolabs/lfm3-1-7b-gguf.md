# Xylolabs/LFM3-1.7B-GGUF

## Resumen

LFM3-1.7B-GGUF es una colección de cuantizaciones en formato GGUF del modelo LFM3-1.7B de LiquidAI, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer de 1.728.801.600 parámetros (aproximadamente 1,73 mil millones) orientado a uso conversacional, y esta versión lo redistribuye en 17 ficheros GGUF que cubren desde 8 bits por peso (Q8_0, 1,846 GB) hasta 1 bit por peso (IQ1_S, 0,487 GB), lo que permite ejecutarlo en hardware muy limitado.

La relevancia de esta publicación radica en que las cuantizaciones se han generado con una importance matrix (imatrix), una técnica que pondera los pesos según su impacto en la perplejidad para reducir la degradación en cuantizaciones agresivas. La model card documenta métricas de fidelidad (divergencia KL y acuerdo top-1 frente a la referencia BF16 en WikiText-2, chat y texto reservado) para cada variante, lo que permite elegir el compromiso tamaño-calidad con datos concretos en lugar de estimaciones.

El modelo se distribuye bajo la LFM Open License v1.0 (licencia "other" con nombre lfm1.0) y declara compatibilidad con endpoints. Con 32.638 descargas y una actualización reciente (24 de diciembre de 2026), es una opción práctica para despliegues locales de un modelo conversacional de ~1,7B en CPU o en GPU de gama de entrada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (según modelo base LiquidAI/LFM3-1.7B; detalles de capas no disponibles) |
| Parámetros totales | 1.728.801.600 (~1,73B) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada; el ejemplo de uso emplea `-c 4096` |
| Tipos de cuantización | Q8_0, MIX-Q6_K, MIX-Q5_K_M, MIX-Q4_K_M, Q4_K_S, IQ4_NL, MIX-IQ4_XS, MIX-Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, MIX-Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | No disponibles |
| Licencia | LFM Open License v1.0 (lfm1.0, categoría "other") |
| Formato de pesos | GGUF (con imatrix) |

## Arquitectura y entrenamiento

Esta ficha corresponde a una conversión y cuantización, no a un entrenamiento propio: Xylolabs tomó el checkpoint LiquidAI/LFM3-1.7B (revisión `f382538cba9c`) y lo transformó a GGUF cuantizado mediante una importance matrix. La model card no detalla la arquitectura interna del modelo base (número de capas, dimensión oculta, tipo de atención) ni el proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO), por lo que esos datos deben consultarse en la model card de LiquidAI.

La innovación técnica documentada en esta publicación es el propio proceso de cuantización: los ficheros etiquetados como "MIX" combinan esquemas de cuantización por capa o por tensor, y todos ellos se calibran con imatrix. La model card publica la divergencia KL media y el acuerdo top-1 frente a la referencia BF16 GGUF sobre tres conjuntos (WikiText-2 con 80 fragmentos, chat con 40 y texto reservado con 40), lo que permite verificar empíricamente dónde empieza la degradación significativa. Las variantes por debajo de 4,5 bits por peso están marcadas explícitamente como "para uso con memoria limitada".

## Capacidades

- Generación de texto y uso conversacional: la etiqueta `conversational` y los fragmentos de chat usados en la evaluación confirman que el modelo está ajustado para diálogo.
- Razonamiento y conocimiento general: no hay benchmarks publicados en la información disponible que cuantifiquen MMLU, GSM8K o HumanEval.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: la model card incluye una sección "Quickstart with agents" con un prompt para agentes de programación, pero se refiere al flujo de ejecución en llama.cpp, no a capacidades de agente del modelo.
- Capacidades multilingües: no disponibles (los idiomas no están declarados en los metadatos).
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que el repositorio puede servirse a través de la infraestructura de endpoints de Hugging Face.

## Casos de uso

- Despliegue local en portátiles sin GPU: con MIX-Q4_K_M (1,092 GB) o MIX-IQ4_XS (1,000 GB) el modelo cabe en RAM convencional y se ejecuta en CPU con llama.cpp, manteniendo un 91,05% y un 86,93% de acuerdo top-1 respectivamente, suficiente para tareas conversacionales de baja exigencia.
- Asistentes de texto integrados en aplicaciones de escritorio: el tamaño de 1,05–1,26 GB de las variantes Q4/Q5 permite empaquetar el modelo dentro de una aplicación de escritorio sin depender de la nube.
- Evaluación y prototipado de pipelines RAG: usar un fichero GGUF de calidad alta (Q8_0 o MIX-Q6_K) para experimentar con fragmentación de contexto y prompts de sistema antes de fijar el modelo definitivo.
- Generación de texto en entornos con RAM restringida (por ejemplo, Raspberry Pi o contenedores pequeños): las variantes IQ2/IQ1 (0,487–0,650 GB) permiten mantener un modelo conversacional vivo en 1 GB de memoria, a costa de un acuerdo top-1 de entre el 23,23% y el 70,23%.
- Servicio de inferencia con llama.cpp en un servidor modesto: llama.cpp soporta offload parcial a GPU y ejecución híbrida, de modo que un servidor con una GPU de gama de entrada puede atender varias sesiones concurrentes con una ventana de 4096 tokens.
- Docencia y formación en cuantización de modelos: el repositorio publica dos gráficas (KL medio y acuerdo top-1 frente al tamaño) y un CSV por tamaño, útiles para explicar el compromiso entre bits por peso y fidelidad con un caso real y reproducible.
- Integración en agentes de programación con flujo automático: la model card ofrece un prompt listo para que un agente de código descargue y ejecute el modelo en llama.cpp (requiere b12531 o superior con soporte LFM3).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí publica métricas de fidelidad de cuantización frente a la referencia BF16 GGUF:

| Cuantización | Tamaño | KL medio | Acuerdo top-1 |
|---|---:|---:|---:|
| Q8_0 | 1,846 GB | 0,003359 | 96,94% |
| MIX-Q6_K | 1,427 GB | 0,006900 | 95,78% |
| MIX-Q5_K_M | 1,259 GB | 0,016603 | 93,54% |
| MIX-Q4_K_M | 1,092 GB | 0,031656 | 91,05% |
| Q4_K_S | 1,053 GB | 0,098428 | 84,74% |
| IQ4_NL | 1,050 GB | 0,132349 | 82,73% |
| MIX-IQ4_XS | 1,000 GB | 0,073172 | 86,93% |
| MIX-Q3_K_M | 0,872 GB | 0,144616 | 82,00% |
| IQ3_M | 0,869 GB | 0,263641 | 75,62% |
| IQ3_S | 0,855 GB | 0,308602 | 73,76% |
| IQ3_XXS | 0,750 GB | 0,459513 | 68,45% |
| MIX-Q2_K | 0,651 GB | 0,399973 | 70,23% |
| IQ2_M | 0,650 GB | 0,576009 | 65,23% |
| IQ2_S | 0,629 GB | 0,907635 | 57,20% |
| IQ2_XS | 0,616 GB | 1,079483 | 53,55% |
| IQ2_XXS | 0,572 GB | 1,666535 | 43,83% |
| IQ1_M | 0,519 GB | 2,390391 | 33,88% |
| IQ1_S | 0,487 GB | 3,211992 | 23,23% |

Evaluación realizada contra la referencia BF16 GGUF en WikiText-2 (80 fragmentos), chat (40 fragmentos) y texto reservado (40 fragmentos). Las variantes por debajo de 4,5 bits por peso están marcadas en la model card como de uso para memoria limitada.

## Requisitos de hardware

- VRAM/RAM para inferencia: los tamaños de fichero (0,487 GB en IQ1_S hasta 1,846 GB en Q8_0) cubren solo los pesos; hay que añadir memoria para el runtime de llama.cpp y la caché KV, proporcional a la ventana de contexto. Con `-c 4096` y un modelo de 1,7B, la caché KV es del orden de cientos de MB.
- GPU recomendadas: no hay recomendaciones explícitas en la información disponible. Por tamaño, cualquier GPU con 4 GB o más de VRAM puede alojar las variantes Q4/Q5 con offload completo; las GPU de 8–24 GB (RTX 3060, RTX 4090, A100, H100) sobran para este modelo y permiten ventanas de contexto mayores y más sesiones concurrentes.
- GPU de consumo: sí cabe en GPU de consumo. Las variantes MIX-Q4_K_M (1,092 GB), MIX-Q5_K_M (1,259 GB) y Q8_0 (1,846 GB) entran holgadamente en tarjetas de 4 GB o más, e incluso las variantes IQ2/IQ1 caben en 2 GB.
- Opciones de despliegue: llama.cpp (requiere build b12531 o superior con soporte LFM3), y por extensión los runners basados en llama.cpp compatibles con GGUF. La model card no menciona vLLM, TGI, Ollama ni otros motores; el tag `endpoints_compatible` apunta a la infraestructura de endpoints de Hugging Face.
- Latencia y throughput: no disponibles. La model card no publica mediciones de tokens por segundo ni de latencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tarea del modelo base en la información proporcionada, por lo que la comparación se limita a parámetros, formato y licencia:

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Xylolabs/LFM3-1.7B-GGUF (esta ficha) | 1,73B | No disponible | GGUF (17 cuantizaciones, con imatrix) | LFM Open License v1.0 | Hugging Face, 32.638 descargas |
| LiquidAI/LFM3-1.7B (modelo base) | 1,73B | No disponible | Pesos originales (no especificado) | LFM Open License v1.0 | Hugging Face (revisión `f382538cba9c`) |

No se han identificado en la información proporcionada otros modelos comparables de la misma categoría (conversacionales de ~1,7B en GGUF). Cualquier comparación de rendimiento con alternativas como Qwen, Llama o Gemma de tamaño similar requeriría datos de benchmarks que aquí no constan.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta sesgos del modelo base ni del proceso de cuantización.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de tasas de alucinación. En un modelo de 1,7B el riesgo es estructuralmente alto y debe mitigarse con verificación externa.
- Degradación por cuantización: en las variantes por debajo de 4,5 bits por peso el acuerdo top-1 cae por debajo del 75% (IQ3_M: 75,62%; IQ2_S: 57,20%; IQ1_S: 23,23%). La propia model card las etiqueta como de uso para memoria limitada; no son adecuadas para tareas que exijan fidelidad.
- Limitaciones de contexto e idioma: la longitud de contexto no está declarada en la información disponible, y los idiomas soportados tampoco. El ejemplo de la model card usa 4096 tokens, pero no debe asumirse como máximo.
- Restricciones de licencia: la LFM Open License v1.0 es una licencia "other" con condiciones propias; antes de un uso comercial hay que revisar el fichero LICENSE del repositorio. No es una licencia permisiva tipo Apache 2.0 o MIT.
- Dependencia de la versión de llama.cpp: la model card exige llama.cpp b12531 o superior con soporte LFM3; builds anteriores no cargarán el modelo correctamente.
- Repositorio de terceros: la cuantización la realiza Xylolabs, no LiquidAI. La licencia y las garantías del modelo base siguen aplicando, pero la calidad de la conversión depende del procedimiento de terceros; conviene validar contra la referencia BF16 antes de usarla en producción.
- Tamaño del repositorio: 16,2 GB en total, lo que puede ser problemático en entornos con cuota de disco o de descarga limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LFM3-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B (revisión `f382538cba9c99c6706a608e91c567c7b530b751`)
- Guía de ejecución del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/lfm3-1.7b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de LiquidAI sobre LFM3: https://www.liquid.ai/blog/lfm3
- Documentación de LFM: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground de LiquidAI: https://playground.liquid.ai/
- Consola de LiquidAI: https://console.liquid.ai/dashboard
- Benchmarks detallados (relativo al repositorio): BENCHMARKS.md
- CSV de precisión por tamaño (relativo al repositorio): accuracy-by-size.csv
- Licencia (relativo al repositorio): LICENSE
- Aviso legal (relativo al repositorio): NOTICE
- Referencia arXiv citada en los tags: arxiv:2612.00514
