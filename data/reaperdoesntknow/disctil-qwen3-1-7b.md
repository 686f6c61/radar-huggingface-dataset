# reaperdoesntknow/Disctil-Qwen3-1.7B

## Resumen

Disctil-Qwen3-1.7B es un ajuste fino por supervisión (SFT) del modelo reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored, que a su vez deriva de la familia Qwen3. Lo desarrolla el usuario reaperdoesntknow bajo la marca Convergent Intelligence LLC: Research Division, y se distribuye en Hugging Face con la librería transformers. El modelo tiene 2.031.739.904 parámetros totales (aproximadamente 1,7B en nomenclatura comercial) y un repositorio de 4,1 GB en safetensors, lo que sugiere pesos en BF16.

El modelo se presenta como el nodo refinado con "Discrepancy Calculus (DISC)" dentro de una cadena de destilación denominada DistilQwen, en la que se destila conocimiento desde Qwen3-30B-A3B hacia modelos de 1,7B y 0,6B. La model card describe un marco matemático propio (cálculo de discrepancias, descomposición de la identidad fundamental de malla y un teorema de meta-discrepancia) que, según el autor, preserva fronteras estructurales en el espacio de pesos que el ajuste fino convencional difumina. Esta parte teórica no viene acompañada de resultados empíricos verificables en la información disponible.

Es relevante ahora por su orientación a despliegue en el borde (tag "edge"), su tamaño contenido y su compatibilidad con text-generation-inference y endpoints. No obstante, la información pública es escasa: no se declaran licencia, idiomas ni datos de entrenamiento detallados, y las descargas (1.907) y los likes (1) indican una adopción todavía muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3); detalles de capas y atención no disponibles |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card incluye el campo "licence: license" sin concretar) |
| Formato de pesos | safetensors |
| Modelo base | reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored |
| Framework de entrenamiento | TRL 0.29.1, Transformers 5.0.0, PyTorch 2.10.0+cu128, Datasets 4.0.0, Tokenizers 0.22.2 |
| Tamano del repositorio | 4,1 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3 en su variante de 1,7B, un transformer decoder-only con atención causal estándar. El modelo se ha obtenido mediante SFT con TRL sobre el checkpoint DiStil-Qwen3-1.7B-uncensored, que a su vez forma parte de una cadena de destilación de conocimiento desde Qwen3-30B-A3B. La model card menciona tres variantes de profesor (Instruct, Thinking y Coder) y nueve modelos en la colección DistilQwen, con un total combinado de 2.788 descargas.

El autor describe una innovación metodológica llamada Discrepancy Calculus (DISC), un marco de teoría de la medida que cuantifica el desajuste entre integración y diferenciación mediante un operador de discrepancia. Según la model card, el refinamiento DISC aplica una descomposición de la identidad fundamental de malla (parte absolutamente continua, saltos y parte de Cantor) al espacio de pesos, identificando y preservando fronteras estructurales. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. Tampoco se detallan innovaciones de inferencia como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional: el pipeline de ejemplo usa el formato de mensajes con rol de usuario y devuelve texto generado.
- Razonamiento y respuesta a preguntas abiertas: el ejemplo de la model card plantea una pregunta hipotética que requiere razonamiento y justificación.
- Herencia de la familia Qwen3: al derivar de Qwen3, es plausible que conserve capacidades de código y matemáticas, aunque no se documentan explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; no se declaran idiomas.
- Capacidades especiales: no se documentan modo thinking, visión ni audio. El tag "uncensored" del modelo base sugiere un ajuste orientado a reducir rechazos, sin más detalle.
- Compatibilidad de despliegue: tags de text-generation-inference y endpoints_compatible.

## Casos de uso

