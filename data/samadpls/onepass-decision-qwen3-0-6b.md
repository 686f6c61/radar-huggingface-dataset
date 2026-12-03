# samadpls/onepass-decision-qwen3-0.6b

## Resumen

onepass-decision-qwen3-0.6b es un modelo de decisión tipada desarrollado por samadpls a partir del checkpoint Qwen3-0.6B de Alibaba. En lugar de generar texto libre, el modelo recibe un estado (un fragmento de texto) y una serie de preguntas tipadas —verdadero/falso, elección única o selección de un nivel en una escala— y devuelve, en una sola pasada hacia delante, una distribución de probabilidad sobre todas las respuestas posibles de todas las preguntas simultáneamente. Esto elimina por completo el riesgo de salidas malformadas, ya que las respuestas se leen directamente de las puntuaciones del modelo y no se generan token a token.

El modelo parte de la arquitectura transformer densa de Qwen3-0.6B (596.049.920 parámetros reales según safetensors) y se ha afinado mediante LoRA, con aproximadamente 20 millones de parámetros entrenados y posteriormente fusionados en el checkpoint final en bf16. Se entrenó sobre 68.061 textos y 138.928 preguntas procedentes de 19 conjuntos de datos abiertos, incluyendo tareas de inferencia en lenguaje natural, moderación de contenido, clasificación de intenciones, emoción y calidad de resumen.

Su relevancia actual reside en que ofrece una alternativa calibrada y determinista a los modelos generativos para tareas de clasificación y enrutamiento en producción. Al estar calibrado sobre la proporción de anotadores humanos que eligieron cada respuesta (no sobre una única etiqueta), sus probabilidades son interpretables y utilizables directamente como umbrales de decisión en sistemas de agentes, atención al cliente o pipelines de verificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), fine-tuning con LoRA fusionado |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (checkpoint principal); GGUF disponible en repositorio separado (no se detallan los niveles) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo es un transformer denso Qwen3 de 0.6B parámetros, adaptado mediante LoRA (unos 20 millones de parámetros entrenados) y con el adaptador fusionado en el checkpoint final en bf16. La innovación principal no está en la arquitectura, sino en la formulación de la tarea: el prompt se construye con un formato fijo que presenta el estado y las preguntas tipadas con opciones etiquetadas por letras, y la salida se obtiene leyendo las puntuaciones (logits) de las letras correspondientes a cada opción en una única pasada, sin decodificación autoregresiva. Esto permite responder varias preguntas a la vez de forma determinista.

El entrenamiento utilizó 68.061 textos con 138.928 preguntas procedentes de 19 conjuntos de datos abiertos, entre ellos BoolQ, MultiNLI, WANLI, UNLI, Civil Comments, PAWS, VitaminC, SMS Spam Collection, Banking77, CLINC OOS, DBpedia14, Hate Speech Offensive, GoEmotions, Measuring Hate Speech, HelpSteer2 y BRIGHTER. La calibración se realizó sobre la proporción de anotadores humanos que eligieron cada respuesta, con una temperatura de calibración de 1.0. No se menciona el uso de RLHF ni DPO; el ajuste se orienta a la calibración de probabilidades.

## Capacidades

- Clasificación tipada en una sola pasada: preguntas de verdadero/falso, elección única entre opciones y selección de un nivel en una escala.
- Respuesta simultánea a múltiples preguntas sobre un mismo estado, devolviendo una distribución de probabilidad por pregunta.
- Probabilidades calibradas sobre consenso humano, aptas para umbrales de decisión.
- Salidas siempre bien formadas, al no depender de generación de texto.
- Razonamiento de sentido común e inferencia en lenguaje natural (entrenado con MultiNLI, WANLI, Cosmos QA en evaluación).
- Detección de contenido dañino, spam y emociones (entrenado con Civil Comments, Hate Speech Offensive, GoEmotions, Measuring Hate Speech).
- Clasificación de intenciones en dominios conversacionales y bancarios (Banking77, CLINC OOS).
- Evaluación de calidad de resumen y verificación de soporte de respuestas (SummEval, RAGTruth en evaluación).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: parcial, orientado a la toma de decisiones puntuales dentro de trazas de agente (evaluado en la categoría "agent traces").
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: modo de decisión tipada, sin generación de texto ni etiquetas think.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de un mensaje, el modelo devuelve en una pasada la probabilidad de que requiera reembolso y el equipo destinatario (facturación, técnico, etc.), con umbrales calibrados para automatizar la asignación.
- Moderación de contenido en plataformas: clasificación de comentarios según toxicidad, odio o emoción con probabilidades calibradas, lo que permite fijar políticas de revisión humana según el nivel de confianza.
- Clasificación de intenciones en asistentes conversacionales: integración en un pipeline de NLU para determinar la intención del usuario entre un conjunto cerrado de opciones (dominio bancario, telecomunicaciones) con una sola inferencia.
- Verificación de respuestas en sistemas RAG: comprobar si una respuesta generada está respaldada por el contexto recuperado mediante una pregunta de verdadero/falso, usando la probabilidad como señal de abstención.
- Evaluación automática de resúmenes: puntuar la calidad de un resumen en una escala de niveles, aprovechando la calibración para agregar puntuaciones con significado probabilístico.
- Filtrado de spam y fraude: clasificación de SMS o mensajes con preguntas tipadas sobre legitimidad y categoría, con salidas deterministas aptas para reglas de negocio.
- Enrutamiento dentro de agentes: dado un estado intermedio de una traza de agente, decidir la siguiente acción entre opciones predefinidas sin riesgo de formato inválido.

