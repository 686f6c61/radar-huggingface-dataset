# samadpls/onepass-qwen3-0.6b

## Resumen

onepass-qwen3-0.6b es un modelo de decisión de muy bajo tamaño desarrollado por samadpls (samadpls.com) a partir de un ajuste fino con LoRA sobre Qwen/Qwen3-0.6B. No es un modelo generativo al uso: recibe un texto de estado y un conjunto de preguntas tipadas (sí/no, elegir una opción entre varias, o escoger un nivel en una escala) y devuelve, en una única pasada hacia delante, una distribución de probabilidad sobre todas las respuestas posibles a la vez. Al leer las respuestas directamente de las puntuaciones del modelo en lugar de generar texto, la salida no puede estar malformada.

El modelo está calibrado: se entrenó sobre la proporción de anotadores humanos que eligieron cada respuesta, no sobre una única etiqueta dura. Con 596 millones de parámetros totales (unos 20 millones entrenados con LoRA), está pensado para tareas de clasificación y enrutamiento determinista donde la latencia y la fiabilidad importan más que la generación abierta. Se distribuye con licencia Apache-2.0 y solo soporta inglés.

Es relevante ahora porque ofrece una alternativa calibrada y sin generación a los pipelines de clasificación basados en LLM, con un coste de inferencia mínimo y una salida estructurada garantizada. El autor publica además una variante de 1,7B y versiones GGUF y LoRA por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con LoRA fusionado; cabecera de decisión sobre puntuaciones de opciones |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (no es MoE); 20M entrenados con LoRA |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 en el repo principal; GGUF disponible en repo separado (no se detallan los niveles) |
| Idiomas soportados | inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only, y se ajusta con LoRA (unos 20 millones de parámetros entrenados) fusionando después el adaptador en el checkpoint completo en bf16. La innovación principal no está en la arquitectura sino en la interfaz: el modelo no genera texto, sino que lee las puntuaciones de logits correspondientes a las letras de las opciones (A, B, C…) para cada pregunta y devuelve directamente la distribución de probabilidad normalizada. Esto elimina la posibilidad de salidas malformadas y permite responder todas las preguntas en un solo forward pass.

El entrenamiento usó 68.061 textos con 138.928 preguntas procedentes de 19 conjuntos de datos abiertos, entre ellos BoolQ, MultiNLI, WANLI, UNLI, Civil Comments, PAWS, VitaminC, SMS Spam, Banking77, CLINC OOS, DBpedia 14, Hate Speech Offensive, GoEmotions, Measuring Hate Speech, HelpSteer2 y BRIGHTER. La calibración se realizó sobre la proporción de anotadores que eligieron cada respuesta, con una temperatura de calibración de 1.0. El modelo no se entrenó con el benchmark con el que se evalúa (LocalLLaMA/typed-decisions).

## Capacidades

- Decisión tipada en una sola pasada: responde preguntas de sí/no, de elección única y de nivel en escala, todas a la vez.
- Salida probabilística calibrada por opción, apta para umbrales y enrutamiento.
- Clasificación de texto en dominios diversos: atención al cliente, facturas, incidentes de seguridad, detección de spam, emoción, toxicidad.
- Evaluación de trazas de agente (agent traces) y de soporte de respuestas (RAGTruth).
- Sin generación de texto libre: la salida es siempre una distribución sobre opciones predefinidas.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo thinking.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Enrutamiento de tickets de soporte: dada una queja o consulta, el modelo devuelve en una pasada la probabilidad de que el equipo correcto sea facturación, técnico o ventas, con umbrales calibrados para derivar a revisión humana cuando la confianza es baja.
- Triaje de correos y facturas: clasificación de documentos entrantes según tipo y urgencia usando preguntas de elección única y de nivel, con salida estructurada garantizada para integrarse en un ERP.
- Moderación de comentarios: detección de toxicidad y emociones con probabilidades calibradas, útil para ordenar por riesgo en lugar de aplicar un corte binario.
- Validación de respuestas en pipelines RAG: comprobar si una respuesta está respaldada por el contexto mediante preguntas de sí/no, con probabilidad asociada para decidir si se muestra al usuario.
- Evaluación de trazas de agentes: puntuar si un paso intermedio de un agente es correcto o si la trayectoria cumple criterios, en un solo forward pass y sin generación.
- Control de calidad de resúmenes: asignar un nivel de calidad a un resumen con probabilidad por nivel, para filtrar automáticamente antes de publicación.
- Clasificación de intenciones en asistentes conversacionales: elección única entre intenciones predefinidas con latencia mínima por su tamaño de 0,6B.

