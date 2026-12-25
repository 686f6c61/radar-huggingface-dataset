# Xylolabs/MiniCPM5-2B-GGUF

## Resumen

MiniCPM5-2B es un modelo de lenguaje denso de 2.516.756.480 parámetros desarrollado por OpenBMB (serie MiniCPM5). La ficha que nos ocupa, `Xylolabs/MiniCPM5-2B-GGUF`, es la conversión a formato GGUF realizada por Xylolabs a partir de `openbmb/MiniCPM5-2B` (checkpoint `42433e90dad9`), con cuantizaciones generadas mediante matriz de importancia (imatrix) y técnicas OBS/GPTQ para su uso en llama.cpp.

El modelo está orientado a despliegue local, en dispositivo y en entornos con recursos limitados. Según la model card del autor original, alcanza SOTA en la categoría de 2B de código abierto y compite con modelos de 4B en tareas de código, matemáticas, comprensión de contexto largo, uso de herramientas y tareas agénticas. Su licencia Apache 2.0 lo hace utilizable en producción sin restricciones adicionales de uso comercial.

Es relevante ahora porque combina una ventana de contexto de 32.768 tokens (según el comando de ejemplo de la model card) con un tamaño reducido que permite ejecutarlo en GPUs de consumo, y ofrece 23 niveles de cuantización documentados con métrica objetiva de degradación (divergencia KL frente a BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (2B) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (según ejemplo de la model card: `-c 32768`) |
| Tipos de cuantizacion | Q8_0, MIX-Q6_K, MIX-Q5_K_M, MIX-Q5_K_S, MIX-Q4_K_M, MIX-IQ4_NL, MIX-Q4_K_S, MIX-Q4_0, MIX-IQ4_XS, MIX-Q3_K_L, MIX-Q3_K_M, MIX-IQ3_M, MIX-IQ3_S, MIX-Q3_K_S, IQ3_XXS, MIX-Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 29,2 GB con 23 cuantizaciones) |

## Arquitectura y entrenamiento

MiniCPM5-2B es un Transformer denso de 2.516.756.480 parámetros. Es el segundo modelo de la serie MiniCPM5, tras MiniCPM5-1B, y escala la misma receta de entrenamiento de ese modelo a un tamaño mayor. La model card original no ofrece detalles sobre número de tokens de entrenamiento, composición del dataset, ni si hubo etapas de RLHF o DPO; el informe técnico referenciado (`arxiv:2506.07900`) es la fuente indicada para estos datos. Los tags del repositorio incluyen una segunda referencia, `arxiv:2602.09003`, y las etiquetas `conversational` e `imatrix`.

La contribución técnica propia de esta ficha es la cuantización: Xylolabs convirtió el checkpoint BF16 a GGUF, generó las cuantizaciones con matriz de importancia (imatrix) y, según el changelog del 2026-12-07, reconstruyó los 15 niveles GGUF con OBS/GPTQ. La card documenta la degradación de cada tier mediante divergencia KL media calculada sobre WikiText-2, chat y texto reservado frente al modelo BF16, además de una métrica de "key answers" (aciertos sobre 6). Para evitar la salida degenerativa, el ejemplo de uso recomienda `--min-p 0` y llama.cpp b12847 o superior.

## Capacidades

- Generación de texto conversacional y tareas de razonamiento general.
- Código: el autor del modelo destaca ventaja frente a modelos de tamaño comparable.
- Matemáticas: incluida como área de ventaja según la model card original.
- Comprensión de contexto largo: ventana de 32.768 tokens y destacado positivo en la categoría long-context.
- Uso de herramientas (tool calling / function calling): citado como área de ventaja del modelo.
- Tareas agénticas y razonamiento en varios pasos: citado como área de ventaja.
- Multilingüe: el repositorio original publica README en inglés y chino; no hay lista de idiomas soportados en la información disponible.
- Visión y audio: no disponibles; el modelo es textual.
- Etiquetas think: no se mencionan en la información disponible.

## Casos de uso

- Asistente de código en local: integrado en un IDE o en un pipeline de revisión con llama.cpp, el modelo puede generar y completar código con una ventana de 32.768 tokens, suficiente para incluir varios ficheros y el historial de conversación, funcionando en una sola GPU de consumo.
- Chat conversacional de bajo coste: servido con la cuantización Q4_K_M (1,56 GB) permite despliegues multi-usuario modestos en hardware sin acelerador dedicado o con una GPU de 8 GB, con divergencia KL media de 0,026 respecto a BF16.
- Uso agéntico y tool calling: encadenar llamadas a funciones (búsqueda, ejecución de comandos, APIs) en tareas de varios pasos; el autor cita el uso de herramientas como uno de los puntos fuertes del modelo frente a rivales de 2B.
- Evaluación y prototipado rápido en investigación: el repo ofrece 23 cuantizaciones con métrica KL y aciertos en "key answers", lo que permite estudiar el impacto de la compresión de pesos en calidad sin reentrenar.
- Despliegue en el borde o en dispositivo: las cuantizaciones IQ3/IQ2 (entre 1,2 GB y 0,8 GB) permiten ejecutar el modelo en entornos con memoria muy limitada, a cambio de una degradación significativa de la KL media (0,12 a 3,99).
- Generación de texto larga con contexto extenso: resúmenes o análisis de documentos de hasta 32K tokens, aprovechando la ventana de contexto y un coste de memoria de alrededor de 1,5-2,7 GB para los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K, etc.). La única métrica objetiva presente es la divergencia KL media frente a BF16 por cuantización, junto con "key answers" (4/6 en la mayoría de tiers, 5/6 en MIX-IQ3_M):

