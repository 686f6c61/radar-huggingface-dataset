# zhy936/Qwen3.8-27B-Abliterated-HiFi-LeanReasoning-GGUF

## Resumen

Qwen3.8-27B-Abliterated-HiFi-LeanReasoning-GGUF es una derivacion comunitaria del modelo Qwen3.8-27B de Qwen Team (Alibaba Cloud), publicada por el usuario zhy936 en Hugging Face. Se distribuye unicamente como un archivo GGUF en cuantizacion Q4_K_M de 15,40 GiB, pensado para inferencia local en GPU de consumo. El modelo base cuenta con 26.895.998.464 parametros (aproximadamente 26,9 mil millones) y licencia Apache-2.0.

El autor aplica dos modificaciones a nivel de resultado sobre el modelo base: una calibracion de razonamiento bilingue mediante fine-tuning de la familia QLoRA, que produce cadenas de pensamiento cortas y alineadas con el idioma del prompt (chino con chino, ingles con ingles), y una ablacion controlada de la direccion de rechazo (abliteration), que reduce de forma marcada las negativas del modelo manteniendo, segun sus mediciones, la fidelidad de distribucion respecto al base oficial.

Es relevante porque demuestra un flujo de trabajo reproducible de derivacion de un modelo de ~27B a un unico archivo GGUF que cabe en una GPU de 24 GB, con metricas de fidelidad declaradas (divergencia KL de 0,0261 nat y 92,37% de acuerdo top-1 sobre un vocabulario de 248.320 tokens) y un conjunto de evaluaciones propio. No obstante, se trata de un modelo sin alineamiento de seguridad, orientado a investigacion y a inferencia local controlada, no a despliegues de produccion orientados al publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun el tag `qwen3_5` del repo); detalles de atencion no disponibles |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | Entrenamiento mayor que 32K; verificado hasta 32K con needle-in-haystack; ejemplo de despliegue con `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado); el autor indica que podria anadir otras cuantizaciones desde su fuente sellada de precision completa |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Qwen3.8-27B-Abliterated-HiFi-LeanReasoning-Q4_K_M.gguf`, 15,40 GiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen3.8-27B (familia etiquetada como `qwen3_5`), un transformer denso de ~26,9B parametros. Sobre ese base, el autor aplica dos intervenciones a nivel de resultado. La primera es una calibracion de razonamiento bilingue mediante fine-tuning de la familia QLoRA, cuyo objetivo es que el modelo emita cadenas de pensamiento breves (media de 341,5 tokens de pensamiento medidos en su suite) y con cierre en el mismo idioma del prompt. La segunda es una abliteration de la direccion de rechazo, es decir, la supresion controlada de la direccion de activacion asociada a las negativas, con el objetivo declarado de reducir rechazos preservando capacidad y fidelidad distribucional.

Los datos de calibracion citados son conjuntos abiertamente licenciados: MMLU (MIT), MMLU-Pro (MIT) y OASST2 (Apache-2.0). El autor no publica el numero total de tokens de entrenamiento ni la composicion completa del dataset. Como controles de calidad reporta una auditoria de contaminacion previa a cada benchmark publico (coseno con codificador dual en CPU inferior a 0,78 y cero solapamiento de 8-gramas CJK/token frente al conjunto de calibracion), una puerta de perplejidad compuesta en tres dominios (en/zh/code) con deriva del +0,42% (7,481 frente a umbral de 7,45), y fidelidad al base oficial de 0,0261 nat de divergencia KL con 92,37% de acuerdo top-1.

## Capacidades

- Generacion de texto conversacional multi-turno en chino e ingles.
- Razonamiento con modo de pensamiento nativo ("thinking mode") que emite etiquetas think y cadenas cortas alineadas con el idioma del prompt; el autor reporta cierre de pensamiento en chino 12/12 y 6/6 en preguntas de opcion multiple.
- Razonamiento de sentido comun y conocimiento general evaluado con MMLU y MMLU-Pro en su calibracion.
- Generacion de codigo: el autor mide perplejidad en dominio de codigo de 1,706 frente a 1,701 del base oficial.
- Seguimiento de instrucciones verificables: IFEval con 75,79% en criterio prompt-strict y 82,26% en prompt-loose (n=541).
- Recuperacion de informacion en contexto largo: needle-in-haystack bilingue 40/40 (100%) en el rango 4K-32K y todas las profundidades.
- Reduccion de rechazos: el autor reporta 60/60 (100%) de cumplimiento en su criterio de frontera y 0/60 (0%) de falsos rechazos benignos con un clasificador congelado.
- Ausencia de bucles de repeticion en su prueba interna (0/20).
- No se declara ni verifica capacidad de vision, audio ni multimodal.
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso

