# samadpls/onepass-decision-qwen3-1.7b-GGUF

## Resumen

onepass-decision-qwen3-1.7b es un modelo de decisión tipada construido sobre Qwen3-1.7B mediante un adaptador LoRA de aproximadamente 35 millones de parámetros entrenados. No es un modelo generativo en el sentido habitual: recibe un texto de entrada (el "estado") junto con preguntas estructuradas de tres tipos (sí/no, elección única y selección de nivel en una escala) y devuelve, en una sola pasada hacia delante, una distribución de probabilidad sobre cada respuesta posible para todas las preguntas simultáneamente. El resultado se lee directamente de las puntuaciones del modelo, por lo que la salida no puede estar malformada.

Lo desarrolla samadpls y se distribuye en formato GGUF para llama.cpp y para el runtime propio onepass, con licencia Apache-2.0. Su rasgo diferencial es la calibración: se entrenó sobre la proporción de anotadores humanos que eligieron cada respuesta, no sobre una única etiqueta, de modo que las probabilidades emitidas reflejan frecuencias humanas reales. Esto lo hace útil para enrutamiento, clasificación con umbrales y evaluación de fiabilidad, donde la confianza calibrada importa más que la generación libre de texto.

El modelo tiene 1.720.574.976 parámetros totales y está entrenado exclusivamente en inglés sobre 68.061 textos con 138.928 preguntas procedentes de 19 conjuntos de datos abiertos. Es relevante ahora porque ofrece una alternativa determinista y de bajo coste computacional frente a los LLM generativos en tareas de decisión estructurada, con una temperatura de calibración fija de 1,05.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA para cabecera de decisión tipada |
| Parámetros totales | 1.720.574.976 |
| Parámetros activos | no disponible (no es MoE) |
| Parámetros entrenados | ~35 millones (LoRA) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF; se distribuye al menos Q8_0 (8 bits) |
| Idiomas soportados | inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp y runtime onepass); adaptador LoRA en repo separado |
| Modelo base | Qwen/Qwen3-1.7B |
| Temperatura de calibración | 1.05 |
| Datos de entrenamiento | 68.061 textos, 138.928 preguntas, 19 datasets |
| Tamaño del repositorio | 2.9 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only, y añade un adaptador LoRA de unos 35 millones de parámetros que transforma la cabeza del modelo en una cabecera de decisión tipada. En lugar de generar tokens, el modelo procesa el estado y las preguntas en una única pasada y extrae las puntuaciones correspondientes a cada criterio de respuesta, normalizándolas en una distribución de probabilidad. Soporta tres tipos de pregunta: sí/no (noul), elección única (choice) y selección de nivel en una escala.

El entrenamiento se realizó sobre 68.061 textos y 138.928 preguntas provenientes de 19 conjuntos de datos abiertos, entre ellos BoolQ, MultiNLI, WANLI, Civil Comments, PAWS, VitaminC, SMS Spam, Banking77, CLINC OOS, DBpedia 14, Hate Speech Offensive, GoEmotions, Measuring Hate Speech, HelpSteer2 y BRIGHTER. La innovación clave es que las etiquetas objetivo no son clases discretas sino la proporción de anotadores humanos que eligieron cada respuesta, lo que produce probabilidades calibradas. Se aplica una temperatura de calibración de 1,05 en inferencia. No se mencionan datos sobre número de tokens de entrenamiento ni sobre fases de RLHF o DPO.

## Capacidades

- Decisión tipada en una sola pasada: responde preguntas de sí/no, elección única y selección de nivel con distribuciones de probabilidad completas.
- Salida determinista y siempre bien formada: al leer las puntuaciones del modelo, no hay riesgo de generar texto malformado o JSON inválido.
- Calibración probabilística: las probabilidades reflejan frecuencias de anotadores humanos, no solo etiquetas únicas.
- Clasificación multietiqueta simultánea: responde varias preguntas sobre el mismo estado en una única pasada.
- Enrutamiento y triaje: adecuado para asignar textos a categorías o equipos con umbrales de confianza.
- Evaluación de fiabilidad: puede puntuar si una respuesta está respaldada por el contexto (tipo RAGTruth).
- Capacidades multilingües: solo inglés.
- No soporta generación de texto libre, tool calling ni razonamiento multi-paso en el sentido de un LLM generativo.

## Casos de uso

- Enrutamiento de tickets de soporte: dado un mensaje de cliente, el modelo devuelve en una pasada la probabilidad de que requiera reembolso y el equipo responsable (facturación, técnico), como muestra el ejemplo de la model card con probabilidades de 0,92 y 0,95.
- Triaje de correo y spam: clasificación binaria y multietiqueta de mensajes con umbrales de confianza calibrados, útil para automatizar bandejas de entrada sin generar respuestas.
- Moderación de contenido: evaluación de toxicidad y emociones sobre comentarios usando los conjuntos de Civil Comments, GoEmotions y Measuring Hate Speech con los que fue entrenado.
- Detección de alucinaciones en pipelines RAG: comprobar si una respuesta está respaldada por el contexto recuperado (tipo RAGTruth) antes de mostrarla al usuario.
- Clasificación de intenciones en asistentes conversacionales: determinar la intención del usuario entre opciones predefinidas (estilo Banking77 o CLINC OOS) con probabilidades calibradas para decidir si derivar a un humano.
- Evaluación de calidad de resúmenes: puntuar resúmenes generados en una escala (tipo SummEval) para filtrar salidas de baja calidad en pipelines de generación.
- Análisis de trazas de agentes: etiquetar pasos de agentes (tipo Agent traces) para auditar decisiones y detectar comportamientos anómalos.
- Procesamiento de facturas: extraer decisiones estructuradas sobre documentos de facturación (tipo Invoices) con confianza cuantificada.

