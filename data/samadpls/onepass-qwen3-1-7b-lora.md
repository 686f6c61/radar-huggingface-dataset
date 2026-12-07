# samadpls/onepass-qwen3-1.7b-lora

## Resumen

onepass-qwen3-1.7b-lora es un adaptador LoRA sobre el modelo base Qwen3-1.7B, desarrollado por samadpls, que convierte un modelo de lenguaje generativo en un clasificador de decisiones tipadas. En lugar de generar texto libre, el modelo recibe un estado (un fragmento de texto) y una o varias preguntas con opciones cerradas (sí/no, elegir una opción, o seleccionar un nivel en una escala), y devuelve una distribución de probabilidad sobre cada respuesta en un único forward pass. Esto elimina el riesgo de salidas malformadas y permite obtener probabilidades calibradas.

La innovación principal es el enfoque de "una pasada, nada generado": las probabilidades se leen directamente de los logits de los tokens correspondientes a las letras de cada opción (A, B, C...), sin decodificación autoregresiva. El modelo se entrenó sobre la proporción de anotadores humanos que eligieron cada respuesta, no sobre una única etiqueta, lo que produce una calibración explícita. El adaptador entrena 35M de parámetros sobre los 1.7B del modelo base, con un coste computacional reducido y un tamaño de repositorio de 0.1 GB.

Es relevante para flujos de trabajo donde se necesita clasificación estructurada, enrutamiento de decisiones o evaluación de trazas de agentes con probabilidades interpretables, sin la latencia ni la fragilidad de la generación de texto. El modelo está orientado exclusivamente al inglés y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA |
| Parametros totales | 1.7B (modelo base); 35M entrenados con LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | no disponible en esta ficha; existen versiones GGUF en samadpls/onepass-decision-qwen3-1.7b-GGUF |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer decoder-only. La configuración LoRA utiliza rank 32, alpha 64, sin dropout, y afecta a los módulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj en los 28 bloques del modelo base. El adaptador en fp32 ocupa 140 MB. El mecanismo de decisión consiste en construir un prompt donde cada pregunta se presenta con sus opciones como letras (A, B, C...) seguidas de "Answer:", y las probabilidades se extraen de los logits del token de la letra en esa posición. Un placeholder fijo tras cada slot evita que la respuesta de una pregunta contamine la siguiente.

El entrenamiento utilizó 68.061 textos con 138.928 preguntas procedentes de 19 conjuntos de datos abiertos, entre ellos BoolQ, MultiNLI, WANLI, Civil Comments, PAWS, VitaminC, SMS Spam, Banking77, CLINC OOS, DBpedia14, Hate Speech Offensive, GoEmotions, Measuring Hate Speech, HelpSteer2 y BRIGHTER. La supervisión se basa en la distribución de respuestas de anotadores humanos (soft labels), lo que permite calibrar las probabilidades. Se aplica una temperatura de calibración de 1.05 en inferencia. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Clasificación de decisiones tipadas: preguntas de sí/no, elección única entre opciones y selección de nivel en una escala.
- Salida de probabilidad calibrada para cada opción posible, en una sola pasada.
- Procesamiento simultáneo de múltiples preguntas sobre un mismo estado de entrada.
- Evaluación de trazas de agentes (agent traces) con una precisión reportada de 0.574.
- Clasificación en dominios de atención al cliente (0.686), facturas (0.654) e incidentes de seguridad (0.668).
- Detección de soporte de respuestas en contextos RAG (RAGTruth, precisión 0.760 tras el ajuste).
- Capacidad multilingüe limitada: solo inglés.
- No soporta tool calling ni function calling de forma nativa; su función es clasificatoria, no generativa.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Enrutamiento de tickets de soporte: dado un mensaje de cliente, el modelo devuelve probabilidades para preguntas como "¿es una solicitud de reembolso?" y "¿a qué equipo corresponde?" (facturación, técnico, etc.), permitiendo derivar el ticket con un umbral de confianza configurable.
- Moderación de contenido: clasificación de textos según preguntas de sí/no sobre toxicidad, odio o emociones, con probabilidades calibradas que permiten ajustar el punto de corte según la política de la plataforma.
- Validación de respuestas en pipelines RAG: el modelo evalúa si una respuesta generada está respaldada por el contexto recuperado (precisión 0.760 en RAGTruth), integrándose como filtro antes de mostrar la respuesta al usuario.
- Clasificación de intenciones en asistentes conversacionales: con el conjunto CLINC OOS y Banking77 en el entrenamiento, puede asignar intenciones cerradas a mensajes de usuario en dominios bancarios y de servicios.
- Evaluación de calidad de resúmenes: selección de nivel en escalas de calidad (SummEval), útil para puntuar automáticamente resúmenes generados en pipelines de evaluación.
- Análisis de trazas de agentes: clasificación de pasos intermedios en flujos multi-step para detectar errores o decisiones incorrectas, con una precisión de 0.574 en trazas de agentes.
- Clasificación de spam y mensajes no deseados: uso del conjunto SMS Spam Collection para filtrar mensajes con probabilidades interpretables.

