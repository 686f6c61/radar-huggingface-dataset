# PolloScript/juan-nano

## Resumen

juan-nano es un modelo de 0,6B parámetros desarrollado por PolloScript, obtenido por destilación a partir de juan-mini-4b y construido sobre Qwen/Qwen3-0.6B. Su propósito no es generar texto libre, sino funcionar como un motor de decisión de un solo token: recibe un texto y una pregunta, y responde con sí, no, una letra de una lista de opciones o un signo de interrogación cuando el texto no contiene la información. Junto a la respuesta devuelve la probabilidad asignada a cada opción.

El modelo está pensado para tareas de clasificación de intención, enrutamiento y abstención en inglés y español. Con 596 millones de parámetros (0,6B), un archivo GGUF de 639 MB en cuantización Q8_0 y un archivo safetensors de 1,19 GB en BF16, puede ejecutarse en la CPU de un portátil, lo que lo sitúa en la categoría de modelos de borde para sistemas de decisión ligeros.

Su relevancia radica en la combinación de tamaño reducido, coste de inferencia muy bajo (medido en milisegundos por consulta en GPU de consumo) y una interfaz de salida restringida a un token, que simplifica la integración en pipelines de producción sin necesidad de postprocesado de texto generado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (base Qwen3-0.6B, ajuste fino) |
| Parámetros totales | 596.049.920 (~0,6B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (safetensors), Q8_0 (GGUF 8 bits) |
| Idiomas soportados | inglés, español |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1,19 GB), GGUF (639 MB) |

## Arquitectura y entrenamiento

juan-nano es un ajuste fino (destilación) de Qwen/Qwen3-0.6B, un transformer causal estándar de 0,6B parámetros. El autor lo describe como destilado de juan-mini-4b, el modelo profesor de 4B que se utiliza como referencia de calidad en la evaluación. La interfaz de inferencia restringe la salida a un único token perteneciente al conjunto de opciones permitidas (por ejemplo, YES, NO o etiquetas definidas por el usuario), y la confianza se obtiene aplicando softmax sobre los logits de esos tokens candidatos.

El entrenamiento emplea una mezcla de 16 datasets públicos, entre ellos google/boolq, rajpurkar/squad_v2, nyu-mll/multi_nli, alisawuffles/WANLI, ChilleD/StrategyQA, tau/commonsense_qa, dvilares/head_qa, openlifescienceai/medmcqa, allenai/qasc, google-research-datasets/paws-x, mteb/amazon_massive_intent, mteb/amazon_massive_scenario, tasksource/ruletaker, PolyAI/banking77, bitext/Bitext-customer-support-llm-chatbot-training-dataset y fancyzhx/dbpedia_14. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO. La model card indica que la versión final del modelo se fijó antes de observar sus puntuaciones en el banco de evaluación y que dos versiones internas anteriores habían sido evaluadas previamente.

## Capacidades

- Decisión binaria sí/no sobre un texto y una pregunta, con probabilidades asociadas a cada opción.
- Clasificación de un token eligiendo entre una lista de etiquetas proporcionada por el usuario.
- Abstención explícita: devuelve "?" cuando el texto no responde a la pregunta.
- Clasificación de intención y escenario (los datasets de entrenamiento incluyen amazon_massive_intent y amazon_massive_scenario).
- Enrutamiento de consultas en atención al cliente (banking77, Bitext customer support).
- Clasificación temática de noticias (dbpedia_14).
- Preguntas de sentido común, inferencia textual y razonamiento básico (boolq, multi_nli, WANLI, StrategyQA, commonsense_qa, ruletaker, qasc).
- Conocimiento de dominio médico y de salud (medmcqa, head_qa).
- Multilingüe limitado a inglés y español.
- No es un modelo conversacional de propósito general: no genera texto libre ni mantiene diálogo multi-turno más allá de lo que permite el formato de prompt.
- No se documenta soporte de tool calling, agentes, visión ni audio.

## Casos de uso

- Clasificación de intención en un chatbot: con `--options "billing;shipping;other"` se enrutan consultas entrantes a un departamento; el modelo devuelve una etiqueta y su probabilidad, lo que permite umbralizar y derivar a un humano cuando la confianza es baja.
- Filtrado de FAQ y abstención: usando `--unknown`, el sistema devuelve "?" cuando el documento no contiene la respuesta, lo que evita respuestas inventadas en atención al cliente.
- Verificación de afirmaciones contra un texto corto: responde sí/no a preguntas de tipo bool q sobre bases documentales o tickets, útil en pipelines de validación de datos.
- Enrutamiento de tickets de soporte: clasifica el texto de un correo o incidencia en categorías configurables (facturación, envío, otro) con latencia de milisegundos por consulta.
- Clasificación temática de titulares de prensa o contenidos (dbpedia_14): asignación de tema por artículo en sistemas de aggregación de noticias.
- Triaje documental en lectura de informes médicos: preguntas sí/no sobre informes o guías en la parte de conocimiento médico que el modelo ha visto durante el entrenamiento.
- Moderación y filtrado de contenidos: decisiones binarias sobre si un texto cumple una política definida, con probabilidad asociada para revisión manual en caso de duda.
- Componente de un pipeline de evaluación de calidad: detección rápida de instancias donde un RAG no encuentra la información (abstención) antes de invocar un modelo generativo más grande.

