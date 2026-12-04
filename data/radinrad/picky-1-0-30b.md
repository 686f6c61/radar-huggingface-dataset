# radinrad/Picky-1.0-30B

## Resumen

Picky-1.0-30B es un adaptador LoRA publicado por el usuario radinrad sobre el modelo base meta-models/Muse-Glimmer-30B (revision `a4e59da`), congelado durante el entrenamiento. No es un modelo generativo al uso: se trata de un "modelo de decisión System One" que recibe preguntas tipadas y devuelve distribuciones de probabilidad calibradas sobre las opciones mediante un único forward pass, sin generar texto. Está diseñado específicamente para el kit Decision Index y su tarea declarada es la clasificación de texto con decisión tipada (`choice` y `noul`).

El modelo resuelve el problema de tomar decisiones cerradas de forma barata y determinista: en lugar de razonar y generar una respuesta, lee los logits del siguiente token correspondientes a los códigos de opción (`A`, `B`, …, hasta 255 opciones codificadas como `A..Z, AA..ZZ`) en una única posición de respuesta, y aplica softmax para obtener la distribución. Esto reduce la latencia y elimina la variabilidad de la generación libre.

Es relevante ahora porque propone un paradigma distinto al de los modelos de razonamiento generativos: un clasificador de decisiones calibrado, con contexto de hasta 131.072 tokens, licencia Apache-2.0 y capacidad de ejecutarse en una sola GPU. Con 31 descargas y 0 likes en el momento de la consulta, es un lanzamiento muy reciente y de nicho, orientado a evaluaciones tipo Decision Index más que a uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Muse-Glimmer-30B) con adaptador LoRA rank 32 sobre todas las proyecciones de atención y MLP; lectura de logits de códigos de opción |
| Parametros totales | 30B (modelo base); el adaptador LoRA se fusiona en los pesos bf16 al cargar |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens por prompt; sin truncado |
| Tipos de cuantizacion | no disponible (el autor indica bf16 en CUDA como configuración probada) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA, librería PEFT) |

## Arquitectura y entrenamiento

El modelo es un fine-tune LoRA (r=32, α=64, dropout 0.05) sobre todas las proyecciones de atención (q, k, v, o) y MLP (gate, up, down) de las capas del modelo de lenguaje de Muse-Glimmer-30B, que permanece congelado. El adaptador se fusiona en los pesos bf16 en el momento de la carga. La inferencia se realiza mediante el motor `picky.engines.letter_readout:LetterReadoutEngine`, que construye un prompt con la plantilla de chat de Glimmer (`reasoning_strength="low"`), coloca el estado, la pregunta y las opciones bajo códigos de un solo token, y lee los logits del siguiente token en la posición de respuesta tras el prefijo ` to=user<|message|>`.

El entrenamiento se organizó en varias etapas supervisadas con objetivos suaves (distribución de probabilidad sobre las opciones), siempre en el formato de pregunta del kit: recasts de decisión tipada desde tasksource, auto-destilación a partir de las respuestas de Glimmer tras razonar, splits de entrenamiento y desarrollo de los datasets fuente de los benchmarks públicos, y datos con licencia permisiva. Las preguntas de una misma petición se empaquetan en una fila compartida con máscara de atención que preserva la visibilidad individual (incluidas las capas de ventana deslizante), de modo que una petición suele resolverse en un único forward pass y solo se divide cuando la fila empaquetada supera los 4.096 tokens.

## Capacidades

- Clasificación de decisiones tipadas: preguntas `choice` con entre 2 y 255 opciones, y preguntas `noul` (verdadero/falso) leídas como dos opciones.
- Salida de distribuciones de probabilidad calibradas sobre las opciones, sin generación de texto.
- Procesamiento de contexto largo de hasta 131.072 tokens sin truncado.
- Empaquetado de múltiples preguntas por petición con máscara de atención por pregunta.
- Integración como motor del kit Decision Index (`picky.engines.letter_readout:LetterReadoutEngine`).
- No soporta tool calling, function calling ni razonamiento multi-paso generativo: es un modelo System One de decisión.

## Casos de uso

