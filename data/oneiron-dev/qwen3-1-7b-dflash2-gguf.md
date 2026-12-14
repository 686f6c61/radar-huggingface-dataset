# oneiron-dev/Qwen3-1.7B-DFlash2-GGUF

## Resumen

Qwen3-1.7B-DFlash2-GGUF es una compilación en formato GGUF del modelo borrador (draft model) especulativo `rasyosef/Qwen3-1.7B-DFlash2`, diseñado para acelerar la decodificación de `Qwen/Qwen3-1.7B` en `llama.cpp` mediante decodificación especulativa con el tipo de draft `dflash2`. Lo publica el usuario oneiron-dev bajo licencia Apache 2.0. No es un modelo de propósito general: es un componente auxiliar que propone bloques de tokens en paralelo para que el modelo objetivo (Qwen3-1.7B) los verifique en un solo paso, manteniendo la distribución de salida exacta del target.

La relevancia de esta release (v2, "VocaTrim") está en el recorte del vocabulario del cabezal de draft a 65.536 tokens mediante una tabla `d2t`, lo que reduce el tamaño del fichero y aumenta el throughput. Según la model card, en una RTX 4090 con `llama.cpp` upstream y decodificación greedy, la variante `q4mix-d2t64k-hQ4_0` alcanza 667,61 tok/s frente a 434,11 tok/s del target sin draft (1,538x), con un pico de VRAM de 2.648 MiB.

El modelo base subyacente es Qwen3-1.7B, un transformer denso de la familia Qwen3 con capacidades de razonamiento, código y multilingüismo. El borrador hereda esa arquitectura pero solo se usa para proponer tokens; la calidad final la determina siempre el modelo objetivo. El repo ocupa 1,4 GB e incluye tres ficheros GGUF con distintos equilibrios entre tamaño y velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (draft model especulativo derivado de Qwen3-1.7B, con cabezal de draft DFlash2 y tabla `d2t` de vocabulario reducido) |
| Parametros totales | 304.894.976 (metadatos del Hub); el modelo base Qwen3-1.7B tiene 1,7B |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (los ejemplos de ejecución usan `-c 4096`) |
| Tipos de cuantizacion | GGUF: `Q4_0-mix` con cabezal `Q4_0`, `Q4_0` puro con cabezal `Q4_0`, y `Q8_0` de vocabulario completo |
| Idiomas soportados | en (declarado); el modelo base Qwen3 soporta multilingüismo amplio |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (para `llama.cpp`) |

## Arquitectura y entrenamiento

El modelo es un draft model para decodificación especulativa: un transformer derivado de Qwen3-1.7B que propone ráfagas de tokens en paralelo ("parallel block drafting"), que el modelo objetivo verifica en un único paso. La innovación principal de esta v2 es el recorte del vocabulario del cabezal de draft a 65.536 tokens mediante una tabla `d2t` (draft-to-target), lo que reduce el tamaño del fichero y el coste por paso de draft. Los tokens raros fuera de la tabla caen en la verificación del target, de modo que la distribución de salida se mantiene exacta.

No se detallan en la información disponible los datos de entrenamiento del draft (número de tokens, composición del dataset, uso de RLHF/DPO). El modelo base Qwen3-1.7B sí incorpora modos de razonamiento, pero la model card de este repo no describe ese proceso para el draft. La integración requiere `llama.cpp` con soporte para `--spec-type draft-dflash2`, sin parches de motor ni cambios en el cliente.

## Capacidades

- Aceleración de decodificación especulativa de Qwen3-1.7B en `llama.cpp` (hasta 1,538x en greedy sobre MT-Bench held-out, 2,170x en matemáticas).
- Propuesta de bloques de tokens en paralelo con verificación exacta por parte del target.
- Compatibilidad con muestreo greedy y no greedy (`--spec-draft-sampling probabilistic`).
- Funciona junto a `Qwen3-1.7B-Q4_K_M.gguf` cargado con `-md`; no requiere cambios en el cliente.
- El modelo base Qwen3-1.7B aporta generación de texto, razonamiento, código y matemáticas, pero esas capacidades pertenecen al target, no al draft.
- Soporte de tool calling y agentes: heredado del target Qwen3, no del draft.
- Capacidades multilingües: el draft declara solo `en`; el target Qwen3 es multilingüe.

## Casos de uso

- Servicio de inferencia de un solo usuario en `llama.cpp`: cargar el draft con `-md` junto al target `Q4_K_M` para elevar el throughput de 434 a ~667 tok/s en una RTX 4090, útil en asistentes interactivos de baja latencia.
- Extracción estructurada de JSON: la card reporta 1,878x de aceleración en la categoría extraction, adecuado para pipelines que convierten texto libre en campos estructurados.
- Razonamiento matemático y STEM: 2,170x en math y 1,367x en stem, útil en herramientas de resolución de problemas con salidas largas y altamente predecibles.
- Generación de código en local: 1,627x en coding, apropiado para autocompletado o generación de parches en un IDE con GPU de consumo.
- Despliegue en estaciones de trabajo con una sola RTX 4090: el pico de VRAM medido (2.648 MiB) permite convivir con otras cargas en la misma GPU.
- Evaluación comparativa de técnicas de speculative decoding: los tres ficheros (Q8_0, Q4_0, Q4_0-mix) permiten medir el compromiso entre tamaño de fichero y velocidad en un mismo entorno.
- Prototipado de agentes multi-paso con contexto moderado (4.096 tokens en los ejemplos), donde la latencia por token es crítica.

