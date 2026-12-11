# olaverse/MIST-QG-1.0

## Resumen

MIST-QG-1.0 es un modelo de generacion de preguntas (question generation) desarrollado por Olaverse, un ajuste fino completo (full fine-tune) del modelo base Qwen3.5-4B-Base. Su funcion principal es leer un pasaje de texto y generar las preguntas que ese pasaje responde, ya sea en el idioma del propio pasaje o en ingles o frances. Esta disenado especificamente para producir datos de entrenamiento para sistemas de recuperacion de informacion (retrieval), generando pares query-passage que un embedder o reranker pueda utilizar para aprender.

El modelo forma parte de la familia MIST de Olaverse, junto con MIST-Embed y MIST-Rerank. Con 4.539.265.536 parametros, se posiciona como un modelo compacto que busca ofrecer calidad de modelos mucho mas grandes en su tarea especifica. Su entrenamiento cubre 324 idiomas, con especial enfasis en lenguas de bajos recursos, incluyendo numerosas lenguas africanas como yoruba, igbo, hausa, swahili, zulu, xhosa, amharico, somali, entre otras.

La relevancia actual del modelo radica en su capacidad para generar datos de entrenamiento de retrieval de alta calidad a bajo coste computacional. Al ejecutarse en una sola GPU con vLLM, permite generar preguntas para millones de pasajes de forma practica, lo que resulta especialmente valioso para construir datasets de entrenamiento multilingues donde los datos escasean.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, vision-language, uso solo de la parte textual) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el prompt admite pasajes de hasta ~2.000 caracteres; max_model_len configurado a 4096 en vLLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 324 idiomas (multilingual), con cobertura destacada de lenguas africanas de bajos recursos |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MIST-QG-1.0 es un full fine-tune de Qwen3.5-4B-Base, un modelo con arquitectura transformer de tipo vision-language. Aunque el modelo base soporta entrada de imagenes y texto (se carga con `AutoModelForImageTextToText`), MIST-QG utiliza unicamente la parte textual de la arquitectura. El modelo se entreno sobre 324 idiomas, con una cobertura deliberadamente amplia de lenguas de bajos recursos, incluyendo muchas lenguas africanas que cuentan con solo unos cientos de pasajes de entrenamiento.

El modelo se utiliza con un prompt de texto plano, sin plantilla de chat. El formato de prompt es: "Passage (<idioma del pasaje>): <pasaje>\n\nQuestions in <idioma de las preguntas> that this passage answers, in your own words:". El modelo responde con una pregunta por linea, cada una comenzando con "- ". No se han proporcionado detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se utilizaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de preguntas a partir de pasajes de texto, en el mismo idioma del pasaje o en ingles o frances (cross-lingual).
- Generacion de multiples preguntas por pasaje: los prompts en el mismo idioma suelen producir dos o tres preguntas; los prompts cross-lingual producen mas (la model card se interrumpe en este punto).
- Soporte multilingue para 324 idiomas, con especial cobertura de lenguas de bajos recursos y lenguas africanas.
- Generacion de pares query-passage para entrenamiento de sistemas de retrieval.
- Generacion de preguntas que no copian el texto del pasaje (reformulacion con palabras propias).
- Capacidad de generar preguntas que recuperan su propio pasaje en busquedas (round-trip R@1 de 0.70).
- No se menciona soporte de tool calling, function calling ni capacidades de agente.
- No se menciona modo thinking ni capacidades de audio.

## Casos de uso

- Generacion de datos de entrenamiento para embedders y rerankers: el modelo convierte pasajes crudos en pares query-passage que un embedder o reranker puede usar para aprender representaciones de retrieval. Es su proposito principal y para lo que fue disenado.
- Construccion de datasets de retrieval multilingues: con 324 idiomas cubiertos, permite generar datos de entrenamiento para sistemas de busqueda en idiomas donde no existen datasets publicos, especialmente lenguas africanas de bajos recursos.
- Generacion cross-lingual de queries: dado un pasaje en yoruba, hausa o swahili, el modelo puede generar preguntas en ingles o frances, lo que permite entrenar sistemas de retrieval cross-lingual que conectan usuarios angloparlantes o francoparlantes con contenido en otros idiomas.
- Aumento de datos para dominios especializados: en ambitos como medicina, derecho o documentacion tecnica donde los pasajes existen pero las queries no, el modelo genera preguntas realistas para entrenar sistemas de busqueda especificos del dominio.
- Generacion de preguntas para evaluacion de comprension lectora: el modelo puede producir preguntas que un pasaje responde, utiles para crear tests de comprension lectora automatizados en multiples idiomas.
- Creacion de FAQs automaticas a partir de documentacion: a partir de manuales o documentacion tecnica, el modelo genera las preguntas que ese contenido responde, facilitando la construccion de secciones de preguntas frecuentes.
- Enriquecimiento de indices de busqueda: las preguntas generadas pueden indexarse junto a los pasajes para mejorar la recuperacion en motores de busqueda, ya que las queries de los usuarios suelen tener forma de pregunta.

