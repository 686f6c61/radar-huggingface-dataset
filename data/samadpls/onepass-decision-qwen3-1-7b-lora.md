# samadpls/onepass-decision-qwen3-1.7b-lora

## Resumen

onepass-decision-qwen3-1.7b-lora es un adaptador LoRA sobre Qwen/Qwen3-1.7B, desarrollado por samadpls, que convierte un modelo de lenguaje generativo en un clasificador de decisiones tipadas. En lugar de generar texto libre, el modelo recibe un "estado" (un fragmento de texto) junto con preguntas de tipo sí/no, elección única o selección de nivel en una escala, y devuelve una distribución de probabilidad sobre todas las respuestas posibles en un único forward pass. El resultado se lee directamente de las puntuaciones (logits) de los tokens de opción, por lo que la salida nunca puede estar malformada.

La relevancia del modelo reside en su enfoque de calibración: se entrenó sobre la proporción de anotadores humanos que eligieron cada respuesta, no sobre una única etiqueta mayoritaria. Esto lo hace adecuado para tareas de enrutamiento, moderación y evaluación donde interesa una probabilidad fiable más que una etiqueta dura. El adaptador entrena solo 35 millones de parámetros sobre los 1.700 millones del modelo base, con un tamaño de repositorio de 0,1 GB.

