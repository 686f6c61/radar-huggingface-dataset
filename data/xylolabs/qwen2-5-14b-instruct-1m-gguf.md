# Xylolabs/Qwen2.5-14B-Instruct-1M-GGUF

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-1M-GGUF es un repositorio de cuantizaciones GGUF calibradas con imatrix del modelo base Qwen/Qwen2.5-14B-Instruct-1M, desarrollado por Xylolabs. El modelo base es un transformer denso de 14.770.033.664 parámetros (~14,77B) con una ventana de contexto de 1M de tokens, afinado para instrucciones y conversaciones de largo alcance. El repositorio ofrece cuantizaciones desde IQ1_S hasta Q8_0 para su uso en llama.cpp.

La relevancia de este repositorio radica en su rango de cuantizaciones: cubre desde archivos de 3,61 GB (IQ1_S, apenas utilizable de forma fiable) hasta 15,70 GB (Q8_0, casi sin pérdida respecto a BF16/F16), lo que permite ejecutar un modelo de ~14,8B con contexto de 1 millón de tokens en GPUs de consumo de 12 GB o más con cuantizaciones de 4 bits. El autor incluye mediciones públicas de divergencia KL y precisión top-1 frente a la referencia BF16/F16 sobre WikiText-2, además de 22.039 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-14B-Instruct-1M) |
| Parametros totales | 14.770.033.664 (~14,77B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens (según el nombre e ID del modelo base) |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de ~14,77B parámetros con instrucción y ventana de contexto de 1 millón de tokens. Este repositorio no es un modelo entrenado desde cero, sino una familia de cuantizaciones GGUF del modelo base, calibradas con un dataset de calibración imatrix para minimizar la degradación en cuantizaciones de baja precisión.

El autor publica métricas de fidelidad frente a la referencia BF16/F16 (KL divergence y acuerdo top-1) sobre WikiText-2 con 80 chunks y 40 chunks reservados, bajo la configuración `-ngl 99 -c 512`. No se proporciona información sobre composición del dataset de entrenamiento, RLHF/DPO ni innovaciones técnicas del modelo base en la información disponible.

## Capacidades

- Generación de texto y modelado conversacional (pipeline `text-generation`, tag `conversational`).
- Afinado para instrucciones (modelo Instruct).
- Ventana de contexto larga de 1M tokens (según el modelo base).
- Compatible con llama.cpp e implementaciones compatibles con GGUF.
- Compatible con endpoints (tag `endpoints_compatible`).
- Capacidades de tool calling, agentes, razonamiento o multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue local en GPU de consumo: usar Q4_K_M (8,99 GB) en GPUs de 12 GB o Apple Silicon para ejecutar un modelo Instruct de ~14,8B sin depender de la nube.
- Procesamiento de documentos largos: la ventana de 1M tokens permite analizar manuales, repositorios de código o transcripciones extensas en una sola pasada (requiere memoria proporcional al contexto).
- Servidores de bajo presupuesto: variantes IQ4_XS/IQ4_NL de ~8,1-8,5 GB para entornos con VRAM limitada y precisión razonable (93,46-93,50% top-1 en el conjunto reservado).
- Evaluación comparativa de cuantizaciones: tablas de la model card permiten elegir el trade-off tamaño/precisión según la métrica (KL y top-1) publicada.
- Integración vía llama.cpp CLI: quickstart con `llama-cli -hf Xylolabs/Qwen2.5-14B-Instruct-1M-GGUF:Q4_K_M`.
- Prototipado de agentes con herramientas locales: tag `endpoints_compatible` e integración con llm en llama.cpp.
- Ajuste fino o destilación: Q8_0 (15,70 GB, KL 0.0016 / top-1 98,14% en WikiText-2) para usar como referencia cercana al BF16/F16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K, etc.). El autor publica únicamente métricas de fidelidad de cuantización frente a BF16/F16.

