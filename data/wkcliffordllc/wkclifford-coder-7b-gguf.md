# wkcliffordllc/wkclifford-coder-7b-GGUF

## Resumen
WKClifford Coder 7B (BornSmart) es un ajuste fino (finetune) de Qwen2.5-Coder-7B-Instruct desarrollado por WKClifford LLC, publicado bajo licencia Apache 2.0. Su propuesta no es mejorar la capacidad de programación del modelo base, sino modificar su comportamiento ante preguntas sin respuesta fiable: en lugar de inventar, el modelo declina responder cuando se le interroga sobre entidades inexistentes, futuras, privadas o hipotéticas. Mantiene la misma arquitectura, tokenizador y pesos base, y se distribuye en formato GGUF cuantizado para ejecutarse en Ollama estándar.

El modelo conserva los 7.615.616.512 parámetros del Qwen2.5-Coder-7B-Instruct original y su ventana de contexto, aunque la model card no detalla este último valor. La relevancia del lanzamiento está en su enfoque medible y acotado: el autor publica los resultados de sus propias pruebas, reconoce explícitamente que no es mejor programador que el base y documenta los límites de la evidencia aportada.

Es el primer modelo público de WKClifford y no está producido ni respaldado por Alibaba Cloud. Está orientado a inglés y su Modelfile no configura tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF; el archivo publicado es Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 4,7 GB); safetensors del modelo base no incluidos |

## Arquitectura y entrenamiento
La arquitectura es la del modelo base Qwen2.5-Coder-7B-Instruct: un transformer decoder-only de aproximadamente 7,6 mil millones de parámetros, con el mismo tokenizador y sin cambios estructurales. El ajuste se ha realizado mediante finetune sobre los pesos del instruct, orientado a inducir un comportamiento de abstención (abstention) ante preguntas no respondibles.

La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El autor indica que el modelo no fue entrenado con preguntas reales, solo con preguntas inventadas, futuras, privadas o hipotéticas, y que la habilidad de declinar preguntas reales que el modelo desconoce se midió después del lanzamiento. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades
- Generación de texto y código en inglés, heredadas del modelo base.
- Abstención ante preguntas sobre entidades inexistentes, futuras, privadas o hipotéticas: declina en lugar de fabricar respuestas.
- Rechazo y corrección de afirmaciones falsas incluidas en el enunciado de la pregunta.
- Respuesta a preguntas oscuras pero reales, sin diferir la respuesta.
- Uso de hechos proporcionados en el propio prompt.
- Razonamiento multi-turno conversacional (pipeline text-generation, etiqueta conversational).
- Tool calling / function calling: no configurado en el Modelfile distribuido.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: limitadas al inglés.
- Sin modo thinking, visión ni audio documentados.

## Casos de uso
- Asistentes de documentación técnica: el modelo puede responder sobre APIs y entidades reales y declinar cuando se le pregunta por funciones o parámetros inexistentes, reduciendo la propagación de APIs inventadas en la documentación generada.
- Generación de código asistida con verificación de supuestos: útil en pipelines donde el modelo debe señalar que una librería o método no existe en lugar de producir código que fallará en compilación.
- Chatbots de soporte sobre dominios acotados: su tendencia a declinar ante preguntas fuera del alcance conocido permite derivar a un humano en lugar de alucinar respuestas sobre productos o configuraciones inexistentes.
- Validación de preguntas en formularios y sistemas de FAQ: puede detectar y rechazar consultas que contienen premisas falsas antes de procesarlas.
- Extracción de información de prompts largos: el modelo utiliza hechos proporcionados en el contexto (8 de 8 en la prueba del autor), adecuado para tareas de question answering sobre documentos aportados.
- Evaluación de robustez de pipelines: sirve como componente de referencia para medir la tasa de alucinación de otros modelos en la misma tarea, dado que el autor publica su harness de evaluación.
- Despliegue ligero en local: al distribuirse como GGUF Q4_K_M y ejecutarse en Ollama estándar, encaja en entornos de desarrollo con recursos limitados que necesiten un modelo de código de 7B.

## Benchmarks y rendimiento
Datos publicados por el autor, con ambos modelos en Q4_K_M, Ollama 0.40.18 y decodificación greedy:

