# PatriotOSS/Patriot-Nemotron-Cascade-3-30B-A3B-GGUF

## Resumen

Patriot-Nemotron-Cascade-3-30B-A3B-GGUF es una familia de cuantizaciones GGUF del modelo nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicada por PatriotOSS. El modelo base es un transformer híbrido de 52 capas que combina 23 capas Mamba-2, 23 capas MoE (128 expertos enrutados, top-6, activación relu2) y solo 6 capas de atención, con 31.577.940.288 parámetros totales y aproximadamente 3.000 millones activos por token (de ahí el sufijo A3B). Está orientado a generación de código agéntica, uso de herramientas y razonamiento.

La relevancia de esta publicación no está en el modelo base, sino en el trabajo de cuantización: las dimensiones internas de Cascade-3 (hidden_size 2688, moe_intermediate_size 1856, moe_shared_expert_intermediate_size 3712) no son divisibles por 256, por lo que los presets estándar de llama-quantize (Q4_K_M, IQ3_S, IQ3_XXS, Q2_K) provocan 134 avisos de fallback sobre 401 tensores e invierten la asignación de precisión en la columna vertebral híbrida. PatriotOSS resuelve esto con formatos de bloque nativo de 32 elementos (cero fallbacks) y protección Q8_0 en las capas recurrentes y de atención siempre activas.

La familia incluye cuatro niveles (IQ4_NL, MXFP4_MOE, Q5_0 y Q8_0) con plantilla de chat oficial byte a byte y verificación estructural mediante Patriot Shield. El objetivo declarado es ejecutar un modelo de 31,6 B en GPU de consumo de 8 GB de VRAM con llama.cpp sin modificar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + MoE + atención (52 capas: 23 Mamba-2, 23 MoE, 6 de atención) |
| Parámetros totales | 31.577.940.288 (31,6 B) |
| Parámetros activos | ~3 B (MoE con 128 expertos enrutados, top-6, relu2) |
| Longitud de contexto | 1M configurada en el modelo base; hasta 256K de contexto FP16 asignado en 8 GB RTX 4060 según el autor |
| Tipos de cuantización | IQ4_NL, MXFP4_MOE, Q5_0, Q8_0 (expertos); columna vertebral en Q8_0; tensores SSM y routers en F32 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |

Tamaños de los cuatro ficheros publicados:

| Fichero | Cuantización (expertos / backbone) | Tamaño | Code KLD vs Q8_0 | Code Top-1 Agree |
|---|---|---|---|---|
| Patriot-Nemotron-Cascade-3-30B-A3B-IQ4_NL.gguf | Imatrix IQ4_NL / Q8_0 | 17,60 GiB | 0,0212 | 95,10% |
| Patriot-Nemotron-Cascade-3-30B-A3B-MXFP4_MOE.gguf | MXFP4 nativo / Q8_0 | 16,75 GiB | 0,0423 | 93,66% |
| Patriot-Nemotron-Cascade-3-30B-A3B-Q5_0.gguf | Imatrix Q5_0 (Q5_1 en blk.1,3 down) / Q8_0 | 21,09 GiB | 0,0110 | 96,18% |
| Patriot-Nemotron-Cascade-3-30B-A3B-Q8_0.gguf | Q8_0 / Q8_0 | 31,28 GiB | 0,0000 (referencia) | 100,0% |

## Arquitectura y entrenamiento

El modelo base es una arquitectura híbrida de 52 capas que alterna bloques Mamba-2 (modelo de espacio de estados) con bloques MoE y un número reducido de capas de atención (6). Las dimensiones clave son hidden_size 2688, moe_intermediate_size 1856 y moe_shared_expert_intermediate_size 3712, con 128 expertos enrutados y top-6 activos por token. Esta combinación busca mantener la eficiencia de inferencia de Mamba-2 en secuencias largas y la capacidad de representación de los expertos, con un coste de atención reducido.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones de decodificación especulativa ni mecanismos de atención lineal adicionales.

El trabajo técnico destacable de esta publicación es la cuantización arquitectura-consciente: los formatos de bloque de 32 elementos evitan los fallbacks de los K-quants e I-quants de 256 elementos. La importancia de los expertos se calcula con una matriz imatrix de 4 dominios sobre 204.800 tokens con `-c 2048 --parse-special`, cubriendo 128/128 expertos activos en las 23 capas MoE. Las capas siempre activas (ssm_in, ssm_out, attn_q/k/v/output, ffn_up_shexp, ffn_down_shexp, output y token_embd) se mantienen en Q8_0, ocupando 1.900,2 MiB (1,856 GiB) de huella estática en GPU. Los tensores ssm_conv1d, ssm_a, ssm_d, ssm_dt, ssm_norm, attn_norm, ffn_gate_inp y exp_probs_b.bias permanecen en F32. Según el autor, proteger el backbone en Q8_0 reduce la divergencia KL en código 4,36 veces (0,0212 frente a 0,0924) respecto a una ablación IQ3_S construida con la misma imatrix, a cambio de +0,90 GiB.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso.
- Programación agéntica: el modelo está etiquetado como agentic-coding y orientado a tareas de código con múltiples pasos.
- Uso de herramientas y function calling (etiqueta tool-use).
- Modo de razonamiento con etiquetas think, según la nomenclatura del modelo base.
- Capacidades multilingües: no disponible (no se documentan idiomas soportados).
- Contexto largo: hasta 1M configurado en el modelo base y hasta 256K de contexto FP16 asignado en 8 GB de VRAM según las mediciones del autor.
- No se documentan capacidades de visión ni de audio.

## Casos de uso

