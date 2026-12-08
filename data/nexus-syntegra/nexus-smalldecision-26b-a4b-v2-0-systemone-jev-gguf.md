# nexus-syntegra/Nexus-SmallDecision-26B-A4B-v2.0-SystemOne-Jev-GGUF

## Resumen

Nexus SmallDecision 26B-A4B v2.0 SystemOne Jev es un modelo de clasificación zero-shot desarrollado por nexus-syntegra. No genera texto: recibe un estado descrito en lenguaje natural junto con preguntas tipadas (sí/no, elección entre hasta 255 opciones, o puntuación ordenada de hasta 10 niveles) y devuelve una probabilidad calibrada para cada respuesta en un único forward pass. Está construido sobre Gemma 4 26B-A4B (NVFP4) con un adaptador LoRA fusionado a fuerza 0.75, entrenado exclusivamente en las posiciones de respuesta, de modo que el texto de estado nunca se entrena como lenguaje.

La arquitectura es un transformer MoE (mixture of experts) con 25.233.910.814 parámetros totales y aproximadamente 4B activos, según la nomenclatura A4B del nombre. Se sirve en el layout "read twice": el estado y la pregunta se escriben dos veces y la respuesta se lee en un token de respuesta tras la segunda copia, aplicable a peticiones de hasta 3.000 tokens. Para peticiones más largas se escribe una sola vez, con el estado primero.

