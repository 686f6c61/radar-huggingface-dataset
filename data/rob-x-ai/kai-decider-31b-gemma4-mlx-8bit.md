# rob-x-ai/kai-decider-31b-gemma4-MLX-8bit

## Resumen
kai-decider-31b-gemma4-MLX-8bit es una conversión a formato MLX (Apple silicon) del modelo de decisión kroonen-ai/kai-decider-31b-gemma4, cuantizada a 8 bits en aritmética afín con tamaño de grupo 64. Lo publica el usuario rob-x-ai y está construido sobre una base Gemma 4 de aproximadamente 30.700 millones de parámetros. No es un modelo generativo de texto al uso: es un modelo de decisión que lee un estado estructurado y una serie de preguntas tipadas (elección entre criterios, booleana y puntuación por niveles) y devuelve una probabilidad para cada opción, extraída de la distribución del siguiente token sobre las etiquetas de las opciones.

El modelo resuelve el problema de convertir información estructurada (por ejemplo, el estado de una factura) en decisiones calibradas y auditables, en lugar de generar texto libre. Es relevante para pipelines de automatización de decisiones donde se necesita una probabilidad por opción y no una respuesta en lenguaje natural. La conversión MLX está pensada para ejecutarse en Apple silicon, aunque el autor indica que la validación se hizo sobre el backend CUDA de MLX, no sobre hardware Apple.

