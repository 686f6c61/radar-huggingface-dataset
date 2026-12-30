# open-athena/Marin-Snowball-67B-A2B-v0.25

## Resumen

Marin Snowball 67B-A2B v0.25 es un artefacto de investigación de tipo mixture-of-experts (MoE) publicado por open-athena, construido como un merge inverso de peso de tipo Arm A a escala 0.50 sobre Snowball v0.2 (paso global 40). El task vector empleado es el SFT del 5 de octubre menos el punto de partida de Arm A; el proceso de merge mantiene 78 tensores de attention gate y GatedNorm con los valores de v0.2 y modifica el 78,8152% de los pesos escalares indexados.

El modelo parte del checkpoint base open-athena/Marin-Snowball-67B-A2B-v0.2 y se distribuye en formato transformers con pesos safetensors, con un tamaño de repositorio de 134,2 GB. Su interés radica en que documenta una mejora media pareada de +2,67 puntos porcentuales (IC 95%: +1,60 a +3,75) frente a v0.2 sobre 23 familias de benchmarks bajo la política de diciembre, con 5 familias mejoradas, ninguna empeorada y 18 con intervalos que incluyen el cero.

Se trata de un modelo no validado ni evaluado exhaustivamente por el autor y explícitamente marcado como no necesariamente seguro, por lo que debe considerarse un objeto de estudio de técnicas de weight merging y no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (tag `grug_moe`), transformers |
| Parametros totales | 67B (según el identificador del modelo; no verificado) |
| Parametros activos | 2B (A2B, según el identificador del modelo; no verificado) |
| Longitud de contexto | 131.072 tokens servidos en la configuración de evaluación de diciembre |
| Tipos de cuantizacion | Build MLX de 4 bits (mixed4) usada en la evaluación agéntica; no se detallan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (librería transformers) |
| Modelo base | open-athena/Marin-Snowball-67B-A2B-v0.2 |
| Tamaño del repositorio | 134,2 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE etiquetado como `grug_moe`, con el tag `mixture-of-experts`, e incluye componentes como attention gates y GatedNorm, según se desprende de la descripción del merge. El modelo no se entrena desde cero: v0.25 (M1-d) es un merge inverso de peso Arm A a escala 0.50 aplicado sobre Snowball v0.2 en el paso global 40, usando como task vector la diferencia entre el SFT del 5 de octubre y el punto de partida de Arm A. El merge congela 78 tensores de attention gate y GatedNorm en sus valores de v0.2 y altera el 78,8152% de los pesos escalares indexados.

No se dispone de información detallada sobre el volumen de tokens de entrenamiento, la composición del dataset ni sobre etapas de RLHF o DPO. La evaluación se realizó con un arnés congelado de la política de diciembre ("December card harness") y un juez Together DeepSeek-V4.1-Flash-1017 para ocho de los benchmarks juzgados. La configuración de servicio empleada en esas evaluaciones fue de cuatro GPU H100 con tensor parallelism 1, data parallelism 4, expert parallelism, 131.072 tokens de contexto servido, parser de razonamiento Grug y parser de herramientas Hermes.

## Capacidades

- Generación de texto conversacional (tag `conversational` y pipeline `text-generation`).
- Razonamiento científico y matemático avanzado, con resultados destacados en gpqa-diamond (75,42%), frontierscience-olympiad (55,00%) e imo-answerbench (78,07%).
- Programación y resolución de tareas de código, con livecodebench en 86,73% y swebench-multilingual en 34,00%.
- Uso de herramientas y ejecución de agentes en entornos con sandbox (tool calls ejecutadas en un contenedor Docker desechable con proxy de egress y registro).
- Razonamiento de largo horizonte en tareas multi-turno, con un límite de 30 turnos, 900 segundos y 32.768 tokens de salida por respuesta en la evaluación agéntica.
- Capacidad multilingüe evaluada parcialmente mediante swebench-multilingual; el conjunto completo de idiomas soportados no está disponible.
- Modo de razonamiento mediante etiquetas think, gestionado por el parser de razonamiento Grug en la configuración de servicio.

## Casos de uso

