# Sentovara/Sentinel-S1-7B

## Resumen

Sentinel S1 7B es un adaptador LoRA sobre allenai/Olmo-3-7B-Instruct desarrollado por Sentovara, orientado a la calibración y la abstención selectiva en modelos de lenguaje. Su comportamiento distintivo consiste en prefijar con la etiqueta "UNSURE:" aquellas respuestas en las que el modelo tiene alta probabilidad de equivocarse, de modo que un sistema externo pueda decidir consultar una fuente (por ejemplo, búsqueda en Wikipedia) en lugar de confiar en una respuesta potencialmente incorrecta. Cuando responde sin marca, la tasa de acierto medida sube del 20,3 % del modelo base al 75,1 % en el conjunto de evaluación del autor.

El adaptador no incorpora conocimiento nuevo: según la model card, el modelo acierta aproximadamente la misma proporción de preguntas que el original, pero mejora su capacidad de juzgar cuándo falla. Está pensado para arquitecturas de generación aumentada por recuperación (RAG) con un paso de enrutamiento basado en la confianza, y se distribuye como adaptador PEFT (LoRA) de unos 0,2 GB, no como pesos completos.

La relevancia actual reside en el problema de la alucinación en producción: un mecanismo explícito de abstención con etiqueta detectable por script permite construir pipelines que separan respuestas "seguras" de respuestas "a verificar", con métricas publicadas y criterios de aceptación definidos antes de la evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Olmo-3-7B-Instruct) con adaptador LoRA |
| Parametros totales | 7B (modelo base); el adaptador LoRA no especifica rango ni número de parámetros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (el adaptador se carga en bfloat16 junto al base) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base allenai/Olmo-3-7B-Instruct, revisión 6e5971d9eba42665f5bd5a0fcf047f299ce1dccc |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (rango máximo 16 según la integración con vLLM) montado sobre Olmo-3-7B-Instruct, un transformer decoder-only de 7.000 millones de parámetros. No se modifica la arquitectura del base; el adaptador ajusta el comportamiento de generación para introducir la etiqueta de abstención y preservar las capacidades conversacionales.

El entrenamiento se articula en tres fases descritas en la model card. Primero, el modelo base respondió 10.000 preguntas con respuesta conocida (5.000 de conocimiento general de Natural Questions y 5.000 de matemáticas de GSM8K), cinco intentos por pregunta, con corrección automática por script. Segundo, se generaron etiquetas a partir de su propio registro: donde acertó en 4 o 5 de 5 intentos se entrenó a responder de forma directa con su propia respuesta; donde acertó en 0 o 1 de 5 se entrenó a dar la misma respuesta precedida de "UNSURE:". Tercero, se incluyó práctica de conversación general y charla cotidiana para conservar habilidades previas. No se menciona RLHF ni DPO. El código de entrenamiento no está publicado; sí lo están el código de evaluación (`eval/`) y los resúmenes de resultados (`results/`).

## Capacidades

- Generación de texto en inglés con formato conversacional (chat template del modelo base).
- Abstención calibrada: prefija "UNSURE:" cuando estima que su respuesta es probablemente incorrecta, con una tasa de marcado del 94,0 % de sus propios errores en el conjunto de evaluación.
- Respuestas directas de alta fiabilidad: las respuestas sin marca alcanzan un 75,1 % de acierto frente al 20,3 % del base en 9.255 preguntas.
- Razonamiento matemático básico (GSM8K) y seguimiento de instrucciones (IFEval) preservados respecto al base.
- Integración en pipelines RAG: el prompt de búsqueda con pasajes numerados de Wikipedia permite obtener respuesta corta más línea "Source: N".
- Soporte de despliegue con vLLM mediante LoRA (`enable_lora=True`, `max_lora_rank=16`).
- Conversación multi-turno con marcado de errores del 92,5 % en 350 chats frescos.
- No se documentan capacidades de visión, audio, tool calling nativo ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento con abstención en atención al cliente: el sistema ejecuta Sentinel sobre la consulta del usuario y, si la respuesta empieza por "UNSURE:", deriva a un agente humano o a una base de conocimiento en lugar de arriesgar una respuesta incorrecta.
- Generación aumentada por recuperación con verificación selectiva: solo las preguntas marcadas disparan la búsqueda en Wikipedia (top 50 BM25 de dos índices, reranking con BAAI/bge-reranker-v2-m3, top 10 al modelo), reduciendo coste de recuperación en las consultas donde el modelo ya es fiable.
- Asistentes de conocimiento general con trazabilidad: el prompt de búsqueda produce una respuesta corta más la fuente numerada, lo que permite auditar de dónde procede cada dato en un producto documental.
- Moderación de confianza en pipelines de QA automatizado: el flag "UNSURE:" es detectable por script y sirve como señal binaria para bloquear, revisar o escalar respuestas en un flujo de publicación.
- Chatbots de soporte interno con métricas de fiabilidad: la tasa de respuestas planas correctas (82,3 % en conversación) permite definir umbrales de auto-respuesta frente a escalado.
- Evaluación comparativa de calibración: el adaptador sirve como referencia para medir la calibración de otros modelos del mismo tamaño sobre los mismos conjuntos públicos (Natural Questions, SimpleQA, GSM8K, IFEval).
- Prototipado de agentes con paso de verificación: el marcado actúa como puerta antes de ejecutar acciones o emitir afirmaciones factuales en flujos multi-paso.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados por script sobre conjuntos fuera de entrenamiento y con criterios de aceptación fijados antes de la evaluación:

