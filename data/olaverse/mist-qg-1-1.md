# olaverse/MIST-QG-1.1

## Resumen
MIST-QG-1.1 es un modelo de generacion de preguntas (question generation) desarrollado por Olaverse, afinado a partir de MIST-QG-1.0, que a su vez deriva de Qwen3.5-4B-Base. Su funcion es leer un pasaje y producir las preguntas que ese pasaje responde, con control explicito del idioma de salida y del numero de preguntas. Esta pensado como generador de datos sinteticos para entrenar embedders y rerankers, dentro de la familia MIST junto a MIST-Embed y MIST-Rerank.

El modelo tiene 4.539.265.536 parametros (aproximadamente 4B) y esta entrenado sobre 324 idiomas, incluyendo lenguas con muy pocos datos, con enfasis en idiomas africanos y de bajos recursos. La version 1.1 anade control del numero de preguntas (de 1 a N), mas direcciones cross-lingual (pasaje en cualquier idioma a preguntas en ingles o frances, y pasaje en ingles o frances a preguntas en 30 idiomas mayoritarios, ademas de traduccion entre esos 30) y mejoras en la calidad de las preguntas generadas.

Su relevancia actual radica en que ofrece calidad cercana a modelos mucho mayores en la tarea de generar pares consulta-pasaje utiles para retrieval, con un coste de inferencia bajo: un unico GPU con vLLM permite generar preguntas para millones de pasajes. La licencia Apache 2.0 y la disponibilidad de pesos en safetensors y GGUF facilitan su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-4B-Base, tag `qwen3_5`) |
| Parametros totales | 4.539.265.536 (aproximadamente 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configuracion recomendada `max_model_len=4096`); pasajes de hasta aproximadamente 2000 caracteres |
| Tipos de cuantizacion | GGUF disponible en `olaverse/MIST-QG-1.1-GGUF`; niveles concretos no disponibles |
| Idiomas soportados | 324 idiomas de entrenamiento; salida cross-lingual a 30 idiomas mayoritarios mas ingles y frances |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 9.1 GB); GGUF en repositorio separado |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only de aproximadamente 4B parametros, construido sobre Qwen3.5-4B-Base y afinado completamente (full fine-tune) a partir de MIST-QG-1.0. La interfaz es de prompt en texto plano, sin plantilla de chat: se indica el idioma del pasaje, el numero de preguntas deseado y el idioma de las preguntas, y el modelo responde con una pregunta por linea precedida de `- `.

Los detalles sobre el volumen de tokens de entrenamiento, la composicion exacta del dataset y el uso de RLHF o DPO no estan disponibles en la informacion proporcionada. La model card si documenta que el entrenamiento cubre 324 idiomas, con especial atencion a lenguas de bajos recursos y africanas, y que la version 1.1 amplia las direcciones cross-lingual y el control del numero de preguntas. No se detallan innovaciones de decodificacion especulativa ni mecanismos de atencion alternativos.

## Capacidades
- Generacion de preguntas a partir de un pasaje, en el mismo idioma o en otro distinto.
- Control del numero de preguntas solicitado (de 1 a N); en cross-lingual genera exactamente N, en mismo idioma trata N como maximo y evita rellenar con preguntas debiles.
- Generacion cross-lingual: pasaje en cualquier idioma a preguntas en ingles o frances; pasaje en ingles o frances a preguntas en 30 idiomas mayoritarios; y entre esos 30 idiomas.
- Cobertura de 324 idiomas, incluidos idiomas de bajos recursos y africanos.
- Generacion de pares consulta-pasaje utiles para entrenamiento de retrieval (las preguntas recuperan su propio pasaje con round-trip R@1 de 0.70).
- Generacion de datos sinteticos para embedders y rerankers.
- Salida estructurada simple: una pregunta por linea con prefijo `- `, con parada automatica.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso
- Generacion de datos de entrenamiento para retrieval: dado un corpus de pasajes en cualquiera de los 324 idiomas, el modelo produce pares consulta-pasaje que alimentan el entrenamiento de embedders y rerankers; su round-trip R@1 de 0.70 indica que las preguntas recuperan su propio pasaje con frecuencia.
- Aumento de datos para idiomas de bajos recursos: en lenguas con pocos cientos de pasajes de entrenamiento, genera preguntas utilizables (28% en las mas raras) donde modelos mayores rinden entre 15% y 25%, lo que permite construir datasets donde antes no habia material.
- Creacion de benchmarks de QA y recuperacion: a partir de documentos existentes se generan preguntas evaluables para medir sistemas de busqueda o lectura comprensiva en multiples idiomas.
- Traduccion cross-lingual de consultas para busqueda multilingue: con un pasaje en un idioma se generan preguntas en ingles o frances (77% utilizables) o en cualquiera de los 30 idiomas mayoritarios, lo que sirve para entrenar recuperadores que cruzan idiomas.
- Generacion de FAQs y material de estudio: a partir de documentacion tecnica, articulos o manuales se producen preguntas de repaso en el idioma solicitado, controlando cuantas se quieren.
- Enriquecimiento de indices de busqueda interna: para cada documento de una base corporativa se generan varias consultas plausibles que se indexan junto al documento, mejorando la recuperacion ante consultas formuladas de forma natural.
- Generacion masiva a bajo coste: con 4B parametros y vLLM en un solo GPU, es viable procesar millones de pasajes en pipelines de datos sinteticos sin depender de APIs externas.

