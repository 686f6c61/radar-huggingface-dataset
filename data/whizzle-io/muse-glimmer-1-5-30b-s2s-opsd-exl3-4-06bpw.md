# whizzle-io/Muse-Glimmer-1.5-30B-S2S-OPSD-EXL3-4.06bpw

## Resumen

Muse-Glimmer-1.5-30B-S2S-OPSD-EXL3-4.06bpw es una cuantizacion EXL3 de 4.06 bits por peso del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario whizzle-io. El checkpoint incorpora un LoRA de autodestilacion denominado S2S-OPSD R1, fusionado en BF16 antes de cuantizar, con el objetivo de mejorar razonamiento y generacion de codigo reduciendo el numero de tokens generados.

La relevancia del artefacto reside en el compromiso entre tamano y calidad: el autor reporta un peso medido de 13,479 GB en GPU (12,55 GiB) y un total de safetensors de 17,619 GB, con el que afirma encajar en GPU de consumo de 16 GB como la RTX 4080, la RTX 5070 Ti o la RTX 5080, dejando margen para la cache KV en contextos largos. Se conserva la torre de vision cuantizada a 6 bits por peso y los embeddings en BF16 sin cuantizar, que se mantienen en RAM de host.

El modelo base pertenece a la familia Muse-Glimmer 1.5, orientada a codigo y razonamiento, y la cuantizacion se publica bajo licencia Apache 2.0. Se trata de un artefacto muy reciente (creado el 30 de diciembre de 2026) sin descargas ni valoraciones registradas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (muse_glimmer) con modulo de vision; detalles de atencion no disponibles |
| Parametros totales | No disponible en la model card; el nombre comercial indica 30B, pero el tamaño del repo es de 17,6 GB en formato EXL3 de 4,06 bpw |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el autor menciona "long-context KV headroom" sin cifra) |
| Tipos de cuantizacion | EXL3 a 4,06 bpw (formato exllamav3); torre de vision a 6 bpw; embeddings en BF16 sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato EXL3 (requiere exllamav3 / TabbyAPI / mg2) |

Metadatos adicionales del repositorio:

| Dato | Valor |
|---|---|
| ID | whizzle-io/Muse-Glimmer-1.5-30B-S2S-OPSD-EXL3-4.06bpw |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Parametros registrados en el Hub | 8.809.380.224 |
| Tamano del repositorio | 17,6 GB |
| Peso medido en GPU | 13,479 GB (12,55 GiB) |
| Presupuesto de cuantizacion | 4,06 bpw (objetivo declarado 3,96) |
| Fecha de creacion | 2026-12-30 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La ficha no documenta la arquitectura interna del modelo base, salvo que se clasifica como muse_glimmer y que dispone de una torre de vision, lo que confirmaria capacidades multimodales. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card indica que el artefacto se construye en dos pasos: primero se fusiona en precision FP32, llamada "without loss", el LoRA de autodestilacion S2S-OPSD R1 (rango r=16, alpha=32, aplicado en las capas L24 a L51), denominado "verifier-free"; despues se cuantiza el resultado a EXL3.

El proceso de cuantizacion presenta varias decisiones tecnicas explicitas. Se aplica una sensibilidad KLD por tensor derivada de LDLQ (`noise_attrib.json`) combinada con una asignacion convexa exacta de medio bit en el trellis (`sc_optimize.py` con `-b 3.96 -hb 6 -ks 0.5 --tie k_proj+v_proj` y codebook `mul1`), lo que el autor cifra en una KLD predicha de 0,0142 frente a 0,0199 del enfoque "ends-first" (0,0199), es decir, un 28,3% menos. Adicionalmente, `embed_tokens` se mantiene en BF16 (`-eb 16`, fuera de la GPU en TabbyAPI y `mg2`) y la torre de vision se cuantiza a 6 bpw (`-vb 6`).

## Capacidades