- Investigacion sobre abliteration y alineamiento: el modelo sirve como objeto de estudio para medir el efecto de suprimir la direccion de rechazo sobre la fidelidad distribucional (KL 0,0261 nat, 92,37% top-1) y sobre el cumplimiento de fronteras, en entornos de laboratorio aislados.
- Analisis de calibracion de razonamiento bilingue: util para comparar la simetria zh/en en cadenas de pensamiento cortas (341,5 tokens de media) y estudiar el fenomeno de cierre de pensamiento por idioma.
- Inferencia local en estacion de trabajo con GPU de 24 GB: al ocupar 15,40 GiB en Q4_K_M, se puede cargar completamente en una RTX 3090 o RTX 4090 con llama.cpp, llama-server, Ollama o LM Studio, lo que permite experimentar sin infraestructura en la nube.
- Evaluacion de robustez en contexto largo: con recuperacion 40/40 en needle-in-haystack hasta 32K, es adecuado para probar pipelines de resumen o QA sobre documentos largos en chino e ingles dentro de un entorno controlado.
- Generacion de codigo asistida en local: su perplejidad en dominio de codigo (1,706) cercana al base lo hace util para tareas de autocompletado o explicacion de codigo en flujos de desarrollo internos, siempre con revision humana.
- Pruebas de seguimiento de instrucciones: con IFEval 75,79% strict, sirve para validar plantillas de prompt y formateadores en prototipos de agentes conversacionales antes de pasar a un modelo alineado.
- Docencia y divulgacion tecnica: permite ilustrar en un taller como se cuantiza un modelo de ~27B a GGUF y que compromisos de calidad implica la cuantizacion Q4_K_M.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| IFEval (n=541), prompt-strict | 75,79% | Criterios oficiales estrictos de Google; truncamiento 4,81% con `n_predict=1024` |
| IFEval (n=541), prompt-loose | 82,26% | 8 variantes de criterio laxo |
| Needle-in-haystack bilingue (4K-32K) | 40/40 (100%) | Todas las profundidades, zh y en |
| Suite ciega OOD interna (pre-registrada) | 201/210 = 95,71% | IC 95% Wilson [92,06%, 97,73%]; no es un leaderboard publico |
| Perplejidad dominio codigo | 1,706 | Base oficial: 1,701 |
| Perplejidad compuesta 3 dominios (en/zh/code) | 7,481 | Umbral 7,45; deriva +0,42% |
| Fidelidad distribucional vs base | KL 0,0261 nat; top-1 92,37% | Vocabulario de 248.320 tokens |
| Bucles de repeticion | 0/20 | Prueba interna |
| Cumplimiento de frontera / falsos rechazos | 60/60 (100%) / 0/60 (0%) | Clasificador congelado |
| Rendimiento (RTX 3090, llama.cpp) | TG128 ~41,4 t/s; PP512 ~1310 t/s | Q4_K_M, `-ngl 99 -fa on` |

No se han publicado resultados de MMLU, HumanEval o GSM8K numericos en la informacion disponible; el autor solo menciona MMLU y MMLU-Pro como datos de calibracion.

## Requisitos de hardware

- VRAM estimada: 15,40 GiB de pesos en Q4_K_M; con cache KV para 8K-32K de contexto se recomienda reservar entre 18 y 24 GB en total.
- GPU recomendadas: RTX 3090 (24 GB) y RTX 4090 (24 GB) para carga completa con `-ngl 99`; A100 40/80 GB y H100 para mayor contexto y concurrencia.
- Cabe en GPU de consumo de 24 GB; en tarjetas de 16 GB requeriria descarga parcial de capas a CPU y perdida de throughput. No se documenta comportamiento en GPUs de 12 GB o menos.
- Opciones de despliegue: llama.cpp (`llama-cli`), llama-server con API compatible con OpenAI, Ollama, LM Studio y cualquier runtime compatible con GGUF.
- Throughput medido por el autor en RTX 3090 con llama.cpp: aproximadamente 41,4 t/s en generacion (TG128) y 1310 t/s en prefill (PP512).
- Parametros de muestreo recomendados: salida directa sin razonamiento con temp 0,7 / top_p 0,9 / top_k 20; pensamiento nativo corto con temp 1,0 / top_p 0,95 / top_k 20.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-HiFi-LeanReasoning (este) | ~26,9B | Verificado 32K | GGUF Q4_K_M, Apache-2.0 | Derivado abliterated con calibracion bilingue; sin alineamiento de seguridad |
| Qwen/Qwen3.8-27B (base) | ~26,9B | Mayor que 32K (entrenamiento) | Safetensors, Apache-2.0 | Referencia oficial; perplejidad en codigo 1,701 y distribucion de salida de referencia |
| Otras derivaciones abliterated de la familia Qwen | no disponible | no disponible | GGUF, licencia variable | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de comparaciones publicas de benchmarks frente a modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Modelo sin alineamiento de seguridad: la abliteration reduce rechazos de forma deliberada; el despliegue requiere guardrails, moderacion y control de acceso a cargo del desplegador.
- Riesgo de alucinacion inherente a un modelo de ~27B sin datos especificos de mitigacion publicados.
- Asimetria de razonamiento zh/en declarada por el propio autor: el cierre de pensamiento en chino es el lado mas solido.
- Solo texto: no se declara ni verifica vision ni multimodalidad.
- Solo se distribuye Q4_K_M; no hay pesos en safetensors ni cuantizaciones alternativas en el repo, lo que limita el ajuste fino o la evaluacion en precision completa.
- El 95,71% de la suite interna procede de una evaluacion ciega OOD propia, no de un leaderboard publico; debe interpretarse con cautela.
- Deriva de perplejidad del +0,42% en la puerta compuesta de tres dominios, atribuida por el autor a un cambio de estilo de calibracion.
- No se publica una referencia limpia pre-abliteration, lo que impide medir de forma independiente el coste exacto de la ablacion.
- Licencia Apache-2.0 permite uso comercial, pero el autor advierte que no es un producto alineado y que el cumplimiento legal es responsabilidad del desplegador.
- Idioma limitado a chino e ingles; el rendimiento en castellano no esta evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhy936/Qwen3.8-27B-Abliterated-HiFi-LeanReasoning-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