El modelo está pensado exclusivamente para inglés y se distribuye con licencia Apache-2.0. Existe una variante de 0,6B y versiones completas y en GGUF publicadas por el mismo autor. Su entrenamiento se realizó sobre 68.061 textos y 138.928 preguntas procedentes de 19 conjuntos de datos abiertos, y se evaluó en un benchmark (LocalLLaMA/typed-decisions) que el modelo nunca vio durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE); 35 millones entrenados con LoRA |
| Longitud de contexto | no disponible (heredada de Qwen3-1.7B; no especificada en la informacion) |
| Tipos de cuantizacion | no disponible en esta ficha; existe repositorio GGUF separado del autor |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer decoder-only. La configuración LoRA usa rango 32, alpha 64, sin dropout, y ataca los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` en los 28 bloques del modelo. El adaptador en fp32 ocupa 140 MB. La innovación clave no está en la arquitectura sino en el formato de la tarea: el prompt presenta el estado y luego cada pregunta con sus opciones etiquetadas como letras (A, B, C...), cada una seguida de `Answer:`. Las puntuaciones del modelo para las letras de opción en esa posición se interpretan como probabilidades de respuesta. Un marcador de posición fijo tras cada hueco impide que una respuesta contamine la siguiente, de modo que todas las preguntas se resuelven simultáneamente en un solo paso.

El entrenamiento utilizó 68.061 textos con 138.928 preguntas de 19 conjuntos de datos abiertos, entre ellos BoolQ, MultiNLI, WANLI, Civil Comments, PAWS, VitaminC, SMS Spam, Banking77, CLINC OOS, DBpedia 14, GoEmotions, Measuring Hate Speech, HelpSteer2 y BRIGHTER. La supervisión no es una etiqueta única sino la distribución de respuestas de anotadores humanos, lo que produce un modelo calibrado. Se aplicó una temperatura de calibración de 1,05 en inferencia. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Clasificación de decisiones tipadas: preguntas de sí/no, elección única entre opciones y selección de nivel en una escala, con distribución de probabilidad por respuesta.
- Salida estructurada por diseño: al leer logits de tokens de opción, la respuesta no puede ser texto malformado.
- Calibración probabilística: entrena sobre proporciones de anotadores, lo que permite usar las probabilidades como señal de confianza.
- Resolución de múltiples preguntas en un solo forward pass, sin generación autorregresiva.
- Capacidades heredadas del modelo base Qwen3-1.7B en la medida en que el adaptador las preserve; la ficha no documenta generación de texto libre, código, matemáticas ni tool calling para este adaptador.
- Sin soporte declarado de visión, audio ni modo de razonamiento explícito.
- Multilingüismo: solo inglés.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de un mensaje, preguntar si requiere reembolso (sí/no) y a qué equipo dirigirlo (elección única); la ficha reporta 0,92 y 0,95 de probabilidad en un ejemplo de este tipo, lo que permite umbrales de derivación automática.
- Moderación de contenido: clasificar comentarios con preguntas de sí/no sobre toxicidad y con escalas de intensidad, aprovechando la calibración para priorizar revisiones humanas según la probabilidad.
- Procesamiento de facturas y documentos: extraer decisiones tipadas (tipo de gasto, aprobación, nivel de riesgo) sobre texto OCR, con precisión reportada de 0,654 en el flujo de facturas del benchmark.
- Triaje de incidentes de seguridad: asignar severidad en escala y categoría en elección única sobre descripciones de incidentes, con 0,668 de precisión en el flujo de seguridad del benchmark.
- Evaluación de resúmenes y respuestas RAG: preguntar si una respuesta está respaldada por el contexto (sí/no) y puntuar calidad en escala; en RAGTruth la precisión sube de 0,476 a 0,760 tras el ajuste.
- Análisis de trazas de agentes: clasificar pasos de un agente (tipo de acción, éxito/fallo) para monitorización de pipelines, con 0,574 de precisión en la categoría de trazas del benchmark.
- Filtrado de spam y clasificación de intenciones: sobre SMS y consultas de banca, usando los conjuntos CLINC OOS y Banking77 presentes en el entrenamiento como dominio de referencia.

## Benchmarks y rendimiento

Evaluado sobre la partición de test de 400 casos (2.000 decisiones) de LocalLLaMA/typed-decisions, no vista en entrenamiento. Accuracy: mayor es mejor; KL, Brier y ECE: menor es mejor.

| Modelo | Accuracy | KL from gold | Brier | ECE |
|---|---|---|---|---|
| Qwen3-1.7B sin ajuste | 0,278 | 1,914 | 0,812 | 0,611 |
| Frecuencias de etiqueta del train (ignora la entrada) | 0,481 | 0,327 | 0,181 | 0,036 |
| onepass 1.7B | 0,646 | 0,236 | 0,129 | 0,076 |

Precisión por tipo de pregunta y flujo (onepass 1.7B):

| Categoría | Accuracy |
|---|---|
| Sí/no | 0,755 |
| Elección única | 0,605 |
| Selección de nivel | 0,594 |
| Trazas de agente | 0,574 |
| Atención al cliente | 0,686 |
| Facturas | 0,654 |
| Incidentes de seguridad | 0,668 |

Conjuntos humanos reservados (nunca vistos en entrenamiento):

| Conjunto | Mayoría trivial | Antes → después |
|---|---|---|
| CondaQA (negación, sí/no) | 0,483 | 0,495 → 0,476 |
| Cosmos QA (sentido común, elección única) | 0,260 | 0,529 → 0,506 |
| SummEval (calidad de resumen, nivel) | 0,651 | 0,073 → 0,376 |
| RAGTruth (respuesta respaldada, sí/no) | 0,768 | 0,476 → 0,760 |

El autor señala que la precisión es mixta, pero las probabilidades mejoran en los cuatro conjuntos (el KL frente al gold cae en todos).

## Requisitos de hardware

- VRAM estimada: el adaptador en fp32 ocupa 140 MB; el modelo base Qwen3-1.7B requiere aproximadamente 3,5 GB en fp16 y alrededor de 1,5 GB en cuantización de 4 bits (estimación orientativa, no publicada en la ficha).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; A100, H100 o L40S para despliegues con concurrencia alta.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, incluso en fp16.
- Despliegue: al ser un adaptador PEFT, se carga con `peft` y `transformers`; para producción pueden usarse vLLM o TGI con soporte de adaptadores LoRA. El autor publica un repositorio GGUF separado para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; al no generar texto y resolver todas las preguntas en un único forward pass, la latencia es sustancialmente menor que la de un modelo generativo del mismo tamaño.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| onepass 1.7B (este) | 1,7B (35M LoRA) | no disponible | Clasificación tipada calibrada | Apache-2.0 | Hugging Face, GGUF, PyPI |
| onepass 0.6B | 0,6B | no disponible | Igual, menor tamaño | Apache-2.0 | Hugging Face |
| Qwen3-1.7B sin ajuste | 1,7B | no disponible | Generación de texto | Apache-2.0 | Hugging Face |
| Clasificador por frecuencias de etiqueta | n/a | n/a | Línea base trivial | n/a | n/a |

La comparación con la línea base de frecuencias es relevante: onepass 1.7B supera en accuracy (0,646 frente a 0,481) y en Brier (0,129 frente a 0,181), aunque la línea base obtiene mejor ECE (0,036 frente a 0,076), lo que indica que onepass está peor calibrado en términos absolutos que una distribución constante. No se dispone de comparación con otros clasificadores neuronales en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe declarado.
- Rendimiento mixto en conjuntos reservados: pierde precisión frente al ajuste previo en CondaQA (0,495 → 0,476) y Cosmos QA (0,529 → 0,506), y en SummEval sigue por debajo de la mayoría trivial (0,376 frente a 0,651).
- Calibración mejorable: el ECE de 0,076 es superior al de la línea base de frecuencias (0,036), por lo que las probabilidades no deben tratarse como perfectamente calibradas sin recalibración adicional.
- Es un adaptador, no un modelo completo: requiere cargar Qwen3-1.7B y aplicar el adaptador; no funciona de forma autónoma.
- Diseñado para decisiones tipadas: no es adecuado para generación de texto libre, código o conversación abierta, aunque herede el modelo base.
- Riesgo de alucinación: limitado por el formato de salida (las respuestas se restringen a opciones predefinidas), pero las probabilidades pueden ser incorrectas si el estado de entrada está fuera de la distribución de entrenamiento.
- Sesgos: los 19 conjuntos de entrenamiento incluyen datos de moderación y emoción con sesgos demográficos y anotaciones subjetivas; no se documenta una auditoría de sesgos.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-1.7B debe verificarse por separado.
- Contexto máximo no documentado en esta ficha; conviene consultar la model card del modelo base antes de usarlo con entradas largas.

## Enlaces

- Adaptador LoRA: https://huggingface.co/samadpls/onepass-decision-qwen3-1.7b-lora
- Modelo completo: https://huggingface.co/samadpls/onepass-decision-qwen3-1.7b
- Versión GGUF: https://huggingface.co/samadpls/onepass-decision-qwen3-1.7b-GGUF
- Variante 0.6B: https://huggingface.co/samadpls/onepass-decision-qwen3-0.6b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de código: https://github.com/samadpls/onepass-decision-model
- Paquete PyPI: https://pypi.org/project/onepassai/
- Benchmark: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Sitio del autor: https://samadpls.com