## Benchmarks y rendimiento

Resultados de la model card en RTX 4090, `llama.cpp` upstream, 80 prompts MT-Bench held-out, greedy, `--spec-draft-n-max 7`, KV cache `q8_0`:

| Arm | tok/s ponderado | vs Plain | vs v1 Q8_0 | Long. aceptación | ms/paso | VRAM pico (MiB) |
|---|---:|---:|---:|---:|---:|---:|
| Plain target (dos runs fríos) | 434,11 | baseline | — | — | 2,30 | — |
| Full-vocab `Q8_0` (v1) | 644,44 | 1,485x | baseline | 3,21 | 4,98 | 2.552 |
| `Q4_0` + `d2t-64K` `Q4_0` head (v2 compacto) | 664,40 | 1,531x | 1,031x | 3,11 | 4,68 | 2.608 |
| `Q4_0-mix` + `d2t-64K` `Q4_0` head (v2) | 667,61 | 1,538x | 1,036x | 3,13 | 4,68 | 2.648 |

Desglose por categoría de la variante `Q4_0-mix` + `d2t-64K`:

| Categoría | vs Plain | Long. aceptación | ms/paso |
|---|---:|---:|---:|
| coding | 1,627x | 3,33 | 4,71 |
| extraction | 1,878x | 3,92 | 4,83 |
| humanities | 1,280x | 2,57 | 4,61 |
| math | 2,170x | 4,56 | 4,84 |
| reasoning | 1,638x | 3,34 | 4,69 |
| roleplay | 1,296x | 2,60 | 4,62 |
| stem | 1,367x | 2,75 | 4,63 |
| writing | 1,449x | 2,93 | 4,65 |

Muestreo no greedy (`T=1.0`, `top_p=0.95`, `top_k=20`, 16 prompts): plain 433,61 tok/s; draft greedy 651,39 tok/s (1,502x, longitud de aceptación 3,06); draft probabilístico 620,59 tok/s (1,431x, 2,90).

## Requisitos de hardware

- VRAM estimada: 2.552 MiB (v1 Q8_0), 2.608 MiB (Q4_0 compacto) y 2.648 MiB (Q4_0-mix) de pico medido en RTX 4090, incluyendo el target Q4_K_M.
- GPU recomendadas: RTX 4090 (medido); cualquier GPU con ≥3 GB libres debería acomodar el conjunto según los picos reportados, aunque no se han publicado mediciones en otras tarjetas.
- Cabe en GPU de consumo: sí, con los datos de la RTX 4090; no se aportan cifras para gamas inferiores.
- Opciones de despliegue: `llama.cpp` upstream con `--spec-type draft-dflash2` (requisito imprescindible); ejemplo con `llama-server` en la model card.
- Latencia y throughput: 667,61 tok/s greedy (1,538x) y 4,68 ms/paso en RTX 4090; 651,39 tok/s con muestreo no greedy.
- Tamaños de fichero: 297.113.888 bytes (`q4mix-d2t64k-hQ4_0`), 253.761.824 bytes (`Q4_0-d2t64k-hQ4_0`) y 330.143.968 bytes (`Q8_0`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oneiron-dev/Qwen3-1.7B-DFlash2-GGUF (v2) | 305M (draft) | no disponible | 667,61 tok/s (1,538x) en RTX 4090 | apache-2.0 | GGUF en HF |
| rasyosef/Qwen3-1.7B-DFlash2 | no disponible | no disponible | no disponible | no disponible | HF (origen del draft) |
| Full-vocab `Q8_0` v1 (mismo repo) | 305M (draft) | no disponible | 644,44 tok/s (1,485x) | apache-2.0 | GGUF en HF |
| Qwen/Qwen3-1.7B (target sin draft) | 1,7B | no disponible | 434,11 tok/s (baseline) | apache-2.0 | HF, GGUF vía unsloth |

## Limitaciones y advertencias

- El cabezal `d2t` de vocabulario reducido solo propone tokens dentro de su tabla de 65.536; los tokens raros caen en la verificación del target, lo que mantiene la distribución exacta pero puede reducir la tasa de aceptación.
- La sobrecarga del draft pesa más en prosa de alta entropía (1,280x en humanities, 1,296x en roleplay) que en matemáticas (2,170x) o extracción (1,878x).
- En batching concurrente, la decodificación batched plana es más rápida que la especulativa: no es adecuado para alta concurrencia.
- En empates cercanos (near-ties), la verificación multi-fila puede invertir argmax en matmuls cuantizados; la card reporta 0 divergencias por encima de 0,50 de margen de logit en 80 prompts, pero el riesgo existe en empates.
- El draft declara únicamente inglés; el comportamiento en otros idiomas depende del target.
- Requiere `llama.cpp` con `--spec-type draft-dflash2`; versiones sin ese soporte no pueden cargarlo.
- Es un componente auxiliar, no un modelo autónomo: no debe usarse como generador principal.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-1.7B y del draft original `rasyosef/Qwen3-1.7B-DFlash2`.
- No se han publicado datos de sesgos ni de alucinación específicos del draft; aplican los del target Qwen3-1.7B.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3-1.7B-DFlash2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Draft original: https://huggingface.co/rasyosef/Qwen3-1.7B-DFlash2
- GGUF del target (ejemplo de la card): https://huggingface.co/unsloth/Qwen3-1.7B-GGUF
- `llama.cpp` (requerido, con `--spec-type draft-dflash2`): no disponible en la información proporcionada
