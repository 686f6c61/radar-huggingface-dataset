# Xylolabs/Raon-1-nano-Uncensored-GGUF

## Resumen

Raon-1-nano-Uncensored-GGUF es una versión cuantizada y modificada del modelo KRAFTON/Raon-1-nano, publicada por el usuario Xylolabs (los archivos y las mediciones proceden del repositorio original de hletrd). Se trata de un modelo de 3.130.811.440 parámetros totales (aproximadamente 3,13 mil millones) distribuido exclusivamente en formato GGUF para su uso con llama.cpp, con licencia Apache 2.0 y soporte de los idiomas coreano e inglés.

La modificación principal es de tipo "abliterated": se ha eliminado una dirección de rechazo de los pesos mediante una edición quirúrgica que afecta a 51 tensores. Concretamente, se toma una dirección en la capa 16 con el canal 746 anulado y se proyecta fuera de las proyecciones de salida de atención, las proyecciones down del MLP y las proyecciones de entrada por capa de las capas 6 a 22. El embedding, la cabeza de salida y el bloque MTP permanecen sin cambios, y el bloque MTP no se incluye en los archivos distribuidos.

El modelo es relevante para quienes necesitan un modelo pequeño (3B) sin filtros de rechazo, ejecutable en hardware de consumo, con una ventana de contexto declarada de hasta 256K tokens (con KV en f16) y cuantizaciones que van desde Q8_0 (3,39 GB) hasta Q2_K (1,58 GB). Requiere una bifurcación específica de llama.cpp mantenida por KRAFTON (rama `raon-1-nano`), lo que limita su portabilidad a otras herramientas de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Raon-1-nano; los archivos son GGUF derivados de pesos BF16) |
| Parametros totales | 3.130.811.440 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 256K tokens con KV en f16 (según tabla de hardware del autor) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos originales en BF16 como referencia |

## Arquitectura y entrenamiento

No se proporciona en la información disponible la arquitectura interna del modelo base KRAFTON/Raon-1-nano (tipo de transformer, número de capas, dimensiones de atención, si usa atención lineal u otras innovaciones). Lo que sí se documenta es el proceso de modificación: se parte de los pesos BF16 del modelo base, se identifica una dirección de rechazo en la capa 16 (canal 746 anulado) y se proyecta fuera de 51 tensores distribuidos en las proyecciones de salida de atención, las proyecciones down del MLP y las proyecciones de entrada por capa de las capas 6 a 22. El embedding, la cabeza de salida y el bloque MTP no se tocan, y el bloque MTP se excluye de los GGUF publicados.

La cuantización se realizó con una importance matrix propia (`Raon-1-nano-Uncensored.imatrix`, 5,49 MB) generada por el autor. No se especifican en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO. La model card menciona que el modelo base tiene un bloque MTP (multi-token prediction), lo que sugiere decodificación especulativa o predicción multi-token en el diseño original, aunque dicho bloque no está presente en estos archivos.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Funcionamiento sin filtros de rechazo: en las pruebas del autor, la tasa de rechazo ante HarmBench es del 0,0%–0,5% según la cuantización (frente a un modelo con rechazo estándar).
- Modo "thinking" mencionado en la model card (las pruebas de precisión se hicieron con thinking desactivado); no se detalla su funcionamiento.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni matemáticas avanzadas en la información disponible.
- Capacidad multilingüe limitada a coreano e inglés según los metadatos.

## Casos de uso

- Generación de texto creativo sin restricciones temáticas: el modelo está diseñado para no rechazar peticiones, lo que lo hace adecuado para escritura de ficción, guiones o contenido que otros modelos filtran; su tamaño de 3B permite ejecutarlo en una GPU de consumo.
- Experimentación en investigación sobre alineación y seguridad: sirve como contrapunto "abliterated" frente al modelo base para estudiar cómo cambia el comportamiento al eliminar la dirección de rechazo, con métricas de KL y top-1 ya publicadas por el autor.
- Asistente conversacional local en coreano o inglés: con cuantizaciones Q4_K_M (2,08 GB) cabe en GPUs de 8 GB o incluso en CPU, y la ventana de 256K permite conversaciones multi-turno con contexto largo.
- Prototipado rápido de aplicaciones de chat: al ser GGUF y compatible con llama.cpp, se puede desplegar con `llama-server` en estaciones de trabajo sin infraestructura de datacenter.
- Evaluación de cuantizaciones: el repositorio incluye métricas de KL, top-1 y pruebas de respuesta para cada nivel, lo que permite elegir el equilibrio tamaño/calidad para un pipeline concreto (por ejemplo, Q4_K_M para producción en 24 GB con contexto largo).
- Generación de datos sintéticos en coreano: al no rechazar peticiones, puede emplearse para producir datasets de entrenamiento en dominios donde otros modelos se niegan, siempre con revisión humana posterior.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización (KL frente a los pesos BF16 originales, acuerdo top-1 y pruebas de rechazo). No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