## Benchmarks y rendimiento
Los datos de la model card se expresan como porcentaje de preguntas "utilizables" (el pasaje las responde, encuentran su propio pasaje en busqueda, no estan copiadas del pasaje y estan en el idioma solicitado). Mayor es mejor.

| Benchmark | MIST-QG-1.1 | Qwen3.5-27B | Llama 3.3 70B | Qwen3.5-9B | gpt-oss-20b | Gemma 4 31B |
|---|---|---|---|---|---|---|
| Media en 238 idiomas (mismo idioma) | 46% | 47% | 43% | 42% | 39% | 51% |
| Idiomas de muy bajos recursos | 28% | 15-25% (rango de Qwen, gpt-oss y Llama hasta 70B) | 15-25% | 15-25% | 15-25% | 32% |
| Cross-lingual (preguntas en ingles o frances) | 77% | 71% | 70% | no disponible | no disponible | 67% |
| Round-trip R@1 | 0.70 | no disponible | no disponible | no disponible | no disponible | no disponible |

En el test de control del numero de preguntas, con prompt cross-lingual genero exactamente N preguntas para todo N de 1 a 5. En cross-lingual produce aproximadamente 1,75 preguntas por pasaje, frente a una en la version 1.0. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 9-10 GB en precision de 16 bits (pesos de 9.1 GB mas overhead); en cuantizacion GGUF de 8 bits cabe en torno a 5-6 GB y en 4 bits alrededor de 3-4 GB (estimaciones, no confirmadas en la model card).
- GPU recomendadas: A100, H100 o L40S para generacion masiva; una RTX 4090 (24 GB) es suficiente para inferencia en 16 bits con contexto de 4096 tokens.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y tarjetas con 8 GB o mas usando cuantizacion GGUF.
- Despliegue: vLLM es la opcion recomendada por el autor (`max_model_len=4096`, `max_tokens=320`, `temperature=0.3`, `top_p=0.9`); llama.cpp y Ollama mediante los GGUF de `olaverse/MIST-QG-1.1-GGUF`; tambien disponible via API en Olaverse (`mist-qg-1.1` en `POST /v1/questions/generate`).
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo indica que a 4B "corre comodamente en un solo GPU" y que la generacion de millones de pasajes es practica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad misma lengua (238 idiomas) | Idiomas de bajos recursos | Cross-lingual | Licencia |
|---|---|---|---|---|---|---|
| MIST-QG-1.1 | aproximadamente 4B | 4096 | 46% | 28% | 77% | Apache 2.0 |
| Qwen3.5-9B | 9B | no disponible | 42% | 15-25% | no disponible | no disponible |
| Qwen3.5-27B | 27B | no disponible | 47% | 15-25% | 71% | no disponible |
| Llama 3.3 70B | 70B | no disponible | 43% | 15-25% | 70% | no disponible |
| Gemma 4 31B | 31B | no disponible | 51% | 32% | 67% | no disponible |
| gpt-oss-20b | 20B | no disponible | 39% | 15-25% | no disponible | no disponible |

MIST-QG-1.1 iguala o supera en calidad media a modelos entre 2 y 17 veces mayores, y lidera claramente en generacion cross-lingual con 77% de preguntas utilizables. Solo Gemma 4 31B lo supera en calidad media y en idiomas de bajos recursos, a costa de un tamano mucho mayor.

## Limitaciones y advertencias
- No se han documentado sesgos especificos del modelo en la informacion disponible; al entrenarse sobre 324 idiomas con cobertura desigual, la calidad varia notablemente entre lenguas (46% de media frente a 28% en las mas raras).
- Riesgo de alucinacion: el propio criterio de "pregunta utilizable" implica que parte de las preguntas generadas no son respondidas por el pasaje, estan copiadas de el o no estan en el idioma pedido; en produccion conviene filtrar o validar las salidas.
- En generacion en el mismo idioma, el numero solicitado se trata como maximo, no como objetivo: puede devolver menos preguntas si el pasaje no da para mas.
- El modelo solo genera preguntas; no responde preguntas, no hace retrieval por si mismo ni verifica la calidad de sus salidas.
- La interfaz es texto plano sin plantilla de chat; usar plantillas de chat puede degradar el comportamiento.
- Los nombres de idioma deben escribirse completos y en ingles ("Spanish", "Japanese", "Yoruba"), no como codigos ISO.
- Los pasajes deben limitarse a aproximadamente 2000 caracteres; el contexto maximo recomendado es de 4096 tokens.
- Licencia Apache 2.0: permite uso comercial, pero no se detallan condiciones adicionales de atribucion en la informacion disponible.
- No se documentan capacidades de tool calling, agentes, vision ni audio; no debe asumirse que las tiene.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/olaverse/MIST-QG-1.1
- Version GGUF: https://huggingface.co/olaverse/MIST-QG-1.1-GGUF
- Coleccion MIST-QG 1.1: https://huggingface.co/collections/olaverse/mist-qg-11-6af865b795c64cce97c1f0a1
- Modelo base MIST-QG-1.0: https://huggingface.co/olaverse/MIST-QG-1.0
- Modelo original Qwen3.5-4B-Base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Consola de desarrollador de Olaverse: https://console.olaverselab.com
- Documentacion de la API de generacion de preguntas: https://docs.olaverselab.com/api/questions/