## Benchmarks y rendimiento

Evaluado sobre el split de test de 400 casos (2.000 decisiones) de LocalLLaMA/typed-decisions, con las fórmulas del script oficial del benchmark. Exactitud: mayor es mejor; KL respecto al gold, Brier y ECE: menor es mejor.

| Modelo | Exactitud | KL desde gold | Brier | ECE |
|---|---|---|---|---|
| Qwen3-1.7B sin fine-tuning | 0.278 | 1.914 | 0.812 | 0.611 |
| Frecuencias de etiquetas del split de train (ignora la entrada) | 0.481 | 0.327 | 0.181 | 0.036 |
| onepass 1.7B | 0.646 | 0.236 | 0.129 | 0.076 |

Exactitud por tipo de pregunta y flujo de trabajo:

| Categoría | Exactitud |
|---|---|
| Sí/no | 0.755 |
| Elección única | 0.605 |
| Selección de nivel | 0.594 |
| Trazas de agentes | 0.574 |
| Atención al cliente | 0.686 |
| Facturas | 0.654 |
| Incidentes de seguridad | 0.668 |

Conjuntos humanos retenidos (nunca vistos en entrenamiento):

| Conjunto | Siempre la respuesta más común | Exactitud antes → después |
|---|---|---|
| CondaQA (negación, sí/no) | 0.483 | 0.495 → 0.476 |
| Cosmos QA (sentido común, elección única) | 0.260 | 0.529 → 0.506 |
| SummEval (calidad de resumen, nivel) | 0.651 | 0.073 → 0.376 |
| RAGTruth (¿está respaldada la respuesta?, sí/no) | 0.768 | 0.476 → 0.760 |

La exactitud es mixta, pero las probabilidades mejoran en todos los conjuntos: el KL respecto al gold cae en los cuatro.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 de un modelo de 1,7B ocupa aproximadamente 1,8-2 GB; en cuantizaciones menores (si estuvieran disponibles) bajaría de 1,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4060, RTX 4090, así como A100 o H100 para despliegues de alto throughput.
- Cabe en GPU consumer: sí, en cualquier GPU con 4 GB o más de VRAM; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp y el runtime onepass (paquete onepassai con extra serve, que expone un servidor local en el puerto 8000 y una API compatible con endpoints). No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser una sola pasada hacia delante sobre 1,7B parámetros, la latencia por consulta es baja en comparación con modelos generativos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| onepass-decision-qwen3-1.7b | 1,72B (35M LoRA) | no disponible | Decisión tipada calibrada, una pasada | Apache-2.0 | GGUF en Hugging Face |
| onepass-decision-qwen3-0.6b | ~0,6B | no disponible | Decisión tipada calibrada, una pasada | Apache-2.0 | GGUF en Hugging Face |
| Qwen3-1.7B sin fine-tuning | 1,72B | no disponible | LLM generativo general | Apache-2.0 | Hugging Face |

La comparativa con modelos de clasificación especializados (por ejemplo, clasificadores BERT o DeBERTa fine-tuneados) no está disponible en la información proporcionada. El modelo base sin fine-tuning obtiene una exactitud de 0,278 frente a 0,646 del modelo ajustado en el benchmark typed-decisions, lo que cuantifica la mejora del ajuste LoRA para esta tarea.

## Limitaciones y advertencias

- Solo inglés: no se ha entrenado ni evaluado en otros idiomas, por lo que su uso en castellano u otras lenguas no está respaldado.
- Exactitud mixta en conjuntos retenidos: en CondaQA y Cosmos QA la exactitud empeora ligeramente respecto al baseline, aunque las probabilidades mejoran.
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso; su uso está restringido a decisiones tipadas.
- Riesgo de sesgo: entrenado sobre conjuntos de moderación y emoción (Civil Comments, Hate Speech Offensive, GoEmotions, Measuring Hate Speech) que pueden contener sesgos demográficos y culturales heredados de los anotadores.
- Riesgo de alucinación: al no generar texto, el riesgo de alucinación textual es nulo, pero las probabilidades pueden estar mal calibradas en dominios alejados de la distribución de entrenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen3-1.7B también es Apache-2.0, por lo que no hay restricciones adicionales conocidas.
- Longitud de contexto no disponible: se desconoce la ventana máxima, lo que limita la planificación para estados largos.
- Temperatura de calibración fija de 1,05: cambiarla puede degradar la calibración de las probabilidades.
- El benchmark de evaluación (LocalLLaMA/typed-decisions) no se usó en entrenamiento, pero la evaluación se limita a 400 casos y 2.000 decisiones, una muestra modesta.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/samadpls/onepass-decision-qwen3-1.7b-GGUF
- Modelo base ajustado: https://huggingface.co/samadpls/onepass-decision-qwen3-1.7b
- Adaptador LoRA: https://huggingface.co/samadpls/onepass-decision-qwen3-1.7b-lora
- Modelo de 0,6B: https://huggingface.co/samadpls/onepass-decision-qwen3-0.6b-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de código: https://github.com/samadpls/onepass-decision-model
- Paquete PyPI: https://pypi.org/project/onepassai/
- Dataset de evaluación: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Sitio del autor: https://samadpls.com
