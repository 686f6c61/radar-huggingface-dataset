# quanx1808/BRIDGE-3B

## Resumen

BRIDGE-3B es un checkpoint de un agente de búsqueda que combina un razonador basado en Qwen2.5-3B-Instruct con un retriever E5-base-v2 ajustado mediante un adaptador LoRA. Lo desarrolla quanx1808 y se presenta en el artículo "Bilevel Retrieval-Credit-Aware Agentic Reinforcement Learning", aceptado en ICLR 2027. El modelo resuelve preguntas de múltiples saltos alternando entre razonamiento y búsqueda: el LLM decide qué consulta formular y cuándo tiene evidencia suficiente para responder, mientras el retriever aprende a recuperar pasajes que apoyan la respuesta o revelan una pista para la siguiente búsqueda.

La innovación principal es el entrenamiento conjunto mediante optimización bilevel con una aproximación de primer orden eficiente en memoria, que mantiene un único estado del retriever. Según el artículo, cada actualización del retriever reduce un 49,7 % la memoria pico y un 55,8 % el tiempo frente al estimador de dos estados. El repositorio incluye tres checkpoints (dos y tres búsquedas máximas) y el modelo se distribuye bajo licencia qwen-research con idioma inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-3B-Instruct) como razonador + retriever E5-base-v2 con adaptador LoRA |
| Parametros totales | No disponible (el recuento del repositorio no está verificado; no se infiere del tamaño de los pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | other / qwen-research (enlace a la licencia de Qwen2.5-3B-Instruct) |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El sistema empareja un razonador Qwen2.5-3B-Instruct ajustado con un adaptador LoRA para el codificador de consultas del retriever E5-base-v2. El razonador aprende a formular consultas y a combinar evidencia entre búsquedas; el adaptador ajusta el codificador de consultas que mapea cada consulta a un vector comparado con vectores de pasajes fijos. Cada búsqueda devuelve tres pasajes y el agente puede responder antes de alcanzar el límite de búsquedas.

El entrenamiento usa optimización bilevel: primero actualiza el retriever con la recompensa de la respuesta final (RL) y la verosimilitud de la respuesta de referencia dado cada pasaje (RAG), y después actualiza el razonador con la recompensa final de las mismas trayectorias de búsqueda. El LLM se entrena con GRPO en las tres versiones. Los pesos RL/RAG del retriever varían entre checkpoints: 0,1/0,9 en la versión recomendada y 0,8/0,2 en la configuración del artículo y en la de tres búsquedas. Los checkpoints se seleccionaron entre hasta 250 pasos de entrenamiento según el macro exact match (EM) en siete conjuntos de datos.

## Capacidades

- Generación de texto y razonamiento en inglés orientado a preguntas de múltiples saltos.
- Búsqueda iterativa: el modelo decide qué consulta formular y cuándo responder con la evidencia recuperada.
- Recuperación aumentada (RAG) con retriever ajustado conjuntamente mediante LoRA.
- Respuesta a preguntas (question-answering) sobre pasajes recuperados.
- Razonamiento multi-paso con un máximo configurable de búsquedas (dos o tres según el checkpoint).
- Capacidad de responder antes de agotar el límite de búsquedas.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Preguntas de múltiples saltos sobre una base documental: el agente encadena hasta dos o tres búsquedas para reunir evidencia de varios pasajes antes de responder, lo que resulta adecuado para consultas que no se resuelven con una sola recuperación.
- Asistentes de búsqueda corporativa: integrado sobre un índice de pasajes fijos, el retriever ajustado recupera fragmentos relevantes y el razonador sintetiza la respuesta citando la evidencia.
- Sistemas de QA sobre Wikipedia o enciclopedias: los benchmarks reportados (Natural Questions, TriviaQA, HotpotQA, 2WikiMultiHopQA) indican un uso directo en este dominio.
- Investigación en recuperación y RL: el checkpoint sirve como referencia reproducible para estudiar optimización bilevel y crédito de recuperación en agentes de búsqueda.
- Evaluación comparativa de agentes de búsqueda: los tres checkpoints permiten comparar configuraciones de dos y tres búsquedas y distintos pesos RL/RAG en un mismo pipeline.
- Prototipado de agentes de búsqueda en entornos de investigación: al estar basado en un modelo de 3B y un retriever base, es viable para experimentación con recursos moderados, siempre que se respete la licencia de investigación.

## Benchmarks y rendimiento

Evaluación reportada sobre 51.713 preguntas en siete conjuntos de datos en inglés con semilla 42. Puntuaciones como porcentaje de exact match (EM) normalizado:

| Dataset | Recomendado (2 búsquedas) | Configuración del artículo (2 búsquedas) | Tres búsquedas |
|---|---:|---:|---:|
| Natural Questions | 48,01 | 46,32 | 47,53 |
| TriviaQA | 63,15 | 61,65 | 62,13 |
| PopQA | 46,25 | 44,69 | 47,09 |
| HotpotQA | 43,27 | 42,30 | 43,78 |
| 2WikiMultiHopQA | 42,88 | 41,44 | 41,76 |
| MuSiQue | 16,26 | 16,80 | 18,91 |
| Bamboogle | 40,80 | 37,60 | 40,00 |
| Multi-hop EM | 35,80 | 34,53 | 36,11 |
| Macro EM | 42,94 | 41,54 | 43,03 |

El macro EM pondera cada conjunto de datos por igual; el multi-hop EM promedia HotpotQA, 2WikiMultiHopQA, MuSiQue y Bamboogle (la descripción se corta en la información disponible).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio (40,8 GB) incluye los tres checkpoints y no permite inferir la VRAM de una sola configuración.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el componente razonador es un modelo de 3B, pero no se documentan requisitos concretos.
- Opciones de despliegue: la model card indica la librería transformers y la etiqueta text-generation-inference / endpoints_compatible; no se documentan instrucciones para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| BRIDGE-3B | No disponible (razonador Qwen2.5-3B + retriever E5-base-v2) | No disponible | Agente de búsqueda con RL bilevel | qwen-research |
| Qwen2.5-3B-Instruct | 3B | No disponible en esta ficha | LLM instructivo general | qwen-research |
| E5-base-v2 | No disponible en esta ficha | No disponible | Retriever denso | No disponible en esta ficha |

No se dispone de datos comparativos con otros agentes de búsqueda de múltiples saltos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación: no se reportan tasas de alucinación ni mecanismos de abstención más allá de la posibilidad de responder antes del límite de búsquedas.
- Licencia qwen-research: restringe el uso comercial; es necesario revisar los términos de la licencia de Qwen2.5-3B-Instruct antes de cualquier despliegue en producción.
- El rendimiento en MuSiQue es notablemente bajo (16,26–18,91 EM) frente al resto de conjuntos, lo que indica dificultades en preguntas de múltiples saltos más complejas.
- El repositorio contiene tres checkpoints y el tamaño total es de 40,8 GB; no se especifica qué archivos corresponden a cada revisión.
- Los parámetros totales no están verificados y no deben inferirse del tamaño de los pesos.
- No se documentan requisitos de hardware, cuantizaciones ni latencias, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quanx1808/BRIDGE-3B
- Página del proyecto: https://jenniferquanxiao.github.io/BRIDGE/
- Artículo en arXiv: https://arxiv.org/abs/2609.36505
- Artículo en OpenReview (ICLR 2027): https://openreview.net/forum?id=qUEHP1ucAK
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Retriever base: https://huggingface.co/intfloat/e5-base-v2
