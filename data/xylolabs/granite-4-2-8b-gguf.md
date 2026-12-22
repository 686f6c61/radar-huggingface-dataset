# Xylolabs/granite-4.2-8b-GGUF

## Resumen

`Xylolabs/granite-4.2-8b-GGUF` es un conjunto de cuantizaciones en formato GGUF del modelo base `ibm-granite/granite-4.2-8b`, desarrollado por IBM y redistribuido en versiones cuantizadas por Xylolabs. El objetivo es facilitar la ejecución local del modelo en `llama.cpp` y otros motores compatibles con GGUF, reduciendo el espacio en disco y la memoria necesaria sin renunciar a una calidad razonable.

El modelo base tiene 8.791.592.960 parámetros (aproximadamente 8,8 mil millones) y está orientado a generación de texto conversacional. Esta variante ofrece cuantizaciones calibradas con imatrix desde `IQ1_S` (2,117 GB) hasta `Q8_0` (9,346 GB), lo que permite desplegarlo desde equipos con poca VRAM hasta GPUs de 16 GB o superiores.

Su relevancia actual radica en que permite ejecutar un modelo de casi 9 mil millones de parámetros en hardware de consumo, con métricas de degradación publicadas (divergencia KL y acuerdo top-1 frente a BF16/F16) para elegir el equilibrio entre tamaño y precisión. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: ibm-granite/granite-4.2-8b) |
| Parametros totales | 8.791.592.960 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 32K segun la model card (con Q8_0 en 16 GB+) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se proporciona información detallada sobre la arquitectura interna del modelo base en la información disponible. Se trata de un modelo de generación de texto de tipo transformer, según la categoría del pipeline (`text-generation`), pero no se especifican detalles como tipo de atención, número de capas o dimensiones ocultas.

Tampoco se dispone de datos sobre el entrenamiento del modelo base: número de tokens, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas concretas. La única información técnica relevante de esta variante es el proceso de cuantización: se han generado cuantizaciones GGUF calibradas con imatrix, con métricas de fidelidad frente a la referencia BF16/F16 medidas sobre WikiText-2 (80 chunks de calibración, 40 chunks held-out).

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Ejecución local mediante `llama.cpp` y motores compatibles con GGUF.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse en un portátil con Apple Silicon o una GPU de 16 GB usando la cuantización `Q8_0` (9,3 GB) y mantener conversaciones multi-turno con hasta 32K de contexto.
- Prototipado sin conexión: desarrolladores que necesitan probar flujos de generación de texto sin depender de APIs externas pueden usar `Q4_K_M` (5,3 GB) en una RTX 4090 o similar.
- Despliegue en entornos con recursos limitados: las cuantizaciones `IQ2_M` (3,1 GB) o `Q2_K` (3,4 GB) permiten ejecutar el modelo en equipos con 4-6 GB de VRAM, aceptando una degradación de precisión documentada (acuerdo top-1 en torno al 66-72%).
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas de divergencia KL y top-1 por cuantización, útil para investigar el impacto de la cuantización en modelos de ~9B.
- Integración en pipelines de CI/CD para pruebas de regresión de texto: al ser GGUF y compatible con `llama.cpp`, se puede automatizar la generación de respuestas en tests.
- Servicio de generación de texto en edge computing: con cuantizaciones de 2-3 GB se puede desplegar en dispositivos con poca memoria para tareas de resumen o clasificación simple.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización frente a BF16/F16 (divergencia KL y acuerdo top-1) sobre WikiText-2:

| Cuantizacion | Tamano | Wiki KL | Wiki top-1 | Held KL | Held top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 9.346 GB | 0.0113 | 97.44% | 0.0038 | 97.56% |
| Q6_K | 7.216 GB | 0.0234 | 95.43% | 0.0131 | 95.46% |
| Q5_K_M | 6.254 GB | 0.0368 | 93.58% | 0.0227 | 94.11% |
| Q4_K_M | 5.348 GB | 0.0873 | 89.56% | 0.0691 | 89.63% |
| Q4_K_S | 5.091 GB | 0.1018 | 88.75% | 0.0808 | 89.13% |
| IQ4_NL | 5.077 GB | 0.1187 | 88.17% | 0.0954 | 87.78% |
| IQ4_XS | 4.820 GB | 0.1179 | 87.99% | 0.0951 | 87.64% |
| Q3_K_M | 4.347 GB | 0.2477 | 81.93% | 0.2349 | 81.46% |
| IQ3_M | 4.089 GB | 0.2655 | 80.54% | 0.2607 | 80.06% |
| IQ3_S | 3.965 GB | 0.2764 | 80.30% | 0.2757 | 79.07% |
| IQ3_XXS | 3.524 GB | 0.4170 | 75.55% | 0.4260 | 74.16% |
| Q2_K | 3.412 GB | 0.5257 | 72.46% | 0.6405 | 68.30% |
| IQ2_M | 3.159 GB | 0.6349 | 69.87% | 0.6882 | 66.23% |
| IQ2_S | 2.945 GB | 0.8457 | 65.16% | 0.8909 | 60.73% |
| IQ2_XS | 2.782 GB | 0.9210 | 63.03% | 1.0422 | 56.84% |
| IQ2_XXS | 2.546 GB | 1.1051 | 59.38% | 1.4157 | 48.99% |
| IQ1_M | 2.278 GB | 1.5945 | 50.48% | 2.1241 | 35.49% |
| IQ1_S | 2.117 GB | 2.1521 | 42.47% | 2.8250 | 25.77% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~2,1 GB (IQ1_S) hasta ~9,3 GB (Q8_0), más overhead de contexto.
- GPU recomendadas: el modelo cabe en GPUs de 16 GB o superiores (por ejemplo, RTX 4080/4090, A100, H100) para cuantizaciones altas con contexto amplio.
- Cabe en GPU de consumo: sí, en GPUs de 16 GB+ para Q8_0 con hasta 32K de contexto; en GPUs de 8 GB se pueden usar cuantizaciones Q4/Q5.
- Apple Silicon: compatible según la model card, con hasta 32K de contexto usando Q8_0.
- Opciones de despliegue: `llama.cpp` (comando de ejemplo `llama-cli -hf Xylolabs/granite-4.2-8b-GGUF:Q4_K_M`), y otros motores compatibles con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-8b-GGUF | 8,79B | hasta 32K | Apache 2.0 | GGUF | Cuantizaciones de ibm-granite/granite-4.2-8b |
| ibm-granite/granite-4.2-8b | 8,79B | no disponible | Apache 2.0 | safetensors | Modelo base original |
| Alternativas de ~8B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos suficientes para comparar con modelos concretos de la misma categoría.

## Limitaciones y advertencias

- Las cuantizaciones de baja precisión (IQ1, IQ2) presentan una degradación severa: en IQ1_S el acuerdo top-1 cae al 42,47% en WikiText-2 y al 25,77% en held-out.
- No se dispone de información sobre sesgos del modelo base.
- Riesgo de alucinación: no evaluado en la información disponible.
- Idiomas soportados: no disponible; no se puede garantizar un rendimiento multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base `ibm-granite/granite-4.2-8b`.
- El repositorio ocupa 78,3 GB en total por incluir todas las cuantizaciones; descargar solo el archivo necesario.
- La model card no documenta el chat template ni el formato de prompt; conviene consultar la del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/granite-4.2-8b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md: https://huggingface.co/Xylolabs/granite-4.2-8b-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/granite-4.2-8b-GGUF/blob/main/accuracy-by-size.csv