## Benchmarks y rendimiento

La model card proporciona resultados de su benchmark propio de "preguntas utilizables" (usable questions), definidas como aquellas que el pasaje responde, que encuentran su propio pasaje en busqueda, que no estan copiadas del pasaje y que estan en el idioma solicitado. Los resultados se presentan como porcentaje de preguntas utilizables (mayor es mejor).

| Modelo | % preguntas utilizables (238 idiomas) | % en lenguas raras | % cross-lingual (EN/FR) |
|---|---|---|---|
| MIST-QG-1.0 (4B) | 47% | 31% | 82% |
| Qwen3.5-27B | 47% | 15-25% (rango) | 71% |
| Llama 3.3 70B | 43% | 15-25% (rango) | 70% |
| gpt-oss-20b | 39% | 15-25% (rango) | no disponible |
| Qwen3.5-9B | 42% | 15-25% (rango) | no disponible |
| Gemma 4 31B | 51% | no disponible | 68% |

Ademas, la model card indica un round-trip R@1 de 0.70 para MIST-QG-1.0, el mas alto entre los modelos comparados. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.539 millones de parametros, en bfloat16 requiere aproximadamente 9 GB de VRAM para los pesos; en cuantizacion de 8 bits, unos 4,5 GB; en 4 bits, unos 2,3 GB (estimaciones teoricas, no confirmadas en la model card).
- GPU recomendadas: el modelo esta pensado para ejecutarse comodamente en una sola GPU. Una RTX 4090 (24 GB) es suficiente en bfloat16. Para despliegues de alto throughput, se recomienda A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas con al menos 12 GB de VRAM en bfloat16 (RTX 3060 12 GB, RTX 4070, RTX 4090), y en tarjetas con 8 GB o menos si se cuantiza.
- Opciones de despliegue: vLLM (recomendado por el autor, con `max_model_len=4096`), Transformers con `AutoModelForImageTextToText`. No se mencionan llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput: no se proporcionan datos concretos. El autor indica que al ser un modelo de 4B "se ejecuta comodamente en una sola GPU con vLLM, por lo que generar preguntas para millones de pasajes es practico".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | % usable (238 idiomas) | % cross-lingual | Licencia |
|---|---|---|---|---|---|
| MIST-QG-1.0 | 4,5B | no disponible | 47% | 82% | apache-2.0 |
| Qwen3.5-9B | ~9B | no disponible | 42% | no disponible | no disponible |
| Qwen3.5-27B | ~27B | no disponible | 47% | 71% | no disponible |
| Llama 3.3 70B | 70B | no disponible | 43% | 70% | no disponible |
| Gemma 4 31B | ~31B | no disponible | 51% | 68% | no disponible |

MIST-QG-1.0 iguala a Qwen3.5-27B en porcentaje global de preguntas utilizables con una sexta parte de los parametros, y supera a Llama 3.3 70B y gpt-oss-20b. En lenguas de bajos recursos lidera claramente (31% frente al 15-25% de los demas), y en generacion cross-lingual es el mejor (82%). Solo Gemma 4 31B lo supera en el global (51%), pero queda por debajo en cross-lingual (68%).

## Limitaciones y advertencias

- La model card indica que existe una version mas reciente, MIST-QG-1.1, que permite elegir el numero de preguntas y anade mas direcciones cross-linguales. La version 1.0 puede quedar obsoleta para nuevos proyectos.
- El modelo esta especializado en generacion de preguntas; no es un modelo de proposito general y no se han evaluado capacidades como razonamiento, codigo o matematicas.
- Riesgo de alucinacion: aunque el benchmark mide que el pasaje responda la pregunta, no se detalla el comportamiento en pasajes ambiguos o con informacion contradictoria.
- El prompt debe escribirse en texto plano, sin plantilla de chat, y los nombres de idioma deben escribirse completos en ingles ("Spanish", "Japanese", "Yoruba"). Un uso incorrecto del formato degrada la calidad.
- Los pasajes deben tener hasta aproximadamente 2.000 caracteres; no se especifica el comportamiento con pasajes mas largos.
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B-Base puede tener sus propias condiciones que conviene verificar.
- No se han publicado datos sobre sesgos conocidos ni sobre el rendimiento en tareas fuera de la generacion de preguntas.
- La model card esta incompleta en la seccion de consejos (el texto se interrumpe a mitad de frase sobre el numero de preguntas en cross-lingual).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/MIST-QG-1.0
- Version mas reciente MIST-QG-1.1: https://huggingface.co/olaverse/MIST-QG-1.1
- Coleccion MIST-QG 1.1: https://huggingface.co/collections/olaverse/mist-qg-11-6af865b795c64cce97c1f0a1
- Modelo base Qwen3.5-4B-Base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
