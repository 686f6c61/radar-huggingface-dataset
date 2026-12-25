# Xylolabs/InternVL3.5-8B-GGUF

## Resumen

InternVL3.5-8B-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo OpenGVLab/InternVL3_5-8B, publicadas por Xylolabs para su uso con llama.cpp. El modelo base es un modelo multimodal de 8.190.735.360 parámetros (aproximadamente 8,19 mil millones) desarrollado por OpenGVLab, con capacidades de texto y visión, y esta versión cuantizada mantiene el pipeline de text-generation junto con sidecars de proyección multimodal (`mmproj`).

La relevancia de esta publicación reside en que ofrece un rango amplio de cuantizaciones calibradas con imatrix, desde IQ1_S (2,12 GB) hasta Q8_0 (8,71 GB), acompañadas de métricas de fidelidad frente a la referencia BF16 en WikiText-2 y en un corpus de prosa reservada. Esto permite desplegar el modelo en equipos con 16 GB o más de VRAM, GPUs de consumo y Macs con Apple Silicon, con contexto de hasta 32K.

El repositorio, con 17.415 descargas, se distribuye bajo licencia Apache 2.0 y está orientado a entornos conversacionales y agentes que ejecutan llama.cpp localmente, incluyendo el uso de `llama-mtmd-cli` para la parte multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base InternVL3_5-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | hasta 32K (según la sección Hardware de la model card) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) con sidecars mmproj en BF16 y Q8_0 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base InternVL3_5-8B más allá de su identificador, su número de parámetros (8.190.735.360) y su naturaleza multimodal, evidenciada por la necesidad de ficheros `mmproj` (proyector multimodal) junto con el fichero GGUF principal. El pipeline declarado es text-generation y la relación con el modelo base es "quantized".

El proceso de cuantización se llevó a cabo con calibración imatrix, desde IQ1_S hasta Q8_0, y la model card publica métricas de divergencia KL media y acuerdo top-1 frente a una referencia GGUF BF16. No se ofrece información sobre datos de entrenamiento, número de tokens, composición del dataset ni sobre técnicas de alineación como RLHF o DPO.

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Capacidades multimodales de visión gestionadas mediante los sidecars `mmproj-InternVL3.5-8B-BF16.gguf` (0,679 GB) y `mmproj-InternVL3.5-8B-Q8_0.gguf` (0,365 GB), usados con `llama-mtmd-cli`.
- Ejecución en llama.cpp con soporte de cuantizaciones desde 2,12 GB (IQ1_S) hasta 8,71 GB (Q8_0).
- Compatible con endpoints (tag `endpoints_compatible`).
- Contexto de hasta 32K según la sección de hardware.
- No se documentan en la información disponible capacidades de tool calling, agentes, matemáticas o razonamiento multi-paso específicas; la model card solo menciona "Quickstart with agents" como instrucción para agentes de código.

## Casos de uso

