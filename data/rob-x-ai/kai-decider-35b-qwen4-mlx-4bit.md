# rob-x-ai/kai-decider-35b-qwen4-MLX-4bit

## Resumen

kai-decider-35b-qwen4-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo de decisión kai-decider-35b-qwen4, desarrollado por el autor rob-x-ai a partir del modelo base de kroonen-ai. No es un modelo generativo al uso: se trata de un modelo de clasificación de texto especializado en responder preguntas tipadas (`choice`, `noul`, `score`) sobre un estado estructurado, devolviendo probabilidades calibradas para cada opción a partir de la distribución del siguiente token sobre las etiquetas de las opciones. Está pensado para tomar decisiones auditables en flujos de negocio, no para conversar.

La conversión se realizó con mlx-lm en el commit `7b35ab5`, correspondiente al pull request #2140, que añade soporte para la arquitectura Qwen4 MoE y que aún no está fusionado en la rama principal. Los pesos se cuantizaron de forma afina con tamaño de grupo 64, dando un repositorio de 31,3 GB. El dato de safetensors indica 55.518.000.128 parámetros totales, aunque la nomenclatura del modelo ("35b") y la arquitectura MoE sugieren que el número de parámetros activos por token es sustancialmente menor; el desglose de parámetros activos no está disponible en la información proporcionada.

