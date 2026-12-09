# open-athena/Snowball-67B-A2B-Merge-TIES-d0.5

## Resumen

Snowball-67B-A2B-Merge-TIES-d0.5 es un modelo de lenguaje de gran tamano publicado por open-athena, un proyecto vinculado al ecosistema Marin. No se trata de un modelo entrenado desde cero, sino del resultado de una fusion de pesos (weight merging) mediante el algoritmo TIES con densidad 0.5, aplicada sobre tres expertos del experimento de dos expertos del proyecto Snowball: el ancla B y los donantes E y E₂. El modelo resultante hereda la arquitectura y el tokenizador del estudiante B, es decir, el checkpoint open-athena/Snowball-67B-A2B-10T-Mixed-RLVR-Sync-Step92.

La relevancia de esta publicacion es metodologica: documenta de forma reproducible una receta de merging sobre un modelo de 67.000 millones de parametros con arquitectura MoE de tipo grug_moe (etiqueta del repositorio), ejecutada integramente en CPU en 68 minutos, y acompanada de un evaluador congelado (Evalchemy) y de un informe de experimento con contabilidad de GPU-horas. Los resultados reportados en la model card son notables para un modelo base de 67B con unos 2.000 millones de parametros activos: GSM8K 92,3, MATH500 90,0, CruxEval 72,75/68,1, MMLU-Pro 61,4 en subconjunto y 60,8 en held-out, GPQA-D 47,3 e IFEval en modo estricto 81,8.

El modelo se distribuye bajo licencia Apache 2.0 en formato safetensors (134,2 GB de repositorio, pesos en shards) e incluye config.json, generation_config.json, tokenizer y chat_template.jinja. No se ha publicado informacion sobre idiomas soportados ni sobre pipeline de uso, y el numero de descargas en el momento de la consulta es de 24, lo que indica una adopcion muy temprana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de tipo grug_moe (etiqueta del repo), derivada de Snowball-67B-A2B |
| Parametros totales | 67.078.882.816 |
| Parametros activos | aproximadamente 2.000 millones (sufijo A2B del modelo base); cifra exacta no disponible |
| Longitud de contexto | 32.768 tokens (contexto de evaluacion reportado); contexto nativo de entrenamiento no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards), config.json, generation_config.json, tokenizer, chat_template.jinja |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) con 67.078.882.816 parametros totales y un prefijo A2B que sugiere del orden de 2.000 millones de parametros activos por token, aunque la cifra exacta de parametros activos no se detalla en la informacion disponible. El checkpoint base es el estudiante B del experimento Snowball-67B-A2B-10T-Mixed-RLVR-Sync-Step92, entrenado con 10 billones de tokens y con una etapa de RLVR (RL con verificacion) en su nombre; el detalle de la composicion del dataset, el numero exacto de tokens de cada fase y el uso de RLHF/DPO no estan disponibles en la informacion proporcionada. El tokenizador y la plantilla de chat son los de B, sin modificaciones.

La innovacion principal de esta publicacion no es el entrenamiento sino la fusion: TIES merging con densidad 0.5 y pesos de donante a = b = 1.0, aplicado sobre el ancla B con los expertos E y E₂, ejecutado en CPU en 68 minutos con las herramientas de weight merging de Marin (PR #9974). El sesgo de consulta del router se mantiene en float32 de B. No hay entrenamiento adicional tras la fusion. La evaluacion se realizo con un evaluador congelado (Evalchemy, commit ae362881) sobre vLLM en 8x H100, con contexto de 32.768 tokens, tope de generacion de 30.720 tokens, modo thinking activado y muestreo sin semilla a temperatura 1.0. Los pesos publicados se verificaron identicos por sha256 al commit ffb5b685, y el export S3 original se elimino el 2026-10-17.

## Capacidades

- Generacion de texto y razonamiento de varios pasos, con modo thinking activado en la evaluacion (etiquetas think en la plantilla de chat).
- Razonamiento matematico de nivel competitivo: GSM8K 92,3 y MATH500 90,0 en el evaluador congelado.
- Generacion y evaluacion de codigo: CruxEval 72,75 y 68,1 en las dos metricas reportadas.
- Conocimiento general y profesional: MMLU-Pro 61,4 (subconjunto) y 60,8 (held-out); GPQA-D 47,3 en preguntas de nivel doctorado.
- Seguimiento de instrucciones: IFEval en modo estricto 81,8.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el modo thinking y el tope de generacion de 30.720 tokens son compatibles con flujos multi-paso.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio): no disponible; el repo solo incluye pesos de texto.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas de nivel MATH500 y GSM8K con alta precision (90,0 y 92,3 respectivamente), por lo que es adecuado para tutoria matematica, generacion de soluciones paso a paso y verificacion de ejercicios en plataformas educativas.
- Generacion de codigo y evaluacion de expresiones: con CruxEval en torno a 70, puede emplearse para completar funciones, razonar sobre ejecucion de fragmentos y generar tests, integrándose en pipelines de revision de codigo.
- Respuesta a preguntas tecnicas y cientificas: GPQA-D 47,3 y MMLU-Pro en torno a 61 lo situan como candidato para asistentes de documentacion tecnica y QA sobre dominios especializados, siempre con verificacion humana.
- Seguimiento de instrucciones en produccion: IFEval estricto 81,8 permite usarlo en tareas de transformacion de texto con formato fijo (extraccion, reescritura, clasificacion con plantilla) donde el cumplimiento de restricciones es critico.
- Experimentacion en fusion de modelos: al ser un artefacto de merging reproducible con receta, evaluador congelado e informe de GPU-horas, sirve como referencia para investigar tecnicas TIES, densidad de poda y seleccion de donantes en modelos MoE de gran tamano.
- Despliegue con contexto largo: la ventana de 32.768 tokens evaluada permite procesar documentos extensos, contratos o informes completos en una sola pasada para resumen y extraccion de entidades.
- Base para fine-tuning posterior: al estar bajo Apache 2.0 y en safetensors estandar, puede adaptarse con LoRA o QLoRA a dominios verticales (legal, sanitario, financiero) partiendo de un checkpoint ya alineado con RLVR.

