# samadpls/onepass-decision-qwen3-0.6b-lora

## Resumen

onepass-decision-qwen3-0.6b-lora es un adaptador LoRA de tipo PEFT sobre el modelo base Qwen/Qwen3-0.6B, desarrollado por samadpls. No es un modelo generativo convencional: es un modelo de decisión tipada que, dado un texto de entrada (el "estado") y una o varias preguntas con opciones cerradas (sí/no, elegir una opción, seleccionar un nivel en una escala), devuelve una distribución de probabilidad sobre cada respuesta posible en una única pasada hacia delante, sin generar texto.

La propuesta diferencial es que las respuestas se leen directamente de las puntuaciones (logits) del modelo en posiciones fijas del prompt, de modo que la salida nunca puede estar malformada. Además, el adaptador se entrenó con la proporción de anotadores humanos que eligieron cada respuesta, no con una única etiqueta, lo que produce probabilidades calibradas (temperatura de calibración 1.0).

El adaptador entrena 20M parámetros sobre los 0.6B del modelo base, con rango 32 y alpha 64 sobre los siete módulos de atención y MLP en las 28 capas del transformer. Se distribuye bajo licencia Apache-2.0, solo en inglés, y está pensado para tareas de clasificación y enrutamiento en producción donde se necesita una salida estructurada y probabilística con latencia mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA de PEFT |
| Parametros totales | 0.6B (modelo base Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Parametros entrenados | 20M (adaptador LoRA) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en repo separado (samadpls/onepass-decision-qwen3-0.6b-GGUF); variante de 8 bits mencionada en la model card |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en repositorio aparte |
| Rango / alpha LoRA | 32 / 64, sin dropout |
| Modulos objetivo | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj (28 bloques) |
| Tamano del adaptador | 81 MB en fp32 |
| Temperatura de calibracion | 1.0 |
| Datos de entrenamiento | 68.061 textos con 138.928 preguntas de 19 datasets abiertos |

## Arquitectura y entrenamiento

El modelo base es Qwen3-0.6B, un transformer decoder-only de la familia Qwen3. Sobre él se aplica un adaptador LoRA con rango 32 y alpha 64, sin dropout, que modifica las proyecciones de atención (q_proj, k_proj, v_proj, o_proj) y de la MLP (gate_proj, up_proj, down_proj) en las 28 capas del modelo. El adaptador entrena 20M parámetros y ocupa 81 MB en fp32.

El entrenamiento utiliza 68.061 textos con 138.928 preguntas procedentes de 19 datasets abiertos, entre ellos google/boolq, nyu-mll/multi_nli, alisawuffles/WANLI, google/civil_comments, tals/vitaminc, PolyAI/banking77, clinc/clinc_oos, fancyzhx/dbpedia_14, google-research-datasets/go_emotions, nvidia/HelpSteer2 y brighter-dataset/BRIGHTER-emotion-intensities. La innovación técnica clave es el entrenamiento sobre la distribución de respuestas de anotadores humanos en lugar de etiquetas duras, lo que permite obtener probabilidades calibradas. El mecanismo de inferencia coloca cada pregunta con sus opciones como letras (A, B, C...) seguidas de `Answer:`, y las puntuaciones del modelo para esas letras en esa posición se interpretan como probabilidades de respuesta. Un placeholder fijo tras cada slot impide que la respuesta de una pregunta contamine la siguiente.

## Capacidades

- Clasificación de texto con preguntas tipadas: sí/no, elección única entre opciones y selección de nivel en una escala.
- Salida probabilística calibrada sobre todas las opciones de todas las preguntas en una sola pasada.
- Respuesta a múltiples preguntas simultáneas sobre un mismo texto de entrada.
- Enrutamiento y etiquetado estructurado sin generación de texto libre (la salida no puede estar malformada).
- Evaluación de trazas de agentes, atención al cliente, facturas e incidentes de seguridad (categorías evaluadas en el benchmark).
- Detección de soporte de respuestas en contextos RAG (evaluado en RAGTruth).
- Capacidades multilingües: no disponibles; solo inglés.
- Tool calling / function calling: no disponible como capacidad generativa; el modelo no genera llamadas a herramientas.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Enrutamiento de tickets de soporte: dado un mensaje de cliente, el modelo devuelve en una pasada la probabilidad de que sea una solicitud de reembolso y la del equipo destinatario (facturación, técnico, etc.), como muestra el ejemplo de la model card (reembolso 0.96, equipo billing 0.98). Es adecuado por su latencia mínima y su salida estructurada.
- Moderación de contenido: clasificar comentarios según odio, toxicidad o emociones (entrenado con civil_comments, hate_speech_offensive, go_emotions y measuring-hate-speech) con probabilidades calibradas que permiten fijar umbrales operativos.
- Clasificación de intenciones en asistentes conversacionales: usar las preguntas de elección única sobre dominios de banking77 y clinc_oos para determinar la intención del usuario sin generación de texto.
- Validación de respuestas en pipelines RAG: comprobar si la respuesta generada está respaldada por el contexto recuperado (evaluado en RAGTruth con precisión 0.752), integrándolo como filtro previo a la entrega al usuario.
- Etiquetado de datos a escala: anotar grandes volúmenes de texto con preguntas tipadas y obtener distribuciones de probabilidad que reflejan el desacuerdo entre anotadores, útil para curar datasets de entrenamiento.
- Evaluación de calidad de resúmenes: seleccionar un nivel en una escala sobre la calidad de un resumen (evaluado en SummEval), con probabilidades que permiten comparar alternativas de forma granular.
- Clasificación de spam en SMS: usar el modelo sobre sms-spam-collection como filtro binario de bajo coste en pasarelas de mensajería.
- Análisis de sentimiento y emoción en reseñas: preguntas de escala sobre intensidad emocional (BRIGHTER-emotion-intensities) para priorizar casos en atención al cliente.

## Benchmarks y rendimiento

Evaluado sobre el split de test de 400 casos (2.000 decisiones) de LocalLLaMA/typed-decisions, con las fórmulas del script de evaluación del propio benchmark. Exactitud: mayor es mejor; KL, Brier y ECE: menor es mejor.

| Modelo | Exactitud | KL from gold | Brier | ECE |
|---|---|---|---|---|
| Qwen3-0.6B sin fine-tuning | 0.311 | 0.888 | 0.428 | 0.306 |
| Frecuencias de etiquetas del split de train (ignora la entrada) | 0.481 | 0.327 | 0.181 | 0.036 |
| onepass 0.6B | 0.601 | 0.270 | 0.154 | 0.049 |

Exactitud por tipo de pregunta y flujo de trabajo:

| Categoría | Exactitud |
|---|---|
| Sí/no | 0.737 |
| Elegir una opción | 0.518 |
| Elegir un nivel | 0.561 |
| Trazas de agentes | 0.564 |
| Atención al cliente | 0.630 |
| Facturas | 0.614 |
| Incidentes de seguridad | 0.596 |

Conjuntos humanos reservados (nunca vistos en entrenamiento):

| Conjunto | Siempre la respuesta más común | Antes → después |
|---|---|---|
| CondaQA (negación, sí/no) | 0.483 | 0.455 → 0.563 |
| Cosmos QA (sentido común, elegir una) | 0.260 | 0.282 → 0.373 |
| SummEval (calidad de resumen, nivel) | 0.651 | 0.504 → 0.265 |
| RAGTruth (¿está respaldada la respuesta?, sí/no) | 0.768 | 0.704 → 0.752 |

La exactitud es mixta: mejora en CondaQA, Cosmos QA y RAGTruth, pero empeora en SummEval. Las probabilidades mejoran en los cuatro conjuntos (el KL frente al gold cae en todos).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0.6B en fp16 requiere aproximadamente 1,2 GB; en 8 bits, menos de 1 GB; en 4 bits, alrededor de 0,5 GB. El adaptador LoRA añade 81 MB en fp32.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090). Para despliegues de alto throughput, A100 o H100 permiten batchear muchas peticiones.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el modelo base), llama.cpp u Ollama mediante los ficheros GGUF del repositorio samadpls/onepass-decision-qwen3-0.6b-GGUF, y vLLM o TGI para servir el modelo fusionado. El paquete onepassai en PyPI facilita el uso desde Python.
- Latencia y throughput: no disponibles de forma explícita; al tratarse de una única pasada hacia delante sobre un modelo de 0.6B y no generar tokens, la latencia esperada es muy baja en comparación con modelos generativos del mismo tamaño.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| onepass-decision-qwen3-0.6b-lora | 0.6B (20M entrenados) | no disponible | Decisiones tipadas probabilísticas en una pasada | Apache-2.0 | Hugging Face, GGUF, PyPI |
| onepass-decision-qwen3-1.7b-lora | 1.7B | no disponible | Misma tarea, mayor tamaño | Apache-2.0 | Hugging Face |
| Qwen3-0.6B sin fine-tuning | 0.6B | no disponible | Generación de texto general | Apache-2.0 | Hugging Face |
| Clasificadores BERT de la misma tarea | no disponible | 512 tokens típicos | Clasificación supervisada por etiqueta única | variable | Hugging Face |