- Prototipado rápido de asistentes conversacionales: con 1,7B parámetros y pesos safetensors, el modelo se puede cargar con transformers en una GPU de consumo para iterar sobre prompts y flujos multi-turno sin infraestructura dedicada.
- Despliegue en el borde (edge): el tag "edge" y el tamaño contenido permiten ejecutarlo en dispositivos con recursos limitados, como mini-PC con GPU integrada o estaciones de trabajo modestas, para tareas de generación de texto offline.
- Generación de texto en pipelines de investigación: útil como nodo de una cadena de destilación para experimentar con técnicas de compresión de conocimiento desde modelos mayores.
- Evaluación de metodologías de ajuste fino: sirve como caso de estudio para comparar SFT convencional frente al refinamiento DISC descrito por el autor, en entornos de investigación.
- Chatbot de dominio acotado: para preguntas y respuestas sobre un corpus específico, se puede ajustar de nuevo o usar con prompting few-shot, siempre que se valide su calidad en el idioma objetivo.
- Servicio de inferencia ligero: compatible con text-generation-inference y endpoints, se puede exponer como API de generación de texto para cargas de baja concurrencia.
- Generación de borradores y texto creativo: el ejemplo de la model card (pregunta hipotética sobre una máquina del tiempo) ilustra su uso para respuestas narrativas o exploratorias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2.031.739.904 parámetros, en BF16 se requieren aproximadamente 4,1 GB solo para pesos; en FP16, similar; en cuantización de 8 bits, alrededor de 2 GB; en 4 bits, alrededor de 1 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: para BF16, una GPU con al menos 8 GB de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); para mayor throughput, A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070, RTX 4080 y RTX 4090 en BF16; en GPUs de 6-8 GB requeriría cuantización.
- Opciones de despliegue: transformers (pipeline de text-generation), text-generation-inference (tag declarado), endpoints compatibles. No se confirma soporte de llama.cpp, Ollama, vLLM ni TGI más allá del tag.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Disctil-Qwen3-1.7B | 2,03B | no disponible | no disponible | Hugging Face (1.907 descargas) | SFT sobre DiStil-Qwen3-1.7B-uncensored |
| Qwen3-1.7B (original) | ~1,7B | no disponible en esta ficha | Apache-2.0 (según familia Qwen3) | Hugging Face, amplia adopción | Modelo base de referencia de la familia |
| Qwen3-1.7B-Coder-Distilled-SFT | ~1,7B | no disponible | no disponible | Hugging Face (1.677 descargas) | Mismo autor, orientado a código |
| DiStil-Qwen3-1.7B-uncensored | ~1,7B | no disponible | no disponible | Hugging Face (1.602 descargas) | Modelo base directo de este ajuste |

La comparación con Qwen3-1.7B original se basa en la pertenencia a la familia; los datos de licencia y contexto del original no se han verificado en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada de forma concreta: la model card incluye "licence: license" sin especificar términos, lo que impide confirmar si el uso comercial está permitido.
- Idiomas no declarados: no se puede garantizar un rendimiento adecuado en castellano ni en otros idiomas sin evaluación previa.
- Contexto no documentado: se desconoce la longitud máxima de contexto, lo que limita el diseño de aplicaciones con ventanas largas.
- Riesgo de alucinación: al ser un modelo de 1,7B ajustado por SFT, es previsible una tasa de alucinación superior a la de modelos mayores; no hay evaluaciones publicadas que lo cuantifiquen.
- Linaje "uncensored": el modelo base está etiquetado como sin censura, lo que puede implicar menor alineación de seguridad y mayor probabilidad de generar contenido inapropiado; requiere filtros adicionales en producción.
- Adopción muy baja: 1 like y 1.907 descargas sugieren poca validación comunitaria; no hay informes independientes de calidad.
- Marco teórico no verificado: las afirmaciones sobre Discrepancy Calculus y el teorema de meta-discrepancia provienen únicamente del autor y no cuentan con resultados empíricos en la información disponible.
- Sin benchmarks: no se pueden comparar sus capacidades con alternativas de forma objetiva.
- Fecha de creación futura (2026-03-28) y actualización (2026-12-09) según los metadatos: conviene verificar la vigencia y el estado del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Modelo base: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Colección DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Modelo destacado de la colección: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Paper "Structure Over Scale": https://doi.org/10.57967/hf/8165
- Repositorio del paper "Structure Over Scale": https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Paper "Three Teachers to Dual Cognition": https://doi.org/10.57967/hf/8184
- Repositorio del paper "Three Teachers to Dual Cognition": https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Paper "Discrepancy Calculus": https://doi.org/10.57967/hf/8194
- Repositorio del paper "Discrepancy Calculus": https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
