# Xylolabs/gemma-4-31B-GGUF

## Resumen

Xylolabs/gemma-4-31B-GGUF es una colección de cuantizaciones en formato GGUF para llama.cpp del modelo google/gemma-4-31B, publicado por Xylolabs Inc. Está pensada para ejecutar inferencia local en GPU de consumo y servidores con VRAM limitada, manteniendo la modalidad de entrada imagen-texto a texto del modelo base e incluyendo proyectores visuales cuantizados en Q8_0 y BF16.

El repositorio ofrece 18 niveles de cuantización desde IQ1_S (7,156 GB) hasta Q8_0 (32,636 GB), con una matriz de calibración imatrix (27,56 MB) y métricas de degradación frente a la referencia BF16 mediante divergencia KL y acuerdo top-1 sobre WikiText-2. El modelo pesa 30.697.345.596 parámetros, soporta los idiomas inglés y coreano, y se distribuye bajo licencia Apache 2.0.

Es relevante ahora porque permite desplegar un modelo multimodal de ~31B en equipos con 24-48 GB de memoria, con cifras verificadas de pérdida de precisión por tamaño de archivo y comandos directos de llama.cpp para texto y multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base google/gemma-4-31B no detalla arquitectura en la informacion proporcionada) |
| Parametros totales | 30.697.345.596 (30,7B) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | 32K segun la tabla de hardware de la model card (ejemplos con -c 8192) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S; proyectores visuales Q8_0 y BF16 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 274,2 GB con todos los archivos |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni los datos de entrenamiento del modelo base google/gemma-4-31B; la información disponible corresponde al proceso de cuantización de Xylolabs. Se trata de cuantizaciones GGUF para llama.cpp, generadas con una matriz de importancia imatrix (archivo `gemma-4-31B.imatrix`, 27,56 MB) y complementadas con proyectores de visión cuantizados en Q8_0 y BF16 para mantener la entrada multimodal imagen-texto.

El autor publica métricas de fidelidad frente a la referencia BF16 ("-ngl 99 -c 512", WikiText-2 con 40 chunks y 20 chunks held-out) usando divergencia KL y acuerdo top-1. Por ejemplo, Q8_0 alcanza KL 0,0015 y top-1 98,65% en Wiki y 98,84% en held-out; Q4_K_M alcanza KL 0,0175 y top-1 94,78% (Wiki) / 95,10% (held-out); en el extremo inferior, IQ1_S cae a KL 2,2351 y top-1 41,32%. No se dispone de información sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto a partir de prompts en inglés y coreano.
- Inferencia multimodal imagen-texto a texto (pipeline `image-text-to-text`) mediante `llama-mtmd-cli` y proyectores visuales cuantizados.
- Integración directa con llama.cpp mediante el selector `-hf Xylolabs/gemma-4-31B-GGUF:<cuantizacion>`.
- Cuantizaciones con matriz imatrix para preservar calidad en niveles bajos de bits.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades específicas de tool calling, agentes, modo de razonamiento o audio en la información disponible.

## Casos de uso

- Despliegue local en estación de trabajo con RTX 4090 (24 GB): usar `gemma-4-31B-Q3_K_M.gguf` (15,3 GB) con contexto de 32K para asistentes de chat y consultas de texto en inglés o coreano sin depender de la nube.
- Servidor con 32 GB de VRAM: cargar `Q5_K_M` (21,8 GB) para mantener KL 0,0056 (Wiki) y top-1 ~97% con contexto de 32K, adecuado para atención al cliente multi-turno.
- Servidor con 48 GB de VRAM: ejecutar `Q8_0` (32,6 GB) para tareas sensibles a la precisión con KL 0,0015 y top-1 98,65-98,84%, cercano a la referencia BF16.
- Descripción de imágenes y extracción de texto visual: usar `llama-mtmd-cli` con los proyectores Q8_0/BF16 para clasificar, resumir o etiquetar imágenes en pipelines locales.
- Evaluación de cuantizaciones en investigación: comparar las 18 variantes (de 7,156 GB a 32,636 GB) usando las tablas KL y top-1 de WikiText-2 y held-out para elegir el compromiso tamaño-calidad.
- Integración en entornos de desarrollo con agentes de código: el prompt de inicio rápido ("Run ... in llama.cpp") permite a un agente de código configurar llama.cpp y lanzar el modelo con una sola instrucción.
- Pruebas de rendimiento y benchmarking de llama.cpp: el repositorio incluye BENCHMARKS.md y accuracy-by-size.csv para validar cuantizaciones frente a rivales.

## Benchmarks y rendimiento

Métricas de fidelidad frente a BF16 publicadas por el autor (WikiText-2, 40 chunks; held-out, 20 chunks; "-ngl 99 -c 512"):

