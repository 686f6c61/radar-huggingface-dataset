# sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v5-GGUF

## Resumen
Qwen3-4B-2507-Turkish-Legal-QA-v5-GGUF es un ajuste fino del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, especializado en preguntas y respuestas sobre derecho turco. Lo desarrolla el usuario sinanelms y se distribuye en formato GGUF cuantizado para su uso con llama.cpp y Ollama. El modelo parte de una base de 4.022 millones de parametros y ha sido entrenado en dos etapas: un ajuste supervisado (SFT) con 10.000 ejemplos y un posterior entrenamiento con DPO (Direct Preference Optimization) sobre 1.200 pares de preferencias.

El problema que aborda es la falta de modelos abiertos con conocimiento practico del ordenamiento juridico turco, un dominio muy especifico y con terminologia propia que los modelos generalistas no cubren con precision. Al estar cuantizado en Q8_0, Q5_K_M y Q4_K_M, puede ejecutarse en equipos de consumo, lo que facilita su despliegue en entornos con recursos limitados.

Es relevante ahora porque combina un modelo base moderno y compacto con un proceso de alineacion especifico de dominio, y porque el autor publica resultados de benchmarks propios sobre conjuntos de evaluacion juridica turca, lo que permite comparar su rendimiento frente a alternativas del mismo nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo se construye sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.022 millones de parametros. El ajuste fino se realizo en dos fases: primero un SFT con 10.000 ejemplos y despues un entrenamiento con TRL DPO sobre 1.200 pares de preferencias. Los conjuntos de datos empleados incluyen sinanelms/hukukisorularV2, Turkish-NLI/legal_nli_TR_V1 y enes1863/turkish-foreigners-labor-law-benchmark, todos ellos orientados a contenido juridico en turco.

No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni la composicion exacta del dataset mas alla de los identificadores citados. Tampoco se documentan innovaciones tecnicas adicionales en la arquitectura del modelo base, como decodificacion especulativa o mecanismos de atencion alternativa.

## Capacidades
- Generacion de texto conversacional en turco, orientada a preguntas y respuestas sobre derecho turco.
- Razonamiento juridico basico: identificacion de articulos, conceptos y elementos legales en las respuestas.
- Soporte de conversaciones multi-turno (etiqueta conversational en Hugging Face).
- Compatible con endpoints y con el ecosistema llama.cpp y Ollama.
- Capacidad de integracion en pipelines de recuperacion aumentada (RAG), tal como reflejan los benchmarks del autor con un sistema hibrido BM25 + BGE-M3 + reranker.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso
- Asistencia juridica en turco para consultas de particulares: el modelo responde preguntas sobre legislacion turca en conversaciones multi-turno, sirviendo como primera capa de orientacion antes de consultar a un profesional.
- Integracion en sistemas RAG juridicos: combinado con un recuperador como BGE-M3 y un reranker, el modelo puede generar respuestas fundamentadas en articulos concretos, tal como se evalua en los benchmarks del autor (hasta un 78,33 % en el conjunto de 200 preguntas con RAG hibrido).
- Despliegue en estaciones de trabajo con recursos limitados: las versiones Q4_K_M (2,50 GB) y Q5_K_M (2,89 GB) permiten ejecutar el modelo en portatiles y equipos sin GPU dedicada mediante llama.cpp u Ollama.
- Prototipado rapido de asistentes legales: la licencia Apache 2.0 y el formato GGUF facilitan la experimentacion y la integracion en demos y aplicaciones internas.
- Analisis de textos legales turcos: el modelo puede resumir o explicar el contenido de normativa y documentos juridicos en turco, apoyandose en su ajuste especifico de dominio.
- Evaluacion comparativa de modelos juridicos: sirve como referencia en investigacion sobre ajuste fino de dominio, ya que el autor publica resultados frente a otros modelos del mismo nicho.

## Benchmarks y rendimiento
Los resultados publicados por el autor corresponden a benchmarks propios de derecho turco. En el conjunto de 200 preguntas held-out con RAG hibrido v2, el modelo obtiene un 78,33 % de puntuacion global, frente al 81,89 % de la version v4 y el 81,26 % de Domyn-Edge-4B v1. Sin RAG, obtiene un 65,94 %. En el benchmark Master-1000 sin RAG, logra un 65,52 % global y una velocidad de 79,9 tokens por segundo. En el benchmark Non-OSYM 649 sin RAG, alcanza un 58,71 % global, por encima del modelo base Qwen3-4B-Instruct-2507 (54,20 %) pero por debajo de la version v4 (60,82 %).