- Asistente de programación en local: con 3 B de parámetros activos y 17,60 GiB en IQ4_NL, el modelo puede ejecutarse en una RTX 4060 de 8 GB con 32 GB de RAM del sistema, permitiendo autocompletado y refactorización de código sin depender de la nube.
- Agente de código multi-paso: las etiquetas agentic-coding y tool-use indican que el modelo está diseñado para encadenar llamadas a herramientas (lectura de ficheros, ejecución de tests, parches) en pipelines de CI/CD, con contexto de hasta 256K para mantener el estado del repositorio.
- Atención al cliente automatizada: la ventana de contexto de 1M configurada permite gestionar conversaciones multi-turno con historial extenso y documentación de producto adjunta, aunque el despliegue real estará limitado por la VRAM disponible.
- Inferencia en estaciones de trabajo con GPU de consumo: los niveles IQ4_NL y MXFP4_MOE están medidos en 8 GB de VRAM con 32 GB de RAM, lo que permite desplegar un modelo de 31,6 B en equipos de desarrollo sin GPU de datacenter.
- Servicio multiusuario en una sola GPU: con 4 flujos concurrentes el autor mide 54,8 tok/s agregados, adecuado para un pequeño equipo interno con llama.cpp y peticiones en cola.
- Razonamiento con modo think en tareas de análisis: el modelo puede usarse para depuración de código o análisis de trazas donde se requiera un razonamiento explícito antes de la respuesta final.
- Evaluación comparativa de cuantizaciones: los cuatro niveles publicados (con sus métricas de KLD y Top-1 Agree frente a Q8_0) sirven como referencia para elegir el compromiso entre tamaño y fidelidad en despliegues con VRAM limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son mediciones de velocidad y fidelidad de cuantización del autor:

| Métrica | Valor |
|---|---|
| Prefill 32,8K | 1.040–1.344 tok/s |
| Decodificación en un flujo | 33–40,7 tok/s |
| Decodificación agregada (4 flujos) | 54,8 tok/s |
| RTX 4060 8 GB, IQ4_NL | 1.285 pp tok/s, 39 tg tok/s |
| Code KLD vs Q8_0 (IQ4_NL) | 0,0212 |
| Code KLD vs Q8_0 (MXFP4_MOE) | 0,0423 |
| Code KLD vs Q8_0 (Q5_0) | 0,0110 |
| Code Top-1 Agree (IQ4_NL / MXFP4_MOE / Q5_0) | 95,10% / 93,66% / 96,18% |

## Requisitos de hardware

- VRAM estimada: 17,60 GiB (IQ4_NL), 16,75 GiB (MXFP4_MOE), 21,09 GiB (Q5_0) y 31,28 GiB (Q8_0) para los pesos, más overhead de contexto y caché KV.
- Mediciones del autor en 8 GB de VRAM: los cuatro niveles pasan la prueba funcional en una RTX 4060 de 8 GB con 32 GB de RAM del sistema; el Q8_0 solo se verifica de forma funcional paginando contra SSD.
- GPU recomendadas según el autor: 24 GB de GPU para IQ4_NL y MXFP4_MOE en VRAM completa; 16 GB de GPU para MXFP4_MOE con 7 capas MoE en CPU; 24 GB en Linux/headless para Q5_0 (ajustado en Windows de escritorio); 48 GB o más para Q8_0.
- Cabe en GPU de consumo: sí, en RTX 4060 de 8 GB con descarga parcial a RAM del sistema, según las mediciones publicadas.
- Opciones de despliegue: llama.cpp (versión ≥ b13468 sin modificar), con soporte de endpoints compatible.
- Latencia y throughput: 33–40,7 tok/s en un flujo y 54,8 tok/s agregados con 4 flujos concurrentes en el entorno medido; prefill de 1.040–1.344 tok/s a 32,8K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Patriot-Nemotron-Cascade-3-30B-A3B (esta ficha) | 31,6 B totales, ~3 B activos | 1M configurado | OpenMDW-1.1 | GGUF en Hugging Face |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (base) | 31,6 B totales, ~3 B activos | 1M configurado | no disponible | Pesos del modelo base en Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa con otras alternativas de tamaño o tarea similares.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo base ni del proceso de cuantización.
- Riesgo de alucinación: no evaluado en la información disponible; los modelos de razonamiento con modo think pueden producir cadenas de razonamiento plausibles pero incorrectas.
- Idiomas soportados: no disponible; no se puede garantizar el rendimiento en castellano ni en otros idiomas distintos del inglés.
- Licencia OpenMDW-1.1: es una licencia de pesos abiertos con condiciones específicas; es necesario revisar sus términos antes de un uso comercial en producción, ya que el Hub la etiqueta como "other".
- Los niveles IQ4_NL y MXFP4_MOE introducen pérdida de fidelidad medible (KLD de 0,0212 y 0,0423 frente a Q8_0); para tareas sensibles a la precisión conviene usar Q5_0 o Q8_0.
- El rendimiento medido en 8 GB de VRAM depende de paginación entre GPU y RAM del sistema; el throughput real puede degradarse con contextos muy largos o con carga concurrente.
- El contexto de 1M está configurado en el modelo base, pero el contexto FP16 asignado en 8 GB se limita a 256K según el autor; no se documenta el comportamiento de la calidad en contextos extremos.
- La cuantización requiere llama.cpp ≥ b13468; versiones anteriores pueden no soportar los formatos nativos de bloque 32 o la arquitectura híbrida Mamba-2.
- No se han publicado resultados de benchmarks estándar, por lo que la calidad en tareas concretas debe validarse con evaluaciones propias antes de desplegar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/PatriotOSS/Patriot-Nemotron-Cascade-3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Patriot Shield: https://github.com/PatriotOSS/patriot-shield
- Matriz de importancia: https://huggingface.co/PatriotOSS/Patriot-Nemotron-Cascade-3-30B-A3B-GGUF/tree/main/imatrix