Frente a Qwen3-0.6B sin ajuste, onepass mejora la exactitud de 0.311 a 0.601 en el benchmark typed-decisions y reduce el ECE de 0.306 a 0.049. Frente a un clasificador BERT convencional, la diferencia es que onepass responde varias preguntas tipadas a la vez con probabilidades calibradas en lugar de una etiqueta única. La variante de 1.7B del mismo autor ofrece un punto intermedio de capacidad.

## Limitaciones y advertencias

- Solo inglés: no se ha entrenado ni evaluado en otros idiomas.
- La exactitud es mixta: en SummEval cae de 0.504 a 0.265, por debajo del baseline trivial de la respuesta más común (0.651). No es fiable para evaluar calidad de resúmenes con este esquema.
- Las preguntas de elección única tienen exactitud baja (0.518), solo ligeramente por encima de la frecuencia de etiquetas del train (0.481).
- El modelo no genera texto: no sirve para tareas generativas, tool calling ni razonamiento multi-paso en el sentido convencional.
- Riesgo de sesgo heredado de los datasets de entrenamiento (civil_comments, hate_speech_offensive, measuring-hate-speech, HelpSteer2), con posibles sesgos demográficos y culturales en las etiquetas.
- Al devolver probabilidades calibradas, las decisiones operativas deben fijar umbrales explícitos; la calibración se midió con temperatura 1.0 y puede desviarse en dominios distintos a los de entrenamiento.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento por si imponen restricciones adicionales sobre los pesos derivados.
- La longitud de contexto no está documentada; para entradas largas conviene verificar el comportamiento empíricamente.
- El adaptador requiere cargar el modelo base Qwen3-0.6B por separado; no es un modelo autónomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samadpls/onepass-decision-qwen3-0.6b-lora
- Modelo completo fusionado: https://huggingface.co/samadpls/onepass-decision-qwen3-0.6b
- Ficheros GGUF: https://huggingface.co/samadpls/onepass-decision-qwen3-0.6b-GGUF
- Variante de 1.7B: https://huggingface.co/samadpls/onepass-decision-qwen3-1.7b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio de código: https://github.com/samadpls/onepass-decision-model
- Paquete PyPI: https://pypi.org/project/onepassai/
- Benchmark typed-decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Sitio del autor: https://samadpls.com
