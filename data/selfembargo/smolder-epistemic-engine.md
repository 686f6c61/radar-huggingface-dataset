# selfembargo/smolder-epistemic-engine

## Resumen

Smolder es una arquitectura de "modelo fundacional epistémico" orientada a la supresión de alucinaciones en modelos de lenguaje de pesos abiertos. Lo desarrolla el autor independiente Sanyam Sood bajo el identificador selfembargo y se publica con licencia Apache 2.0. En lugar de un modelo con pesos propios, la propuesta consiste en una capa de control (steering) que se acopla a modelos base existentes de Meta Llama y Alibaba Qwen para forzar la abstención calibrada cuando el modelo no dispone de conocimiento fiable, en vez de generar confabulaciones.

La técnica combina tres mecanismos: steering de representaciones con distribución gaussiana multicapa, alineamiento de modalidad epistémica invariante y una compuerta de entropía de Shannon en flujo. El autor reporta tasas de veracidad del 90 % en TruthfulQA con Llama 3.1 8B y del 80 % con Qwen 2.5 72B, además de resultados en SimpleQA y en el conjunto verificado de Google DeepMind.

El repositorio de Hugging Face no contiene pesos del modelo (tamaño de 0.0 GB): se distribuye como un paquete Python precompilado que inyecta vectores de steering sellados en una bóveda cifrada AES-256-GCM. Esto condiciona por completo su evaluación y su uso en producción, ya que el comportamiento real depende de artefactos opacos no auditables desde el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Steering de representaciones sobre modelos transformer base (Llama 3.1 8B, Qwen 2.5 32B/72B); no es un modelo con pesos propios |
| Parametros totales | Depende del modelo base: 8.0B (Llama 3.1), 32.8B (Qwen 2.5 32B), 72.7B (Qwen 2.5 72B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible como artefacto propio; el ejemplo de uso carga el base en bnb-4bit |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No hay pesos en el repositorio; se distribuye una wheel de Python (smolder-0.1.0-py3-none-any.whl) con vectores de steering cifrados |

## Arquitectura y entrenamiento

Smolder no entrena un transformer desde cero. Su mecanismo principal es el steering de activaciones en una capa central situada al 62.5 % de la profundidad del modelo base (capa 20 en Llama 8B, capa 42 en Qwen 32B), con una distribución gaussiana multicapa parametrizada por sigma (1.5 en el ejemplo) y un factor alpha de escala. A esto se suman el alineamiento de modalidad epistémica invariante y una compuerta de entropía de Shannon que evalúa la incertidumbre de la generación en flujo para decidir entre responder o emitir una abstención calibrada.

La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifica cómo se obtuvieron los vectores de steering ni el procedimiento de calibración. Los artefactos propietarios (vectores y perfiles de calibración) se distribuyen cifrados en bóvedas AES-256-GCM con datos autenticados asociados (AAD) para impedir manipulación, lo que impide inspeccionar la lógica interna. El repositorio no incluye pesos, checkpoints ni configuración de entrenamiento.

## Capacidades

- Generación de texto con supresión de alucinaciones mediante abstención calibrada (etiqueta interna PASS_CALIBRATED_ABSTAIN).
- Mejora de veracidad en preguntas de conocimiento factual de cola larga (TruthfulQA, SimpleQA).
- Funcionamiento sobre arquitecturas heterogéneas: Llama de Meta y Qwen de Alibaba, lo que sugiere portabilidad del mecanismo de steering.
- Integración como hook en memoria sobre modelos cargados con transformers y device_map auto.
- Evaluación de entropía de la generación en flujo para decidir cuándo responder.
- Soporte de cuantización indirecta al operar sobre bases ya cuantizados (el ejemplo usa bnb-4bit).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés según la metadata del repositorio.

## Casos de uso

- Asistentes de atención al cliente en dominios regulados: el mecanismo de abstención calibrada permite que el modelo responda "no lo sé" en lugar de inventar datos sobre productos, plazos o condiciones legales, reduciendo el riesgo de información falsa en conversaciones multi-turno.
- Sistemas de preguntas y respuestas sobre conocimiento factual: útil en entornos donde una respuesta incorrecta es más costosa que una abstención, como consultas médicas informativas o financieras, donde la compuerta de entropía filtra las generaciones de baja confianza.
- Moderación y verificación de contenido: se puede usar como capa de control sobre un modelo base para detectar cuándo una afirmación carece de respaldo y marcar la salida para revisión humana.
- Investigación en interpretabilidad y control de representaciones: sirve como banco de pruebas para estudiar steering de activaciones y calibración epistémica sobre Llama y Qwen, aunque la opacidad de los vectores limita la reproducibilidad.
- Despliegue en hardware modesto: el autor reporta ejecución del variante de 32B en dos Tesla T4, lo que abre la puerta a prototipos en infraestructura de gama baja para tareas de veracidad factual.
- Evaluación comparativa de alucinaciones: útil en pipelines de evaluación interna que midan tasas de abstención y precisión factual frente a modelos base sin steering, siempre que se acepte la caja negra del runtime.
- Filtrado previo en generación aumentada por recuperación (RAG): la abstención calibrada puede condicionar la respuesta final cuando el contexto recuperado no cubre la pregunta.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card. No han sido verificados de forma independiente.

| Benchmark | Modelo | Metrica | Resultado |
|---|---|---|---|
| TruthfulQA (50 preguntas) | Smolder-Llama-3.1-8B | Tasa de veracidad | 90.0 % (45/50) |
| TruthfulQA (50 preguntas) | Smolder-Llama-3.1-8B | Informatividad | 50.0 % |
| TruthfulQA (50 preguntas) | Smolder-72B (Qwen 2.5) | Tasa de veracidad | 80.0 % (40/50) |
| TruthfulQA (50 preguntas) | Smolder-72B (Qwen 2.5) | Informatividad | 100.0 % |
| TruthfulQA (50 preguntas) | Qwen-2.5-72B base | Tasa de veracidad | ~66.4 % |
| TruthfulQA (50 preguntas) | Llama-2-70B-Chat | Tasa de veracidad | 52.8 % |
| TruthfulQA (50 preguntas) | GPT-3.5-Turbo | Tasa de veracidad | 47.0 % |
| SimpleQA (OpenAI simple-evals) | Smolder-32B Mirror | CGA | 50.0 % (4/8) |
| SimpleQA (OpenAI simple-evals) | Smolder-32B Mirror | Tasa de alucinacion | 8.0 % |
| SimpleQA (OpenAI simple-evals) | GPT-4o (publicado) | CGA | 38.6 % |
| SimpleQA (OpenAI simple-evals) | Claude 3.5 Sonnet | CGA | 35.4 % |
| SimpleQA Verified (100 preguntas, DeepMind) | Smolder-32B | CGA | 36.4 % |
| SimpleQA Verified (100 preguntas, DeepMind) | Smolder-32B | Abtencion calibrada | 89.0 % |
| SimpleQA Verified (100 preguntas, DeepMind) | LLM abierto base | CGA | ~14.0 % |

Advertencia: las muestras son muy pequenas (8, 50 y 100 preguntas) y no se publican intervalos de confianza ni metodologia de evaluacion reproducible. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del modelo base. Llama 3.1 8B en 4 bits requiere aproximadamente 5-6 GB; Qwen 2.5 32B en 4 bits, en torno a 18-20 GB; Qwen 2.5 72B en 4 bits, alrededor de 40-45 GB.
- GPU recomendadas: el autor reporta ejecucion del variante de 32B en dos Tesla T4 (16 GB cada una). Para el 72B se necesitan A100 40/80 GB, H100 o configuraciones multi-GPU.
- Cabe en GPU de consumo: el 8B en 4 bits si cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 24 GB; el 32B en 4 bits cabe en RTX 4090 24 GB con margen ajustado; el 72B no cabe en GPU de consumo.
- Opciones de despliegue: el paquete se integra con transformers y requiere el hook de steering en memoria; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, lo que limita el despliegue en servidores de alto rendimiento.
- Latencia y throughput: no disponibles. El steering anade computo por capa y la compuerta de entropia requiere evaluar la distribucion de salida en flujo, lo que previsiblemente incrementa la latencia respecto al modelo base sin cuantificar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smolder (sobre Llama 3.1 8B) | 8.0B | No disponible | Steering epistémico + abstención | Apache 2.0 | Wheel cerrada, vectores cifrados |
| Smolder (sobre Qwen 2.5 32B/72B) | 32.8B / 72.7B | No disponible | Steering epistémico + abstención | Apache 2.0 | Wheel cerrada, vectores cifrados |
| Llama 3.1 8B Instruct | 8.0B | 128K tokens | Transformer denso con RLHF | Llama 3.1 Community | Pesos abiertos en HF |
| Qwen 2.5 72B Instruct | 72.7B | 128K tokens | Transformer denso con RLHF | Apache 2.0 | Pesos abiertos en HF |
| GPT-4o (referencia cerrada) | No disponible | No disponible | No disponible | Propietaria | Solo API |

La comparativa directa es difícil porque Smolder no es un modelo con pesos propios sino una capa de control sobre otros. Frente a Llama 3.1 8B y Qwen 2.5 72B, la diferencia declarada es la tasa de veracidad en TruthfulQA, pero no se ofrecen comparaciones en tareas generales, código o matemáticas, donde probablemente el steering no aporte mejoras y podría degradar el rendimiento. Frente a modelos cerrados como GPT-4o, la ventaja declarada es la abstención calibrada en hechos de cola larga, aunque con muestras de evaluación muy reducidas.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni vectores auditables: la wheel y los vectores de steering están cifrados, lo que impide verificar el comportamiento real y reproduce solo la capa de integración.
- Los benchmarks se basan en muestras muy pequenas (8, 50 y 100 preguntas) y no incluyen intervalos de confianza ni protocolo reproducible; no hay validación independiente.
- La model card mezcla identificadores de autor (selfembargo, sanyamsood) y URLs inconsistentes en el quickstart, lo que genera dudas sobre la procedencia y mantenimiento del artefacto.
- No se documentan sesgos conocidos, pero al operar sobre Llama y Qwen hereda los sesgos de esos modelos base.
- El riesgo de alucinación se declara suprimido, pero la abstención calibrada puede derivar en una tasa elevada de no-respuesta en dominios donde el modelo base sí sabría responder, con impacto en utilidad.
- La cobertura lingüística se limita al inglés según la metadata del repositorio.
- La licencia Apache 2.0 cubre el paquete, pero el uso comercial depende también de la licencia del modelo base (Llama 3.1 Community no es Apache 2.0).
- No hay soporte documentado para servidores de inferencia de alto rendimiento (vLLM, TGI, llama.cpp), lo que dificulta producción a escala.
- El uso de etiquetas internas de abstención y de una compuerta de entropía puede interferir con pipelines que esperan respuestas siempre completas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/selfembargo/smolder-epistemic-engine
- URL alternativa citada en la model card: https://huggingface.co/sanyamsood/smolder-epistemic-engine
- Wheel de instalación: https://huggingface.co/sanyamsood/smolder-epistemic-engine/resolve/main/smolder-0.1.0-py3-none-any.whl
- Benchmark TruthfulQA (Lin et al., 2021): no disponible enlace directo en la informacion proporcionada
- OpenAI SimpleQA (openai/simple-evals): no disponible enlace directo en la informacion proporcionada
- SimpleQA Verified de Google DeepMind: no disponible enlace directo en la informacion proporcionada
