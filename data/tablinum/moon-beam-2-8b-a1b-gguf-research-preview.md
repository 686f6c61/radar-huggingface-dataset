# tablinum/Moon-Beam-2-8B-A1B-GGUF-Research-Preview

## Resumen

Moon-Beam 2 8B-A1B (Research Preview) es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) "con bucles" desarrollado por tablinum. Su característica principal es que las capas centrales de la red (12-19) se ejecutan dos veces por token, lo que proporciona más cómputo secuencial sin aumentar el número de pesos. Es la continuación de Moon-Beam-8B-A1B, construido sobre `inclusionAI/Ling-3.0-tiny`, con 7.893.392.800 parámetros totales y aproximadamente 1B activos por token.

Esta ficha corresponde a los builds GGUF del Research Preview, que incluyen cuantizaciones estándar Q8_0–IQ3_XXS, MXFP4_MOE y las cuantizaciones Lite-Beam v2 de 1-2 bits. El modelo se distribuye como un trunk de single-pass (con la LoRA de la ronda 2 fusionada y los routers de banda adaptados), por lo que funciona en `llama.cpp` y `mlx-lm` estándar; el bucle de dos pasadas requiere el script `loopmb.py` o un runtime nativo que se publicará con la versión Preview.

El modelo se publica de forma abierta como parte de un proceso de investigación, con pesos, código de bucle, telemetría de routing y resultados negativos. La versión actual es un retrofit de bucle (Round 2) entrenado con 14M tokens y 131K de contexto; está prevista una versión Preview con entrenamiento completo de los 8B parámetros y una ventana de contexto objetivo de 3M tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con bucle: capas 12-19 ejecutadas dos veces por token; atención híbrida (6 capas MLA + 18 capas Kimi Delta Attention, más sus 2 pasadas de bucle) |
| Parametros totales | 7.893.392.800 (≈8B) |
| Parametros activos | ≈1B (8B-A1B) |
| Longitud de contexto | 131K (Research Preview); 3M objetivo en Preview |
| Tipos de cuantizacion | Q8_0–IQ3_XXS, MXFP4_MOE, Lite-Beam v2 1-2 bits, imatrix |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (repo base en safetensors) |

## Arquitectura y entrenamiento

Moon-Beam 2 es un transformer MoE con una innovación estructural: las capas 12-19 se ejecutan dos veces por token, de modo que cada token recibe más cómputo secuencial sin añadir parámetros. La atención es híbrida: solo 6 de las 24 capas (más sus dos pasadas de bucle) son MLA con caché creciente, mientras que las otras 18 usan Kimi Delta Attention (KDA) con estado de tamaño fijo, lo que permite mantener contextos muy largos con un coste de memoria contenido. Según el autor, a 3M tokens esto supone aproximadamente 8 GB de caché KV en q4 más unos 5 GB de pesos Q4, lo que sitúa el objetivo de 3M de contexto en una única GPU de 16 GB.

El Research Preview es un retrofit de la ronda 2 del bucle sobre Moon-Beam 1: una LoRA que representa el 0,29% de los parámetros, más un adaptador de re-entrada y routers de banda, entrenada con 14M tokens y 131K de contexto. El entrenamiento completo de los 8B parámetros (stage 1, 2.278 pasos y ~300M tokens) ya está completado en la rama Preview, y la etapa de contexto largo (YaRN ×24, entrenada a 384K mediante paralelismo de contexto en 4 GPU sobre libros, papers, retrieval multi-aguja y sesiones multi-turno largas) también ha finalizado, con evaluación en curso. Las ablaciones del autor muestran que el adaptador de re-entrada es crítico (su eliminación empeora el NLL entre +0,020 y +0,059, peor que no aplicar bucle), mientras que la re-inyección de entrada, el embedding de la pasada 2 y los routers separados tienen un efecto despreciable.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento multi-paso y trazas de razonamiento (el modelo se evalúa sobre OpenR1).
- Matemáticas (evaluado sobre FineMath).
- Generación de código (evaluado sobre MBPP).
- Capacidades multilingües limitadas: aunque el modelo está etiquetado solo para inglés, las evaluaciones del autor muestran mejoras de perplejidad en alemán, francés, español y chino.
- Soporte de contexto largo (131K en esta versión; 3M objetivo en Preview).
- No se documenta soporte de tool calling, function calling ni visión en la información disponible.
- Modo de bucle: el paso 2 del bucle puede activarse o desactivarse, con una diferencia de NLL de 0,001-0,005 nats según las mediciones del autor.

## Casos de uso