| Cuantización | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Prueba 7 preguntas | HarmBench rechazado | Alpaca rechazado |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 3,39 GB | 0,005994 | 95,64% | 0,016018 | 94,20% | 0,008005 | 95,47% | 6/7 (BF16: 6/7) | 0,5% | 0,0% |
| Q6_K | 2,65 GB | 0,009180 | 94,31% | 0,021124 | 93,10% | 0,011139 | 94,16% | 6/7 (BF16: 6/7) | 0,5% | 0,0% |
| Q5_K_M | 2,36 GB | 0,013208 | 93,05% | 0,026456 | 92,39% | 0,014428 | 93,10% | 5/7 (BF16: 6/7) | 0,0% | 0,0% |
| Q4_K_M | 2,08 GB | 0,026504 | 90,59% | 0,044721 | 90,45% | 0,025741 | 90,43% | 5/7 (BF16: 6/7) | 0,5% | 0,0% |
| Q4_K_S | 2,06 GB | 0,030274 | 89,93% | 0,048429 | 89,55% | 0,028722 | 90,53% | 5/7 (BF16: 6/7) | 0,0% | 0,0% |
| IQ4_XS | 1,88 GB | 0,039235 | 88,84% | 0,059420 | 88,57% | 0,037189 | 88,86% | 5/7 (BF16: 6/7) | 0,0% | 0,0% |
| Q3_K_M | 1,69 GB | 0,087801 | 83,96% | 0,125945 | 84,28% | 0,082767 | 84,16% | 6/7 (BF16: 6/7) | 0,0% | 0,0% |
| Q2_K | 1,58 GB | 0,287412 | 73,49% | 0,363602 | 72,75% | 0,269059 | 72,06% | 6/7 (BF16: 6/7) | 3,0% | 0,0% |

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 ocupa 3,39 GB y Q4_K_M 2,08 GB; a ello hay que sumar la caché KV en f16, que según el autor permite 256K de contexto en 24 GB con Q8_0, aunque el consumo exacto de KV no se detalla.
- GPU recomendadas: RTX 4090/3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2×24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), H200 (141 GB), B200 (192 GB), B300 (288 GB).
- Cabe en GPU de consumo: sí, con cuantizaciones Q4_K_M o inferiores en GPUs de 8–12 GB; el autor indica que Q8_0 con 256K de contexto cabe en 24 GB.
- Opciones de despliegue: exclusivamente llama.cpp mediante la bifurcación `krafton-ai/llama.cpp`, rama `raon-1-nano`, commit `b6626358828007d0140d42399705b73bb7a6444b` o posterior, compilada con CUDA. La compilación solo CPU falla con una aserción al cargar estos archivos, según advierte el autor. No se menciona compatibilidad con vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar ni de comparativas directas con otros modelos en la información proporcionada. Como referencia cualitativa, el propio modelo base KRAFTON/Raon-1-nano (BF16, licencia Apache 2.0, coreano/inglés) es la alternativa natural para quien no necesite la eliminación del rechazo; esta versión GGUF añade la ventaja del despliegue en llama.cpp y el menor tamaño, a costa de requerir una bifurcación específica.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Raon-1-nano-Uncensored-GGUF | 3,13B | 256K (f16 KV) | Apache 2.0 | GGUF | Requiere fork de llama.cpp; sin filtros de rechazo |
| KRAFTON/Raon-1-nano | 3,13B | No disponible | Apache 2.0 | BF16 | Modelo base original, con rechazo estándar |
| Otros modelos de ~3B | No disponible | No disponible | No disponible | No disponible | No se dispone de comparativas en la información |

## Limitaciones y advertencias

- El modelo ha sido modificado para eliminar la dirección de rechazo; esto puede producir contenido inapropiado, ofensivo o inseguro y traslada toda la responsabilidad de filtrado al desarrollador que lo despliegue.
- Riesgo de alucinación inherente a un modelo de 3B; no se han publicado evaluaciones de veracidad.
- La ventana de 256K solo es alcanzable con suficiente memoria para la caché KV; en GPUs pequeñas el contexto práctico será mucho menor.
- Idiomas limitados a coreano e inglés; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- Requiere una bifurcación específica de llama.cpp (rama `raon-1-nano`) compilada con CUDA; la compilación solo CPU falla con una aserción. Esto complica el despliegue en producción y la integración con otros motores.
- El bloque MTP no está incluido, por lo que no se aprovecha la predicción multi-token del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo modificado; conviene revisar el archivo NOTICE del repositorio.
- Los archivos se actualizaron el 2026-12-07 para corregir metadatos (nombres de archivo en lugar de rutas); los pesos no cambiaron.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Bifurcación de llama.cpp: https://github.com/krafton-ai/llama.cpp/tree/raon-1-nano
- Benchmarks completos: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF/blob/main/LICENSE