## Benchmarks y rendimiento

Evaluado sobre el split de test de 400 casos (2.000 decisiones) de LocalLLaMA/typed-decisions. Accuracy: mayor es mejor; KL, Brier y ECE: menor es mejor.

| Modelo | Accuracy | KL from gold | Brier | ECE |
|---|---|---|---|---|
| Qwen3-0.6B sin ajuste | 0.311 | 0.888 | 0.428 | 0.306 |
| Frecuencias de etiquetas del train split (ignora la entrada) | 0.481 | 0.327 | 0.181 | 0.036 |
| onepass 0.6B | 0.601 | 0.270 | 0.154 | 0.049 |

Accuracy por tipo de pregunta y flujo (onepass 0.6B):

| Categoría | Accuracy |
|---|---|
| Sí/no | 0.737 |
| Elegir una | 0.518 |
| Elegir nivel | 0.561 |
| Trazas de agente | 0.564 |
| Atención al cliente | 0.630 |
| Facturas | 0.614 |
| Incidentes de seguridad | 0.596 |

Conjuntos humanos retenidos (nunca vistos en entrenamiento):

| Conjunto | Respuesta más común | Accuracy antes → después |
|---|---|---|
| CondaQA (negación, sí/no) | 0.483 | 0.455 → 0.563 |
| Cosmos QA (sentido común, elegir una) | 0.260 | 0.282 → 0.373 |
| SummEval (calidad de resumen, nivel) | 0.651 | 0.504 → 0.265 |
| RAGTruth (¿respuesta respaldada?, sí/no) | 0.768 | 0.704 → 0.752 |

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 1,2 GB para los pesos, más overhead de activaciones y contexto; cómodo en GPUs de 4 GB o más.
- Cuantizado en 8 bits, el autor muestra ejemplos funcionales; en 4 bits cabría en GPUs integradas o de gama muy baja.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; también A100/H100 para lotes grandes.
- Cabe en GPU consumer y en muchas iGPU con cuantización agresiva.
- Despliegue: transformers (referencia), llama.cpp/Ollama mediante los GGUF publicados, y text-generation-inference por compatibilidad de pipeline.
- Latencia y throughput: no disponibles de forma numérica; al ser un único forward pass de 0,6B, la latencia por petición es muy baja en comparación con modelos generativos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| onepass-qwen3-0.6b | 0,6B | no disponible | Decisión tipada calibrada, una pasada | Apache-2.0 |
| Qwen3-0.6B (base) | 0,6B | no disponible | Generación abierta | Apache-2.0 |
| onepass-qwen3-1.7b | 1,7B | no disponible | Decisión tipada calibrada, una pasada | Apache-2.0 |

No se dispone de datos de benchmarks de las alternativas en la información proporcionada más allá de la fila de Qwen3-0.6B sin ajuste incluida en la tabla de resultados.

## Limitaciones y advertencias

- Solo inglés; no se ha entrenado ni evaluado en otros idiomas.
- No es un modelo generativo: no sirve para texto libre, resúmenes ni diálogo abierto.
- Accuracy mixta en conjuntos retenidos: en SummEval cae por debajo de la línea base de respuesta más común (0.265 frente a 0.651), aunque la calibración (KL) mejora en los cuatro conjuntos.
- Riesgo de sesgo heredado de los conjuntos de entrenamiento (Civil Comments, Hate Speech, GoEmotions, Measuring Hate Speech), con posibles desequilibrios demográficos y de anotación.
- Las probabilidades están calibradas para la distribución de entrenamiento; en dominios muy distintos puede requerir recalibración.
- La longitud de contexto no está documentada; conviene validar el truncado en textos largos.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- La salida depende del formato exacto de prompt con el que se entrenó; desviarse de él degrada los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samadpls/onepass-qwen3-0.6b
- GGUF para llama.cpp: https://huggingface.co/samadpls/onepass-decision-qwen3-0.6b-GGUF
- Adaptador LoRA: https://huggingface.co/samadpls/onepass-decision-qwen3-0.6b-lora
- Variante 1,7B: https://huggingface.co/samadpls/onepass-decision-qwen3-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio de código: https://github.com/samadpls/onepass-decision-model
- Paquete PyPI: https://pypi.org/project/onepassai/
- Benchmark: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Sitio del autor: https://samadpls.com
