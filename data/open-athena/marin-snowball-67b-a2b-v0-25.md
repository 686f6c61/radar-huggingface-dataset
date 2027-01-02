# open-athena/Marin-Snowball-67B-A2B-v0.25

## Resumen

Marin Snowball 67B-A2B v0.25 es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por open-athena, publicado como artefacto de investigación y derivado de Marin Snowball 67B-A2B v0.2 mediante una fusión de pesos inversa denominada M1-d (Arm A, escala 0,50) sobre el checkpoint global step 40 de v0.2. La operación parte de un task vector definido como SFT del 5 de octubre menos el estado inicial de Arm A, mantiene 78 tensores de attention gate y GatedNorm en los valores de v0.2 y modifica el 78,8152 % de los pesos escalares indexados.

El modelo se distribuye en formato transformers y safetensors con etiquetas `grug_moe`, `snowball` y `weight-merging`, y está orientado a generación de texto conversacional. Su relevancia actual radica en que documenta de forma trazable el efecto de una fusión de pesos a gran escala sobre 23 familias de benchmarks bajo un harness congelado (política de diciembre) y con verificación de política en 23 de 23 resultados, además de una comparación directa frente a Qwen3.6-35B-A3B.

El autor advierte explícitamente de que se trata de un artefacto de investigación no evaluado adecuadamente y que no es necesariamente seguro para producción. El repositorio ocupa 134,2 GB, tiene 123 descargas y 1 like, y la model card no publica número de parámetros totales ni activos verificados, por lo que el sufijo "67B-A2B" del nombre no debe interpretarse como tamaño de pesos confirmado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) de tipo `grug_moe`, según etiquetas del repositorio; detalles de capas y atención no disponibles |
| Parametros totales | No disponible (el sufijo "67B" del nombre no está verificado) |
| Parametros activos | No disponible (el sufijo "A2B" del nombre no está verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es un mixture-of-experts identificado en las etiquetas del repositorio como `grug_moe`, con pipeline de generación de texto y librería `transformers`. No se dispone de información sobre número de capas, dimensión oculta, número de expertos, mecanismo de atención ni función de activación. El modelo base directo es open-athena/Marin-Snowball-67B-A2B-v0.2.

El entrenamiento documentado corresponde a una manipulación de pesos, no a un entrenamiento desde cero: v0.25 es M1-d, una fusión inversa Arm A a escala 0,50 aplicada sobre el checkpoint global step 40 de v0.2. El task vector se construye como el SFT del 5 de octubre menos el punto de partida de Arm A. La fusión congela 78 tensores de attention gate y GatedNorm en sus valores de v0.2 y altera el 78,8152 % de los pesos escalares indexados. No se informa del número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la única referencia a ajuste fino es el SFT del 5 de octubre mencionado en el linaje. La evaluación se realizó con el harness congelado de la tarjeta de diciembre y con el juez Together DeepSeek-V4.1-Flash-1017 para los ocho benchmarks juzgados.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas: no se especifican los idiomas soportados.
- Razonamiento matemático y científico: evaluado en imo-answerbench (78,07 %), imo-proofbench (42,26 %), physics-verified (61,79 %) y frontierscience-olympiad (55,00 %).
- Conocimiento general y de dominio: gpqa-diamond (75,42 %), supergpqa-2500 (50,84 %), genomeqa (34,52 %) y pdbthink (26,32 %).
- Generación de código y tareas de ingeniería de software: livecodebench (86,73 %), ds-1000 (43,50 %), swebench-multilingual (34,00 %), swebench-pro-hard (15,69 %) y swebench-science (11,02 %).
- Seguimiento de instrucciones: ifbench (51,67 %) y multichallenge (39,10 %).
- Contexto largo y recuperación de información: longbench-v2 (42,35 %) y mrcr (29,34 %).
- Fundamentación factual: facts-grounding-v2 (24,53 %) y simpleqa-verified (10,00 %).
- Razonamiento agéntico: en una prueba agéntica local y en sandbox, el modelo superó 17 de 30 ensayos (56,7 %), frente a 24 de un total no disponible para Qwen3.6-35B-A3B.
- Soporte de tool calling o function calling: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación experimental de fusiones de pesos: el modelo sirve como referencia reproducible para medir el efecto de un task vector inverso a escala 0,50 sobre un MoE, gracias a que la model card publica el linaje completo y comparativas apareadas con intervalos de confianza del 95 % frente a v0.2 y v0.1.
- Investigación en razonamiento matemático formal: con 42,26 % en imo-proofbench, el modelo es útil como línea base para estudiar la brecha entre respuesta final (78,07 % en imo-answerbench) y demostración completa, ya que supera a Qwen3.6-35B-A3B en proofbench por 14,88 puntos porcentuales.
- Generación de código en pipelines de investigación: livecodebench de 86,73 % y ds-1000 de 43,50 % lo hacen adecuado para experimentos de generación de código y análisis de datos, siempre fuera de producción y con revisión humana.
- Estudio de seguimiento de instrucciones y formatos: ifbench (51,67 %) y multichallenge (39,10 %) permiten analizar el degradado de capacidades de instrucción tras una fusión de pesos, dado que v0.1 obtenía 68,00 % en ifbench.
- Análisis de contexto largo en documentos técnicos: longbench-v2 de 42,35 % y mrcr de 29,34 % permiten comparar el comportamiento en tareas de recuperación multi-turno, aunque con un rendimiento muy inferior al de Qwen3.6-35B-A3B en mrcr (92,19 %).
- Experimentos agénticos en sandbox: el 56,7 % de éxito en 17 de 30 ensayos lo hace apto para prototipos de agentes locales aislados, no para despliegues con acceso a sistemas reales.
- Benchmarking de infraestructura de inferencia: al ser un MoE servido con transformers y safetensors, puede emplearse para validar configuraciones de serving (tensor parallel, parsers de tool calling) antes de pasar a modelos de producción.

## Benchmarks y rendimiento

Todos los resultados proceden del harness congelado de la tarjeta de diciembre, con el juez Together DeepSeek-V4.1-Flash-1017 en los ocho benchmarks juzgados. Los 23 resultados de M1-d pasaron verificación de política. La columna v0.2 y v0.1 reproduce los valores publicados en la tarjeta de v0.2; Qwen3.6-35B-A3B se evaluó con el mismo harness, juez y reglas de sellado.

| Benchmark | v0.25 (M1-d) | v0.2 | v0.1 | Qwen3.6-35B-A3B |
|---|---:|---:|---:|---:|
| arc-agi-2 | 3,06 % | 2,08 % | 0,00 % | 7,92 % |
| facts-grounding-v2 | 24,53 % | 23,71 % | 18,11 % | 22,78 % |
| frontierscience-olympiad | 55,00 % | 36,00 % | 36,00 % | 65,00 % |
| frontierscience-research | 6,67 % | 1,67 % | 1,67 % | 3,33 % |
| genomeqa | 34,52 % | 29,08 % | 39,81 % | 48,98 % |
| gpqa-diamond | 75,42 % | 70,20 % | 60,27 % | 83,16 % |
| ifbench | 51,67 % | 52,33 % | 68,00 % | 65,00 % |
| imo-answerbench | 78,07 % | 78,88 % | 50,81 % | 78,07 % |
| imo-proofbench | 42,26 % | 43,45 % | 11,79 % | 27,38 % |
| livecodebench | 86,73 % | 80,57 % | 68,34 % | 88,44 % |
| longbench-v2 | 42,35 % | 43,14 % | 40,76 % | 56,26 % |
| mrcr | 29,34 % | 28,42 % | 21,35 % | 92,19 % |
| multichallenge | 39,10 % | 38,72 % | 46,99 % | 61,28 % |
| pdbthink | 26,32 % | 26,97 % | 29,38 % | 59,80 % |
| physics-verified | 61,79 % | 57,97 % | 50,17 % | 71,93 % |
| simpleqa-verified | 10,00 % | 8,40 % | 6,70 % | 19,80 % |
| supergpqa-2500 | 50,84 % | 42,80 % | 46,88 % | 63,40 % |
| ds-1000 | 43,50 % | 44,50 % | 43,00 % | 65,50 % |
| ot-tblite | 29,34 % | 30,55 % | 26,78 % | 64,52 % |
| swebench-multilingual | 34,00 % | 33,00 % | 19,00 % | 58,00 % |
| swebench-pro-hard | 15,69 % | 7,84 % | 3,92 % | 21,57 % |
| swebench-science | 11,02 % | 7,63 % | 1,69 % | 11,11 % |
| tb2 | 17,11 % | 14,34 % | 10,86 % | 37,45 % |

Resumen de los cambios apareados:

- Frente a v0.2: +2,67 puntos porcentuales de media equiponderada (IC 95 % +1,60 a +3,75); 5 familias mejoran, 0 empeoran y 18 tienen intervalos que incluyen el cero.
- Frente a Qwen3.6-35B-A3B: -13,25 puntos porcentuales de media equiponderada (IC 95 % -14,49 a -12,01); 1 victoria (imo-proofbench, +14,88 pp), 16 derrotas y 6 empates.
- DS-1000 tiene 200 ítems; el autor incluye un análisis de repeticiones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 134,2 GB en safetensors, pero el número de parámetros no está verificado y no debe inferirse a partir del recuento sin verificar ni del sufijo del nombre.
- GPU recomendadas: no disponibles en la información proporcionada. Como referencia del entorno de evaluación, la model card indica que Qwen3.6-35B-A3B se sirvió en 4x H100 con TP2/DP2; no se documenta el hardware empleado para v0.25.
- Cabeza en GPU de consumo: no disponible; la información no permite determinarlo con rigor.
- Opciones de despliegue: el repositorio está preparado para `transformers` y lleva la etiqueta `endpoints_compatible`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card menciona un contexto servido de 73 728 tokens para 20 familias de evaluación y 262 144 tokens nativos para genomeqa, pdbthink y longbench-v2, pero se refiere al modelo de comparación, no a v0.25.
- Configuración de serving de referencia para el comparador: parsers `qwen3` (razonamiento) y `qwen3_coder` (tool calls), con modo de razonamiento activado durante la generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media en las 23 familias | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Marin Snowball 67B-A2B v0.25 | No disponible | No disponible | Línea base (referencia) | openmdw-1.1 | Hugging Face, research artifact |
| Marin Snowball 67B-A2B v0.2 | No disponible | No disponible | -2,67 pp frente a v0.25 | openmdw-1.1 | Hugging Face |
| Marin Snowball 67B-A2B v0.1 | No disponible | No disponible | No comparable directamente; se publican sus cifras individuales | openmdw-1.1 | Hugging Face (según su tarjeta) |
| Qwen3.6-35B-A3B | 35B-A3B (nominal; no verificado aquí) | 73 728 tokens servidos; 262 144 nativos | +13,25 pp frente a v0.25 | No disponible | Hugging Face (Qwen/Qwen3.6-35B-A3B, revisión 995ad96eacd98c81ed38be0c5b274b04031597b0) |

Frente a Qwen3.6-35B-A3B, v0.25 gana en 1 de 23 familias (imo-proofbench, +14,88 pp), empata en 6 (facts-grounding-v2, frontierscience-research, imo-answerbench, livecodebench, swebench-pro-hard y swebench-science) y pierde en 16, con diferencias de hasta 62,85 pp en mrcr. En la prueba agéntica en sandbox local, v0.25 superó 17 de 30 ensayos (56,7 %).

## Limitaciones y advertencias

- El autor declara explícitamente que es un artefacto de investigación no evaluado adecuadamente, que no es necesariamente seguro y que su uso en producción es responsabilidad del usuario.
- Riesgo elevado de alucinación en conocimiento factual: simpleqa-verified queda en 10,00 % y facts-grounding-v2 en 24,53 %.
- Rendimiento muy bajo en razonamiento visual-abstracto: arc-agi-2 con 3,06 %.
- Capacidad agéntica limitada y con mayor tasa de fallos que Qwen3.6-35B-A3B: 17 de 30 ensayos, con datos incompletos del comparador en la información disponible.
- En ingeniería de software, los resultados son bajos salvo en livecodebench: swebench-pro-hard (15,69 %) y swebench-science (11,02 %) quedan muy por debajo del 15 % de aciertos, con un benchmark de 200 ítems y otro de 50 ítems respectivamente, lo que implica alta varianza estadística.
- Longitud de contexto máxima y comportamiento fuera de la ventana: no disponibles; la comparación sugiere que las tareas que exigen ventanas largas (longbench-v2, mrcr) son un punto débil.
- Idiomas soportados no declarados; no se puede asumir cobertura fiable en castellano.
- Ficha de evaluación basada en un harness concreto (política de diciembre) y un juez automático concreto (Together DeepSeek-V4.1-Flash-1017); los números no son directamente comparables con harnesses o jueces distintos.
- Licencia openmdw-1.1: se recomienda revisar sus términos antes de cualquier uso comercial. La model card no detalla restricciones específicas, solo exige cumplir la legislación aplicable.
- El repositorio pesa 134,2 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables para su descarga.
- El linaje depende de componentes no publicados en esta información (SFT del 5 de octubre, Arm A y el checkpoint global step 40 de v0.2), lo que dificulta la reproducibilidad completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-athena/Marin-Snowball-67B-A2B-v0.25
- Modelo base: https://huggingface.co/open-athena/Marin-Snowball-67B-A2B-v0.2
- Linaje del experimento y checkpoint (issue 191, marin-logbooks): https://github.com/marin-community/marin-logbooks/issues/191
- Resultados de benchmarks apareados: https://github.com/marin-community/marin-logbooks/issues/191#issuecomment-8179940395
- Análisis de repeticiones de DS-1000 (issue 13964, marin): https://github.com/marin-community/marin/issues/13964
- Comparador citado (Qwen3.6-35B-A3B, revisión 995ad96eacd98c81ed38be0c5b274b04031597b0): https://huggingface.co/Qwen/Qwen3.6-35B-A3B