| Cuantizacion | Tamano (bytes) | KL media | Uso indicado |
|---|---|---|---|
| Q8_0 (stock) | 2.679.709.600 | 0,001273 | - |
| MIX-Q6_K | 2.070.183.840 | 0,004240 | - |
| MIX-Q5_K_M | 1.808.043.936 | 0,010614 | - |
| MIX-Q4_K_M | 1.561.284.512 | 0,026337 | referencia habitual |
| MIX-IQ4_XS | 1.433.337.760 | 0,053595 | - |
| MIX-Q3_K_L | 1.378.959.264 | 0,067112 | memoria limitada |
| MIX-Q2_K | 1.039.921.056 | 0,310792 | memoria limitada |
| IQ1_S | 691.928.736 | 8,323533 | - |

El repositorio incluye además `BENCHMARKS.md` y `accuracy-by-size.csv` con detalle de Top-1 y comparaciones, no reproducidos aquí.

## Requisitos de hardware

- VRAM estimada para pesos: 2,68 GB en Q8_0; 2,07 GB en Q6_K; 1,81 GB en Q5_K_M; 1,56 GB en Q4_K_M; 1,43 GB en IQ4_XS; 1,38 GB en Q3_K_L; 1,04 GB en Q2_K; 0,8 GB en las variantes IQ2/IQ1.
- Contexto: la ventana de 32.768 tokens exige KV cache adicional proporcional al contexto; la model card no da cifras de memoria del KV cache.
- GPU de consumo: cabe en GPUs de 8 GB (Q8_0 o Q6_K con contexto modesto) y de 6 GB (Q4_K_M o IQ4_XS). En GPUs de 4 GB solo con cuantizaciones Q3/Q2 y contextos reducidos.
- GPU de datacenter (A100, H100) y RTX 4090: sobradas para el modelo; la model card no las recomienda explícitamente ni aporta cifras de throughput.
- Opciones de despliegue: llama.cpp (b12847 o superior), con `llama-cli -m MiniCPM5-2B-MIX-Q4_K_M.gguf -c 32768 -ngl 99 --min-p 0`. Compatible con la etiqueta `endpoints_compatible`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; dependen del hardware y de `-ngl`.

## Comparativa con modelos similares

No se dispone de datos numéricos de modelos comparables en la información proporcionada. El autor original afirma SOTA en la categoría 2B de código abierto y competitividad frente a modelos de 4B en código, matemáticas, contexto largo, tool use y tareas agénticas, pero sin tabla de resultados en el material disponible. Como referencia de categoría, el propio repositorio cita MiniCPM5-1B (modelo anterior de la serie) y el modelo base `openbmb/MiniCPM5-2B` (BF16, licencia Apache 2.0). Comparativa con parámetros y contexto de terceros: no disponible.

## Limitaciones y advertencias

- La cuantización introduce degradación no trivial: por debajo de 4,5 bits/weight la KL media sube de 0,067 (Q3_K_L) a 0,31 (Q2_K) y a 8,32 (IQ1_S), lo que se traduce en pérdida apreciable de calidad y alucinación más probable.
- Las variantes IQ3/IQ2 e IQ1 están etiquetadas como "for memory-limited use"; no deben usarse en producción con requisitos de precisión.
- El ejemplo recomienda `--min-p 0` y llama.cpp b12847 o superior; versiones antiguas pueden producir salida degradada.
- La model card no documenta sesgos conocidos ni evaluación de idiomas; no hay lista de idiomas soportados, por lo que su calidad en castellano no está verificada.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de seguridad.
- Licencia Apache 2.0: uso comercial permitido, pero debe conservarse el aviso de licencia y la atribución de Xylolabs como conversor/cuantizador (véase `NOTICE`).
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Guía de ejecución: https://modelzoo.xylolabs.com/m/minicpm5-2b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- MiniCPM Tech Report: https://arxiv.org/pdf/2506.07900
- Segunda referencia arXiv: https://arxiv.org/abs/2602.09003
- MiniCPM Wiki (chino): https://openbmb.cn/docs/
- Repositorio GitHub MiniCPM: https://github.com/OpenBMB/MiniCPM
- UltraData: https://ultradata.openbmb.cn/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-2B-Demo
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