- Investigación sobre weight merging: v0.25 permite replicar y analizar el efecto de un merge inverso Arm A a escala 0.50 sobre un MoE de 67B, comparando directamente contra los checkpoints v0.1 y v0.2 con el mismo arnés de evaluación.
- Evaluación de agentes en sandbox: el modelo puede integrarse en un pipeline de pruebas agénticas con Docker y proxy de egress para medir tasas de éxito en tareas de edición de ficheros, git y ejecución de scripts, con checkers congelados o jueces ciegos.
- Automatización de depuración de tests: las tareas `t03_debug_failing_test` y `t10_refactor_with_tests` del arnés muestran un 1/1 de éxito, lo que lo hace útil como candidato para pipelines de reparación de tests en CI siempre que se validen los resultados.
- Análisis de datos y limpieza de CSV: las tareas `t14_csv_cleaning` (3/3), `t02_python_data_analysis` (1/1) y `t11_plotting_results` (1/1) indican que el modelo maneja con fiabilidad tareas acotadas de manipulación de datos y generación de gráficas.
- Investigación matemática y científica asistida: con 78,07% en imo-answerbench y 61,79% en physics-verified, es adecuado para generar borradores de demostraciones y soluciones que después se validan con un verificador externo.
- Explotación de contexto largo: la ventana de 131.072 tokens servidos permite resumir documentos extensos, auditar repositorios o mantener conversaciones multi-turno con historial largo, aunque longbench-v2 se queda en 42,35%.
- Extracción estructurada de datos: ot-tblite (29,34%) y facts-grounding-v2 (24,53%) lo sitúan como un candidato marginal para extracción de tablas y verificabilidad factual, recomendado solo con validación posterior.

## Benchmarks y rendimiento

Evaluación bajo la política de diciembre con arnés congelado y juez Together DeepSeek-V4.1-Flash-1017 en los benchmarks juzgados. Las columnas v0.2 y v0.1 corresponden a los valores publicados en la model card de v0.2.

| Benchmark | v0.25 (M1-d) | v0.2 | v0.1 |
|---|---:|---:|---:|
| arc-agi-2 | 3,06% | 2,08% | 0,00% |
| facts-grounding-v2 | 24,53% | 23,71% | 18,11% |
| frontierscience-olympiad | 55,00% | 36,00% | 36,00% |
| frontierscience-research | 6,67% | 1,67% | 1,67% |
| genomeqa | 34,52% | 29,08% | 39,81% |
| gpqa-diamond | 75,42% | 70,20% | 60,27% |
| ifbench | 51,67% | 52,33% | 68,00% |
| imo-answerbench | 78,07% | 78,88% | 50,81% |
| imo-proofbench | 42,26% | 43,45% | 11,79% |
| livecodebench | 86,73% | 80,57% | 68,34% |
| longbench-v2 | 42,35% | 43,14% | 40,76% |
| mrcr | 29,34% | 28,42% | 21,35% |
| multichallenge | 39,10% | 38,72% | 46,99% |
| pdbthink | 26,32% | 26,97% | 29,38% |
| physics-verified | 61,79% | 57,97% | 50,17% |
| simpleqa-verified | 10,00% | 8,40% | 6,70% |
| supergpqa-2500 | 50,84% | 42,80% | 46,88% |
| ds-1000 | 43,50% | 44,50% | 43,00% |
| ot-tblite | 29,34% | 30,55% | 26,78% |
| swebench-multilingual | 34,00% | 33,00% | 19,00% |
| swebench-pro-hard | 15,69% | 7,84% | 3,92% |
| swebench-science | 11,02% | 7,63% | 1,69% |
| tb2 | 17,11% | 14,34% | 10,86% |

Agregado: cambio pareado equidistribuido frente a v0.2 de +2,67 puntos porcentuales (IC 95%: +1,60 a +3,75); 5 familias mejoradas, 0 empeoradas y 18 con intervalos que incluyen el cero. DS-1000 dispone de 200 ítems.

Evaluación agéntica local y en sandbox frente a Qwen3.6-35B-A3B (4 bits MLX, pi 1.3.0, 30 turnos, 900 s, 32.768 tokens de salida por respuesta):

| Modelo | Ensayos superados | Tasa | Tareas ganadas |
|---|---:|---:|---:|
| Snowball v0.25 | 17/30 | 56,7% | 0 |
| Qwen3.6-35B-A3B | 24/30 | 80,0% | 7 |

Se puede consultar el detalle por tarea en las tablas de la model card original.

## Requisitos de hardware