- Enrutamiento de consultas en pipelines de atención al cliente: el modelo puede elegir entre categorías predefinidas (facturación, soporte técnico, reclamación) con una distribución calibrada, aprovechando el contexto largo para incluir el historial completo de la conversación sin truncar.
- Clasificación de tickets y triaje automatizado: con hasta 255 opciones por pregunta, puede asignar prioridad, departamento y tipo de incidencia en un único forward pass, reduciendo la latencia frente a modelos generativos.
- Moderación de contenido con decisión binaria o multietiqueta: las preguntas `noul` permiten obtener probabilidades de verdadero/falso calibradas para políticas concretas, útiles para umbrales ajustables.
- Evaluación de sistemas de recuperación (RAG): dado un contexto y una pregunta, decidir si el contexto es suficiente o si la respuesta es correcta, con probabilidad calibrada para medir la calidad del pipeline.
- Selección de herramientas o rutas en un agente: aunque no hace tool calling, puede actuar como decisor previo que elige entre un conjunto cerrado de acciones o herramientas antes de invocar un modelo generativo.
- Anotación asistida y control de calidad de datasets: clasificar pares pregunta-respuesta o muestras de datos con opciones cerradas y probabilidades, para filtrar o priorizar revisiones humanas.
- Decisión sobre cumplimiento normativo: preguntas tipadas sobre si un texto cumple una política concreta, con distribución de probabilidad que permite fijar umbrales de escalado a revisión manual.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente), sobre la suite pública Decision Index 0.3 (140.178 peticiones puntuadas; el índice promedia 37 benchmarks):

| Metrica | Valor |
|---|---|
| Decision Index 0.3, indice publico (corregido por azar) | 71,42 |
| Indice bruto | 77,98 |
| Peticiones respondidas | 140.178 de 140.178, ninguna no soportada |
| Latencia (una A100 80GB, una peticion a la vez) | mediana 118 ms, media 292 ms, p80 324 ms |

Desglose por área del índice:

| Area (peso en el indice) | Puntuacion |
|---|---:|
| Knowledge & Reasoning (25,8%) | 57,7 |
| Language Understanding (25,8%) | 73,4 |
| Retrieval & Classification (20,0%) | 75,9 |
| Tools & Automation (18,3%) | 87,0 |
| Arts & Human Taste (10,0%) | 64,1 |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otros benchmarks estándar de generación.

## Requisitos de hardware

- VRAM estimada: el modelo base es de 30B parámetros; en bf16 requiere aproximadamente 60 GB de VRAM, más overhead del adaptador y del empaquetado de tokens. El autor confirma que la ejecución pública completa cupo en una única A100 de 80 GB.
- GPU recomendadas: A100 80GB (configuración probada) y RTX PRO 6000 de 96 GB (suficiente según el autor). No se documentan configuraciones con cuantización para GPUs de consumo.
- Cabe en GPU de consumo: no disponible; no se han probado cuantizaciones ni configuraciones de menor VRAM.
- Opciones de despliegue: el motor propio del kit Decision Index (`picky.engines.letter_readout:LetterReadoutEngine`) con PEFT, transformers, accelerate y torch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 118 ms, media de 292 ms y p80 de 324 ms por petición en una A100 80GB con una petición a la vez. No se publica throughput agregado.
- Versiones probadas: torch 2.8.0+cu126, transformers 5.19.0, peft 0.21.2, accelerate 1.15.0, Python 3.11.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Picky-1.0-30B | 30B (LoRA sobre Muse-Glimmer-30B) | 131.072 tokens | Decisión tipada por lectura de logits, sin generación | Apache-2.0 | Hugging Face (31 descargas) |
| perplexity-ai/pplx-decider-v1.1-27b | 27B | no disponible | Decisor con formato de prompt similar (referencia de layout) | no disponible | Hugging Face |
| meta-models/Muse-Glimmer-30B | 30B | 131.072 tokens | Modelo base generativo con razonamiento | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Solo admite preguntas de tipo `choice` (2 a 255 opciones) y `noul`; cualquier otro tipo lanza `Unsupported`.
- Las preguntas con más de 255 opciones lanzan `Unsupported`.
- Los prompts que superan los 131.072 tokens lanzan `Unsupported`; no se trunca nunca el contexto.
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso.
- Los resultados del Decision Index son declarados por el autor y no están verificados de forma independiente (`verified: false`); el modelo no figura aún en el leaderboard.
- No se documentan sesgos conocidos ni tasas de alucinación, pero al tratarse de un clasificador de decisiones, los errores se manifiestan como probabilidades mal calibradas en lugar de texto inventado.
- Idiomas soportados no disponibles; el comportamiento multilingüe no está documentado.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Muse-Glimmer-30B tiene licencia no disponible en la información, lo que conviene verificar antes de un despliegue comercial.
- Requiere el kit Decision Index y una versión concreta del repositorio (commit `25c6ec7`) para reproducir los resultados; la suite pública 0.3 debe construirse localmente.
- El modelo tiene muy poca tracción (31 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que no hay validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/radinrad/Picky-1.0-30B
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Resultados del Decision Index: https://huggingface.co/datasets/radinrad/Picky-30B-decision-index-results/tree/main/runs/picky-1.0-30b
- Repositorio del kit Decision Index: https://github.com/apolinario/decision-index
- Modelo de referencia de formato: https://huggingface.co/perplexity-ai/pplx-decider-v1.1-27b