## Benchmarks y rendimiento

El autor publica un banco de 811 preguntas con intervalos de confianza del 95% obtenidos por bootstrap:

| Modelo | Aciertos | Precisión | Intervalo |
|---|---|---|---|
| Qwen3-0.6B sin entrenar | 313 / 811 | 38,6% | 35,4 a 42,0 |
| juan-nano | 605 / 811 | 74,6% | 71,5 a 77,6 |
| juan-nano, GGUF 8 bits | 606 / 811 | 74,7% | 71,8 a 77,7 |
| juan-mini-4b (profesor) en 8 bits | 629 / 811 | 77,6% | 74,6 a 80,5 |

Desglose por parte del banco (juan-nano frente al profesor): inferencia en español 87,5 frente a 65,5; sí o no sobre un texto 78,5 frente a 87,0; temas de noticias 77,0 frente a 87,5; conocimiento general 56,7 frente a 68,0; preguntas de negocio en español 55,7 frente a 77,0. El autor indica que el modelo final fue fijado antes de ver sus puntuaciones, que 14 de las 811 preguntas se parecen a filas de entrenamiento y que, sin ellas, obtiene 593 de 797 (74,4%). Sobre 1.397 preguntas de tareas excluidas del entrenamiento alcanza el 82,8% frente al 89,2% del profesor, cifra que el propio autor considera algo optimista.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

Rendimiento medido en llama.cpp con el archivo de 8 bits y preguntas de 96 tokens de media, tiempos medianos:

| Equipo | Una pregunta | En lote |
|---|---|---|
| RTX 4060 Laptop, 8 GB | 11,7 ms | 295 respuestas por segundo |
| RTX 3050 Ti Laptop, 4 GB | 12,4 ms | 174 respuestas por segundo |
| CPU de portátil (Ryzen) | no disponible (dato truncado) | no disponible |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2 GB en BF16 (safetensors) y alrededor de 0,7 GB en Q8_0 (GGUF), según los tamaños de archivo publicados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; los resultados del autor se obtuvieron en RTX 4060 Laptop (8 GB) y RTX 3050 Ti Laptop (4 GB).
- Cabe en GPU de consumo: sí, en tarjetas de 4 GB o más, y también en la CPU de un portátil con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-server y GGUF), Transformers con PyTorch (safetensors), text-generation-inference (según los tags del repositorio) y endpoints compatibles.
- Latencia y throughput: 11,7 ms por pregunta y 295 respuestas por segundo en RTX 4060 Laptop; 12,4 ms y 174 respuestas por segundo en RTX 3050 Ti Laptop, con llama.cpp y Q8_0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en el banco del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| juan-nano | 0,6B | no disponible | 74,6% (811 preguntas) | Apache 2.0 | Hugging Face, GGUF y safetensors |
| juan-mini-4b (profesor) | 4B | no disponible | 77,6% en 8 bits; 78,2% publicado por su autor | no disponible | Hugging Face (sergiogmn/juan-mini-4b) |
| Qwen3-0.6B (base sin entrenar) | 0,6B | no disponible | 38,6% | no disponible | Hugging Face |

La comparación se limita a los modelos evaluados en el mismo banco por el autor; no hay datos disponibles de otros modelos de clasificación de la misma categoría.

## Limitaciones y advertencias

- No es un modelo generativo de texto libre: su uso previsto es la selección de un token entre opciones; fuera de ese formato los resultados no están garantizados.
- Riesgo de alucinación reducido por diseño (salida restringida a opciones y abstención con "?"), pero el modelo puede responder con seguridad incorrecta cuando el texto es ambiguo o fuera de dominio.
- La puntuación en conocimiento general (56,7%) y en preguntas de negocio en español (55,7%) es sensiblemente inferior a la del profesor de 4B, lo que limita su uso en esos dominios.
- Solo soporta inglés y español; no hay datos de otros idiomas.
- La longitud de contexto no está documentada en la información disponible.
- El banco de evaluación es propio del autor (811 preguntas) y no un benchmark estándar; las cifras no son directamente comparables con las de otros modelos.
- El 82,8% en las 1.397 preguntas de tareas excluidas del entrenamiento puede estar algo inflado, según reconoce el propio autor, porque esas tareas participaron en la selección de la receta de entrenamiento.
- No se ha documentado el proceso de evaluación de sesgos ni de riesgos de la mezcla de datasets (incluye dominios médicos y de atención al cliente).
- Licencia Apache 2.0: permite uso comercial con las condiciones de atribución y aviso de la licencia.
- Para producción conviene umbralizar por confianza y derivar a revisión humana las decisiones con probabilidad baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PolloScript/juan-nano
- Repositorio GitHub: https://github.com/SergioDeIscarValera/juan-nano
- Modelo profesor juan-mini-4b: https://huggingface.co/sergiogmn/juan-mini-4b
- Proyecto levare (música del vídeo): https://github.com/SergioDeIscarValera/levare
- llama.cpp: https://github.com/ggml-org/llama.cpp