| Cuantizacion | Tamano | Wiki KL | Wiki top-1 | Held KL | Held top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 32,636 GB | 0,0015 | 98,65% | 0,0015 | 98,84% |
| Q6_K | 25,201 GB | 0,0030 | 97,77% | 0,0031 | 98,08% |
| Q5_K_M | 21,846 GB | 0,0056 | 97,08% | 0,0065 | 96,94% |
| Q4_K_M | 18,687 GB | 0,0175 | 94,78% | 0,0179 | 95,10% |
| Q4_K_S | 17,763 GB | 0,0201 | 94,65% | 0,0217 | 94,53% |
| IQ4_NL | 17,651 GB | 0,0238 | 93,92% | 0,0311 | 93,25% |
| IQ4_XS | 16,736 GB | 0,0240 | 93,59% | 0,0304 | 93,33% |
| Q3_K_M | 15,287 GB | 0,0657 | 90,04% | 0,0750 | 90,02% |
| IQ3_M | 14,424 GB | 0,0584 | 90,73% | 0,0704 | 89,82% |
| IQ3_S | 13,761 GB | 0,0686 | 89,84% | 0,0854 | 88,28% |
| IQ3_XXS | 12,077 GB | 0,1352 | 86,58% | 0,1543 | 85,29% |
| Q2_K | 11,911 GB | 0,2261 | 82,50% | 0,2663 | 79,92% |
| IQ2_M | 10,917 GB | 0,2177 | 82,90% | 0,2617 | 80,02% |
| IQ2_S | 10,158 GB | 0,2960 | 80,29% | 0,3504 | 77,69% |
| IQ2_XS | 9,530 GB | 0,4225 | 76,37% | 0,4643 | 74,14% |
| IQ2_XXS | 8,675 GB | 0,7807 | 66,00% | 0,7292 | 66,98% |
| IQ1_M | 7,726 GB | 1,2792 | 55,70% | 1,4492 | 51,69% |
| IQ1_S | 7,156 GB | 2,2351 | 41,32% | 2,3834 | 35,61% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 7,2 GB (IQ1_S) y 32,6 GB (Q8_0) solo para pesos; sumar KV cache y proyectores visuales para el contexto deseado.
- Recomendaciones publicadas por el autor: 24 GB con Q3_K_M (15,3 GB, contexto 32K); 32 GB con Q5_K_M (21,8 GB, 32K); 48 GB con Q8_0 (32,6 GB, 32K).
- GPU de consumo: cabe en RTX 4090 / 3090 (24 GB) con Q3_K_M o inferiores; con 32 GB (p. ej. RTX 5090) se puede usar Q5_K_M; en GPUs de 16 GB solo caben cuantizaciones IQ3_S o inferiores.
- GPU de servidor: A100/H100 (40-80 GB) permiten Q8_0 con contexto largo y más margen para KV cache.
- Despliegue: llama.cpp (`llama-completion`, `llama-mtmd-cli`) con `-hf Xylolabs/gemma-4-31B-GGUF:<cuantizacion>` y `-ngl 99`; formato GGUF compatible con servidores basados en llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-GGUF | 30,7B | 32K | GGUF | Apache 2.0 | 18 cuantizaciones, multimodal imagen-texto, en/ko |
| google/gemma-4-31B | 30,7B | no disponible | no disponible | no disponible | Modelo base sin cuantizar del que deriva este repo |
| Otras cuantizaciones GGUF de gemma-4-31B | 30,7B | 32K | GGUF | Apache 2.0 | Rivales mencionados en BENCHMARKS.md, sin datos concretos en la informacion disponible |

No se dispone de datos detallados de modelos competidores en la información proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de Q4 muestran degradación notable: IQ3_XXS cae a top-1 ~85-86% y IQ2/IQ1 (por debajo de 12 GB) bajan a 35-80% de acuerdo top-1, lo que las hace inadecuadas para tareas de precisión.
- Riesgo de alucinación inherente al modelo base: no hay datos publicados en la información disponible.
- Idiomas limitados a inglés y coreano; el rendimiento en castellano no está verificado.
- Sesgos conocidos del modelo base: no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar `LICENSE` y `NOTICE` del repositorio (copyright 2026 Jiyong Youn y Xylolabs Inc.).
- El contexto de 32K exige memoria adicional para KV cache; con cuantizaciones grandes en GPU de 24 GB puede requerir reducir el contexto o descargar capas a CPU.
- La modalidad multimodal depende de `llama-mtmd-cli` y de los proyectores cuantizados; la calidad visual puede variar según el proyector elegido (Q8_0 vs BF16).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-31b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md: https://huggingface.co/Xylolabs/gemma-4-31B-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/gemma-4-31B-GGUF/blob/main/accuracy-by-size.csv
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