- Generacion de texto y razonamiento, con el LoRA orientado a reducir la longitud de las trazas de razonamiento (-13,0% en LiveCodeBench, -10,1% en AIME, -9% en la prueba local en GPU de 16 GB).
- Generacion y evaluacion de codigo: los benchmarks reportados son LiveCodeBench v6 y HumanEval+, orientados a problemas competitivos y funciones verificables.
- Razonamiento matematico en competicion: evaluado en AIME 2025 y 2026.
- Capacidades multimodales via torre de vision cuantizada a 6 bpw (nombre de tag "muse-glimmer" con modulo de vision).
- Reduccion de alucinacion: la tarjeta reporta una tasa de alucinacion del 39,66% frente al 44,68% del modelo original en AA-Omniscience v1.1.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, modo agente ni capacidades de audio.
- Idiomas soportados: no disponible.

## Casos de uso

- Programacion competitiva y resolucion de problemas algorithmic: el delta reportado de +9 puntos en LiveCodeBench v6 sobre la base cuantizada (56/100 frente a 47/100) lo hace util como asistente de practica para el tipo de tareas de esa prueba.
- Evaluacion de codigo generado en pipelines: el modelo esta preparado para tareas de generacion de funciones verificables (HumanEval+, 88,4% en la medicion local), por lo que encaja en sistemas de generacion y filtrado de parches con ejecucion de tests.
- Razonamiento matematico asistido: el resultado de 40/60 en AIME 25+26 lo situa como alternativa viable para resolver problemas de competicion en entornos locales de investigacion.
- Investigacion sobre cuantizacion en modelos de razonamiento: la tarjeta aporta cifras comparativas detalladas (KLD predicha, deltas por benchmark, HUMAneval+, efectos del LoRA) que permiten reproducir y comparar tecnicas de asignacion de bits en trellis.
- Analisis de documentos con imagenes: la torre de vision a 6 bpw permite tareas de lectura de capturas, diagramas o tablas combinadas con razonamiento textual, aunque las metricas de vision no se reportan.
- Despliegue local con contexto largo en GPU de 16 GB: al dejar 13,479 GB de pesos en la GPU, el margen restante permite servir contextos largos en una unica tarjeta de consumo, util para asistentes de codigo personales.
- Reduccion de coste de inferencia en razonamiento: la menor cantidad de tokens de salida (-13% en LiveCodeBench, -10,1% en AIME, -9% en la prueba local) reduce la latencia y el consumo en tareas con trazas de razonamiento explicitas, siempre que se trabaje con las etiquetas think del modelo.

## Benchmarks y rendimiento

Los resultados son los reportados por el autor; no se ha realizado verificacion independiente. La comparacion se hace entre la base BF16 de Meta, la base cuantizada EXL3 sin LoRA y la cuantizacion con S2S-OPSD R1.

| Benchmark | Base BF16 (stock) | EXL3 base 4,06 bpw | EXL3 + S2S-OPSD R1 | Notas |
|---|---|---|---|---|
| LiveCodeBench v6 (100), greedy | 49,0% | 47/100 | 58,0% (merg. BF16) | +9,0% greedy; 56/100 en GPU local (p=0,0112) |
| LiveCodeBench v6, Avg@4 | 52,25% | no disponible | 55,50% | -13,0% tokens de salida |
| AIME 2025+2026 (60), greedy | 60,0% | no disponible | 70,0% | -10,1% tokens de salida |
| AIME 2025+2026 (60), Avg@4 | 65,00% | no disponible | 67,92% | -10,1% tokens de salida |
| AIME 25+26 en RTX 5070 Ti | 36/60 | no disponible | 40/60 | -9% en longitud de razonamiento |
| AA-Omniscience v1.1 (300) | -13,33 | no disponible | -10,33 | Tasa de alucinacion 44,68% -> 39,66% |
| HumanEval+ (80x) | no disponible | no disponible | 145/164 (88,4%) | Medido en local |

## Requisitos de hardware

