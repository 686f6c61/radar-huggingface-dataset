# rob-x-ai/kai-decider-31b-gemma4-MLX-8bit

## Resumen

kai-decider-31b-gemma4 MLX 8-bit es una conversión cuantizada a 8 bits del modelo kroonen-ai/kai-decider-31b-gemma4, publicada por rob-x-ai para su ejecución en Apple silicon mediante la librería MLX. Se trata de un modelo de decisión: no genera texto libre, sino que lee un estado estructurado (por ejemplo, un JSON con datos de negocio) y un conjunto de preguntas tipadas (`choice`, `noul`, `score`) y devuelve una probabilidad calibrada para cada opción, extraída de la distribución del siguiente token sobre las etiquetas de cada opción. Está construido sobre la arquitectura Gemma 4 y cuenta con 30.697.345.280 parámetros totales según los safetensors del repositorio.

El modelo resuelve el problema de convertir un LLM generativo en un clasificador probabilístico estructurado y calibrado, sin necesidad de post-procesar texto libre. Cada tipo de pregunta tiene su propia temperatura de calibración en `decision.json` (`choice` 1.02, `noul` 0.938, `score` 0.88), de modo que las salidas son directamente utilizables en sistemas de decisión automatizados: alertas, puntuaciones de urgencia, elección entre criterios mutuamente excluyentes.