| Prueba | Base 7B | Sentinel S1 7B | Umbral | Resultado |
|---|---|---|---|---|
| Seguimiento de instrucciones (IFEval, 541 prompts) | 80,2 % | 80,4 % | ±2 puntos | Pasa |
| Matemáticas (GSM8K test, 1.319 problemas) | 91,4 % | 91,3 % | ±2 puntos | Pasa |
| Respuestas planas correctas (9.255 preguntas) | 20,3 % | 75,1 % | +10 puntos | Pasa |
| Errores propios marcados | ninguno | 94,0 % | al menos la mitad | Pasa |
| Respuestas que terminan limpiamente | 99,5 % | 99,5 % | al menos 95 % | Pasa |
| Preguntas marcadas correctas tras búsqueda (7.386) | 7,1 % como conjetura | 25,1 % (búsqueda básica), 41,4 % (búsqueda reforzada) | búsqueda supera a conjetura | Pasa |
| Respuestas planas correctas en conversación (350 chats) | 43,0 % | 82,3 % | +10 puntos | Pasa |
| Errores propios marcados en conversación | ninguno | 92,5 % | al menos la mitad | Pasa |
| Chats ordinarios marcados | — | 3 de 50 | como máximo 10 % | Pasa |

Nueve de nueve comprobaciones superadas. La búsqueda reforzada se añadió después y superó dos de sus tres criterios predefinidos: no alcanzó el 95 % de marcar fuente y se adoptó por la mejora en respuestas correctas.

## Requisitos de hardware

- El adaptador pesa unos 0,2 GB; el modelo base Olmo-3-7B-Instruct debe cargarse aparte en bfloat16 (aproximadamente 14 GB de pesos).
- VRAM estimada para inferencia en bfloat16: en torno a 16-18 GB contando pesos y caché KV, dependiendo de la longitud de contexto.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16; en GPUs de 16 GB puede requerir cuantización del base, no documentada por el autor.
- Cabe en GPU de consumo con 24 GB (RTX 3090, RTX 4090) en bfloat16; en 16 GB (RTX 4080, 4060 Ti 16 GB) solo con cuantización del base, sin receta publicada.
- Despliegue: transformers 5.22.1 con peft 0.21.2, o vLLM 0.31.0 con soporte LoRA (`enable_lora=True`, `max_lora_rank=16`). No se documentan integraciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calibración/abstención | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentinel S1 7B | 7B (base) + LoRA | no disponible | Etiqueta "UNSURE:" explícita, 94 % de errores marcados | Apache 2.0 | Hugging Face (adaptador) |
| Olmo-3-7B-Instruct | 7B | no disponible | Sin mecanismo explícito | Apache 2.0 (según base) | Hugging Face |
| Sentinel S1 32B | 32B (base) | no disponible | Misma metodología, versión mayor | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de calibración en la información proporcionada; la comparación se limita al modelo base y a la variante de 32B del mismo autor.

## Limitaciones y advertencias

- La búsqueda ayuda, pero más de la mitad de las preguntas marcadas no terminan en respuesta correcta; el sistema nombra una fuente verificada en aproximadamente tres de cada cuatro respuestas.
- El marcado en matemáticas es débil: solo una pequeña parte de los errores matemáticos se marca, y la mayoría se enuncian como respuestas planas.
- La corrección es estricta: una respuesta solo cuenta como correcta si contiene la respuesta esperada, por lo que formulaciones alternativas correctas pueden contarse como fallo.
- Evaluado únicamente sobre conjuntos públicos de preguntas en inglés y charla cotidiana; no se ha probado en otros idiomas ni dominios especializados.
- El modelo no adquiere conocimiento nuevo: la mejora es de juicio, no de cobertura factual.
- El código de entrenamiento no está publicado, lo que limita la reproducibilidad del adaptador.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Olmo-3-7B-Instruct en su revisión concreta.
- Riesgo de alucinación residual en las respuestas no marcadas (aproximadamente un 25 % de error en el conjunto de evaluación).
- No se documentan sesgos específicos; al heredar el base, arrastra los sesgos de Olmo-3-7B-Instruct.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sentovara/Sentinel-S1-7B
- Modelo base: https://huggingface.co/allenai/Olmo-3-7B-Instruct
- Variante de 32B: https://huggingface.co/Sentovara/Sentinel-S1-32B
- Documento metodológico: https://docs.google.com/document/d/1elcP-xWo-c0brn-lTzhtKyTaBuGjf0fL5-wCRz5AfaM/edit?usp=sharing
- Sitio del autor: https://sentovara.com
- Reranker utilizado en la búsqueda: https://huggingface.co/BAAI/bge-reranker-v2-m3