La ficha se centra en esta variante cuantizada de 8 bits, que ocupa 32,6 GB en el repositorio. Existen otras distribuciones del mismo modelo base (safetensors bf16, GGUF para Ollama y llama.cpp, y MLX 4 bits) publicadas por los mismos autores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma 4), adaptada a modelo de decisión por clasificación sobre etiquetas |
| Parametros totales | 30.697.345.280 (30,7 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afín, tamaño de grupo 64 (MLX); existen variantes bf16 y MLX 4 bits |
| Idiomas soportados | en (inglés) |
| Licencia | muse-spark-open (licencia "other") |
| Formato de pesos | safetensors en formato MLX (librería mlx-lm) |

## Arquitectura y entrenamiento
La arquitectura subyacente es un transformer Gemma 4 de unos 30.700 millones de parámetros, reconvertido a un modelo de decisión. En lugar de generar texto, el modelo construye prompts a partir de un estado y de preguntas tipadas (`choice`, `noul`, `score`) usando `decision.json` y `decision_template.jinja`, y lee la probabilidad de cada opción desde los logits del token anterior a cada marca de etiqueta. Las probabilidades se calibran con temperaturas por tipo de pregunta indicadas en `decision.json` (`choice` 1,02, `noul` 0,938, `score` 0,88).

La model card no detalla el volumen de tokens de entrenamiento ni la composición exacta del dataset, más allá de indicar que los detalles de datos y exposición a benchmarks son los mismos que los del modelo base kroonen-ai/kai-decider-31b-gemma4. Sí se documenta un proceso de descontaminación: antes del entrenamiento se comprobó cada fila de entrenamiento contra todos los ítems de los benchmarks públicos (Typed Decisions, OpenDecisions, JevBench, DecisionPivot, BEV y la suite Decision Index 0.3), mediante hash exacto, MinHash de 5-gramas de caracteres con umbral 0,7 y coincidencia de secuencias de 13 palabras; se descartaron 45.385 filas. Se reconoce solapamiento a nivel de fuente con datasets públicos como ARC o Aegis 2.0.

La conversión a MLX 8 bits se realizó con `mlx_lm.convert --quantize --q-bits 8 --q-group-size 64` sobre el commit `3c5fda5` de mlx-lm. El autor validó la conversión sobre el backend CUDA de MLX (MLX 0.32.5, una RTX PRO 6000), no sobre Apple silicon.

## Capacidades
- Clasificación de decisión con preguntas tipadas: `choice` (probabilidad por criterio), `noul` (probabilidad de verdadero) y `score` (probabilidad por nivel y valor esperado).
- Salida de probabilidades calibradas por tipo de pregunta, apta para umbrales y ranking de opciones.
- Lectura de estados estructurados (por ejemplo, objetos JSON con campos como importe, fecha de vencimiento o estado de pago) para alimentar la decisión.
- Integración con el ecosistema transformers a través de `DecisionConfig`, `label_token_ids` y `process_scores`.
- Ejecución en Apple silicon mediante mlx-lm (objetivo de la conversión), con validación reportada en backend CUDA de MLX.
- No se documentan capacidades de generación de texto libre, tool calling, agentes, visión ni audio en la información disponible.
- Soporte multilingüe limitado al inglés según la etiqueta de idioma.

## Casos de uso
- Automatización de cuentas por pagar: dado el estado de una factura (proveedor, importe, vencimiento, pagada o no), el modelo devuelve la probabilidad de cada estado (pagada, vencida, borrador) y una puntuación de urgencia, lo que permite priorizar cobros y alertas de finanzas.
- Triaje de incidencias: con un estado que describa un ticket, el modelo asigna probabilidad a cada categoría y calcula si debe alertarse a un equipo, útil para enrutamiento automático con umbrales configurables.
- Moderación y clasificación de contenido: usando preguntas `noul` y `choice`, se obtiene la probabilidad de que un ítem cumpla cada criterio, lo que facilita políticas de decisión auditables.
- Scoring de riesgo en pipelines de crédito o seguros: la pregunta de tipo `score` devuelve la probabilidad de cada nivel y su valor esperado, aprovechable para ranking de solicitudes.
- Validación de datos estructurados: el modelo puede evaluar si un registro JSON cumple criterios definidos, integrándose en validadores previos a la escritura en base de datos.
- Decisiones en local sobre Apple silicon: al estar en formato MLX 8 bits, puede desplegarse en estaciones de trabajo Mac para prototipado de sistemas de decisión sin depender de servicios en la nube.
- Investigación en calibración: las temperaturas por tipo de pregunta y la salida probabilística lo hacen útil para estudiar calibración y comparar contra el modelo base bf16.

## Benchmarks y rendimiento
La model card reporta la validación de la conversión MLX 8 bits frente a los resultados del modelo bf16 en transformers, con las mismas preguntas:

| Benchmark | Acuerdo en opción superior | Brecha media de probabilidad | Precisión MLX 8 bits vs bf16 |
|---|---|---|---|
| OpenDecisions (40) | 100% | 0,005 | no disponible |
| JevBench (40) | 100% | 0,005 | no disponible |
| Typed Decisions (200) | 97,5% | 0,048 (máxima 0,33) | 0,670 vs 0,675 |

Además, se indica que la puntuación de decisión del modelo bf16 en el conjunto de test retenido es 84,04, frente a 78,82 de su modelo base. No se han publicado en la información disponible resultados desglosados por familia ni comparativas con otros modelos de decisión.

## Requisitos de hardware
- VRAM estimada: los pesos en 8 bits ocupan 32,6 GB en el repositorio; la inferencia requiere al menos ese espacio más overhead de activaciones y caché.
- GPU recomendadas: el autor validó sobre una NVIDIA RTX PRO 6000; por tamaño, cabría en A100 80 GB, H100 80 GB y GPUs profesionales con 48 GB o más.
- GPU de consumo: no cabe en GPUs consumer de 24 GB (RTX 4090, 3090) en esta cuantización de 8 bits; sería necesaria la variante MLX 4 bits o GGUF más agresiva.
- Apple silicon: es el destino previsto del formato MLX, aunque la validación reportada se hizo en CUDA; se requiere memoria unificada suficiente (del orden de 40 GB o más para 8 bits).
- Opciones de despliegue: mlx-lm (commit `3c5fda5`), transformers >= 5.26 con el módulo `transformers.decision`; para otras plataformas existen GGUF (Ollama, llama.cpp) y safetensors bf16.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| rob-x-ai/kai-decider-31b-gemma4-MLX-8bit | 30,7 mil millones | no disponible | MLX safetensors 8 bits | muse-spark-open | Conversión MLX 8 bits, validada en CUDA |
| kroonen-ai/kai-decider-31b-gemma4 | 30,7 mil millones | no disponible | safetensors bf16 | muse-spark-open | Modelo base, puntuación de decisión 84,04 |
| rob-x-ai/kai-decider-31b-gemma4-MLX-4bit | 30,7 mil millones | no disponible | MLX safetensors 4 bits | muse-spark-open | Variante más ligera para Apple silicon |
| rob-x-ai/kai-decider-31b-gemma4-GGUF | 30,7 mil millones | no disponible | GGUF | muse-spark-open | Para Ollama y llama.cpp |

No se dispone de comparativas con modelos de decisión de otros autores en la información proporcionada.

## Limitaciones y advertencias
- Modelo especializado en decisión: no es un generador de texto general y su uso fuera del esquema de preguntas tipadas no está soportado.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está documentado.
- Sesgos: no se documentan análisis de sesgo específicos; al derivar de un Gemma 4 y de datasets públicos, puede heredar sesgos de esas fuentes.
- Alucinación: al ser un clasificador probabilístico, el riesgo se traslada a decisiones mal calibradas; conviene fijar umbrales y revisar las probabilidades, no solo la opción superior.
- Licencia muse-spark-open: es una licencia "other" con términos propios; es imprescindible revisar el archivo LICENSE-MUSE-SPARK-OPEN.md antes de cualquier uso comercial.
- Validación en hardware: la conversión se comprobó en el backend CUDA de MLX, no en Apple silicon; el comportamiento en Mac no está verificado por el autor.
- Exposición a benchmarks: aunque se aplicó descontaminación (45.385 filas descartadas), persiste solapamiento a nivel de fuente con datasets públicos como ARC o Aegis 2.0, lo que puede inflar ligeramente las métricas.
- Dependencias frágiles: requiere una versión concreta de mlx-lm (commit `3c5fda5`) y transformers >= 5.26 con el módulo `decision`, lo que complica la reproducibilidad en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/rob-x-ai/kai-decider-31b-gemma4-MLX-8bit
- Modelo base bf16: https://huggingface.co/kroonen-ai/kai-decider-31b-gemma4
- Resultados del modelo base: https://huggingface.co/kroonen-ai/kai-decider-31b-gemma4#results
- Variante GGUF: https://huggingface.co/rob-x-ai/kai-decider-31b-gemma4-GGUF
- Variante MLX 4 bits: https://huggingface.co/rob-x-ai/kai-decider-31b-gemma4-MLX-4bit
- Licencia muse-spark-open: https://huggingface.co/rob-x-ai/kai-decider-31b-gemma4-MLX-8bit/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Repositorio mlx-lm (commit de conversión): https://github.com/ml-explore/mlx-lm/commit/3c5fda5c25b7a0822fbd5db7d4b9223a6f9a18ca