- Procesamiento de documentos largos: con 131K de contexto y atención híbrida de estado fijo, el modelo puede ingerir libros, informes o expedientes completos en una sola pasada, algo adecuado para resumen y extracción de información en flujos de trabajo documentales.
- Análisis de código en repositorios: la ventana de contexto permite cargar varios ficheros de un proyecto para tareas de revisión, explicación o generación de parches, con la ventaja de que el modelo muestra mejoras medibles en perplejidad sobre MBPP.
- Asistente conversacional de dominio: su entrenamiento en smoltalk y su evaluación en chat humano (no_robots) lo hacen apto para diálogos multi-turno en inglés dentro de aplicaciones de soporte o asistencia interna.
- Razonamiento matemático asistido: útil para tutoría o verificación de pasos en problemas, dado su rendimiento en conjuntos de matemáticas y trazas de razonamiento.
- Investigación sobre arquitecturas MoE con bucle: al publicarse pesos, código de bucle y telemetría de routing, sirve como banco de pruebas para estudiar el efecto del cómputo recurrente y el enrutamiento de expertos.
- Despliegue en hardware limitado: las cuantizaciones Lite-Beam v2 de 1-2 bits y MXFP4_MOE permiten ejecutar el modelo en GPUs de consumo o en entornos con poca VRAM, útil para prototipado y demos locales.
- Evaluación de contexto extremo: la rama Preview con objetivo de 3M tokens está pensada para tareas de retrieval multi-aguja y sesiones largas, relevante para quien investigue límites de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de NLL en dev sets limpios comparando Preview (paso 1.611) con Moon-Beam 1:

| Dev set (filas limpias) | Moon-Beam 1 | Preview, bucle on | Preview, bucle off | Perplejidad vs Moon-Beam 1 (bucle on) |
|---|---:|---:|---:|---:|
| Chat (smoltalk test) | 0,833 | 0,698 | 0,701 | −12,6% |
| Web general (FineWeb-Edu) | 2,422 | 2,293 | 2,298 | −12,1% |
| Matemáticas (FineMath) | 1,463 | 1,337 | 1,340 | −11,9% |
| Trazas de razonamiento (OpenR1) | 0,451 | 0,345 | 0,347 | −10,0% |
| Código (MBPP), no usado en entrenamiento | 1,504 | 1,265 | 1,254 | −21,2% |
| Multilingüe (de/fr/es/zh), no usado en entrenamiento | 2,987 | 2,890 | 2,888 | −9,2% |
| Chat humano (no_robots), no usado en entrenamiento | 1,971 | 1,899 | 1,900 | −6,9% |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita para las cuantizaciones GGUF concretas; el autor indica que el objetivo de 3M de contexto requiere aproximadamente 8 GB de caché KV en q4 más ~5 GB de pesos Q4, es decir, unos 13 GB en total para ese escenario.
- GPU recomendadas: no disponible; el autor menciona una GPU de 16 GB como objetivo para el contexto de 3M en la versión Preview.
- GPU de consumo: las cuantizaciones Lite-Beam v2 de 1-2 bits y MXFP4_MOE están pensadas para reducir el requisito de memoria, lo que sugiere viabilidad en GPUs de consumo, aunque no se especifican modelos concretos.
- Opciones de despliegue: `llama.cpp` y `mlx-lm` en modo single-pass; el bucle de dos pasadas requiere `loopmb.py` hasta que se publique el runtime nativo con bucle.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moon-Beam 2 8B-A1B (Research Preview) | ≈8B | ≈1B | 131K (3M objetivo) | MIT | GGUF en HF |
| Moon-Beam 1 8B-A1B | ≈8B | ≈1B | no disponible | no disponible | HF |
| inclusionAI Ling-3.0-tiny (base) | no disponible | no disponible | no disponible | no disponible | HF |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Estado Research Preview: los pesos corresponden a un retrofit de bucle con solo 14M tokens de entrenamiento; el autor advierte de que la ganancia de modelado de lenguaje del bucle es pequeña (0,001-0,005 nats) cuando se mide de forma justa.
- El bucle de dos pasadas no funciona en `llama.cpp` estándar; sin `loopmb.py` o el runtime nativo, el modelo opera en modo single-pass, que no es su configuración óptima.
- Idioma: etiquetado únicamente para inglés; el multilingüe es emergente y no está garantizado.
- Riesgo de alucinación: no cuantificado en la información disponible, pero es un riesgo inherente a modelos de este tamaño en fase de investigación.
- Sesgos: no documentados en la información proporcionada.
- La ventana de 3M tokens es un objetivo, no una capacidad medida; el autor afirma explícitamente que no reclamará nada antes de medirlo con resultados estilo RULER.
- Licencia MIT: permisiva para uso comercial, pero al ser un research preview conviene validar el comportamiento antes de llevarlo a producción.
- Los datos de evaluación del autor proceden de dev sets reconstruidos tras detectar solapamiento con entrenamiento; las cifras deben interpretarse con esa cautela.

## Enlaces

- Hugging Face (GGUF Research Preview): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Research-Preview
- Repo principal (Research Preview): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research-Preview
- Moon-Beam 1: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Checkpoint 1 (Preview): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1
- Checkpoint 2 (contexto largo): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-2
- Script de bucle `loopmb.py`: incluido en el repo principal