- Asistentes conversacionales locales: el tag `conversational` y el rango de cuantizaciones permiten desplegar un asistente en una GPU de 16 GB o en Apple Silicon, ajustando el nivel de cuantización al presupuesto de memoria.
- Análisis de imágenes en local: los ficheros `mmproj` habilitan el uso de `llama-mtmd-cli` para tareas de visión junto con el modelo principal, sin depender de servicios en la nube.
- Integración en pipelines con llama.cpp: la cuantización GGUF es directamente consumible por llama.cpp y por herramientas compatibles, lo que facilita su uso en aplicaciones de escritorio y servidores de inferencia locales.
- Experimentación con modelos multilingües y de razonamiento en contextos de hasta 32K: útil para tareas que requieren prompts largos o conversaciones multi-turno extensas.
- Despliegue en entornos con recursos limitados: las variantes IQ2/IQ3 (2,49-4,12 GB) permiten ejecutar el modelo en equipos con poca VRAM o en CPU, sacrificando fidelidad top-1 (hasta 59,63% en IQ2_XXS) pero manteniendo la funcionalidad.
- Evaluación comparativa de cuantizaciones: las métricas KL y top-1 publicadas permiten seleccionar la cuantización óptima para un equilibrio memoria-calidad en aplicaciones de producción.
- Uso en flujos de agentes de código: la model card incluye un prompt de inicio rápido para agentes, lo que sugiere su uso en entornos de desarrollo asistido por agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card proporciona únicamente métricas de fidelidad de cuantización frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 8,71 GB | 0,001405 | 98,25% | 0,001959 | 97,78% |
| Q6_K | 6,73 GB | 0,012655 | 96,29% | 0,012007 | 95,84% |
| Q5_K_M | 5,85 GB | 0,024618 | 95,12% | 0,011489 | 95,29% |
| Q4_K_M | 5,03 GB | 0,025523 | 93,05% | 0,036708 | 92,02% |
| Q4_K_S | 4,80 GB | 0,034110 | 92,38% | 0,038937 | 91,56% |
| IQ4_NL | 4,79 GB | 0,103151 | 89,94% | 0,095611 | 89,33% |
| IQ4_XS | 4,56 GB | 0,104689 | 90,29% | 0,061315 | 90,55% |
| Q3_K_M | 4,12 GB | 0,200476 | 84,36% | 0,247526 | 82,95% |
| IQ3_M | 3,90 GB | 0,098597 | 86,36% | 0,141560 | 83,52% |
| IQ3_S | 3,79 GB | 0,176411 | 84,31% | 0,306299 | 80,72% |
| IQ3_XXS | 3,37 GB | 0,212728 | 81,36% | 0,356768 | 77,55% |
| Q2_K | 3,28 GB | 0,351296 | 76,18% | 0,551576 | 72,87% |
| IQ2_M | 3,05 GB | 0,445596 | 73,96% | 0,466245 | 72,31% |
| IQ2_S | 2,86 GB | 0,498866 | 71,93% | 0,565075 | 68,93% |
| IQ2_XS | 2,70 GB | 0,887631 | 66,05% | 0,807264 | 64,31% |
| IQ2_XXS | 2,49 GB | 1,391491 | 59,63% | 1,244840 | 55,50% |
| IQ1_M | 2,26 GB | 1,939662 | 48,98% | 1,867265 | 46,22% |
| IQ1_S | 2,12 GB | 2,747040 | 39,53% | 2,599883 | 35,78% |

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 2,12 GB (IQ1_S) hasta 8,71 GB (Q8_0) para el fichero del modelo, más 0,365 GB (mmproj Q8_0) o 0,679 GB (mmproj BF16) para la parte multimodal.
- GPU recomendadas: la model card indica que cabe en GPUs de 16 GB o más, sin especificar modelos concretos (no se mencionan A100, H100 ni RTX 4090 en la información disponible).
- Cabe en GPU de consumo: sí, según la model card, en GPUs de 16 GB+ y en Apple Silicon Macs, con contexto de hasta 32K usando `InternVL3.5-8B-Q8_0.gguf` (8,7 GB) + `mmproj-InternVL3.5-8B-Q8_0.gguf` (0,36 GB).
- Opciones de despliegue: llama.cpp (comando `llama-mtmd-cli` documentado) y endpoints compatibles según los tags.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la información proporcionada. La model card no incluye comparativas con otras cuantizaciones de InternVL3.5-8B ni con modelos de la misma categoría.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InternVL3.5-8B-GGUF (Xylolabs) | 8,19 B | hasta 32K | métricas KL/top-1 frente a BF16 | Apache 2.0 | Hugging Face, llama.cpp |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las cuantizaciones de baja precisión (IQ1_S, IQ1_M, IQ2_XXS) muestran un acuerdo top-1 muy bajo (39,53%, 48,98% y 59,63% en WikiText-2), por lo que no son adecuadas para aplicaciones que requieran fidelidad alta.
- Riesgo de alucinación: no se documenta en la información disponible, pero es inherente a los modelos generativos; debe evaluarse en el dominio de uso concreto.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se puede garantizar el rendimiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft, pero debe cumplirse con las condiciones de la licencia.
- El modelo base y las cuantizaciones pueden requerir la carga adicional de los ficheros `mmproj` para las capacidades de visión; sin ellos, solo se dispone de texto.
- El tamaño total del repositorio es de 75,5 GB, lo que implica un consumo de disco considerable si se descargan todas las cuantizaciones.
- No se especifican requisitos de versión de llama.cpp ni compatibilidad con otros runtimes (Ollama, vLLM, TGI) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/InternVL3.5-8B-GGUF
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-8B
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/internvl3.5-8b-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs (assets y herramientas): https://github.com/XylolabsInc/tensix-bfp-gptq
