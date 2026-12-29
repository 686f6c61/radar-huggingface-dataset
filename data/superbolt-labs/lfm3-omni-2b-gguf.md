# superbolt-labs/LFM3-Omni-2B-GGUF

## Resumen

LFM3-Omni-2B-GGUF es un repositorio de cuantizaciones GGUF del modelo LiquidAI/LFM3-Omni-2B, publicado por superbolt-labs. El modelo base es LFM3-Omni, un modelo multimodal (texto, vision y audio) de ~2B parametros desarrollado por Liquid AI (Liquid Foundation Model 3 Omni). Este repositorio concreta la distribucion en formato llama.cpp/GGUF, con una escalera de cuantizaciones "SuperBolt Dynamic" guiadas por sensibilidad, calibradas con una matriz de importancia de 5 dominios disjuntos y verificadas mediante divergencia KL en FP64 frente a la referencia BF16.

El valor practico de este repo es que permite ejecutar un modelo omni de ~1.73B parametros en hardware modesto, con opciones desde 1.44 GiB (IQ2_M) hasta 2.32 GiB (Q8_0), manteniendo el proyector multimodal en BF16 sin perdida (`mmproj-LFM3-Omni-2B-BF16.gguf`, 906 MiB). Con una longitud de contexto nativa de 125K tokens por peticion, soporte para KV cache cuantizado (Q8_0) y modo conversacional, es relevante para despliegues locales de asistentes multimodales con presupuesto de VRAM reducido.

Los datos de calidad publicados en la model card muestran un KLD medio de 0.0013 y 98.33% de coincidencia Top-1% en Q8_0, y 0.0209 KLD / 94.29% en Q4_K_XL, lo que permite elegir el punto de la curva calidad-tamano segun las restricciones del entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; se infiere transformer hibrido segun la nota de capas: 6 capas de atencion completa GQA + 13 conv/linear + 5 sliding (w=256). El modelo base es de Liquid AI |
| Parametros totales | 1.728.801.600 (~1.73B) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | 125K tokens nativos por peticion (hasta 131072 configurado en el ejemplo con `-c`); capacidad pooled de KV mayor para multiples streams concurrentes (783K–924K tokens Q8_0 segun cuantizacion y VRAM) |
| Tipos de cuantizacion | Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, IQ4_XS, Q3_K_XL, IQ3_XXS, Q2_K_XL, IQ2_M |
| Idiomas soportados | No disponibles en los metadatos de la ficha (la model card no los detalla) |
| Licencia | "other" (ver repositorio; la licencia del modelo base es de Liquid AI) |
| Formato de pesos | GGUF (llama.cpp) + proyector multimodal `mmproj` BF16 + `model.imatrix.gguf` |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo desde cero: cuantiza LiquidAI/LFM3-Omni-2B. La parte de Liquid AI corresponde a LFM3-Omni, un modelo multimodal que cubre texto, vision y audio, con ~1.73B parametros. La nota tecnica de la model card indica que el stack de atencion combina 6 capas de atencion completa con GQA, 13 capas conv/lineales y 5 capas de atencion deslizante (sliding window w=256), lo que reduce el coste del KV cache y favorece la eficiencia en contexto largo.

El proceso de cuantizacion de superbolt-labs es "SuperBolt Dynamic": se guia por sensibilidad de capas, se calibra con una matriz de importancia (`model.imatrix.gguf`) sobre 5 dominios disjuntos, y se valida con divergencia KL exacta en FP64 frente a la referencia BF16. Se distribuye ademas un proyector multimodal BF16 de 906 MiB para no penalizar las rutas de vision y audio. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto conversacional con pipeline `text-generation` y etiquetado `conversational`.
- Capacidades multimodales: entrada de texto, vision e imagen y audio (modelo "omni"), con proyector multimodal incluido.
- Uso de contexto largo: hasta 125K tokens nativos; CV pooled superior en configuraciones con mas VRAM.
- Ejecucion via llama.cpp con soporte de plantilla Jinja (`--jinja`) para chat.
- Decodificacion especulativa mediante ngram-mod medida y reportada en la card (`GB10 Spec`).
- KV cache cuantizado (Q8_0 y Q4_0 en la math de KV), con 6.38 KiB/token en Q8_0.
- Compatible con endpoints `endpoints_compatible` segun los tags de la ficha.
- No se documentan capacidades explicitas de tool calling, agentes multi-paso ni modo razonamiento en la informacion disponible.

## Casos de uso

- Asistente local multimodal de escritorio: ejecutar el modelo en equipos con 8–16 GB de VRAM para responder preguntas sobre imagenes o audio adjuntos, usando `mmproj` BF16 para no perder precision en la proyeccion multimodal.
- Aplicaciones de accesibilidad: transcribir y describir contenido de audio o imagenes en local, sin enviar datos a la nube, aprovechando la licencia del repo y el formato GGUF.
- Atencion al cliente con contexto largo: conversaciones multi-turno con historicos de hasta 125K tokens en una sola peticion, con KV Q8_0 para reducir la memoria del cache.
- Prototipado rapido en portatiles y equipos consumer: la variante IQ4_XS (1.74 GiB) o Q4_K_XL (1.82 GiB) caben en GPU de gama media y mantienen 93–94% de coincidencia Top-1%.
- Evaluacion comparativa de cuantizaciones en investigacion: el repo incluye recibos de KLD (`gguf_5domain_kld.json`) y `SHA256SUMS.txt`, utiles para reproducir y comparar la curva calidad-tamano.
- Backends de chat en llama.cpp: desplegar con `llama-server` mediante el ejemplo de arranque (`-ngl 99 -fa 1 -c 131072 -ctk q8_0 -ctv q8_0 --jinja`) y exponer una API compatible con el cliente.
- Inferencia offline en el edge: modelos de ~1.5–2.3 GiB son viables en dispositivos como GB10 (medido en la card) o placas con 8–24 GB.

