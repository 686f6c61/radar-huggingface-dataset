# tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1

## Resumen

Moon-beam 2 · 8B-A1B · GGUF (Preview Checkpoint 1) es una compilación en formato GGUF del checkpoint de investigación de la primera etapa del modelo Moon-beam 2, desarrollado por el usuario tablinum. Se trata de un modelo de mezcla de expertos (MoE) de aproximadamente 7.900 millones de parámetros totales con unos 1.000 millones activos por token, construido sobre inclusionAI/Ling-3.0-tiny y que continúa la estirpe Moon-Beam-8B-A1B. Su rasgo distintivo es una arquitectura «looped»: las capas centrales de la red (12 a 19) se ejecutan dos veces por token, lo que añade cómputo secuencial sin incrementar el número de pesos.

Este checkpoint concreto corresponde a la etapa 1 del entrenamiento completo de los 8B parámetros con el bucle activo: 2.278 pasos y aproximadamente 300 millones de tokens con una longitud de contexto de 131K, publicado antes de la etapa de contexto largo. La versión final apunta a 3M de tokens de contexto mediante YaRN ×24 y atención híbrida (MLA más Kimi Delta Attention), aunque esa etapa se distribuye en otros repositorios.

Es relevante ahora porque el autor publica de forma abierta pesos, código del bucle, telemetría de enrutamiento y resultados negativos, con el objetivo declarado de fomentar el descubrimiento frontier en abierto. Los ficheros GGUF de este repositorio ejecutan el modo de una sola pasada (bucle desactivado) en llama.cpp estándar; el modo de dos pasadas requiere un runtime nativo específico que acompaña a la Preview.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (capas 12-19 ejecutadas dos veces); atención híbrida MLA + Kimi Delta Attention (KDA) |
| Parámetros totales | 7.893.392.800 (~7,9B) |
| Parámetros activos | ~1B (A1B) |
| Longitud de contexto | 131K en este checkpoint (objetivo de 3M en la release final con YaRN ×24) |
| Tipos de cuantización | BF16, Q8_0, Q6_K, Q4_K_M, IQ4_XS; etiqueta mxfp4 |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de 39,9 GB) |

## Arquitectura y entrenamiento

El modelo es un MoE con bucle: de las 24 capas, solo 6 son atención MLA con caché creciente y las otras 18 son Kimi Delta Attention con estado de tamaño fijo, lo que permite mantener contextos muy largos con un consumo de memoria contenido (el autor estima unos 8 GB de caché KV en q4 más ~5 GB de pesos Q4 para 3M de tokens en una GPU de 16 GB). Las capas 12 a 19 se ejecutan dos veces por token, de modo que cada token recibe más cómputo secuencial sin añadir parámetros. El checkpoint se entrenó con todos los 8B parámetros y el bucle activo durante 2.278 pasos (~300M tokens) a 131K de contexto, antes de la etapa de contexto largo.

El informe de entrenamiento de diciembre de 2026 documenta hallazgos relevantes: tras entrenar también la ruta de una sola pasada, la diferencia de NLL entre bucle activado y desactivado se redujo de 0,02-0,036 a 0,001-0,005 nats; se reconstruyeron los conjuntos de desarrollo tras detectar solapamiento con datos de entrenamiento (páginas repetidas en FineMath, prompts de SFT repetidos); y las ablaciones forward-only muestran que el adaptador de reentrada es crítico (su eliminación empeora el NLL entre +0,020 y +0,059, peor que no aplicar bucle), mientras que la incrustación de la segunda pasada y la reinyección de entrada tienen efecto prácticamente nulo. No se detallan en la información disponible cifras de composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés, con soporte multi-turno.
- Razonamiento y trazas de razonamiento (el conjunto OpenR1 figura entre los dominios evaluados).
- Matemáticas (evaluado sobre FineMath).
- Generación de código (evaluado sobre MBPP).
- Contexto largo de 131K en este checkpoint, con arquitectura preparada para escalar a 3M en la release final.
- Enrutamiento MoE con telemetría publicada por el autor.
- Modo de bucle activado/desactivado (el modo de dos pasadas requiere runtime específico).
- Capacidades multilingües limitadas: solo inglés declarado, aunque se evalúa en de/fr/es/zh como conjunto externo.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Investigación sobre arquitecturas con bucle: el modelo permite estudiar el efecto de ejecutar capas dos veces por token, con telemetría de enrutamiento y ablaciones publicadas que facilitan reproducir experimentos.
- Procesamiento de documentos largos en inglés: los 131K tokens de contexto permiten resumir o extraer información de informes, papers y libros sin truncar, con la ventaja de la atención KDA de estado fijo para contener la memoria.
- Generación de código asistida: útil en tareas de autocompletado y generación de funciones evaluables con MBPP, integrable en flujos de desarrollo mediante llama.cpp.
- Análisis de trazas de razonamiento: el modelo se entrenó y evaluó sobre OpenR1, por lo que sirve para estudiar la calidad de cadenas de razonamiento en entornos de investigación.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar el modelo en GPU de gama alta para consumidor, adecuado para prototipos y demos locales.
- Evaluación comparativa de cuantizaciones: al ofrecer BF16, Q8_0, Q6_K, Q4_K_M e IQ4_XS del mismo checkpoint, es un banco de pruebas para medir la degradación por cuantización en modelos MoE.
- Estudio de olvido catastrófico: los conjuntos de desarrollo incluyen datos no vistos por el modelo (código, multilingüe, chat humano) para analizar la retención de capacidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de NLL en conjuntos de desarrollo limpios frente a Moon-Beam 1:

| Conjunto de desarrollo (filas limpias) | Moon-Beam 1 | Preview, bucle on | Preview, bucle off | Perplejidad vs Moon-Beam 1 (bucle on) |
|---|---:|---:|---:|---:|
| Chat (smoltalk test) | 0,833 | **0,698** | 0,701 | **−12,6%** |
| Web general (FineWeb-Edu) | 2,422 | **2,293** | 2,298 | **−12,1%** |
| Matemáticas (FineMath) | 1,463 | **1,337** | 1,340 | **−11,9%** |
| Trazas de razonamiento (OpenR1) | 0,451 | **0,345** | 0,347 | **−10,0%** |
| Código (MBPP, no visto) | 1,504 | 1,265 | **1,254** | **−21,2%** |
| Multilingüe de/fr/es/zh (no visto) | 2,987 | 2,890 | **2,888** | **−9,2%** |
| Chat humano (no_robots, no visto) | 1,971 | **1,899** | 1,900 | **−6,9%** |

Ablaciones forward-only en el paso 1.611 (cambio en NLL con bucle on; chat / web / razonamiento):

| Componente eliminado | Δ NLL |
|---|---|
| Adaptador de reentrada | +0,051 / +0,059 / +0,020 |
| Incrustación de la segunda pasada | ~0 |
| Reinyección de entrada | ~0 |
| Routers separados de la segunda pasada | ~0 |

## Requisitos de hardware

- VRAM estimada: BF16 requiere ~16 GB solo para pesos; Q8_0 ~8-9 GB; Q4_K_M e IQ4_XS ~4-5 GB.
- GPU recomendadas: A100 o H100 para BF16 y evaluación; RTX 4090 (24 GB) para Q8_0; RTX 4080/4070 Ti o superiores para Q4_K_M.
- Cabe en GPU de consumo: sí, en cuantizaciones Q4_K_M e IQ4_XS en tarjetas de 8-12 GB; Q8_0 en 16 GB o más.
- Despliegue: llama.cpp y Ollama para los GGUF; el modo de dos pasadas requiere el runtime nativo de llama.cpp que acompaña a la Preview. vLLM y TGI no están documentados para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moon-beam 2 Preview Checkpoint 1 | ~7,9B | ~1B | 131K | MIT | GGUF en HF |
| Moon-Beam-8B-A1B | ~8B | ~1B | no disponible | no disponible | HF |
| inclusionAI/Ling-3.0-tiny | no disponible | no disponible | no disponible | no disponible | HF (base) |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un checkpoint de investigación (Preview Checkpoint 1), no un modelo final; el autor advierte que los resultados de evaluación están en curso.
- Los ficheros GGUF ejecutan solo el modo de una sola pasada; el bucle de dos pasadas no está incluido y requiere un runtime nativo específico.
- El bucle aporta una ganancia pequeña en modelado de lenguaje (0,001-0,005 nats) cuando se mide de forma justa; no debe esperarse una mejora drástica por esta vía.
- Solo inglés declarado; el rendimiento multilingüe es limitado y se evalúa como conjunto externo.
- Riesgo de alucinación no cuantificado en la información disponible; al ser un checkpoint de investigación, la fiabilidad en producción no está validada.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia MIT, que permite uso comercial, pero al tratarse de un checkpoint de investigación conviene validar el comportamiento antes de desplegarlo.
- El contexto de 3M corresponde a la release final con YaRN ×24, no a este checkpoint de 131K.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1
- Modelo base de investigación: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research
- Release final (pesos completos y código del bucle): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B
- Release final en GGUF (contexto 3M): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Modelo predecesor: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Modelo base original: https://huggingface.co/inclusionAI/Ling-3.0-tiny