| Benchmark | Modo | Puntuacion |
|---|---|---|
| Turkish Legal QA (200 held-out) | RAG hibrido v2 | 78,33 % |
| Turkish Legal QA (200 held-out) | Sin RAG | 65,94 % |
| Master-1000 | Sin RAG | 65,52 % |
| Non-OSYM 649 | Sin RAG | 58,71 % |
| LawChatAI 72 | RAG hibrido v2 | 22,80 % |

No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 4,3 GB para Q8_0, 2,9 GB para Q5_K_M y 2,5 GB para Q4_K_M, mas el espacio adicional para el contexto.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para Q8_0; para Q4_K_M basta con 4 GB. Una RTX 3060, RTX 4060 o superior es suficiente.
- Cabe en GPU de consumo: si, en todas las versiones cuantizadas, incluidas tarjetas de gama media y algunos portatiles.
- Opciones de despliegue: llama.cpp, Ollama (el repositorio incluye un Modelfile), y cualquier runtime compatible con GGUF.
- Latencia y throughput: el autor reporta 79,9 tokens por segundo en el benchmark Master-1000 con la version Q5_K_M, en el hardware no especificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Non-OSYM 649) | Licencia |
|---|---|---|---|---|
| Qwen3-4B-2507-Turkish-Legal-QA-v5 | 4,02 B | no disponible | 58,71 % | Apache 2.0 |
| Qwen3-4B-2507-Turkish-Legal-QA-v4 | 4,02 B | no disponible | 60,82 % | Apache 2.0 |
| Domyn-Edge-4B-Turkish-Legal-QA-v1 | no disponible | no disponible | 54,06 % | no disponible |
| Qwen3-4B-Instruct-2507 (base) | 4,02 B | no disponible | 54,20 % | Apache 2.0 |

La version v5 mejora al modelo base en el benchmark Non-OSYM 649, pero queda por debajo de la version v4 del mismo autor en ese conjunto, aunque la v5 obtiene mejores resultados que la v4 en el benchmark de 200 preguntas con RAG hibrido (78,33 % frente a 81,89 % de la v4, que es superior en ese conjunto).

## Limitaciones y advertencias
- El modelo esta especializado exclusivamente en derecho turco y en idioma turco; su rendimiento en otros dominios o idiomas no esta documentado y probablemente sea limitado.
- Riesgo de alucinacion juridica: aunque el autor reporta un 15,28 % de respuestas sin halucinacion en el conjunto LawChatAI 72 con RAG, esto implica que una parte significativa de las respuestas puede contener informacion incorrecta o inventada.
- Los benchmarks son propios del autor y no han sido validados de forma independiente; deben interpretarse con cautela.
- La puntuacion en el conjunto LawChatAI 72 sin RAG es muy baja (3,89 %), lo que sugiere que el modelo rinde mal en preguntas abiertas complejas sin apoyo de recuperacion.
- No se debe utilizar como sustituto de asesoramiento juridico profesional; sus respuestas pueden estar desactualizadas o ser incorrectas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la exactitud del contenido juridico.
- No se dispone de informacion sobre sesgos especificos, longitud de contexto maxima ni limitaciones de idioma mas alla del turco.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v5-GGUF
- Modelo base (no GGUF): https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v5
- Modelo base original: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Version anterior v4: https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v4-GGUF
- Version v6: https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v6-GGUF
- Modelo Domyn-Edge-4B: https://huggingface.co/sinanelms/Domyn-Edge-4B-Turkish-Legal-QA-v1-GGUF
- Modelo Gemma4-E2B: https://huggingface.co/sinanelms/Gemma4-E2B-Turkish-Legal-QA-v4-GGUF
- Modelo Qwen2.5-7B-DoRA: https://huggingface.co/sinanelms/Qwen2.5-7B-Instruct-Turkish-Legal-DoRA-GGUF
- Dataset hukukisorularV2: https://huggingface.co/datasets/sinanelms/hukukisorularV2
- Dataset legal_nli_TR_V1: https://huggingface.co/datasets/Turkish-NLI/legal_nli_TR_V1
- Dataset turkish-foreigners-labor-law-benchmark: https://huggingface.co/datasets/enes1863/turkish-foreigners-labor-law-benchmark
