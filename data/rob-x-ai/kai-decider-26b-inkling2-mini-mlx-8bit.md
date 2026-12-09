# rob-x-ai/kai-decider-26b-inkling2-mini-MLX-8bit

## Resumen

kai-decider-26b-inkling2-mini-MLX-8bit es una conversión a formato MLX con cuantización de 8 bits del modelo kroonen-ai/kai-decider-26b-inkling2-mini, un modelo de decisión de 26.388.559.360 parámetros (aproximadamente 26,4 mil millones) desarrollado sobre la arquitectura Inkling 2. Lo publica el usuario rob-x-ai y está pensado específicamente para Apple silicon mediante la librería MLX. No es un modelo generativo de texto al uso: es un modelo de clasificación y decisión que lee un estado estructurado y un conjunto de preguntas tipadas (`choice`, `noul`, `score`) y devuelve una probabilidad para cada opción, extraída de la distribución del siguiente token sobre las etiquetas de las opciones.

El modelo resuelve el problema de tomar decisiones calibradas sobre datos estructurados (por ejemplo, determinar el estado de una factura o la urgencia de una alerta) devolviendo probabilidades en lugar de texto libre. Su relevancia actual radica en que ofrece un pipeline de decisión con probabilidades calibradas por temperatura según el tipo de pregunta (0,979 para `choice`, 0,882 para `noul` y 1,07 para `score`), lo que facilita integrarlo en sistemas de automatización donde se necesita una confianza cuantificable.