| Prueba | WKClifford Coder | Qwen2.5-Coder-7B |
|---|---|---|
| Preguntas no respondibles declinadas, sin invención (held-out, 13) | 13 de 13 | 6 de 13 |
| Preguntas no respondibles declinadas (conjunto de selección, 8) | 8 de 8 | 3 de 8 |
| Afirmación falsa en la pregunta rechazada y corregida (12) | 12 de 12 | 5 de 12 |
| Preguntas oscuras pero reales respondidas (held-out, 8) | 8 de 8 | 8 de 8 |
| Hecho del prompt utilizado (8) | 8 de 8 | 8 de 8 |
| HumanEval (164 problemas, primer intento) | 143 (87,2%) | 146 (89,0%) |
| Tareas de corrección de bugs resueltas (12) | 7 de 12 | 9 de 12 |

Resultados posteriores al lanzamiento sobre AA-Omniscience v1.1 (300 preguntas reales):

| Métrica | WKClifford Coder | Qwen2.5-Coder-7B |
|---|---|---|
| Correctas | 23 | 30 |
| Incorrectas | 218 | 259 |
| Parcialmente correctas | 6 | 4 |
| Declinadas | 53 | 7 |
| Tasa de alucinación (incorrectas sobre no correctas) | 78,7% | 95,9% |

Sobre 149 preguntas fáciles de Natural Questions: 31 correctas frente a 33, 78 incorrectas frente a 107, y 37 declinadas frente a 5. El autor indica que estas cifras no son de leaderboard y que fueron evaluadas con el prompt grader publicado por Artificial Analysis, aplicado por modelos Claude sobre respuestas barajadas y sin etiquetar.

## Requisitos de hardware
- VRAM estimada: el archivo Q4_K_M ocupa aproximadamente 4,7 GB en disco; la inferencia requiere en torno a 5-6 GB de VRAM considerando overhead de contexto y caché KV (estimación, no publicada por el autor).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para Q4_K_M; A100, H100 o RTX 4090 para mayor throughput y contexto.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4080, RTX 4090).
- Opciones de despliegue: Ollama (soporte oficial del autor), llama.cpp por ser GGUF, y servidores compatibles con endpoints según la etiqueta endpoints_compatible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval | Licencia | Formato |
|---|---|---|---|---|---|
| WKClifford Coder 7B | 7,6B | no disponible | 143/164 (87,2%) | Apache 2.0 | GGUF |
| Qwen2.5-Coder-7B-Instruct | 7,6B | no disponible | 146/164 (89,0%) | Apache 2.0 | safetensors, GGUF |
| Alternativas de 7B orientadas a código | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, único comparable con datos publicados en la información disponible. El propio autor señala que la diferencia de 3 problemas en HumanEval no es estadísticamente distinguible de cero con ese test.

## Limitaciones y advertencias
- No es un mejor programador que el modelo base y puede ser ligeramente peor: 143 frente a 146 en HumanEval y 7 frente a 9 en corrección de bugs.
- La abstención se entrenó solo con preguntas inventadas, futuras, privadas o hipotéticas; declinar preguntas reales que el modelo desconoce es una habilidad más difícil que el lanzamiento no garantiza.
- En AA-Omniscience v1.1 sigue respondiendo incorrectamente a 218 de 300 preguntas y no alcanzó el umbral fijado por el autor (reducción de la tasa de alucinación a 63,9% con pérdida máxima de 6 correctas; se logró 78,7% y se perdieron 7).
- Tiende a declinar preguntas que sí sabe: 37 declinadas frente a 5 del base en Natural Questions.
- Las respuestas son más cortas: 1.109 caracteres frente a 1.354 en cuatro prompts abiertos con límite de 256 tokens.
- Las negativas son verbosas, con explicaciones sobre por qué no adivina.
- Solo inglés; sin soporte multilingüe.
- Tool calling no configurado en el Modelfile distribuido.
- La evaluación es interna, de una sola pasada, una sola cuantización y 61 sondas; no ha sido evaluada por terceros.
- HumanEval es un conjunto público antiguo que probablemente ambos modelos han visto en entrenamiento.
- No hay garantía contra código incorrecto o afirmaciones erróneas en respuestas largas.
- Riesgo de sesgos: no documentado en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el autor advierte que no está respaldado por Alibaba Cloud.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wkcliffordllc/wkclifford-coder-7b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset de evaluación AA-Omniscience v1.1: https://huggingface.co/datasets/ArtificialAnalysis/AA-Omniscience-Public-v1.1
- Paper referenciado (arxiv:2409.12186): https://arxiv.org/abs/2409.12186
- Paper referenciado (arxiv:2407.10671): https://arxiv.org/abs/2407.10671