## Benchmarks y rendimiento

Evaluado sobre el split de test de 400 casos (2.000 decisiones) de LocalLLaMA/typed-decisions, con las fórmulas del script oficial del benchmark. Exactitud: mayor es mejor; KL respecto al oro, Brier y ECE: menor es mejor.

| Modelo | Exactitud | KL respecto al oro | Brier | ECE |
|---|---|---|---|---|
| Qwen3-0.6B sin fine-tuning | 0.311 | 0.888 | 0.428 | 0.306 |
| Frecuencias de etiquetas del split de entrenamiento (ignora la entrada) | 0.481 | 0.327 | 0.181 | 0.036 |
| onepass 0.6B | 0.601 | 0.270 | 0.154 | 0.049 |

Exactitud por tipo de pregunta y flujo de trabajo:

| Categoría | Exactitud |
|---|---|
| Verdadero/falso | 0.737 |
| Elección única | 0.518 |
| Selección de nivel | 0.561 |
| Trazas de agente | 0.564 |
| Atención al cliente | 0.630 |
| Facturas | 0.614 |
| Incidentes de seguridad | 0.596 |

Conjuntos humanos retenidos (nunca vistos en entrenamiento):

| Conjunto | Respuesta más común | Exactitud antes → después |
|---|---|---|
| CondaQA (negación, verdadero/falso) | 0.483 | 0.455 → 0.563 |
| Cosmos QA (sentido común, elección única) | 0.260 | 0.282 → 0.373 |
| SummEval (calidad de resumen, nivel) | 0.651 | 0.504 → 0.265 |
| RAGTruth (¿está la respuesta respaldada?, verdadero/falso) | 0.768 | 0.704 → 0.752 |

La exactitud es mixta, pero las probabilidades mejoran en todos los conjuntos: el KL respecto al oro cae en los cuatro.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 1,2 GB de pesos más overhead de activaciones y caché, en torno a 1,5-2 GB en total.
- Cabe en cualquier GPU de consumo moderna: RTX 3060, RTX 4060, RTX 4090, así como en GPUs de datacenter A100 y H100.
- También es viable en CPU para cargas de baja concurrencia, dado el tamaño reducido.
- Opciones de despliegue: transformers (referencia oficial), llama.cpp y Ollama mediante los GGUF publicados en samadpls/onepass-decision-qwen3-0.6b-GGUF, y TGI por ser un checkpoint compatible con text-generation-inference.
- Latencia y throughput: no disponibles en la información proporcionada; al requerir una sola pasada sin generación autoregresiva, la latencia esperada es sustancialmente menor que la de un modelo generativo del mismo tamaño.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| onepass-decision-qwen3-0.6b | 0.6B | No disponible | Decisión tipada calibrada, una pasada | Apache-2.0 | Hugging Face, GGUF, LoRA |
| Qwen3-0.6B (base) | 0.6B | No disponible | Generación de texto | Apache-2.0 | Hugging Face |
| onepass-decision-qwen3-1.7b | 1.7B | No disponible | Decisión tipada calibrada, una pasada | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de la variante 1.7B en la información proporcionada para una comparación numérica directa.

## Limitaciones y advertencias

- Solo admite inglés; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- La exactitud es desigual: 0.601 global, con un rendimiento notablemente inferior en elección única (0.518) y en SummEval, donde empeora respecto a la línea base (0.265 frente a 0.504).
- No es un modelo generativo: no puede producir texto libre, resúmenes ni respuestas abiertas; solo distribuciones sobre opciones predefinidas.
- El formato de prompt es crítico; desviarse del diseño de preguntas tipadas invalida las probabilidades.
- Riesgo de alucinación acotado por diseño (no genera texto), pero las probabilidades pueden estar mal calibradas fuera de la distribución de entrenamiento.
- Sesgos potenciales heredados de los conjuntos de datos de moderación y anotación humana utilizados (Civil Comments, Measuring Hate Speech, HelpSteer2, entre otros); no se documentan análisis de sesgo específicos.
- Licencia Apache-2.0, que permite uso comercial, pero sin garantías del autor sobre el rendimiento en dominios no cubiertos por los datos de entrenamiento.
- La longitud de contexto no está documentada, lo que limita la planificación para estados de entrada largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samadpls/onepass-decision-qwen3-0.6b
- GGUF para llama.cpp: https://huggingface.co/samadpls/onepass-decision-qwen3-0.6b-GGUF
- Adaptador LoRA: https://huggingface.co/samadpls/onepass-decision-qwen3-0.6b-lora
- Variante 1.7B: https://huggingface.co/samadpls/onepass-decision-qwen3-1.7b
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio de código: https://github.com/samadpls/onepass-decision-model
- Paquete PyPI: https://pypi.org/project/onepassai/
- Dataset de evaluación: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Sitio del autor: https://samadpls.com