## Benchmarks y rendimiento

Evaluado sobre el split de test de 400 casos (2.000 decisiones) de LocalLLaMA/typed-decisions. Accuracy: mayor es mejor. KL from gold, Brier y ECE: menor es mejor.

| Modelo | Accuracy | KL from gold | Brier | ECE |
|---|---|---|---|---|
| Qwen3-1.7B sin fine-tuning | 0.278 | 1.914 | 0.812 | 0.611 |
| Frecuencias de etiquetas del train split (ignora la entrada) | 0.481 | 0.327 | 0.181 | 0.036 |
| onepass 1.7B | 0.646 | 0.236 | 0.129 | 0.076 |

Precisión por tipo de pregunta y flujo de trabajo:

| Categoría | onepass 1.7B |
|---|---|
| Sí/no | 0.755 |
| Elegir una opción | 0.605 |
| Seleccionar nivel | 0.594 |
| Trazas de agentes | 0.574 |
| Atención al cliente | 0.686 |
| Facturas | 0.654 |
| Incidentes de seguridad | 0.668 |

Conjuntos humanos no vistos en entrenamiento (accuracy antes → después):

| Conjunto | Respuesta más común | Antes → después |
|---|---|---|
| CondaQA (negación, sí/no) | 0.483 | 0.495 → 0.476 |
| Cosmos QA (sentido común, elegir una) | 0.260 | 0.529 → 0.506 |
| SummEval (calidad de resumen, nivel) | 0.651 | 0.073 → 0.376 |
| RAGTruth (¿está respaldada la respuesta?, sí/no) | 0.768 | 0.476 → 0.760 |

La accuracy es mixta en conjuntos externos, pero las probabilidades mejoran en todos los casos (KL from gold cae en los cuatro conjuntos).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA (140 MB en fp32) se suma al modelo base Qwen3-1.7B. En fp16, el modelo base requiere aproximadamente 3.4 GB; con cuantización de 8 bits, alrededor de 1.7 GB; en 4 bits, en torno a 1 GB. Estas cifras son estimaciones a partir del tamaño de parámetros, no datos publicados en la model card.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes. Cabe en GPU de consumo.
- Opciones de despliegue: transformers + peft para el adaptador; llama.cpp u Ollama para la versión GGUF del repositorio samadpls/onepass-decision-qwen3-1.7b-GGUF; vLLM o TGI no están documentados para este adaptador en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada. Al tratarse de un único forward pass sin generación autoregresiva, la latencia debería ser inferior a la de un modelo generativo del mismo tamaño, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| onepass-qwen3-1.7b-lora | 1.7B (35M entrenados) | no disponible | Clasificación tipada con probabilidades calibradas, una pasada | Apache-2.0 | Hugging Face (adaptador PEFT y GGUF) |
| Qwen3-1.7B (base) | 1.7B | no disponible | Generación de texto libre | Apache-2.0 | Hugging Face |
| onepass-decision-qwen3-0.6b-lora | 0.6B | no disponible | Misma tarea, menor tamaño | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría (clasificadores de decisión tipada) en la información proporcionada.

## Limitaciones y advertencias

- Solo admite inglés; no se ha entrenado ni evaluado en otros idiomas.
- La accuracy en conjuntos externos es mixta: en CondaQA y Cosmos QA el rendimiento tras el ajuste es inferior o similar al de la línea base de respuesta más común, aunque las probabilidades mejoran.
- Riesgo de alucinación reducido en el sentido de que no genera texto libre, pero las probabilidades pueden estar mal calibradas en dominios alejados de los datos de entrenamiento.
- Sesgos potenciales heredados de los 19 conjuntos de datos de entrenamiento, que incluyen datos de toxicidad, odio y emojis; no se documenta un análisis de sesgos específico.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-1.7B tiene su propia licencia que debe verificarse por separado.
- El adaptador requiere cargar el modelo base Qwen3-1.7B, por lo que el coste de despliegue no es el de un clasificador ligero independiente.
- No soporta tool calling, agentes generativos ni modos de razonamiento extendido; su uso está acotado a clasificación con opciones cerradas.
- La temperatura de calibración debe fijarse en 1.05 en inferencia; usar otro valor altera las probabilidades.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/samadpls/onepass-qwen3-1.7b-lora
- Modelo completo: https://huggingface.co/samadpls/onepass-decision-qwen3-1.7b
- Versión GGUF: https://huggingface.co/samadpls/onepass-decision-qwen3-1.7b-GGUF
- Versión 0.6B: https://huggingface.co/samadpls/onepass-decision-qwen3-0.6b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de código: https://github.com/samadpls/onepass-decision-model
- Paquete PyPI: https://pypi.org/project/onepassai/
- Dataset de evaluación: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Sitio del autor: https://samadpls.com
