# oneiron-dev/Qwen3.8-27B-DFlash2-RedHatAI-GGUF

## Resumen

Qwen3.8-27B-DFlash2-RedHatAI-GGUF es un modelo borrador (draft model) para decodificación especulativa, publicado por el usuario oneiron-dev en formato GGUF y pensado para su uso con llama.cpp. No es un modelo generativo autónomo: se carga junto al modelo objetivo Qwen3.8-27B (en su variante cuantizada UD-Q4_K_M) para acelerar la inferencia mediante la técnica DFlash2 de RedHatAI, que combina borradorado paralelo por bloques con una ventana deslizante de atención de 2048 tokens y 5 capas.

El modelo deriva de RedHatAI/Qwen3.8-27B-speculator.dflash2 y se distribuye bajo licencia Apache 2.0. Su interés práctico es inmediato: en una única RTX 4090, la versión v2 (cuerpo Q4_0-mix con cabeza d2t de 98304 tokens) alcanza 156,80 tok/s sobre MT-Bench, un 3,101x respecto a la decodificación plana del modelo objetivo, con un pico de VRAM de 19126 MiB. La verificación completa por parte del modelo objetivo garantiza que la distribución de salida se mantiene exacta.

La ficha describe un artefacto de infraestructura más que un modelo de propósito general: sus especificaciones reflejan el borrador (1976 millones de parámetros según metadatos del Hub, repositorio de 6,0 GB), mientras que las capacidades finales dependen del modelo objetivo Qwen3.8-27B al que acompaña.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador con atención de ventana deslizante de 2048 tokens y 5 capas (DFlash2) |
| Parametros totales | 1.976.834.560 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 2048 tokens (ventana deslizante del borrador) |
| Tipos de cuantizacion | Q4_0-mix (cuerpo) con cabeza d2t Q4_0; Q4_K_M de vocabulario completo |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador especulativo DFlash2 que emplea borradorado paralelo por bloques sobre una atención de ventana deslizante limitada a 2048 tokens y 5 capas. Se distribuye en dos variantes: un cuerpo Q4_0-mix (con proyecciones selector y convolución causal en Q8_0) emparejado con una cabeza d2t Q4_0 de 98304 tokens, y una variante Q4_K_M de vocabulario completo que comparte el lm_head del modelo objetivo. La cabeza reducida d2t solo propone tokens dentro de su tabla; el modelo objetivo verifica cada paso, de modo que los tokens raros fuera de la tabla recaen en la verificación del objetivo y la distribución de salida permanece exacta.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada. La innovación técnica central es el borradorado paralelo por bloques con ventana deslizante acotada, que permite múltiples propuestas por paso de decodificación con un coste de memoria contenido.

## Capacidades

- Aceleración de decodificación especulativa para Qwen3.8-27B en llama.cpp mediante `--spec-type draft-dflash2`.
- Borradorado paralelo por bloques con ventana deslizante de 2048 tokens y 5 capas.
- Soporte de muestreo no greedy mediante `--spec-draft-sampling probabilistic` o `greedy`.
- Compatibilidad con cabezas de vocabulario reducido (d2t de 98304 tokens) y de vocabulario completo (Q4_K_M).
- Verificación exacta de la distribución de salida por parte del modelo objetivo.
- Integración directa con llama-server sin parches de motor ni cambios en el cliente.
- No es un modelo generativo autónomo: no produce respuestas por sí mismo, sino propuestas que el objetivo verifica.

## Casos de uso

- Servicio de inferencia interactiva en una sola GPU: cargar el borrador junto a Qwen3.8-27B-UD-Q4_K_M con `-md` y `--spec-type draft-dflash2` para triplicar el throughput de un solo usuario (156,80 tok/s frente a 50,56 tok/s en RTX 4090).
- Asistentes de código en local: la categoría coding alcanza 3,506x sobre la decodificación plana, lo que hace viable un copiloto de programación en hardware de consumo.
- Extracción de datos estructurados: la categoría extraction lidera con 4,134x y una longitud de aceptación de 5,78, adecuada para pipelines de parsing de documentos.
- Razonamiento matemático y STEM: las categorías math (4,045x) y stem (3,077x) se benefician especialmente del borradorado paralelo, útil en entornos educativos o de análisis.
- Despliegue con VRAM ajustada: usar la variante Q4_K_M de vocabulario completo (18616 MiB de pico) cuando la memoria es el factor limitante frente a los 19126 MiB de la v2.
- Generación creativa y roleplay con muestreo no greedy: con `--spec-draft-sampling probabilistic` se obtienen 144,98 tok/s (2,864x) a T=1.0, top_p=0.95 y top_k=20.
- Evaluación comparativa de motores de inferencia: el repositorio documenta un protocolo A/B/B/A con bloques balanceados por categoría y dos ejecuciones en frío, reutilizable para medir otras optimizaciones.

## Benchmarks y rendimiento

Mediciones en RTX 4090 con llama.cpp upstream, run NE-327-qwen38-27b-redhatai-vocatrim-d2t-r2, sobre 80 prompts MT-Bench celebrados, decodificación greedy, un solo usuario, `--spec-draft-n-max 7` y caché KV q8_0.