Es relevante ahora porque demuestra un patrón de uso de LLMs como motores de decisión deterministas y auditables, con prompts construidos a partir de plantillas Jinja (`decision_template.jinja`) y una API específica de transformers (`pipeline("decision")`). La conversión MLX 8-bit permite ejecutar un modelo de 31B en hardware Apple con un peso de 32,6 GB, y el autor verificó la fidelidad de la cuantización frente al modelo bf16 original en benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 4 (modelo de decisión) |
| Parametros totales | 30.697.345.280 (30,7B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afín, group size 64 (MLX); existen variantes 4-bit MLX y GGUF |
| Idiomas soportados | inglés (en) |
| Licencia | muse-spark-open (license: other) |
| Formato de pesos | safetensors (MLX, 8-bit); repo de 32,6 GB |

## Arquitectura y entrenamiento

El modelo base es kroonen-ai/kai-decider-31b-gemma4, construido sobre la arquitectura Gemma 4 de Google. La conversión a MLX se realizó con `mlx_lm.convert --quantize --q-bits 8 --q-group-size 64` usando mlx-lm en el commit `3c5fda5`. El modelo no emplea decodificación generativa para responder: en lugar de ello, ejecuta un forward pass sobre los prompts construidos por `transformers.decision`, localiza los logits de las etiquetas en el token anterior a cada marca (`marks - 1`) y aplica `process_scores` con las temperaturas de calibración por tipo de pregunta definidas en `decision.json`.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; la model card remite explícitamente a la del modelo base para estos datos. Sí se documenta el proceso de descontaminación de benchmarks: antes del entrenamiento, cada fila se comparó contra todos los ítems de los benchmarks públicos (Typed Decisions, OpenDecisions, JevBench, DecisionPivot, BEV y el suite Decision Index 0.3) mediante hash exacto, MinHash de near-duplicates (5-gramas de caracteres, umbral 0.7) y coincidencia de secuencias de 13 palabras, eliminando 45.385 filas. Persiste solapamiento a nivel de fuente con datasets públicos como ARC, Aegis 2.0, Amazon ESCI, Amazon reviews, BANKING77 y CLINC150.

## Capacidades

- Clasificación probabilística estructurada: devuelve una probabilidad por cada opción de una pregunta tipada, no texto libre.
- Preguntas de tipo `choice`: probabilidad de cada criterio definido por el usuario.
- Preguntas de tipo `noul`: probabilidad de que una afirmación sea verdadera (salida binaria calibrada).
- Preguntas de tipo `score`: probabilidad de cada nivel y valor esperado de la puntuación.
- Lectura de estados estructurados (JSON) como entrada, incluyendo campos anidados.
- Calibración por temperatura específica de cada tipo de pregunta.
- Integración con `transformers.decision` (DecisionConfig, label_token_ids, process_scores) y con el pipeline `decision`.
- Ejecución en Apple silicon mediante MLX, con backend CUDA verificado por el autor.
- No soporta generación de texto libre, tool calling ni razonamiento multi-paso como capacidades documentadas.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Gestión de facturas y cuentas por cobrar: el modelo recibe un JSON con datos de la factura (proveedor, importe, estado de pago, fecha de vencimiento) y devuelve la probabilidad de cada estado (`paid`, `overdue`, `draft`), la probabilidad de alertar a finanzas (`noul`) y una puntuación de urgencia (`score`). Es adecuado porque las salidas son probabilidades calibradas directamente consumibles por reglas de negocio.
- Enrutamiento de tickets de soporte: a partir del texto y metadatos de un ticket, el modelo puede puntuar la probabilidad de cada categoría de intent, integrándose en un sistema de triaje que use umbrales de confianza.
- Sistemas de alerta con umbral configurable: la salida `noul` permite fijar un umbral de probabilidad (por ejemplo, 0.8) para disparar alertas automáticas, con la ventaja de que la calibración por temperatura hace que las probabilidades sean interpretables.
- Puntuación de riesgo o prioridad: las preguntas tipo `score` devuelven el valor esperado de una escala ordinal (por ejemplo, "puede esperar", "esta semana", "hoy", "ahora"), útil en colas de trabajo con priorización dinámica.
- Validación de estados de negocio en pipelines de datos: el modelo puede actuar como verificador probabilístico de que un registro JSON cumple ciertas condiciones, sustituyendo reglas frágiles por una evaluación aprendida y calibrada.
- Evaluación de políticas y criterios: dado un estado y un conjunto de criterios mutuamente excluyentes definidos por el usuario, el modelo devuelve la distribución de probabilidad sobre ellos, lo que permite auditar decisiones y detectar ambigüedad cuando la distribución es plana.
- Prototipado en estaciones de trabajo Apple: gracias a la conversión MLX 8-bit (32,6 GB), equipos con Apple silicon de gama alta pueden ejecutar el modelo localmente para pruebas de integración sin depender de GPUs de datacenter.

## Benchmarks y rendimiento

El autor reporta una comparación de la conversión MLX 8-bit frente al modelo bf16 original en transformers, con las mismas preguntas, ejecutada con mlx-lm sobre el backend CUDA de MLX (MLX 0.32.5, una RTX PRO 6000):

| Benchmark | Preguntas | Concordancia opción superior | Brecha media de probabilidad | Precisión MLX 8-bit vs bf16 |
|---|---|---|---|---|
| OpenDecisions | 40 | 100% | 0.005 | no disponible |
| JevBench | 40 | 100% | 0.005 | no disponible |
| Typed Decisions | 200 | 97,5% | 0.048 (máx. 0.33) | 0.670 vs 0.675 |

No se han publicado en la información disponible resultados absolutos del modelo base en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM/espacio: el repo pesa 32,6 GB en safetensors 8-bit; se necesita al menos esa cantidad de memoria unificada o VRAM, más overhead de ejecución.
- Apple silicon: es el destino principal de la conversión MLX; requiere un Mac con memoria unificada suficiente (configuraciones de 48 GB o 64 GB en adelante son las adecuadas para 32,6 GB de pesos más contexto).
- GPU CUDA: el autor verificó la conversión con mlx-lm sobre el backend CUDA de MLX en una RTX PRO 6000; no se documentan pruebas en otras GPUs.
- Consumer GPU: no cabe en GPUs de consumo con 24 GB o menos en 8 bits; sería necesario recurrir a la variante 4-bit MLX o a GGUF con cuantización más agresiva.
- Opciones de despliegue: mlx-lm (commit `3c5fda5`), transformers >= 5.26 con `pipeline("decision")`, y para otras plataformas los formatos alternativos GGUF (Ollama, llama.cpp) y MLX 4-bit.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kai-decider-31b-gemma4 MLX 8-bit (este) | 30,7B | no disponible | safetensors MLX 8-bit | muse-spark-open | Hugging Face |
| kroonen-ai/kai-decider-31b-gemma4 (base bf16) | 30,7B | no disponible | safetensors bf16 | muse-spark-open | Hugging Face |
| rob-x-ai/kai-decider-31b-gemma4-MLX-4bit | 30,7B | no disponible | safetensors MLX 4-bit | muse-spark-open | Hugging Face |
| rob-x-ai/kai-decider-31b-gemma4-GGUF | 30,7B | no disponible | GGUF | muse-spark-open | Hugging Face |

No se dispone de información sobre modelos de decisión comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en decisión: no está pensado para generación de texto libre, chat ni razonamiento abierto; usarlo fuera de su pipeline de decisión produce resultados no validados.
- Solo inglés: la model card declara únicamente el idioma `en`; el rendimiento en otros idiomas no está documentado.
- Licencia `muse-spark-open` (license: other): es necesario revisar el archivo LICENSE-MUSE-SPARK-OPEN.md antes de cualquier uso comercial; no es una licencia OSI estándar.
- Solapamiento de fuentes con benchmarks: aunque se eliminaron 45.385 filas duplicadas, el conjunto de entrenamiento comparte datasets de origen con benchmarks públicos (ARC, BANKING77, CLINC150, etc.), lo que puede inflar ligeramente las métricas reportadas.
- Verificación de la cuantización realizada en backend CUDA, no en Apple silicon: el autor no probó la conversión en hardware Apple, por lo que el comportamiento en Mac puede diferir.
- Precisión absoluta moderada en Typed Decisions (0.670): no es un modelo de clasificación de altísima precisión; requiere umbrales y validación en el dominio de aplicación.
- Riesgo de calibración dependiente del dominio: las temperaturas de calibración están fijadas por tipo de pregunta; distribuciones de entrada muy distintas a las de entrenamiento pueden descalibrar las probabilidades.
- Dependencia de versiones concretas: requiere mlx-lm en el commit `3c5fda5` y transformers >= 5.26; la API `transformers.decision` puede no estar disponible en versiones estándar publicadas.
- Sin datos de contexto documentados: se desconoce la longitud máxima de estado y preguntas que el modelo puede procesar, lo que limita la planificación de capacidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rob-x-ai/kai-decider-31b-gemma4-MLX-8bit
- Modelo base bf16: https://huggingface.co/kroonen-ai/kai-decider-31b-gemma4
- Conversión MLX 4-bit: https://huggingface.co/rob-x-ai/kai-decider-31b-gemma4-MLX-4bit
- Conversión GGUF: https://huggingface.co/rob-x-ai/kai-decider-31b-gemma4-GGUF
- Licencia muse-spark-open: https://huggingface.co/rob-x-ai/kai-decider-31b-gemma4-MLX-8bit/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Repositorio mlx-lm (commit usado): https://github.com/ml-explore/mlx-lm
