# XueqiangXu/Qwen3-4B-Instruct-2507-OPSE-OPSD-200step

## Resumen

Qwen3-4B-Instruct-2507-OPSE-OPSD-200step es un punto de control experimental publicado por XueqiangXu (usuario individual, no un laboratorio) que aplica un ciclo de destilación auto-dirigida en política (OPSE, *on-policy self-distillation*, función de pérdida OPSD) sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Se trata de un experimento de ajuste fino orientado a razonamiento matemático: un sintetizador entrenado con 30 pasos de GRPO genera problemas y pistas, se seleccionan los 1.600 pares con menor divergencia temprana y el modelo se destila durante 200 pasos de optimizador en bf16 con tasa de aprendizaje 1e-6.

El resultado relevante no es una arquitectura nueva, sino la evidencia empírica de que la auto-destilación repetida mejora la precisión en competiciones matemáticas de forma marginal pero consistente en un modelo de 4.411 millones de parámetros de pesos totales. En la rama `main` (paso 200) la media de AMC23, AIME24, AIME25 y HMMT25 pasa de 56,17 % (modelo base) a 57,81 %, y otra rama con banco de problemas posterior (`newbank_step_200`) alcanza 59,56 %.

Su interés para desarrolladores e investigadores es doble: por un lado documenta un protocolo reproducible de auto-destilación con puntos de control intermedios y un *rerun* para mitigar la ausencia de guardados tempranos; por otro, sirve como material de estudio sobre la varianza experimental, ya que el autor advierte que la variación entre ejecuciones repetidas es desconocida y que el `step_50` de la nueva ejecución difiere del original (similitud coseno de las actualizaciones de pesos de 0,964).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, heredada del modelo base Qwen3-4B-Instruct-2507; sin cambios estructurales) |
| Parametros totales | 4.411.424.256 (metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible (los experimentos usan hasta 38.912 tokens por problema) |
| Tipos de cuantizacion | no disponible (el entrenamiento se realizó en bf16; no se publican cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3-4B-Instruct-2507, sin modificaciones estructurales: este repositorio solo contiene pesos derivados mediante ajuste fino. El entrenamiento aplica una ronda de OPSE con los ajustes por defecto del repositorio de referencia: un sintetizador entrenado durante 30 pasos de GRPO escribe los problemas y las pistas, se filtran los 1.600 pares con la divergencia temprana más baja y se distila el modelo durante 200 pasos de optimizador en bf16 con tasa de aprendizaje 1e-6.

La particularidad del repositorio es su gestión de ramas: `main` contiene el paso 200; las ramas `step_50` a `step_190` provienen de la ejecución de 200 pasos, que no guardó ningún punto de control antes del paso 50. Para recuperar los pasos tempranos se repitieron los primeros 50 pasos desde el modelo base con los mismos datos y ajustes, generando las ramas `rerun_step_10` a `rerun_step_50`. A partir de `rerun_step_50` se lanzan dos continuaciones de 150 pasos con el maestro congelado en `rerun_step_50`: `newbank_step_*` con un banco de 2.550 problemas del generador entrenado con la recompensa extraps (etapa 6) y `origbank_step_*` con el banco original (2.623 problemas, `syn_hN_i4`) como control.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Qwen3-4B-Instruct-2507.
- Razonamiento matemático de competición, evaluado en AMC23, AIME24, AIME25 y HMMT25.
- Resolución de problemas con cadenas de razonamiento extensas de hasta 38.912 tokens.
- Compatible con el pipeline `text-generation` y con `text-generation-inference` y endpoints compatibles del Hub.
- Soporte de tool calling, agentes y capacidades multimodales: no se documenta en la información proporcionada; debe verificarse contra el modelo base.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Investigación reproducible sobre auto-destilación: el repositorio ofrece 40 puntos de control (`rerun_step_10`–`rerun_step_50`, `step_50`–`step_190`, `newbank_step_60`–`200`, `origbank_step_60`–`200`) para trazar el efecto de cada paso de OPSD sobre la precisión en matemáticas, algo inusual en publicaciones de ajuste fino.
- Evaluación metodológica de varianza experimental: comparar `step_50` y `rerun_step_50` (similitud coseno 0,964) permite estudiar hasta qué punto la selección del banco de problemas y la aleatoriedad del *rerun* importan frente a las diferencias de precisión observadas.
- Fine-tuning como punto de partida para razonamiento matemático: la rama `newbank_step_200` mejora el modelo base en 2,43 puntos porcentuales de media (59,56 % frente a 56,17 %), por lo que sirve como inicialización para tareas de matemáticas con presupuesto de cómputo pequeño (200 pasos de optimizador).
- Servir un asistente matemático de bajo coste: con 4,4 mil millones de parámetros, el modelo cabe en una GPU de consumo con cuantización de 4 bits y puede desplegarse en vLLM o TGI como endpoint compatible con el Hub.
- Generación de datos sintéticos de matemáticas: las ramas intermedias y los bancos de problemas usados (2.550 y 2.623 problemas) documentan un proceso completo para construir conjuntos de entrenamiento verificables.
- Ablación de la función de pérdida OPSD: comparar `newbank` frente a `origbank` con el mismo maestro congelado y el mismo número de pasos permite aislar el efecto del banco de problemas (59,56 % frente a 58,77 % de media en el paso 200).

## Benchmarks y rendimiento

Precisión (%), 3 semillas × 16 respuestas por problema, temperatura 0,6, top-p 0,95, top-k 20, máximo 38.912 tokens. AMC23 tiene 83 problemas; el resto de conjuntos, 30 cada uno. "–" indica no evaluado.

| Paso | Rama | AMC23 | AIME24 | AIME25 | HMMT25 | Media |
|---|---|---|---|---|---|---|
| 0 | modelo base | 85,57 | 62,01 | 46,39 | 30,69 | 56,17 |
| 10 | `rerun_step_10` | 85,34 | 62,29 | 47,08 | 30,69 | 56,35 |
| 20 | `rerun_step_20` | 85,47 | 63,26 | 47,71 | 31,53 | 56,99 |
| 30 | `rerun_step_30` | 85,12 | 63,12 | 48,75 | 31,18 | 57,04 |
| 40 | `rerun_step_40` | 85,89 | 62,15 | 48,33 | 31,04 | 56,86 |
| 50 | `rerun_step_50` | 86,24 | 62,85 | 48,82 | 31,67 | 57,39 |
| 200 | `main` | 87,83 | 62,01 | 49,65 | 31,74 | 57,81 |
| 100 | `newbank_step_100` | 87,45 | 63,40 | 51,53 | 32,36 | 58,69 |
| 200 | `newbank_step_200` | 88,93 | 63,26 | 52,36 | 33,68 | 59,56 |
| 200 | `origbank_step_200` | 87,88 | 62,50 | 51,46 | 33,26 | 58,77 |

Notas del autor: las puntuaciones usan la corrección de calificación del 29-12-2026 (`math_verify` ejecutado en el hilo principal); hay una ejecución de entrenamiento por configuración y se desconoce la variación entre ejecuciones repetidas. Las ramas `step_50`–`step_190` no se evaluaron con este protocolo.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: no disponible de forma explícita; para 4,41 mil millones de parámetros se espera del orden de 9–10 GB solo de pesos, más la caché KV correspondiente a contextos de hasta 38.912 tokens.
- GPU recomendadas: no indicadas por el autor. Dado el tamaño, el modelo no requiere GPU de datacenter; una A100, H100 o L40S permite servirlo con contextos largos y lotes grandes.
- GPU de consumo: presumiblemente cabe en tarjetas de 16–24 GB en bf16 (por ejemplo RTX 4090) con contextos moderados, y en 8–12 GB con cuantización de 4–8 bits; no se publican cuantizaciones oficiales.
- Despliegue: `transformers` (librería declarada), `text-generation-inference` (etiqueta `text-generation-inference` y `endpoints_compatible`), y por compatibilidad con Qwen3, vLLM, llama.cpp y Ollama tras conversión a GGUF; estos últimos no están validados por el autor.
- Latencia y throughput: no disponibles.
- Almacenamiento: el tamaño del repositorio es de 411,1 GB porque incluye decenas de puntos de control; descargar una rama concreta reduce drásticamente el espacio necesario.
- Entrenamiento: el ajuste se hizo en bf16 con 200 pasos de optimizador y tasa 1e-6; el coste de reproducción no se cuantifica en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en matemáticas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (base) | 4,41 mil millones | no disponible | 56,17 % de media (AMC23 85,57; AIME24 62,01) | Apache 2.0 | Hugging Face, oficial |
| Qwen3-4B-Instruct-2507-OPSE-OPSD-200step (`main`) | 4,41 mil millones | no disponible | 57,81 % de media (AMC23 87,83; AIME24 62,01) | Apache 2.0 | Hugging Face, comunitario |
| Qwen3-4B-Instruct-2507-OPSE-OPSD-200step (`newbank_step_200`) | 4,41 mil millones | no disponible | 59,56 % de media (AMC23 88,93; AIME24 63,26) | Apache 2.0 | Hugging Face, comunitario |
| Qwen3-4B-Instruct-2507-hier-grpo-cloop | no disponible | no disponible | no disponible en la información proporcionada | Apache 2.0 (derivado) | Hugging Face, mismo autor |

El autor no incluye comparación frente a otros modelos de 4 mil millones de parámetros; la única referencia cuantitativa es el propio modelo base.

## Limitaciones y advertencias

- Es un experimento de investigación con 194 descargas y 0 likes; no hay validación independiente ni revisión por pares.
- Una sola ejecución por configuración: la variación entre ejecuciones repetidas es desconocida, por lo que mejoras de 1–2 puntos porcentuales en conjuntos de 30 problemas deben interpretarse con cautela.
- El banco de evaluación es pequeño (30 problemas en AIME24, AIME25 y HMMT25; 83 en AMC23), lo que implica alta incertidumbre estadística.
- Las ramas `step_50`–`step_190` no se evaluaron con el protocolo descrito; no hay datos de rendimiento para esos puntos de control.
- El `rerun_step_50` no es idéntico al `step_50` de la ejecución principal (similitud coseno 0,964), de modo que las trayectorias de las ramas no son directamente encadenables.
- Riesgo de sobreajuste a matemáticas de competición y posible degradación de capacidades generales o de conversación respecto del modelo base; no se reportan evaluaciones de lenguaje general ni de seguridad.
- Riesgo de alucinación en razonamiento: el autor usa contextos de hasta 38.912 tokens, y no se documenta el comportamiento con truncamiento.
- Idiomas soportados, sesgos y restricciones específicas no se detallan; la licencia Apache 2.0 permite uso comercial, pero deriva del modelo base, por lo que conviene revisar también las condiciones de Qwen3-4B-Instruct-2507.
- El repositorio ocupa 411,1 GB y contiene 40 ramas; conviene descargar solo la revisión necesaria para evitar consumos de disco excesivos.
- No se publican cuantizaciones oficiales, por lo que el despliegue en GPU de consumo exige convertir los pesos por cuenta propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XueqiangXu/Qwen3-4B-Instruct-2507-OPSE-OPSD-200step
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio OPSE: https://github.com/GasolSun36/OPSE
- Repositorio relacionado (hier-grpo-cloop): https://huggingface.co/XueqiangXu/Qwen3-4B-Instruct-2507-hier-grpo-cloop
- Repositorio relacionado (self-distillation-experiments): https://huggingface.co/XueqiangXu/Qwen3-4B-Instruct-2507-self-distillation-experiments