| Arm | Weighted tok/s | vs Plain (bootstrap CI) | vs v1 Q4_K_M | Live acc. len | ms / step | Peak VRAM (MiB) |
|---|---:|---:|---:|---:|---:|---:|
| Plain target (dos ejecuciones en frío) | 50,56 | baseline | — | — | 19,78 | — |
| Full-vocab Q4_K_M (v1) | 152,39 | 3,014x [2,866, 3,177] | baseline | 4,32 | 28,37 | 18616 |
| Q4_0-mix + d2t-64K Q4_0 head | 153,12 | 3,028x [2,876, 3,198] | 1,005x | 4,19 | 27,35 | 18972 |
| Q4_0-mix + d2t-98K Q4_0 head (v2) | 156,80 | 3,101x [2,950, 3,269] | 1,029x | 4,30 | 27,40 | 19126 |

Desglose por categoría de la variante v2:

| Categoría | vs Plain | Live acc. len | ms / step |
|---|---:|---:|---:|
| coding | 3,506x | 4,87 | 27,45 |
| extraction | 4,134x | 5,78 | 27,67 |
| humanities | 2,490x | 3,44 | 27,29 |
| math | 4,045x | 5,63 | 27,51 |
| reasoning | 3,323x | 4,61 | 27,44 |
| roleplay | 2,533x | 3,50 | 27,30 |
| stem | 3,077x | 4,26 | 27,37 |
| writing | 2,609x | 3,61 | 27,33 |

Muestreo no greedy (T=1.0, top_p=0.95, top_k=20, 16 prompts): objetivo plano 50,62 tok/s; borrador probabilístico 144,98 tok/s (2,864x, longitud de aceptación 3,97); borrador greedy 141,01 tok/s (2,786x, longitud de aceptación 3,85). El repositorio reporta cero divergencias por encima de 0,50 de margen de logit en los 80 prompts retenidos.

## Requisitos de hardware

- VRAM estimada: 18616 MiB de pico con la variante Q4_K_M de vocabulario completo y 19126 MiB con la v2 (cabeza d2t de 98304 tokens), ambas incluyendo el modelo objetivo Qwen3.8-27B-UD-Q4_K_M.
- GPU recomendadas: RTX 4090 (mediciones oficiales); el requisito de VRAM deja fuera a la mayoría de GPU de consumo con menos de 24 GB.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y en tarjetas con al menos 20 GB de VRAM libre; no cabe en GPU de 16 GB o menos.
- Opciones de despliegue: llama.cpp upstream con soporte de `--spec-type draft-dflash2` (llama-server o llama-cli); requiere `-ngl 99 -ngld 99 -c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja`.
- Latencia y throughput: 156,80 tok/s (v2) y 152,39 tok/s (Q4_K_M) en un solo usuario; 27,40 ms por paso en la v2.
- Bajo batching paralelo intenso, la decodificación por lotes plana supera a la especulativa, según las limitaciones documentadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Throughput (RTX 4090) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen3.8-27B-DFlash2-RedHatAI-GGUF v2 (este) | 1.976.834.560 (borrador) | 2048 (ventana del borrador) | 156,80 tok/s | apache-2.0 | Hugging Face (GGUF) |
| Qwen3.8-27B-DFlash2-RedHatAI-GGUF Q4_K_M (v1) | 1.172.501.312 bytes de archivo | 2048 (ventana del borrador) | 152,39 tok/s | apache-2.0 | Hugging Face (GGUF) |
| Qwen3.8-27B plano (UD-Q4_K_M) | no disponible | no disponible | 50,56 tok/s | no disponible | Hugging Face (GGUF) |

No se dispone de datos de otros borradores especulativos comparables en la información proporcionada.

## Limitaciones y advertencias

- Cabeza d2t de vocabulario reducido: la variante v2 solo propone tokens dentro de su tabla de 98304 tokens; los tokens raros fuera de ella recaen en la verificación del objetivo, lo que puede reducir la tasa de aceptación en dominios con vocabulario atípico.
- Compromiso de memoria: la cabeza Q4_0 embebida añade unos 510 MiB de VRAM sobre la variante Q4_K_M (19126 MiB frente a 18616 MiB); conviene elegir el archivo de vocabulario completo si la VRAM es limitada.
- Alta concurrencia: bajo batching paralelo intenso, la decodificación plana por lotes es más rápida que la especulativa.
- Empates en greedy: la verificación multi-fila puede alterar argmax casi empatados en modelos cuantizados, según las limitaciones documentadas.
- Dependencia de motor: requiere una versión de llama.cpp con `--spec-type draft-dflash2`; no funciona en motores sin ese soporte.
- Idioma: la model card declara únicamente inglés; el comportamiento multilingüe depende del modelo objetivo, no del borrador.
- No es un modelo generativo autónomo: no debe evaluarse como modelo de chat o razonamiento por separado.
- Riesgo de alucinación y sesgos: no documentados en la información disponible para el borrador; heredados del modelo objetivo Qwen3.8-27B.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.8-27B-DFlash2-RedHatAI-GGUF
- Modelo base objetivo: https://huggingface.co/Qwen/Qwen3.8-27B
- Borrador original: https://huggingface.co/RedHatAI/Qwen3.8-27B-speculator.dflash2
- GGUF del objetivo: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