- VRAM de pesos: 13,479 GB (12,55 GiB) medidos en GPU segun el autor, para la variante EXL3 de 4,06 bpw con torre de vision a 6 bpw.
- Memoria adicional: los embeddings en BF16 no cuantizados (`-eb 16`) se mantienen en RAM de host con TabbyAPI y `mg2`, con un coste declarado de 0,00 GB de VRAM.
- Tamaño total del repositorio: 17,6 GB en safetensors.
- GPU objetivo declaradas por el autor: RTX 4080, RTX 5070 Ti y RTX 5080, dentro del nivel de 16 GB de consumo.
- Encaje en GPU de consumo: si, siempre que el runtime descargue los embeddings a RAM de host; con un runtime que los cargue en GPU, el margen se reduce.
- Opciones de despliegue: exllamav3 como backend de cuantizacion (tag `exllamav3`), TabbyAPI y la herramienta `mg2` mencionada por el autor. El formato EXL3 no es compatible con llama.cpp, GGUF, vLLM ni Ollama por los datos disponibles.
- Latencia y throughput: no disponible; solo se reporta una reduccion del 9% al 13% en tokens de salida en los benchmarks citados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Rendimiento relevante |
|---|---|---|---|---|---|
| whizzle-io/Muse-Glimmer-1.5-30B-S2S-OPSD-EXL3-4.06bpw | ~30B (nombre); 17,6 GB en repo | No disponible | EXL3 4,06 bpw | Apache 2.0 | LCB v6 56/100; AIME 40/60 en GPU 16 GB; HumanEval+ 88,4% |
| meta-models/Muse-Glimmer-1.5-30B | ~30B (nombre) | No disponible | BF16 | Apache 2.0 | LCB v6 49,0%; AIME 60,0%; AA-Omniscience -13,33 |
| Muse-Glimmer-1.5-30B cuantizado EXL3 base (mismo autor) | ~30B | No disponible | EXL3 4,06 bpw | Apache 2.0 | LCB v6 47/100 |
| Alternativas de la misma categoria (p. ej. otros modelos de codigo y razonamiento de 30B o cuantizaciones GGUF) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Todos los resultados proceden del autor del repositorio; no hay evaluaciones independientes ni informacion sobre la metodologia de evaluacion mas alla de las cifras reportadas.
- Los benchmarks de LiveCodeBench y AIME son pruebas de competicion; el rendimiento en tareas de ingenieria real puede diferir y el propio autor reporta un 88,4% en HumanEval+ local, inferior al 95% tipico de modelos mas grandes de codigo.
- Riesgo de alucinacion: aunque el autor reporta una bajada de la tasa de alucinacion del 44,68% al 39,66% en AA-Omniscience, sigue practicamente cuatro respuestas de cada diez marcadas como alucinacion en ese benchmark.
- La informacion disponible no detalla el contexto maximo soportado, los idiomas cubiertos ni el comportamiento del modulo de vision, por lo que estos puntos deben validarse antes de produccion.
- Formato propietario EXL3: la inferencia exige exllamav3, TabbyAPI o `mg2`; no hay conversiones GGUF ni soporte vLLM documentados, lo que limita la portabilidad del despliegue.
- El LoRA fusionado esta limitado a las capas L24 a L51 y el modelo base es una version 1.5 de la familia; las mejoras del LoRA no son necesariamente extrapolables a otros modelos de la familia.
- Licencia Apache 2.0 favorable al uso comercial, pero conviene revisar los terminos del modelo base por si existiera alguna restriccion adicional no reflejada en esta ficha.
- El modelo registra un recuento de parametros en el Hub (8.809.380.224) que no coincide con la denominacion comercial de 30B; esta discrepancia no se explica en la tarjeta.

## Enlaces

- Hugging Face: https://huggingface.co/whizzle-io/Muse-Glimmer-1.5-30B-S2S-OPSD-EXL3-4.06bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantizador exllamav3: https://github.com/turboderp-org/exllamav3
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion proporcionada.