El modelo es relevante porque aborda una categoría de tareas (decisiones tipadas sobre texto: clasificación de intención, análisis de sentimiento, selección de herramienta) con una sola pasada, sin generación autorregresiva, y con calibración explícita. Esta versión GGUF cuantizada está pensada para despliegue en llama.cpp, con un runtime propio incluido en el repositorio (`nexus_systemone/`) bajo la misma licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), base Gemma 4 26B-A4B (NVFP4) con adaptador LoRA fusionado a 0.75 |
| Parámetros totales | 25.233.910.814 |
| Parámetros activos | Aproximadamente 4B (nomenclatura A4B) |
| Longitud de contexto | No disponible de forma explícita; el layout "read twice" aplica a peticiones de hasta 3.000 tokens, y las más largas se escriben una sola vez |
| Tipos de cuantización | GGUF, incluyendo IQ4_XS-dyn (15,0 GB) y Q6_K (22,6 GB); los builds `-dyn` mantienen atención, MLP denso y embeddings a 8 bits y reducen solo los pesos de expertos |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (quantized, llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 26B-A4B en formato NVFP4, un transformer con mezcla de expertos de aproximadamente 25.230 millones de parámetros totales y unos 4.000 millones activos por token. Sobre esta base se fusiona un adaptador LoRA a fuerza 0.75, que es un "uniform soup" de cuatro ejecuciones de fine-tuning. El entrenamiento se realiza únicamente en las posiciones de respuesta (answer slots), de modo que el texto de estado se procesa pero no se entrena como lenguaje generativo. Esta decisión de diseño es la que permite que el modelo responda en una sola pasada sin generar tokens de texto.

El conjunto de entrenamiento total comprende 165.747 ítems contados una vez por ejecución, de los cuales 165.717 no tienen vínculo con ningún benchmark evaluado en la model card. Las fuentes incluyen MASSIVE y MultiDoGO (intenciones), ABCD (diálogos de atención al cliente), DynaSent (sentimiento), xLAM y Hermes (function calling), documentación de funciones BFCL y synth-intents-v1, generado por el modelo profesor para este proyecto. Los 30 ítems restantes son descripciones de funciones del paquete BFCL, sin casos de prueba ni respuestas, lo que implica que el benchmark Decision Index no es estrictamente zero-shot para este modelo. La model card declara que no se usaron splits de entrenamiento, test ni claves de respuesta de los benchmarks puntuados, ni se reescribieron datos de benchmarks en su propio formato.

Como innovación destacable, el modelo emplea kernels batch-invariant que devuelven la misma respuesta independientemente del contenido del lote, lo que garantiza reproducibilidad a costa de velocidad (55,6 ms de mediana y 24,7 req/s con 16 clientes en una RTX 5090, frente a 42,5 ms y 32,0 req/s con los kernels por defecto no reproducibles).

## Capacidades

- Clasificación zero-shot de texto en una sola pasada, sin generación autorregresiva.
- Preguntas de sí/no con probabilidad calibrada para cada respuesta.
- Elección entre hasta 255 opciones por pregunta.
- Puntuación ordenada con hasta 10 niveles.
- Clasificación de intención (intent classification) sobre mensajes de usuario.
- Análisis de sentimiento (sentiment analysis) con salida probabilística.
- Selección de herramienta (tool selection) a partir de descripciones de funciones, con soporte de function calling en el entrenamiento.
- Calibración de confianza: ECE de 0.0687 en MMLU-Pro frente a 0.3680 de Gemma stock, y 0.0093 frente a 0.1166 en el conjunto held-out propio del modelo.
- Capacidad de conocimiento en preguntas de opción múltiple (MMLU-Pro 60,15%).
- Soporte multilingüe limitado al inglés.
- No soporta visión, audio ni modo de razonamiento extendido (thinking mode) según la información disponible.

## Casos de uso

- Clasificación de intención en asistentes conversacionales: el modelo recibe el mensaje del usuario como estado y una pregunta con las intenciones candidatas (hasta 255 opciones), devolviendo una distribución de probabilidad que permite enrutar la conversación con umbrales de confianza calibrados.
- Análisis de sentimiento en reseñas y tickets: con preguntas de elección entre niveles (positivo/negativo/neutro o escala de hasta 10 niveles), el modelo produce una puntuación ordenada por reseña en una sola pasada, adecuado para pipelines de alto volumen.
- Enrutamiento de herramientas en agentes: dado un estado con la petición del usuario y las descripciones de las funciones disponibles, el modelo selecciona la herramienta adecuada mediante una pregunta de elección múltiple, integrándose en orquestadores de agentes que necesitan decidir la siguiente acción sin coste de generación.
- Moderación y triaje de contenido: preguntas de sí/no sobre textos de entrada permiten clasificar mensajes como spam, abusivos o válidos con probabilidad calibrada, lo que facilita fijar umbrales operativos reproducibles gracias a los kernels batch-invariant.
- Extracción de decisiones en atención al cliente: sobre diálogos de servicio (tipo ABCD), el modelo puede responder preguntas tipadas sobre el estado de la conversación (si el cliente está satisfecho, si se ha resuelto el problema) para alimentar sistemas de calidad y enrutamiento.
- Clasificación de documentos y correos: con preguntas de elección entre categorías, el modelo etiqueta documentos en una sola pasada, con la ventaja de que IQ4_XS-dyn ocupa 15,0 GB y cabe en GPUs de consumo alto, reduciendo el coste de despliegue frente a modelos generativos.
- Evaluación de conocimiento en pipelines de control de calidad: preguntas de opción múltiple sobre textos permiten verificar la coherencia de contenido generado, usando la calibración del modelo para detectar casos de baja confianza que requieran revisión humana.

## Benchmarks y rendimiento

| Benchmark | Nexus SmallDecision 26B-A4B | Gemma stock | Diferencia |
|---|---|---|---|
| MMLU-Pro (accuracy) | 60,15% | 52,51% | +7,64 pts |
| MMLU-Pro (sin offset por posición) | — | — | +5,81 pts |
| MMLU-Pro (ECE, menor es mejor) | 0,0687 | 0,3680 | — |
| Conjunto held-out propio (ECE) | 0,0093 | 0,1166 | — |
| nibzard banking77 | — | — | +1,95 pts |
| SST-5 completo | — | — | +1,94 pts |
| nibzard clinc150 | — | — | +1,51 pts |
| IMDB polarity-choice | — | — | +0,55 pts |
| IMDB polarity | — | — | -0,25 pts |

Rendimiento medido en una RTX 5090 con el motor sin servidor web: 55,6 ms de mediana y 24,7 req/s con 16 clientes usando kernels batch-invariant; 42,5 ms y 32,0 req/s con los kernels por defecto. Los resultados de MMLU-Pro mezclan el efecto del adaptador con el layout "read twice", y la model card advierte que el par MMLU-Pro es la comparación más justa frente al conjunto held-out propio. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: IQ4_XS-dyn ocupa 15,0 GB y Q6_K 22,6 GB; el repositorio completo pesa 135,9 GB por incluir todas las cuantizaciones.
- GPU recomendadas: RTX 5090 (mediciones oficiales del autor), A100 y H100 para despliegues de mayor concurrencia; el modelo cabe en GPUs de consumo con 16 GB o más en la cuantización IQ4_XS-dyn.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 5090 (32 GB) con IQ4_XS-dyn o Q6_K; en GPUs de 16 GB solo con la cuantización más pequeña.
- Opciones de despliegue: llama.cpp (formato GGUF nativo) y el runtime `nexus_systemone/` incluido en el repositorio, necesario para renderizar peticiones y leer las respuestas según el layout previsto.
- Latencia y throughput: 55,6 ms de mediana con un cliente y 24,7 req/s con 16 clientes en RTX 5090 con kernels batch-invariant; 42,5 ms y 32,0 req/s con kernels por defecto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nexus SmallDecision 26B-A4B v2.0 SystemOne Jev | 25,2B totales / ~4B activos | Hasta 3.000 tokens en layout read twice | Clasificación zero-shot con probabilidades calibradas | Apache-2.0 | GGUF en Hugging Face |
| Gemma 4 26B-A4B (stock) | 25,2B totales / ~4B activos | No disponible | Modelo generativo base | Términos de Gemma | Pesos originales |
| Jev (System One original) | No disponible | No disponible | Clasificación tipo System One | No disponible | No disponible |

La model card compara explícitamente con Gemma stock (MMLU-Pro 52,51% frente a 60,15%, ECE 0,3680 frente a 0,0687) y menciona a Jev como el modelo System One original del que este es una implementación independiente. No se dispone de datos de otros modelos comparables de clasificación zero-shot en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se declaran capacidades multilingües.
- No genera texto: requiere un runtime específico (`nexus_systemone/`) para renderizar peticiones y leer las respuestas; sin él no funciona según lo previsto.
- El layout "read twice" solo aplica a peticiones de hasta 3.000 tokens; las más largas se procesan con una sola escritura, lo que puede alterar el comportamiento respecto al entrenamiento.
- El benchmark Decision Index no es estrictamente zero-shot para este modelo, ya que 30 descripciones de funciones BFCL estuvieron presentes en el entrenamiento (sin casos de prueba ni respuestas).
- Los resultados de MMLU-Pro mezclan el efecto del adaptador con el layout "read twice"; la comparación limpia (sin offset por posición) reduce la ventaja a 5,81 puntos.
- Los kernels por defecto son más rápidos pero no reproducibles; los kernels batch-invariant garantizan consistencia a costa de throughput.
- Riesgo de alucinación no aplicable en el sentido generativo, pero la calibración puede degradarse fuera de la distribución de entrenamiento; la model card recomienda usar el par MMLU-Pro como referencia de calibración más fiable que el conjunto held-out propio.
- Licencia Apache-2.0 permite uso comercial y modificación, pero el modelo base Gemma 4 puede estar sujeto a términos adicionales de Google que conviene verificar antes de producción.
- El repositorio ocupa 135,9 GB por incluir múltiples cuantizaciones; el despliegue real solo necesita una de ellas.

## Enlaces

- Hugging Face: https://huggingface.co/nexus-syntegra/Nexus-SmallDecision-26B-A4B-v2.0-SystemOne-Jev-GGUF
- Modelo base: https://huggingface.co/nexus-syntegra/Nexus-SmallDecision-26B-A4B-v2.0-SystemOne-Jev
- Paper de referencia (arXiv:2204.08582): https://arxiv.org/abs/2204.08582
- Paper de referencia (arXiv:2012.15349): https://arxiv.org/abs/2012.15349
- Paper de referencia (arXiv:2406.18518): https://arxiv.org/abs/2406.18518
- Runtime incluido en el repositorio: carpeta `nexus_systemone/` del repositorio de Hugging Face