Su relevancia es doble: por un lado, demuestra el soporte de MLX para arquitecturas MoE recientes (Qwen4) en Apple Silicon, aunque la validación reportada se hizo en un backend CUDA de MLX con una RTX PRO 6000, no en hardware Apple; por otro, expone una pérdida de fidelidad medible frente al modelo bf16 en preguntas de tipo "typed decisions" (75,0 % de acuerdo en la opción superior, frente al 88,0 % de la conversión a 8 bits), lo que lo convierte en una opción de compromiso entre tamaño y precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (mezcla de expertos), conversión MLX |
| Parametros totales | 55.518.000.128 (según safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afina, tamaño de grupo 64 |
| Idiomas soportados | en (inglés) |
| Licencia | muse-spark-open (licencia "other", enlace en el repositorio) |
| Formato de pesos | safetensors (MLX), cuantización 4-bit |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de la familia Qwen4, según la etiqueta `qwen4_moe` y el soporte añadido en el pull request #2140 de mlx-lm. La conversión a MLX no reentrena ni modifica el comportamiento del modelo: únicamente cuantiza los pesos lineales a 4 bits con cuantización afina y grupo de 64, y adapta el grafo para ejecutarse con mlx-lm. El modelo resultante conserva la cabeza de decisión del original, que lee los logits de las etiquetas de opción en la posición del token anterior a cada marca (`marks`) y aplica temperaturas de calibración por tipo de pregunta definidas en `decision.json`: `choice` 0,973, `noul` 1,0 y `score` 0,91.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada; la model card remite explícitamente a la ficha de kroonen-ai/kai-decider-35b-qwen4. Sí se documenta el proceso de descontaminación de benchmarks: antes del entrenamiento, cada fila de entrenamiento se comparó contra todos los ítems de los benchmarks públicos reportados (Typed Decisions, OpenDecisions, JevBench en sus niveles públicos, DecisionPivot, BEV y la suite Decision Index 0.3) mediante hash exacto, MinHash de 5-gramas de caracteres con umbral 0,7 y coincidencia de secuencias de 13 palabras; se descartaron 45.385 filas. Persiste solapamiento a nivel de fuente con otros conjuntos de datos públicos de los que se construyen esos benchmarks.

## Capacidades

- Clasificación de decisiones tipadas: responde preguntas de tipo `choice` (probabilidad por criterio), `noul` (probabilidad de verdadero) y `score` (probabilidad por nivel y valor esperado).
- Lectura de estado estructurado: acepta un estado en formato JSON (por ejemplo, datos de facturación) y formula las preguntas contra ese estado.
- Salida probabilística calibrada: devuelve distribuciones de probabilidad, no texto libre, lo que permite umbrales y auditoría.
- Razonamiento sobre criterios definidos por el usuario: los criterios de cada opción se pasan en la petición, de modo que el modelo no requiere reentrenamiento para nuevas taxonomías.
- Procesamiento por lotes de preguntas: `prepare_inputs` genera varias preguntas por petición y el bucle de decisión las resuelve en una pasada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.
- No se documentan tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Clasificación de facturas y cuentas por cobrar: el modelo recibe un estado con proveedor, importe, estado de pago y fecha de vencimiento, y devuelve la probabilidad de que la factura esté pagada, vencida o en borrador, además de un nivel de urgencia esperado. Es el ejemplo canónico de la model card y encaja porque la decisión es estructurada y auditable.
- Triaje de alertas financieras: con la pregunta `noul` "¿debería avisarse a finanzas?", el equipo puede fijar un umbral de probabilidad (por ejemplo, 0,8) para enrutar solo los casos de alta confianza a revisión humana, reduciendo falsos positivos.
- Enrutamiento de tickets de soporte: definiendo criterios como "incidente crítico", "petición de funcionalidad" o "consulta de facturación", el modelo asigna probabilidad a cada categoría sin necesidad de un clasificador entrenado a medida.
- Evaluación de riesgo en onboarding de clientes: a partir de un estado con datos KYC, el modelo puntúa niveles de riesgo (`score`) y permite priorizar expedientes según el valor esperado.
- Control de calidad en pipelines de datos: verificar si un registro cumple criterios de validez definidos en la petición, usando la salida probabilística como señal para descartar o marcar filas.
- Decisión sobre acciones de mantenimiento: con estado de sensores o partes de trabajo, decidir si una incidencia requiere intervención inmediata, esta semana o puede esperar, mediante la escala `score`.
- Automatización de revisiones de cumplimiento: comprobar si un documento cumple una lista de criterios legales pasados como `choice`, con probabilidad por criterio para justificar la decisión.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan esta conversión 4-bit con el modelo bf16 original, usando las mismas preguntas y evaluando el acuerdo en la opción superior y la precisión. La validación se ejecutó con mlx-lm sobre el backend CUDA de MLX (MLX 0.32.5, una RTX PRO 6000), no en Apple Silicon.

| Benchmark | Preguntas | Acuerdo con bf16 | Brecha media de probabilidad | Precisión 4-bit | Precisión bf16 |
|---|---|---|---|---|---|
| OpenDecisions | 40 | 100 % | 0,019 | no disponible | no disponible |
| JevBench | 40 | 100 % | 0,025 | no disponible | no disponible |
| Typed Decisions | 200 | 75,0 % | 0,190 (máx. 0,67) | 0,590 | 0,665 |

El modelo base bf16 obtiene una puntuación de decisión de 82,09 en el conjunto de test reservado, frente a 75,19 de su modelo base. La model card indica que la conversión a 8 bits es preferible para preguntas de tipo typed decisions: 88,0 % de acuerdo y precisión 0,620. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, y no procede extrapolarlos.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 31,3 GB en pesos de 4 bits; se necesita al menos esa cantidad de memoria unificada o VRAM, más overhead de activaciones y caché KV. Con contexto largo, el requisito crece de forma proporcional al contexto.
- GPU recomendadas: la validación se hizo con una RTX PRO 6000 (48 GB o más según variante), suficiente para los pesos completos. En Apple Silicon, se requiere un equipo con memoria unificada de 32 GB o superior; 64 GB o más es recomendable para contexto amplio.
- ¿Cabe en GPU de consumo? En una RTX 4090 (24 GB) no caben los 31,3 GB de pesos sin descarga parcial a CPU o cuantización adicional; en una RTX 5090 (32 GB) el margen es muy ajustado. En Mac con 32 GB unificados es posible con contexto corto.
- Opciones de despliegue: mlx-lm (requiere el commit `7b35ab5` del PR #2140, aún sin fusionar) para MLX; para el modelo base o la conversión GGUF, llama.cpp y Ollama (repositorio `rob-x-ai/kai-decider-35b-qwen4-GGUF`); el modelo bf16 original se ejecuta con transformers (>= 5.26) y su código de decisión. No se documenta soporte de vLLM ni TGI para esta conversión.
- Latencia y throughput: no disponibles. La model card no reporta tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Contexto | Precisión typed decisions | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| rob-x-ai/kai-decider-35b-qwen4-MLX-4bit | 55.518.000.128 totales (activos no disponibles) | 4 bits, grupo 64 | no disponible | 0,590 (75,0 % acuerdo con bf16) | muse-spark-open | MLX, 31,3 GB |
| rob-x-ai/kai-decider-35b-qwen4-MLX-8bit | mismo modelo base | 8 bits | no disponible | 0,620 (88,0 % acuerdo con bf16) | muse-spark-open | MLX |
| kroonen-ai/kai-decider-35b-qwen4 (bf16) | mismo modelo base | bf16 | no disponible | 0,665 | muse-spark-open | safetensors, transformers |
| rob-x-ai/kai-decider-35b-qwen4-GGUF | mismo modelo base | GGUF (varias) | no disponible | no disponible | muse-spark-open | llama.cpp, Ollama |

La comparación con modelos de decisión de otros autores no está disponible en la información proporcionada. La alternativa más directa dentro del mismo ecosistema es la conversión a 8 bits, que sacrifica tamaño a cambio de mayor fidelidad.

## Limitaciones y advertencias

- Pérdida de fidelidad en typed decisions: con 4 bits el acuerdo con el modelo bf16 cae al 75,0 % y la precisión baja de 0,665 a 0,590; para este tipo de preguntas la model card recomienda la conversión a 8 bits.
- Dependencia de código no fusionado: requiere el commit `7b35ab5` del PR #2140 de mlx-lm, que añade Qwen4 MoE y no está en la rama principal; esto implica riesgo de rotura en actualizaciones y dificulta el despliegue estándar.
- Validación en hardware distinto al objetivo: las pruebas se hicieron en el backend CUDA de MLX con una RTX PRO 6000, no en Apple Silicon, por lo que el rendimiento en Mac no está verificado por el autor.
- Idiomas: solo inglés; no hay soporte multilingüe documentado.
- Es un modelo de decisión, no un chatbot: no genera texto libre ni mantiene conversaciones; su salida son probabilidades sobre etiquetas predefinidas.
- Riesgo de calibración fuera de distribución: las temperaturas de calibración son fijas por tipo de pregunta; estados o criterios muy distintos a los de entrenamiento pueden degradar la calibración.
- Solapamiento de fuentes en entrenamiento: aunque se eliminaron 45.385 filas duplicadas de benchmarks, el mix de entrenamiento contiene ejemplos de otros conjuntos públicos de los que se construyen esos benchmarks, lo que puede inflar ligeramente las métricas reportadas.
- Licencia restrictiva: la licencia muse-spark-open es de tipo "other"; debe revisarse el archivo LICENSE-MUSE-SPARK-OPEN.md antes de cualquier uso comercial, y no se garantiza permiso de uso comercial en la información disponible.
- Sesgos: no se documentan análisis de sesgo en la información proporcionada.
- Contexto máximo: no disponible, lo que impide planificar despliegues con estados muy extensos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rob-x-ai/kai-decider-35b-qwen4-MLX-4bit
- Modelo base bf16: https://huggingface.co/kroonen-ai/kai-decider-35b-qwen4
- Resultados del modelo base: https://huggingface.co/kroonen-ai/kai-decider-35b-qwen4#results
- Conversión GGUF: https://huggingface.co/rob-x-ai/kai-decider-35b-qwen4-GGUF
- Conversión MLX 8 bits: https://huggingface.co/rob-x-ai/kai-decider-35b-qwen4-MLX-8bit
- Licencia muse-spark-open: https://huggingface.co/rob-x-ai/kai-decider-35b-qwen4-MLX-4bit/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Pull request de mlx-lm con soporte Qwen4 MoE: https://github.com/ml-explore/mlx-lm/pull/2140
- Commit de mlx-lm usado en la conversión: https://github.com/ml-explore/mlx-lm/commit/7b35ab57159442082a64f0a8282ea61b4940cd17