| Quant | Tamaño (GB) | Wiki KL | Wiki top-1 | Held KL | Held top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 15,702 | 0,0016 | 98,14% | 0,0009 | 98,77% |
| Q6_K | 12,125 | 0,0055 | 96,55% | 0,0025 | 97,35% |
| Q5_K_M | 10,509 | 0,0144 | 95,09% | 0,0062 | 96,40% |
| Q4_K_M | 8,988 | 0,0399 | 92,10% | 0,0156 | 94,27% |
| Q4_K_S | 8,573 | 0,0480 | 91,59% | 0,0191 | 93,75% |
| IQ4_NL | 8,549 | 0,0497 | 91,27% | 0,0196 | 93,50% |
| IQ4_XS | 8,120 | 0,0503 | 91,30% | 0,0199 | 93,46% |
| Q3_K_M | 7,339 | 0,1123 | 87,08% | 0,0498 | 90,09% |
| IQ3_M | 6,914 | 0,1433 | 85,58% | 0,0618 | 89,13% |
| IQ3_S | 6,693 | 0,1416 | 85,66% | 0,0624 | 88,88% |
| IQ3_XXS | 5,947 | 0,2137 | 81,83% | 0,1068 | 86,02% |
| Q2_K | 5,770 | 0,3110 | 77,70% | 0,1738 | 82,22% |
| IQ2_M | 5,356 | 0,3332 | 76,80% | 0,1884 | 81,65% |
| IQ2_S | 5,004 | 0,4238 | 74,03% | 0,2574 | 78,58% |
| IQ2_XS | 4,704 | 0,4603 | 72,38% | 0,2999 | 76,97% |
| IQ2_XXS | 4,313 | 0,5953 | 68,28% | 0,4769 | 70,22% |
| IQ1_M | 3,872 | 1,0563 | 58,82% | 0,9078 | 60,38% |
| IQ1_S | 3,608 | 1,5480 | 51,49% | 1,3157 | 52,40% |

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización y longitud de contexto): Q4_K_M ≈ 8,99 GB de pesos; Q8_0 ≈ 15,70 GB. A añadir overhead de KV cache, que crece con la ventana de contexto (relevante si se usan contextos cercanos a 1M de tokens).
- GPU recomendadas: la model card indica que cabe en GPUs de 12 GB o más con Q4_K_M (8,99 GB) y en GPUs de 24 GB o más con Q8_0 (15,70 GB).
- Cabe en GPUs de consumo: sí, en 12 GB o más con cuantizaciones de 4 bits, y en Apple Silicon Macs.
- Opciones de despliegue: llama.cpp (recomendado por el autor), con compatibilidad con endpoints (tag `endpoints_compatible`); no se detallan opciones como vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.
- Quickstart: `llama-cli -hf Xylolabs/Qwen2.5-14B-Instruct-1M-GGUF:Q4_K_M`.

## Comparativa con modelos similares

No se han proporcionado datos de rendimiento de benchmarks ni de modelos comparables en la información disponible, por lo que no es posible hacer una comparativa cuantitativa fiable contra alternativas. El autor menciona "Full rival comparisons" en su fichero BENCHMARKS.md, pero esos datos no forman parte de la información proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones de baja precisión (IQ1_S, IQ1_M, IQ2_XXS) muestran degradación severa: IQ1_S alcanza un acuerdo top-1 del 51,49% en WikiText-2 y 52,40% en el conjunto reservado, lo que las hace poco recomendables para uso en producción.
- Los cuantizados de 3 bits (IQ3_*) y Q2_K presentan caídas notables de precisión frente a Q4_K_M (top-1 en torno al 77-87% frente al 92,10% de Q4_K_M en WikiText-2).
- Riesgo de alucinación: no se han publicado evaluaciones específicas sobre el modelo base ni sobre las cuantizaciones en la información disponible.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingüe.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial con las atribuciones y condiciones de la licencia. Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.
- El uso de ventana de 1M tokens en hardware de 12 GB es limitado en la práctica por el crecimiento del KV cache; conviene validar el comportamiento real con la longitud de contexto objetivo.
- No se proporciona tamaño total de contexto efectivo tras cuantización, ni evaluación de tool calling o agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-1m-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-GGUF/blob/main/accuracy-by-size.csv
- Repositorio xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
