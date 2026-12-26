# ProjectZoomie/Qwen3.6-35B-A3B-Zoomie

## Resumen

Qwen3.6-35B-A3B-Zoomie es un empaquetado de pesos cuantizados del modelo Qwen3.6-35B-A3B (desarrollado por el equipo Qwen) publicado por ProjectZoomie el 21 de diciembre de 2026. El repositorio redistribuye el checkpoint base en el formato nativo de Zoomie, una herramienta de código abierto para construir e inferir modelos comprimidos, en dos variantes cuantizadas: NVFP4 y NVFP4-Compact.

El modelo base Qwen3.6-35B-A3B es un modelo de arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que permite inferencia con un coste computacional cercano al de un modelo denso de 3B. Zoomie lo repaqueta con el formato `model.zoomie` y añade un borrador de decodificación especulativa (DFlash 2) que acelera la generación.

La relevancia de esta ficha reside en que ofrece el checkpoint base en formatos de baja precisión (FP4) listos para despliegue en GPUs modernas con soporte de tensor cores FP4, junto con un drafter compacto de 0,46 GiB que reduce la latencia de decodificación sin modificar la arquitectura del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, segun modelo base Qwen3.6-35B-A3B |
| Parametros totales | 35B (nominal, segun el identificador del modelo base) |
| Parametros activos | 3B (nominal, segun el identificador del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 y NVFP4-Compact (formato Zoomie / compressed-tensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.zoomie` (formato nativo de Zoomie); tags safetensors y compressed-tensors en el repo |

Datos adicionales del repo: tamaño total 40,7 GiB; variante NVFP4 con pack de 20,09 GiB; variante NVFP4-Compact con pack de 17,33 GiB; drafter DFlash 2 con pack de 0,46 GiB.

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer MoE con activación de 3B parámetros por token sobre un total de 35B. El repositorio Zoomie no documenta el proceso de entrenamiento del modelo base (datos, número de tokens, RLHF/DPO), por lo que esos detalles no están disponibles en la información proporcionada.

La innovación técnica aportada por este repo es el formato de empaquetado Zoomie (`model.zoomie`), que sustituye los pesos convencionales por un pack con receta de cuantización y `build.toml` para reconstruir el modelo. Adicionalmente se incluye un drafter DFlash 2 para decodificación especulativa: propone varios tokens por paso que el modelo verifica, reduciendo la latencia efectiva de generación sin cambiar la arquitectura ni la salida del modelo principal.

## Capacidades

- Generación de texto autoregresiva multilingüe (idiomas concretos no disponibles).
- Razonamiento y matemáticas: capacidades heredadas del modelo base Qwen3.6-35B-A3B, no verificadas en este repo.
- Generación de código y soporte de tool calling: no documentado en la model card de Zoomie.
- Decodificación especulativa mediante el drafter DFlash 2 incluido en el repo.
- Inferencia en precisión FP4 (NVFP4) y variante compacta.
- Modo de razonamiento (etiquetas think): no documentado en este repo.

## Casos de uso

- Servicio de inferencia de bajo coste: la variante NVFP4-Compact (17,33 GiB) permite desplegar un MoE de 35B en GPUs de 24 GB, reduciendo el coste por token frente a un checkpoint en BF16 (≈70 GB).
- Aceleración de latencia en producción: el drafter DFlash 2 (0,46 GiB) puede integrarse en el pipeline de generación para reducir el tiempo por token en cargas de texto libre y chat.
- Prototipado en estaciones de trabajo con RTX 4090 o L40S: el pack NVFP4 de 20,09 GiB cabe en 24 GB de VRAM con margen para caché KV según contexto.
- Inferencia en clústeres con GPUs Blackwell (soporte nativo NVFP4): aprovecha los tensor cores FP4 para maximizar throughput en despliegues de alto volumen.
- Evaluación comparativa de cuantizaciones: el repo ofrece dos variantes (NVFP4 y NVFP4-Compact) para medir el compromiso entre precisión y tamaño en una misma arquitectura MoE.
- Integración en pipelines de agentes y RAG: el modelo base Qwen3.6-35B-A3B es el candidato habitual para tareas multi-paso; esta versión cuantizada reduce requisitos de memoria sin perder las capacidades del modelo original (verificar con benchmarks propios, ya que el repo no los aporta).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: NVFP4 20,09 GiB; NVFP4-Compact 17,33 GiB. Ambos requieren añadir espacio para caché KV y overhead de contexto (no cuantificado en el repo).
- GPU recomendadas: GPUs con soporte de FP4, como NVIDIA Blackwell (B100/B200/BG200); en GPUs sin soporte FP4 nativo la inferencia puede emular la precisión con penalización de rendimiento (no documentado en el repo).
- ¿Cabe en consumer GPU?: sí, en GPUs de 24 GB (RTX 4090, RTX 5090) la variante Compact (17,33 GiB) y la NVFP4 (20,09 GiB) caben con margen reducido para contexto; en GPUs de 16 GB no cabe ninguna variante completa.
- Opciones de despliegue: runtime de Zoomie (referenciado en https://github.com/dillon-blake/Zoomie); no se documentan compatibilidades con vLLM, llama.cpp, Ollama o TGI para el formato `model.zoomie`.
- Latencia y throughput: no disponibles; el drafter DFlash 2 está pensado para reducir la latencia por token, pero no se han publicado números.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (base) | 35B / 3B | no disponible | BF16 (original) | Apache 2.0 | Hugging Face (Qwen/Qwen3.6-35B-A3B) |
| Qwen3.6-35B-A3B-Zoomie NVFP4 | 35B / 3B | no disponible | NVFP4 (20,09 GiB) | Apache 2.0 | Este repo |
| Qwen3.6-35B-A3B-Zoomie NVFP4-Compact | 35B / 3B | no disponible | NVFP4-Compact (17,33 GiB) | Apache 2.0 | Este repo |

Otras alternativas de la misma categoría (MoE ~35B con ~3B activos) no se han identificado en la información proporcionada; no disponible.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce pérdida de precisión frente al modelo base; no se han publicado evaluaciones que cuantifiquen esta degradación.
- Riesgo de alucinación heredado del modelo base; no cuantificado en este repo.
- Idiomas soportados no documentados.
- Longitud de contexto no documentada.
- Licencia Apache 2.0 permite uso comercial, pero el drafter DFlash 2 puede tener una licencia propia (la model card indica que su carpeta contiene "its authors, its licence"); revisar antes de uso comercial.
- El formato `model.zoomie` no es compatible con las herramientas estándar (vLLM, llama.cpp, Ollama, TGI); requiere el runtime de Zoomie documentado en el repositorio del proyecto.
- Número de descargas y likes igual a cero en el momento de redactar la ficha: modelo nuevo sin validación de la comunidad.
- El tamaño total del repo (40,7 GiB) duplica el de un pack, ya que incluye ambas variantes; planificar espacio en disco.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ProjectZoomie/Qwen3.6-35B-A3B-Zoomie
- Variante NVFP4: https://huggingface.co/ProjectZoomie/Qwen3.6-35B-A3B-Zoomie/tree/main/nvfp4
- Variante NVFP4-Compact: https://huggingface.co/ProjectZoomie/Qwen3.6-35B-A3B-Zoomie/tree/main/nvfp4-compact
- Drafter DFlash 2: https://huggingface.co/ProjectZoomie/Qwen3.6-35B-A3B-Zoomie/tree/main/dflash2
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Proyecto Zoomie: https://github.com/dillon-blake/Zoomie