## Benchmarks y rendimiento

Resultados reportados en la model card con evaluador congelado Evalchemy (commit ae362881), vLLM sobre 8x H100, contexto de 32.768 tokens, tope de generacion de 30.720, thinking on, muestreo sin semilla a temperatura 1.0:

| Benchmark | Resultado |
|---|---|
| CruxEval | 72,75 / 68,1 |
| MMLU-Pro (subconjunto) | 61,4 |
| MMLU-Pro (held-out) | 60,8 |
| GSM8K | 92,3 |
| MATH500 | 90,0 |
| GPQA-D | 47,3 |
| IFEval (instruction-strict) | 81,8 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni desgloses por categoria dentro de cada benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud, 67.078.882.816 parametros en bf16 requieren aproximadamente 134 GB de VRAM solo para pesos, mas cache KV y overhead; en cuantizacion de 8 bits rondaria 67 GB y en 4 bits unos 34 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: la evaluacion se realizo en 8x H100, lo que indica que el checkpoint en precision completa esta pensado para nodos multi-GPU de centro de datos (H100, A100 80GB, H200). Para una sola GPU de 80 GB no cabe en bf16 sin cuantizar.
- Cabe en GPU de consumo: no en bf16. Solo seria viable en GPUs de consumo con cuantizaciones de 4 bits agresivas y offloading, no soportadas oficialmente en el repo.
- Opciones de despliegue: vLLM es el motor usado en la evaluacion oficial; llama.cpp, Ollama y TGI no estan documentados para este checkpoint y requeririan conversion a GGUF no publicada.
- Latencia y throughput: no disponibles. La model card solo reporta el tiempo de la fusion (68 minutos en CPU), no metricas de inferencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A nivel estructural, el modelo se situa en la categoria de MoE de gran tamano con pocos parametros activos (67B totales, aproximadamente 2B activos), lo que lo hace computacionalmente mas cercano a modelos de 2-3B en coste por token pero con la calidad de un modelo mucho mayor. La comparacion con alternativas como Qwen, Mixtral o DeepSeek-MoE requeriria ejecutar el mismo evaluador congelado sobre ellas, algo que no se ha publicado.

| Criterio | Snowball-67B-A2B-TIES | Alternativas |
|---|---|---|
| Parametros totales | 67,08B | no disponible |
| Parametros activos | aproximadamente 2B | no disponible |
| Contexto | 32.768 tokens (evaluacion) | no disponible |
| Licencia | Apache 2.0 | no disponible |
| Formato | safetensors | no disponible |

## Limitaciones y advertencias

- No es un modelo entrenado: es una fusion TIES de pesos sin entrenamiento posterior, por lo que su comportamiento depende enteramente de los checkpoints donantes y del ancla; no hay garantia de que la fusion preserve todas las capacidades de cada experto.
- Riesgo de alucinacion: como todo modelo generativo, puede producir contenido plausible pero incorrecto; los benchmarks no eliminan este riesgo en produccion.
- Idiomas soportados no documentados: no se puede asumir un rendimiento multilingue solido sin evaluacion propia.
- Contexto: los 32.768 tokens son el contexto de evaluacion, no necesariamente el contexto nativo de entrenamiento; superar ese limite puede degradar la calidad.
- Licencia Apache 2.0: permite uso comercial, pero el autor pide cumplimiento de la ley aplicable y uso etico y responsable; no hay restricciones adicionales documentadas.
- Procedencia: el export S3 original se elimino el 2026-10-17 y los pesos se verificaron por sha256 contra el commit ffb5b685; cualquier reexportacion debe comprobar esa integridad.
- Adopcion muy baja (24 descargas, 0 likes): no hay validacion independiente de los resultados reportados ni comunidad que haya reproducido las evaluaciones.
- No hay cuantizaciones oficiales ni soporte documentado fuera de vLLM, lo que limita el despliegue en entornos con GPUs de menor capacidad.
- El modo de evaluacion usa thinking on y muestreo sin semilla a temperatura 1.0, una configuracion que puede no ser la optima para todas las tareas de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-athena/Snowball-67B-A2B-Merge-TIES-d0.5
- Modelo base: https://huggingface.co/open-athena/Snowball-67B-A2B-10T-Mixed-RLVR-Sync-Step92
- Commit del modelo base usado: https://huggingface.co/open-athena/Snowball-67B-A2B-10T-Mixed-RLVR-Sync-Step92/tree/fdc3c3c5fff489d3fb04dcbc2387c179b1bf3fab
- Informe del experimento (issue Marin #9984): https://github.com/marin-community/marin/issues/9984
- Comentario con resultados y contabilidad de GPU-horas: https://github.com/marin-community/marin/issues/9984#issuecomment-6144923850
- Evaluador Evalchemy (commit ae362881): https://github.com/marin-community/evalchemy/commit/ae362881cf53f869a6ad52c8a59fa17343c0b5f8
- Herramientas de weight merging de Marin (PR #9974): https://github.com/marin-community/marin/pull/9974
