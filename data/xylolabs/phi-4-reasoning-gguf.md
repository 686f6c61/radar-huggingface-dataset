# Xylolabs/Phi-4-reasoning-GGUF

## Resumen

Xylolabs/Phi-4-reasoning-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo microsoft/Phi-4-reasoning, calibradas con imatrix para su uso con llama.cpp. Lo publica Xylolabs (Jiyong Youn / Xylolabs Inc.) y cubre desde IQ1_S hasta Q8_0, con 18 archivos de distinto tamaño (entre 3,58 GB y 15,58 GB). El modelo base tiene 14.659.507.200 parámetros (aproximadamente 14,7 B) y está orientado a generación de texto con razonamiento.

El problema que resuelve es práctico: llevar un modelo de razonamiento de ~14,7 B a hardware de consumo y a entornos de despliegue local con llama.cpp, manteniendo una fidelidad medible frente a la referencia BF16/F16. La relevancia actual radica en la disponibilidad de cuantizaciones calibradas con imatrix y en las métricas de divergencia KL y acuerdo top-1 publicadas por el autor para cada archivo, lo que permite elegir el compromiso tamaño/fidelidad con datos en lugar de heurísticas.

La licencia declarada es MIT, los formatos de pesos son GGUF y la ventana de contexto que el autor documenta en su tabla de hardware es de 32K. No se publican en la información disponible los idiomas soportados ni resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base microsoft/Phi-4-reasoning; pesos en GGUF para llama.cpp) |
| Parametros totales | 14.659.507.200 (~14,7 B) |
| Parametros activos | no aplica segun la informacion disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware del autor); contexto nativo del modelo base: no disponible |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_S, IQ2_XS, IQ2_M, IQ3_XXS, Q2_K, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La ficha corresponde a una redistribución cuantizada, no a un entrenamiento propio. El autor indica que los GGUF derivan de microsoft/Phi-4-reasoning mediante cuantización calibrada con imatrix y que están pensados para llama.cpp. En la información disponible no se detallan la arquitectura interna, el número de capas, el tipo de atención ni los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO); todos esos datos quedan como no disponibles.

El detalle técnico destacable es la metodología de evaluación de las cuantizaciones: divergencia KL y acuerdo top-1 frente a la referencia BF16/F16, medidos con los parámetros `-ngl 99 -c 512` sobre 80 bloques de WikiText-2 y 40 bloques reservados (held-out). El autor incluye además comparativas con cuantizaciones rivales en BENCHMARKS.md y accuracy-by-size.csv, y recomienda explícitamente IQ3_XXS (5,84 GB) frente a Q2_K (5,92 GB) por ser más pequeño y más fiel al original.

## Capacidades

- Generación de texto conversacional en formato GGUF, ejecutable con llama.cpp y compatible con endpoints (etiqueta endpoints_compatible).
- Razonamiento: el modelo base es Phi-4-reasoning; la información disponible no detalla modos de pensamiento ni etiquetas think concretas para esta cuantización.
- Cuantización selectiva por archivo: 18 niveles desde IQ1_S hasta Q8_0, con fidelidad medida (KL y top-1) para cada uno.
- Soporte de contexto largo de hasta 32K segun la tabla de hardware del autor.
- Uso mediante CLI de llama.cpp y mediante referencia directa al repositorio del Hub (`llama-cli -hf Xylolabs/Phi-4-reasoning-GGUF:Q4_K_M`).
- Capacidades de tool calling, agentes, visión, audio y multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en estación de trabajo con 24 GB de VRAM: cargar `Q8_0` (15,58 GB) con contexto de 32K segun la guía del autor; es la configuración de mayor fidelidad (KL 0,0003 en WikiText-2, top-1 99,12%).
- Despliegue en GPU de consumo de 16 GB: usar `IQ4_XS` (8,2 GB) con contexto de 32K, que deja margen para la caché KV y 1 GB de buffers, tal como documenta el autor.
- Razonamiento en portátiles o equipos con memoria limitada: `IQ3_XXS` (5,84 GB) ofrece KL 0,0917 y top-1 86,41%, mejor relación tamaño/fidelidad que `Q2_K` (5,92 GB, KL 0,1273, top-1 84,08%).
- Integración en pipelines de generación de texto con llama.cpp como backend: el formato GGUF y la etiqueta endpoints_compatible permiten servirlo detrás de una API compatible con endpoints estándar.
- Evaluación comparativa de cuantizaciones: usar los CSV y gráficas del repositorio para seleccionar el archivo segun presupuesto de memoria y tolerancia a pérdida de fidelidad (KL/top-1) antes de fijar una versión en producción.
- Prototipado de asistentes conversacionales offline: el pipeline declarado es text-generation y el tag conversational, adecuado para pruebas de diálogo multi-turno sin dependencia de la nube.
- Automatización de un agente de código que arranque el modelo: el autor propone un prompt para que un agente de programación ejecute el repositorio en llama.cpp siguiendo las instrucciones de la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de cuantización frente a la referencia BF16/F16:

| Cuantizacion | Tamano | Wiki KL | Wiki top-1 | Held KL | Held top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 15,581 GB | 0,0003 | 99,12% | 0,0002 | 99,16% |
| Q6_K | 12,030 GB | 0,0014 | 98,18% | 0,0010 | 98,42% |
| Q5_K_M | 10,500 GB | 0,0035 | 97,16% | 0,0027 | 97,53% |
| Q4_K_M | 9,059 GB | 0,0110 | 95,03% | 0,0094 | 95,58% |
| Q4_K_S | 8,788 GB | 0,0110 | 95,16% | 0,0094 | 95,42% |
| IQ4_NL | 8,381 GB | 0,0154 | 94,10% | 0,0128 | 94,34% |
| IQ4_XS | 8,187 GB | 0,0136 | 94,40% | 0,0113 | 94,85% |
| Q3_K_M | 7,373 GB | 0,0337 | 91,42% | 0,0298 | 91,83% |
| IQ3_M | 6,911 GB | 0,0423 | 90,44% | 0,0354 | 90,86% |
| IQ3_S | 6,714 GB | 0,0444 | 90,15% | 0,0370 | 90,46% |
| Q2_K | 5,916 GB | 0,1273 | 84,08% | 0,1167 | 84,89% |
| IQ3_XXS | 5,842 GB | 0,0917 | 86,41% | 0,0807 | 87,05% |
| IQ2_M | 5,106 GB | 0,2629 | 77,58% | 0,2902 | 76,58% |
| IQ2_XS | 4,915 GB | 0,2352 | 78,35% | 0,2222 | 78,85% |
| IQ2_S | 4,727 GB | 0,2852 | 76,64% | 0,2983 | 76,51% |
| IQ2_XXS | 4,269 GB | 0,5391 | 69,16% | 0,6421 | 65,42% |
| IQ1_M | 3,831 GB | 0,9470 | 60,42% | 1,0404 | 54,95% |
| IQ1_S | 3,580 GB | 1,2028 | 55,58% | 1,3336 | 47,67% |

Medición realizada por el autor con `-ngl 99 -c 512`, 80 bloques de WikiText-2 y 40 bloques reservados (held-out). No se compara con otros modelos en esta tabla.

## Requisitos de hardware

- VRAM estimada: 3,58 GB (IQ1_S) hasta 15,58 GB (Q8_0) solo para pesos; hay que sumar la caché KV para el contexto elegido y aproximadamente 1 GB de buffers segun el criterio del autor.
- Guía del autor: 16 GB de memoria con `IQ4_XS` (8,2 GB) y contexto de 32K; 24 GB o más con `Q8_0` (15,6 GB) y contexto de 32K. Cada archivo listado es el de menor KL medio que cabe con su caché KV y 1 GB de buffers.
- GPU recomendadas: no disponibles de forma explícita; por tamaño de pesos, `Q8_0` y `Q6_K` encajan en GPUs de 24 GB o más (clase RTX 4090, A100 40/80 GB, H100), y las cuantizaciones IQ4/IQ3 encajan en GPUs de consumo de 16 GB.
- Despliegue: llama.cpp (`llama-cli -hf Xylolabs/Phi-4-reasoning-GGUF:Q4_K_M`). Otros motores (vLLM, Ollama, TGI) no están documentados en la información disponible.
- Latencia y throughput: no disponibles. El repo ocupa 131,7 GB por incluir los 18 archivos de cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-GGUF | 14,66 B | 32K (segun autor) | KL 0,0110 y top-1 95,03% en Q4_K_M frente a BF16/F16 | MIT | GGUF en Hugging Face, 18.193 descargas, 1 like |
| microsoft/Phi-4-reasoning | 14,66 B (pesos completos) | no disponible | referencia BF16/F16 | no disponible en esta ficha | modelo base, safetensors en Hugging Face |
| Cuantizaciones rivales GGUF de Phi-4-reasoning | no disponible | no disponible | comparadas por el autor en BENCHMARKS.md | no disponible | citadas pero no detalladas en la informacion disponible |

No se dispone en la información proporcionada de datos de otros modelos de la misma categoría (mismo tamaño o misma tarea) para comparar de forma independiente.

## Limitaciones y advertencias

- Las cuantizaciones de baja precisión degradan notablemente la fidelidad: IQ1_S tiene top-1 55,58% (47,67% en held-out) y IQ1_M 60,42%; no son adecuadas para tareas sensibles a exactitud.
- Las métricas KL/top-1 se miden sobre WikiText-2 con `-c 512`; no predicen el comportamiento en contextos largos ni en tareas de razonamiento o código.
- El autor advierte que `IQ3_XXS` (5,84 GB) es preferible a `Q2_K` (5,92 GB); usar `Q2_K` conlleva mayor divergencia (KL 0,1273 frente a 0,0917) por un tamaño ligeramente superior.
- No hay información sobre sesgos del modelo base ni sobre su tasa de alucinación en la información disponible.
- Los idiomas soportados no están documentados; no se puede garantizar calidad multilingüe.
- La licencia del repositorio es MIT, pero la licencia del modelo base no se indica en la información disponible: hay que verificarla antes de un uso comercial en producción.
- El contexto documentado (32K) procede de la tabla de hardware del autor, no de una declaración del modelo base; conviene validar el comportamiento real en contextos largos.
- El modelo es de solo texto (pipeline text-generation); no hay capacidades multimodales documentadas.
- La popularidad del repositorio es baja (1 like), pese a las 18.193 descargas; no hay validación comunitaria amplia de las cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Guía del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/phi-4-reasoning-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Phi-4-reasoning-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Phi-4-reasoning-GGUF/blob/main/accuracy-by-size.csv
