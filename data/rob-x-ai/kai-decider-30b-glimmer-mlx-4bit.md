# rob-x-ai/kai-decider-30b-glimmer-MLX-4bit

## Resumen

kai-decider-30b-glimmer MLX 4-bit es una conversión cuantizada a 4 bits del modelo de decisión kroonen-ai/kai-decider-30b-glimmer, publicada por rob-x-ai para su ejecución en Apple silicon mediante MLX. No es un modelo generativo al uso: es un modelo de decisión que lee un estado estructurado y un conjunto de preguntas tipadas (de elección, booleanas y de puntuación) y devuelve, para cada pregunta, una probabilidad sobre cada opción posible, extraída de la distribución del siguiente token sobre las etiquetas de las opciones. Está etiquetado como text-classification en el Hub y su pipeline real es el de decisión de transformers.

El modelo base cuenta con 27.854.780.928 parámetros (unos 27,9 mil millones, denominado comercialmente como 30B) y está entrenado principalmente en inglés. Esta versión MLX aplica una cuantización afín de 4 bits con tamaño de grupo 64, lo que reduce los pesos a 15,7 GB. Según la model card, la conversión se realizó con mlx-lm en el commit 3c5fda5 mediante el comando `mlx_lm.convert --quantize --q-bits 4 --q-group-size 64`.

La relevancia de esta ficha radica en que documenta un caso poco habitual: un modelo de decisión probabilístico, con calibración por tipo de pregunta, empaquetado para hardware Apple. La validación reportada se hizo en el backend CUDA de MLX sobre una RTX PRO 6000, no en silicio Apple, lo que conviene tener en cuenta antes de desplegarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de decisión, formato transformers/MLX) |
| Parámetros totales | 27.854.780.928 |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits afín, grupo 64 (esta versión); existe versión 8 bits MLX y GGUF |
| Idiomas soportados | Inglés (en) |
| Licencia | muse-spark-open (licencia personalizada, enlazada en el repo) |
| Formato de pesos | safetensors (MLX), GGUF disponible en repo aparte |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (tipo de transformer, número de capas, atención, etc.). Lo que sí se documenta es su funcionamiento: el modelo recibe un estado (por ejemplo, un JSON con datos de negocio) y preguntas tipadas de tres clases —`choice`, `noul` y `score`—, y produce probabilidades leyendo los logits de las etiquetas de opción en la posición del token previo a cada marca. Las probabilidades se calibran con temperaturas específicas por tipo de pregunta definidas en `decision.json`: 1.01 para `choice`, 0.856 para `noul` y 1.16 para `score`.

El entrenamiento se describe por referencia al modelo base kroonen-ai/kai-decider-30b-glimmer. La model card indica que los conjuntos de evaluación públicos (Typed Decisions, OpenDecisions, JevBench, DecisionPivot, BEV y la suite Decision Index 0.3) se usaron solo para evaluación, con un filtrado previo de solapamiento sobre cada fila de entrenamiento mediante hash exacto, MinHash de 5-gramas de caracteres con umbral 0,7 y cualquier secuencia compartida de 13 palabras; se descartaron 45.385 filas. Persiste solapamiento a nivel de fuente con datasets públicos como ARC y Aegis 2.0. No se detallan el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de decisiones probabilística: devuelve una distribución de probabilidad sobre las opciones de cada pregunta, no texto libre.
- Preguntas de elección (`choice`): probabilidad por cada criterio definido.
- Preguntas booleanas (`noul`): probabilidad de que la respuesta sea verdadera.
- Preguntas de puntuación (`score`): probabilidad por nivel y valor esperado.
- Procesamiento de estados estructurados (JSON) con campos de texto y numéricos.
- Inferencia en Apple silicon mediante MLX, con forward pass manual sobre mlx-lm.
- Integración con el pipeline `decision` de transformers (versión >= 5.26) para la construcción de prompts y lectura de respuestas.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, audio, tool calling ni agentes.

## Casos de uso

- Triaje de facturas y cuentas por cobrar: el modelo recibe el estado de una factura (proveedor, importe, estado de pago, vencimiento) y responde con la probabilidad de cada estado posible, además de si conviene alertar a finanzas y con qué urgencia; el ejemplo de la model card lo ilustra directamente.
- Enrutamiento de decisiones operativas: dado un estado de sistema o de pedido, asignar probabilidades a opciones de acción predefinidas para alimentar un motor de reglas o un orquestador que decida con umbrales.
- Puntuación de riesgo en flujos de aprobación: usar preguntas de tipo `score` para obtener un valor esperado de urgencia o riesgo y priorizar colas de trabajo.
- Clasificación documental con contexto estructurado: combinar campos JSON extraídos de un documento con preguntas de elección para categorizar el documento con probabilidades calibradas.
- Automatización de decisiones en local sobre Mac: al ser una conversión MLX de 15,7 GB, permite ejecutar el modelo en estaciones de trabajo Apple sin depender de la nube, útil para datos sensibles.
- Evaluación comparativa de modelos de decisión: sirve como referencia cuantizada para reproducir los resultados del modelo bf16 y medir la degradación por cuantización en tareas de decisión.
- Sistemas de alertas con umbral configurable: la salida probabilística de `noul` permite fijar el umbral de alerta según el coste de falsos positivos y negativos.