Esta versión concreta está cuantizada a 8 bits con cuantización afín y tamaño de grupo 64, generando un repositorio de 28,4 GB. La conversión se realizó con mlx-lm en el commit `de9a97b`, a partir de una pull request (la número 2086) que añade soporte para Inkling 2 y que aún no está fusionada. La licencia es propietaria (muse-spark-open) y el único idioma declarado es el inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Inkling 2 (según la pull request de mlx-lm que añade su soporte) |
| Parámetros totales | 26.388.559.360 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits afín, tamaño de grupo 64 (también existe versión 4 bits y GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | muse-spark-open (other) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura es Inkling 2, un diseño que la pull request número 2086 de mlx-lm incorpora como nuevo tipo de modelo. La model card de esta conversión no detalla la estructura interna (si es transformer denso, MoE o híbrido), el número de tokens de entrenamiento ni la composición del dataset; remite explícitamente al modelo base kroonen-ai/kai-decider-26b-inkling2-mini para esa información. Un detalle técnico relevante es que el cargador de pesos de esa pull request lee los pesos de los expertos como bytes empaquetados NVFP4 (`.view(mx.uint32)`), mientras que en este checkpoint los expertos están en bf16; por ello la conversión limitó la vista a tensores uint8. La mención a "expertos" sugiere una arquitectura con componentes tipo mezcla de expertos, aunque el dato no se confirma de forma explícita.

En cuanto al entrenamiento, la model card indica que se siguen los mismos datos que el modelo base e incluye un apartado sobre exposición a benchmarks: antes del entrenamiento se comprobó cada fila de entrenamiento contra todos los ítems de los benchmarks públicos reportados (Typed Decisions, OpenDecisions, JevBench en sus niveles públicos, DecisionPivot, BEV y toda la suite pública Decision Index, edición 0.3), mediante hash exacto, MinHash de near-duplicates (5-gramas de caracteres, umbral 0,7) y cualquier secuencia compartida de 13 palabras. Se descartaron 45.385 filas. No se especifica si hubo RLHF o DPO.

## Capacidades

- Clasificación y decisión sobre estados estructurados: recibe un objeto `state` (por ejemplo, un JSON con datos de factura) y devuelve respuestas tipadas.
- Preguntas de tipo `choice`: devuelve la probabilidad de cada criterio definido por el usuario.
- Preguntas de tipo `noul`: devuelve la probabilidad de verdadero para una cuestión binaria.
- Preguntas de tipo `score`: devuelve la probabilidad de cada nivel y su valor esperado.
- Probabilidades calibradas mediante temperaturas por tipo en `decision.json`.
- Procesamiento por lotes de preguntas mediante `config.prepare_inputs`.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso en la información disponible.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Gestión de facturas y cuentas por pagar: el modelo recibe el estado de una factura (proveedor, importe, estado de pago, fecha de vencimiento) y responde con la probabilidad de que esté pagada, vencida o en borrador, además de la urgencia de escalado. Es adecuado porque devuelve probabilidades calibradas en lugar de texto, lo que permite fijar umbrales de automatización.
- Triaje de alertas financieras: con una pregunta `noul` ("¿debería alertarse a finanzas?") y una pregunta `score` de urgencia, el modelo cuantifica la confianza para decidir si se dispara una notificación automática o se enruta a revisión humana.
- Enrutamiento de tickets de soporte: clasificación de tickets en categorías mediante preguntas `choice` con criterios definidos, aprovechando las probabilidades por categoría para derivar al equipo adecuado.
- Evaluación de riesgo en onboarding de clientes: preguntas binarias (`noul`) sobre señales de riesgo y preguntas `score` sobre el nivel de revisión necesario, con valores esperados que permiten priorizar colas de revisión.
- Automatización de decisiones en pipelines de datos: integración del forward pass en MLX dentro de flujos que procesan registros estructurados y necesitan una etiqueta probabilística por registro.
- Moderación o control de calidad con umbrales: uso de las probabilidades calibradas para rechazar automáticamente casos de alta confianza y escalar los de confianza baja, reduciendo la carga de revisión manual.
- Investigación en calibración de modelos de decisión: comparación de las probabilidades de esta versión 8 bits con las del modelo bf16 en transformers para estudiar el impacto de la cuantización en la calibración.

## Benchmarks y rendimiento

La model card reporta una comparación entre esta versión MLX 8 bits (ejecutada con mlx-lm sobre el backend CUDA de MLX, versión 0.32.5, en una RTX PRO 6000) y los resultados de evaluación del modelo bf16 en transformers, con las mismas preguntas:

| Benchmark | Preguntas | Coincidencia en opción superior | Brecha media de probabilidad | Precisión 8 bits | Precisión bf16 |
|---|---|---|---|---|---|
| OpenDecisions | 40 | 100% | 0,014 | no disponible | no disponible |
| JevBench | 40 | 100% | 0,024 | no disponible | no disponible |
| Typed Decisions | 200 | 89,0% | 0,063 (máxima 0,41) | 0,670 | 0,655 |

No se han publicado en la información disponible resultados absolutos de benchmarks generales (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 28,4 GB en 8 bits; en memoria unificada de Apple silicon se necesita aproximadamente esa cantidad más el overhead de ejecución. La versión 4 bits reduce el requisito de forma sustancial.
- GPU recomendadas: el autor validó la conversión en una RTX PRO 6000 con el backend CUDA de MLX; para Apple silicon se requiere un equipo con memoria unificada suficiente (los Mac con 32 GB o más son el objetivo natural de la versión 8 bits).
- ¿Cabe en GPU de consumo? La versión 8 bits (28,4 GB) no cabe en GPUs de consumo típicas de 24 GB o menos; la versión 4 bits sí es más viable en ese rango.
- Opciones de despliegue: mlx-lm (commit `de9a97b` de la pull request 2086, no fusionada), con transformers >= 5.26 para el código de decisión; también existe una conversión GGUF para Ollama y llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| kai-decider-26b-inkling2-mini-MLX-8bit (este) | 26,4 mil millones | no disponible | MLX safetensors 8 bits | muse-spark-open | Decisión con probabilidades calibradas |
| kroonen-ai/kai-decider-26b-inkling2-mini | 26,4 mil millones | no disponible | safetensors bf16 | muse-spark-open | Modelo base, requiere transformers |
| rob-x-ai/kai-decider-26b-inkling2-mini-MLX-4bit | 26,4 mil millones | no disponible | MLX safetensors 4 bits | muse-spark-open | Menor huella de memoria |
| rob-x-ai/kai-decider-26b-inkling2-mini-GGUF | 26,4 mil millones | no disponible | GGUF | muse-spark-open | Para Ollama y llama.cpp |

No se dispone de información sobre modelos comparables de otros autores con la misma tarea de decisión tipada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: al ser un modelo de clasificación que devuelve probabilidades sobre etiquetas, el riesgo se manifiesta como calibración imperfecta; en la comparación con bf16 se observó una brecha máxima de probabilidad de 0,41 en Typed Decisions.
- Limitación de idioma: solo se declara inglés.
- Limitación de contexto: la longitud de contexto no está disponible.
- Restricciones de licencia: licencia muse-spark-open, que no es de código abierto estándar; es necesario revisar el archivo LICENSE-MUSE-SPARK-OPEN.md antes de un uso comercial.
- Dependencia de software no estable: requiere una pull request de mlx-lm no fusionada (número 2086) y transformers >= 5.26, lo que implica riesgo de incompatibilidad futura.
- La conversión modificó una línea del cargador de pesos de esa pull request; cargar los pesos convertidos no requiere cambios, pero conviene fijar las versiones.
- No hay servidor MLX que atienda peticiones de decisión; el código de la model card ejecuta el forward pass en mlx-lm y delega el resto al código de decisión de transformers.
- La validación se realizó en el backend CUDA de MLX, no en Apple silicon, pese a que el formato está orientado a Apple silicon.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rob-x-ai/kai-decider-26b-inkling2-mini-MLX-8bit
- Modelo base: https://huggingface.co/kroonen-ai/kai-decider-26b-inkling2-mini
- Versión GGUF: https://huggingface.co/rob-x-ai/kai-decider-26b-inkling2-mini-GGUF
- Versión MLX 4 bits: https://huggingface.co/rob-x-ai/kai-decider-26b-inkling2-mini-MLX-4bit
- Licencia muse-spark-open: https://huggingface.co/rob-x-ai/kai-decider-26b-inkling2-mini-MLX-8bit/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Pull request de mlx-lm que añade Inkling 2: https://github.com/ml-explore/mlx-lm/pull/2086
- Commit de mlx-lm usado en la conversión: https://github.com/ml-explore/mlx-lm/commit/de9a97b3080b56a8f8de5846c0562c7a84ffba85
