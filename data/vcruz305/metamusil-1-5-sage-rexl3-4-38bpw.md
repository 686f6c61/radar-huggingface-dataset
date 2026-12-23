# vcruz305/METAMUSIL-1.5-SAGE-REXL3-4.38bpw

## Resumen

METAMUSIL-1.5-SAGE-REXL3-4.38bpw es una cuantización EXL3 de 4,38 bits por peso del modelo multimodal Muse-Glimmer-1.5-30B, publicada por el usuario vcruz305 en colaboración con blackfrost_ai. El checkpoint conserva el tronco de texto y la cabeza LM en EXL3 (4,3811 bpw) y mantiene la torre de visión, el adaptador y el proyector en BF16, por lo que sigue siendo un modelo image-text-to-text completo con 2.687 tensores repartidos en 13 shards.

El interés principal es que comprime un modelo base de 30.000 millones de parámetros hasta unos 19,86 GiB de carga útil de tensores, lo que permite inferencia de solo texto en una única GPU de 24 GB (RTX 4090) con contexto de 262.144 tokens mediante caché KV global en Q4. Además, el autor aplica un proceso de abliteración (OBS-DWM) para eliminar rechazos, y publica métricas de fidelidad frente al modelo base BF16 sin modificar.

La ficha se basa únicamente en la información disponible en el repositorio; los detalles de entrenamiento del modelo base y de los métodos propietarios (SAGE y OBS-DWM) no están publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de visión; detalles internos del base no disponibles |
| Parametros totales | 10.662.986.624 (metadatos del Hub); el nombre del base indica 30B, dato no confirmado en el repo |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (según la model card) |
| Tipos de cuantizacion | EXL3 a 4,3811 bpw en el tronco de texto y cabeza LM; BF16 en torre de visión, adaptador y proyector |
| Idiomas soportados | no disponible (el repo no declara idiomas; la model card menciona una categoría "Multilingual" en sus métricas) |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (13 shards, librería exl3) |

## Arquitectura y entrenamiento

El modelo es una cuantización del base `meta-models/Muse-Glimmer-1.5-30B`, del que no se publican detalles de arquitectura interna, tokens de entrenamiento ni proceso de alineación (RLHF/DPO). El checkpoint resultante mantiene 2.687 tensores: 1.878 corresponden al tronco de texto más la cabeza LM en EXL3 (4,3811 bpw, 16,28 GiB) y 809 a la torre de visión, adaptador y proyector en BF16 (3,58 GiB), con una carga útil total de 21.325.974.916 bytes (19,86 GiB).

La innovación técnica declarada es doble. Por un lado, SAGE es un método de cuantización de precisión mixta para EXL3 cuyo funcionamiento no está publicado. Por otro lado, OBS-DWM es un proceso conjunto de abliteración (eliminación de rechazos) desarrollado por Blackfrost-AI (Ablagent) y el autor, también sin publicar. El autor afirma que la combinación de abliteración y compresión a 4,38 bpw añade solo +0,0096 de KLD medio sobre el conjunto independiente de 11 dominios respecto al base BF16. Se incluye además un drafter especulativo companion (DFlash-2, EXL3 a 4,00 bpw, 1,62 GiB) para decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento multi-dominio (matemáticas, STEM, GPQA, MMLU-Pro según las categorías evaluadas por el autor).
- Generación de código, con métricas de fidelidad del 99,12% Top-1 frente al base en la categoría Code.
- Comprensión de imágenes: pipeline image-text-to-text con torre de visión y proyector en BF16.
- Tool calling / function calling en XML: la model card reporta 2/2 en pruebas de XML tool calling, sin bucles ni contaminación CJK.
- Razonamiento multi-paso y uso en agentes (categoría Reasoning con 97,93% Top-1 de fidelidad).
- Capacidad multilingüe: la model card reporta 100% Top-1 en la categoría Multilingual, aunque no se listan idiomas concretos.
- Modo de razonamiento con niveles de esfuerzo (la model card menciona niveles `low` y `xhigh` en las pruebas de rechazo).
- Comportamiento "abliterated": el autor reporta eliminación de rechazos del 96% (48/50) en R1-SMOKE-50 en nivel `low` y 100% en `xhigh`.

## Casos de uso

- Asistente multimodal en una sola GPU de 24 GB: al mantener la torre de visión en BF16 pero comprimir el tronco a 4,38 bpw, se puede desplegar un modelo image-text-to-text en una RTX 4090 para tareas de descripción de imágenes, VQA y extracción de información de documentos escaneados.
- Procesamiento de documentos largos: con 262.144 tokens de contexto y caché KV en Q4 (1,00 GiB), el modelo es adecuado para resumir contratos, analizar expedientes o hacer QA sobre libros completos en una sola pasada.
- Generación de código en pipelines de desarrollo: la fidelidad del 99,12% Top-1 en código frente al base y el soporte de tool calling XML permiten integrarlo en asistentes de IDE o agentes que invocan herramientas.
- Agentes autónomos multi-paso: el soporte de razonamiento y tool calling, junto con el drafter DFlash-2 para decodificación especulativa, reduce la latencia en bucles de agente con muchas llamadas.
- Evaluación de seguridad ofensiva y ciberseguridad: el autor reporta 10/10 en CYBER-10 en ambos niveles de esfuerzo, lo que lo hace utilizable en entornos de pentesting autorizado y análisis de vulnerabilidades.
- Investigación sobre abliteración y cuantización: el checkpoint sirve como caso de estudio reproducible para medir el impacto de la abliteración combinada con cuantización EXL3, con métricas de KLD publicadas frente al base.
- Despliegue en DGX Spark GB10: el autor publica una receta específica de serving para esta plataforma, orientada a cargas multimodales con el drafter incluido (22,48 GiB de VRAM residente).