## Benchmarks y rendimiento

La model card no incluye benchmarks clasicos (MMLU, HumanEval, GSM8K), pero si una tabla de calidad de cuantizacion y throughput medido en GB10:

| GGUF | Tamano | KLD medio | Top-1% | tg128 base | tg128 spec | KV Q8_0 en 8G / 24G |
|---|---:|---:|---:|---:|---:|---|
| SB-Q8_0 | 2.32 GiB | 0.0013 | 98.33% | 59.3 tok/s | 50.1 tok/s | 783K / 3.32M |
| SB-Q6_K_XL | 2.06 GiB | 0.0028 | 97.89% | 65.7 tok/s | — | 825K / 3.36M |
| SB-Q5_K_XL | 1.94 GiB | 0.0079 | 96.63% | 69.8 tok/s | — | 844K / 3.38M |
| SB-Q4_K_XL | 1.82 GiB | 0.0209 | 94.29% | 73.5 tok/s | 64.0 tok/s | 863K / 3.40M |
| SB-IQ4_XS | 1.74 GiB | 0.0327 | 93.00% | 77.5 tok/s | 62.6 tok/s | 876K / 3.41M |
| SB-Q3_K_XL | 1.60 GiB | 0.0808 | 88.89% | 75.2 tok/s | 63.1 tok/s | 898K / 3.44M |
| SB-IQ3_XXS | 1.50 GiB | 0.1585 | 84.28% | 77.1 tok/s | — | 914K / 3.45M |
| SB-Q2_K_XL | 1.48 GiB | 0.2530 | 80.68% | 82.6 tok/s | — | 918K / 3.46M |
| SB-IQ2_M | 1.44 GiB | 0.2737 | 79.95% | 75.1 tok/s | — | 924K / 3.46M |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada de inferencia: ~1.5–2.4 GiB para los pesos segun cuantizacion, mas ~0.9 GiB del proyector BF16 y el KV cache.
- KV cache: 6.38 KiB/token en Q8_0 (12.00 KiB/token en BF16, 3.38 KiB/token en Q4_0).
- Cabe en GPU consumer de gama media: 8 GB es suficiente para pesos + proyector + contexto moderado; 24 GB permite contextos muy largos (la card indica 3.4M tokens de KV pooled en 24G con Q8_0).
- Hardware medido en la card: GB10 (prefill pp2048, generacion tg128 y modo especulativo ngram-mod).
- Despliegue: llama.cpp (`llama-server`), con `-ngl 99 -fa 1 -ctk q8_0 -ctv q8_0 --jinja`; no se documentan recetas para vLLM, TGI u Ollama en la informacion disponible.
- Throughput medido: 59.3–82.6 tok/s en generacion base en GB10 segun cuantizacion; 50.1–64.0 tok/s en modo especulativo.
- Latencia de prefill: se cita `GB10 Prefill (pp2048)` como columna, sin valor numerico en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B (LiquidAI) | ~1.73B | no detallado en la card | Texto, vision, audio | other (Liquid AI) | Hugging Face |
| LFM3-Omni-2B-GGUF (este repo) | ~1.73B | 125K nat. / pooled muy superior | Texto, vision, audio (mmproj BF16) | other | llama.cpp / GGUF |
| Otros 2B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos comparativos con alternativas concretas de la misma categoria; la comparativa se limita al modelo base y su variante GGUF.

## Limitaciones y advertencias

- Licencia "other": hay que revisar las condiciones del modelo base LiquidAI/LFM3-Omni-2B antes de un uso comercial.
- No se detallan los idiomas soportados en la ficha; no asumir cobertura multilingue amplia.
- El modelo tiene ~1.73B parametros, lo que limita su desempeno en tareas complejas de razonamiento y codigo frente a modelos mayores.
- Las variantes IQ2_M y Q2_K_XL presentan KLD alto (0.2737 y 0.2530) y Top-1% por debajo del 81%: su uso en produccion conlleva degradacion de calidad.
- El KLD se ha medido en 5 dominios; puede no reflejar el comportamiento en dominios fuera de esa calibracion.
- El contexto nativo por peticion esta limitado a 125K tokens aunque la capacidad pooled de KV sea mayor en configuraciones con mas VRAM.
- No hay evidencia en la informacion disponible de soporte de tool calling, agentes o modo de razonamiento; verificar en el modelo base antes de disenar flujos agente.
- Riesgo de alucinacion no cuantificado; en despliegues de atencion al cliente conviene anadir verificacion y limites de dominio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; es una publicacion reciente (creada el 2026-12-28) sin validacion comunitaria.

## Enlaces

- Repo GGUF: https://huggingface.co/superbolt-labs/LFM3-Omni-2B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Coleccion: https://huggingface.co/collections/superbolt-labs/lfm3-omni-2b-6b32c9133720958fd53d37ee
- Recetas y lanzadores: https://github.com/superbolt-labs/recipes
- Recibos de calidad en el repo: `gguf_5domain_kld.json`, `SHA256SUMS.txt`
- Proyector multimodal: `mmproj-LFM3-Omni-2B-BF16.gguf`
- Matriz de importancia: `model.imatrix.gguf`