- Los pesos del repositorio ocupan 134,2 GB en safetensors, por lo que la carga en precisión original exige memoria superior a ese tamaño.
- Configuración de evaluación publicada: cuatro GPU H100 con tensor parallelism 1, data parallelism 4 y expert parallelism.
- Para inferencia en BP16 se requiere un despliegue multi-GPU de, como mínimo, un nodo con cuatro aceleradores de gama alta; el tamaño exacto de VRAM según cuantización no está disponible.
- Opción en Apple Silicon: build MLX de 4 bits ("mixed4"), utilizada por los autores en la evaluación agéntica local.
- No hay datos publicados sobre si cabe en GPU de consumo (RTX 4090 y similares) en ninguna cuantización concreta.
- Opciones de despliegue confirmadas: transformers y MLX. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El único dato operativo es el límite temporal de la evaluación agéntica (900 segundos por tarea, 30 turnos, 32.768 tokens de salida por respuesta).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Marin Snowball 67B-A2B v0.25 | 67B totales / 2B activos (sin verificar) | 131.072 tokens servidos | +2,67 pp frente a v0.2; 17/30 ensayos agénticos | openmdw-1.1 | Hugging Face, transformers |
| Marin Snowball 67B-A2B v0.2 | 67B totales / 2B activos (sin verificar) | no disponible | gpqa-diamond 70,20%; livecodebench 80,57%; 7,84% en swebench-pro-hard | openmdw-1.1 | Hugging Face (modelo base) |
| Marin Snowball 67B-A2B v0.1 | 67B totales / 2B activos (sin verificar) | no disponible | ifbench 68,00%; multichallenge 46,99% | no disponible | Citado en la model card de v0.2 |
| Qwen3.6-35B-A3B | 35B totales / 3B activos (según nombre) | no disponible | 24/30 (80,0%) en el arnés agéntico frente a Snowball | no disponible | `mlx-community/Qwen3.6-35B-A3B-4bit` |

La comparativa agéntica con Qwen3.6-35B-A3B se realizó con ambos modelos en 4 bits MLX, mismo hardware Apple Silicon, mismas herramientas y presupuestos (30 turnos, 900 s, 32.768 tokens), temperaturas de muestreo 0,6 para Snowball y 1,0 para Qwen, y evaluación mediante checkers congelados o juez ciego. Una comparativa de las 23 familias de la política de diciembre frente a Qwen3.6-35B-A3B está en curso según el logbook #222.

## Limitaciones y advertencias

- La model card califica explícitamente el modelo como artefacto de investigación no probado ni evaluado adecuadamente y no necesariamente seguro; el uso en producción es responsabilidad del usuario.
- En la comparativa agéntica, Snowball emitió llamadas a herramientas mal formadas o truncadas, alcanzó el tope de turnos, escribió la salida solicitada en el chat en lugar de en un fichero o terminó sin ejecutar los comandos requeridos.
- La tasa de éxito agéntica (56,7%) es inferior a la de Qwen3.6-35B-A3B (80,0%) y no ganó ninguna tarea de las 20 evaluadas.
- Puntuaciones bajas en razonamiento visual-abstracto (arc-agi-2 3,06%), extracción de tablas (ot-tblite 29,34%) y conocimiento factual (simpleqa-verified 10,00%), con riesgo relevante de alucinación en preguntas factuales.
- La longitud de contexto de 131.072 tokens corresponde a la configuración servida en la evaluación; el rendimiento en longbench-v2 (42,35%) indica que la ventana no se aprovecha completamente en tareas de contexto largo.
- Idiomas soportados no documentados, más allá de la evaluación parcial en swebench-multilingual.
- El modelo base es un finetune derivado de un merge de pesos; no se documentan los sesgos del checkpoint original.
- La licencia openmdw-1.1 condiciona el cumplimiento de la ley aplicable y los términos del propio documento de licencia; no se detallan restricciones específicas para uso comercial en la información disponible.
- Los valores de parámetros totales y activos provienen del identificador del modelo y no están verificados.

## Enlaces

- Hugging Face: https://huggingface.co/open-athena/Marin-Snowball-67B-A2B-v0.25
- Modelo base: https://huggingface.co/open-athena/Marin-Snowball-67B-A2B-v0.2
- Linaje del experimento y checkpoint: https://github.com/marin-community/marin-logbooks/issues/191
- Resultados pareados de benchmarks: https://github.com/marin-community/marin-logbooks/issues/191#issuecomment-8179940395
- Análisis de repetición de DS-1000: https://github.com/marin-community/marin/issues/13964
- Logbook #222 (comparativa con Qwen3.6-35B-A3B): https://github.com/marin-community/marin-logbooks/issues/222
- Applet público de evaluación: https://public.applets.marina.oa.dev/a/bd6af83a-074d-46f8-a58b-2f4d9b1e25c4/
- Build MLX de referencia de Qwen: https://huggingface.co/mlx-community/Qwen3.6-35B-A3B-4bit