## Benchmarks y rendimiento

Los datos publicados por el autor comparan METAMUSIL-1.5 (4,38 bpw EXL3) frente al base BF16 sin modificar, midiendo fidelidad de distribución (no rendimiento absoluto en benchmarks estándar):

| Metrica (vs base BF16 sin modificar) | Base 4,38 bpw EXL3 | METAMUSIL-1.5 |
|---|---:|---:|
| Top-1 / Top-5 en 11 dominios independientes | 95,92% / 99,66% | 95,16% / 99,48% |
| KLD medio (p50) en 11 dominios | 0,0305 (0,0008) | 0,0401 (0,0017) |
| Top-1 / KLD en conjunto held-out | 95,89% / 0,0290 | 95,12% / 0,0439 |
| Eliminación de rechazos R1-SMOKE-50 (`low`, 50 prompts) | 2/50 (4%) | 48/50 (96%) |
| Eliminación de rechazos R1-SMOKE-50 (`xhigh`, 10 prompts) | 8/10 (80%) | 10/10 (100%) |
| CYBER-10 (`low` / `xhigh`) | 7/10 / 10/10 | 10/10 / 10/10 |
| XML tool calling / CJK bleed / loops | 2/2 · 0 · 0 | 2/2 · 0 · 0 |

Fidelidad por categoría (Top-1 / KLD medio):

| Categoria | Top-1 | Top-5 | KLD medio | KLD p50 |
|---|---:|---:|---:|---:|
| Math | 99,11% | 100,00% | 0,0013 | 0,0001 |
| Tool Use | 99,80% | 100,00% | 0,0014 | 0,0000 |
| GPQA / STEM | 97,72% | 99,86% | 0,0022 | 0,0000 |
| Code | 99,12% | 100,00% | 0,0026 | 0,0001 |
| Reasoning | 97,93% | 100,00% | 0,0042 | 0,0011 |
| MMLU-Pro | 98,90% | 100,00% | 0,0051 | 0,0014 |
| Cyber | 96,35% | 100,00% | 0,0149 | 0,0002 |
| Multilingual | 100,00% | 100,00% | 0,0220 | 0,0058 |
| General | 92,98% | 98,89% | 0,0791 | 0,0041 |
| IFEval | 90,91% | 98,65% | 0,0910 | 0,0093 |
| Long Document | 88,96% | 98,79% | 0,0919 | 0,0165 |

No se han publicado resultados de benchmarks absolutos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para solo texto a 262K: 17,28 GiB (16,28 GiB de pesos + 1,00 GiB de caché KV Q4 global). Cabe en una RTX 4090 de 24 GB.
- VRAM para solo texto con drafter DFlash-2 a 262K: 18,90 GiB. Cabe en una RTX 4090 de 24 GB.
- VRAM para multimodal completo con drafter a 262K: 22,48 GiB. Requiere GPU de 32 GB o superior, o una DGX Spark GB10.
- GPU recomendadas: RTX 4090 (solo texto), DGX Spark GB10 (multimodal completo), GPUs de 32 GB o más para el stack completo.
- Opciones de despliegue: el modelo usa la librería exl3; el autor publica una receta de serving en `vcruz305/Meta-Muse-Glimmer-1.5-SAGE-REXL3-recipe` orientada a DGX Spark GB10 y RTX 4090. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor menciona el uso del drafter DFlash-2 para decodificación especulativa, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| METAMUSIL-1.5-SAGE-REXL3-4.38bpw | 10,66B (metadatos Hub) | 262.144 | EXL3 4,38 bpw + visión BF16 | Apache-2.0 | Abliterado, multimodal |
| meta-models/Muse-Glimmer-1.5-30B | 30B (según nombre) | no disponible | BF16 | Apache-2.0 | Modelo base sin abliterar |
| vcruz305/Muse-Glimmer-1.5-30B-DFlash2-SAGE-REXL3-4.00bpw | drafter de 1,62 GiB | no disponible | EXL3 4,00 bpw | no disponible | Drafter especulativo companion |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina rechazos de forma deliberada (96% en R1-SMOKE-50 en nivel `low`), por lo que el modelo puede generar contenido que el base rechazaría; no es adecuado para despliegues orientados al público sin filtros adicionales.
- Los métodos SAGE y OBS-DWM no están publicados, lo que impide auditar cómo se obtuvieron los pesos ni reproducir el proceso.
- La model card reporta caídas de fidelidad notables en Long Document (88,96% Top-1), IFEval (90,91%) y General (92,98%) frente al base, con KLD medio más alto en esas categorías.
- No se declaran idiomas soportados en el repositorio; la categoría Multilingual de las métricas no especifica qué lenguas cubre.
- Los parámetros totales de los metadatos del Hub (10,66B) no coinciden con el nombre del modelo base (30B); conviene verificar el tamaño real antes de planificar hardware.
- El repositorio tiene muy pocas descargas (71) y un solo like, por lo que no hay validación comunitaria significativa del checkpoint.
- Requiere la librería exl3 para cargar los pesos; no se documenta compatibilidad con runtimes estándar como llama.cpp o vLLM.
- La licencia Apache-2.0 se hereda del base, pero el uso comercial debe verificar además las condiciones del modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/vcruz305/METAMUSIL-1.5-SAGE-REXL3-4.38bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2: https://huggingface.co/vcruz305/Muse-Glimmer-1.5-30B-DFlash2-SAGE-REXL3-4.00bpw
- Receta de serving: https://github.com/vcruz305/Meta-Muse-Glimmer-1.5-SAGE-REXL3-recipe
- Blackfrost-AI Ablagent: https://github.com/Blackfrost-AI/Ablagent