## Benchmarks y rendimiento

La model card reporta una comparación de esta conversión 4 bits frente al modelo bf16 en transformers, con las mismas preguntas:

| Benchmark | Preguntas | Coincidencia en opción top | Brecha media de probabilidad | Precisión 4-bit vs bf16 |
|---|---|---|---|---|
| OpenDecisions | 40 | 100% | 0,012 | No disponible |
| JevBench | 40 | 100% | 0,009 | No disponible |
| Typed Decisions | 200 | 91,0% | 0,059 (máx. 0,32) | 0,605 vs 0,610 |

Además, la model card indica que el modelo bf16 obtiene una puntuación de decisión de 84,11 en el conjunto de test reservado, frente a 72,93 de su modelo base. No se aportan resultados de MMLU, HumanEval ni GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- Peso de los pesos cuantizados: 15,7 GB (repo de 15,7 GB), por lo que la inferencia requiere al menos esa cantidad de memoria unificada más overhead.
- GPU Apple silicon: el formato es MLX, pensado para chips M-series con memoria unificada; se necesita un equipo con al menos 24-32 GB de memoria unificada para operar con margen.
- La validación reportada se hizo en una RTX PRO 6000 con el backend CUDA de MLX (MLX 0.32.5), no en Apple silicon, así que el rendimiento real en Mac no está documentado.
- Opciones de despliegue: mlx-lm (commit 3c5fda5) con transformers >= 5.26 y torch; para otros entornos existen la versión GGUF (Ollama, llama.cpp) y la versión 8 bits MLX en repos separados.
- Latencia y throughput: no disponibles.
- No se documenta compatibilidad con vLLM ni TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| rob-x-ai/kai-decider-30b-glimmer-MLX-4bit | 27,9B | No disponible | MLX safetensors 4-bit | muse-spark-open | Esta ficha; 15,7 GB |
| rob-x-ai/kai-decider-30b-glimmer-MLX-8bit | No disponible | No disponible | MLX 8-bit | muse-spark-open | Mayor precisión, mayor tamaño |
| rob-x-ai/kai-decider-30b-glimmer-GGUF | No disponible | No disponible | GGUF | muse-spark-open | Para Ollama y llama.cpp |
| kroonen-ai/kai-decider-30b-glimmer | No disponible | No disponible | safetensors bf16 | muse-spark-open | Modelo base sin cuantizar |

No se dispone de información sobre modelos de decisión alternativos de otros autores para una comparativa funcional.

## Limitaciones y advertencias

- Modelo especializado en decisión: no genera texto libre ni código; usarlo fuera de su pipeline produce resultados sin sentido.
- Solo inglés: no hay soporte multilingüe documentado.
- La validación de esta conversión se hizo en CUDA, no en Apple silicon; el comportamiento en MLX sobre Mac no está verificado por el autor.
- La cuantización a 4 bits introduce una brecha de probabilidad media de hasta 0,059 y una caída de precisión de 0,605 a 0,610 en Typed Decisions; en casos individuales la brecha llega a 0,32.
- Riesgo de calibración: las temperaturas por tipo de pregunta están fijadas en `decision.json`; alterarlas o ignorarlas cambia las probabilidades.
- Solapamiento a nivel de fuente con datasets públicos usados en benchmarks (ARC, Aegis 2.0, entre otros), lo que puede inflar resultados en dominios relacionados.
- Licencia muse-spark-open personalizada: es necesario revisar el archivo LICENSE-MUSE-SPARK-OPEN.md antes de cualquier uso comercial.
- Sin datos publicados sobre sesgos, alucinación (en el sentido generativo) ni límites de contexto.
- Repo con muy poca tracción (26 descargas, 1 like) y creado en diciembre de 2026; no hay garantía de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rob-x-ai/kai-decider-30b-glimmer-MLX-4bit
- Modelo base bf16: https://huggingface.co/kroonen-ai/kai-decider-30b-glimmer
- Versión GGUF: https://huggingface.co/rob-x-ai/kai-decider-30b-glimmer-GGUF
- Versión MLX 8 bits: https://huggingface.co/rob-x-ai/kai-decider-30b-glimmer-MLX-8bit
- Licencia: https://huggingface.co/rob-x-ai/kai-decider-30b-glimmer-MLX-4bit/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Resultados del modelo base: https://huggingface.co/kroonen-ai/kai-decider-30b-glimmer#results
- Repositorio mlx-lm (commit usado): https://github.com/ml-explore/mlx-lm
