# syth1230/wku-chatbot

## Resumen

wku-chatbot (identificado internamente como wku-run-06) es un ajuste fino mediante LoRA del modelo Qwen/Qwen2.5-0.5B-Instruct, desarrollado por el usuario syth1230 en el marco de un proyecto academico de la Universidad Wonkwang (Corea del Sur). El modelo responde en coreano a preguntas sobre la citada universidad, devolviendo respuestas breves en formato JSON estructurado y apoyandose en documentos de referencia que el harness de la aplicacion le pasa junto con la consulta.

Se trata de un modelo muy pequeno (494 millones de parametros) especializado en una unica tarea de dominio cerrado: extraccion de hechos academicos y de servicios de la universidad a partir de contexto recuperado. No es un modelo de proposito general ni un asistente conversacional abierto, sino un componente de un pipeline RAG (retrieval-augmented generation) disenado para un trabajo de fin de curso.

Su relevancia es limitada fuera de ese contexto: no tiene descargas ni likes, la model card documenta exclusivamente el proceso de entrenamiento y evaluacion del autor, y no se han publicado resultados de benchmarks estandar. Resulta util como ejemplo de ajuste fino con LoRA sobre un modelo base pequeno para una tarea de extraccion estructurada con abstención controlada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-0.5B-Instruct) con adaptador LoRA fusionado |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B-Instruct; no especificada en la model card) |
| Tipos de cuantizacion | f16 GGUF (unico formato publicado, 994 MB) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (wku-run-06.gguf); repo de 1.0 GB |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct (revision 7ae557604adf67be50417f59c2c2f167def9a775) |
| Metodo de ajuste | LoRA rank 16 sobre 7 capas lineales, fusionado con el modelo base |
| Datos de entrenamiento | 69 preguntas (43 fact, 11 composite, 15 unknown) |
| Hiperparametros | 5 epocas (90 pasos), learning rate 0.0002, loss medio 0.0497, 156,9 s de entrenamiento |
| Compatibilidad de despliegue | GGUF (Ollama 0.40.21 documentado); endpoints_compatible |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 494 millones de parametros con atencion causal estandar. Sobre el se aplico un adaptador LoRA de rango 16 en siete capas lineales, que posteriormente se fusiono con los pesos base para producir un unico checkpoint en precision f16 y convertirlo a GGUF. No hay innovaciones arquitectonicas propias: el interes esta en el procedimiento de ajuste, no en la arquitectura.

El conjunto de entrenamiento es muy reducido: 69 preguntas elaboradas primero con Claude y revisadas manualmente por el autor, divididas en preguntas factuales (43), compuestas que requieren varios hechos (11) y preguntas sin respuesta posible en los documentos (15). El objetivo de estas ultimas es ensenar al modelo a abstenerse cuando el contexto recuperado no contiene la informacion. El harness de la aplicacion (src/student_bot) envia la pregunta junto con los documentos recuperados y el modelo debe devolver un JSON con los campos de respuestas y fuentes. Las preguntas de validacion y del conjunto publico de 20 items se excluyeron explicitamente del entrenamiento mediante comprobaciones automatizadas (uv run check y uv run train).

## Capacidades

- Generacion de texto en coreano limitada al dominio de la Universidad Wonkwang (historia, simbolos, ubicacion, servicios academicos).
- Extraccion de hechos a partir de contexto recuperado y salida en JSON estructurado con los campos answers, sources y abstain.
- Respuesta a preguntas compuestas que combinan dos o tres hechos en una sola salida.
- Capacidad de abstención: el modelo puede marcar abstain cuando la respuesta no figura en el contexto, aunque su rendimiento en este aspecto es deficiente (ver limitaciones).
- No dispone de soporte documentado de tool calling ni function calling mas alla del formato JSON de salida.
- No dispone de capacidades de agente, razonamiento multi-paso, vision, audio ni modo thinking.
- Multilingue: solo coreano segun la model card; el modelo base soporta mas idiomas, pero el ajuste no esta evaluado fuera del coreano.

## Casos de uso

- Chatbot de informacion universitaria: integrado en el harness RAG del proyecto, responde a estudiantes sobre historia, simbolos y servicios de la Universidad Wonkwang usando los documentos recuperados como unica fuente.
- Extraccion estructurada de hechos: convierte texto recuperado en JSON con respuestas y fuentes citadas, lo que facilita la validacion automatica y la trazabilidad en un pipeline de preguntas y respuestas.
- Filtro de abstención en dominios cerrados: el modelo intenta detectar cuando la respuesta no esta en el contexto y devolver abstain, un patron reutilizable en sistemas que deben evitar inventar datos.
- Prototipo docente de ajuste fino: sirve como ejemplo reproducible de LoRA sobre un modelo de 0,5B con un dataset minimo y despliegue en Ollama, util en cursos de NLP aplicado.
- Evaluacion de pipelines RAG: al devolver las fuentes utilizadas, permite medir la calidad de la recuperacion ademas de la generacion, como muestra la tabla de fallos por tipo de la model card.
- Despliegue en entornos con recursos minimos: el GGUF f16 de 994 MB cabe en CPU y en GPUs de gama baja, lo que permite ejecutarlo en portatiles o servidores sin acelerador dedicado.
- Base para ampliaciones de dominio: al ser un LoRA fusionado sobre un modelo Apache 2.0, puede reajustarse o sustituirse el dataset para cubrir otras instituciones con el mismo esquema de salida JSON.

## Benchmarks y rendimiento

Los unicos datos disponibles son las evaluaciones internas del autor con el corrector de la semana 14 del curso (sobre 100 puntos), no benchmarks estandar:

| Conjunto | Items | Total | fact | composite | unknown |
|---|---:|---:|---:|---:|---:|
| valid | 20 | 70,17 | 75,00 | 75,83 | 50,00 |
| public | 20 | 79,90 | 95,56 | 62,83 | 50,00 |

Desglose de fallos en valid: 2 items de tipo "respondio cuando debia abstenerse" (valid-18, valid-20) con 10,00 puntos perdidos en la media; 6 items con hechos omitidos o respuestas innecesarias (19,13 puntos); 2 items con fuentes incorrectas (0,70 puntos). En public: 2 fallos de abstención (10,00 puntos), 4 de hechos (6,67 puntos) y 5 de fuentes (3,43 puntos). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en f16 GGUF (fichero de 994 MB mas overhead de contexto y runtime); en cuantizaciones de 4 bits cabria en torno a 0,5-0,7 GB, aunque el autor solo publica f16.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060); tambien funciona en CPU por su tamano reducido.
- Cabe en GPU consumer: si, en practicamente cualquier modelo actual e incluso en placas integradas con suficiente memoria compartida.
- Opciones de despliegue: Ollama 0.40.21 (version documentada por el autor); al ser GGUF, tambien es compatible con llama.cpp y con servidores compatibles con la API de endpoints (endpoints_compatible en los tags). No se documenta soporte de vLLM ni TGI para este artefacto concreto.
- Latencia y throughput: no disponibles; el autor solo reporta el tiempo de entrenamiento (156,9 s), no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| wku-chatbot | 494 M | no disponible | coreano | Apache 2.0 | LoRA especializado en QA de una universidad |
| Qwen2.5-0.5B-Instruct (base) | 494 M | no disponible en la informacion | multilingue | Apache 2.0 | Asistente generalista |
| Qwen2.5-1.5B-Instruct | 1.500 M aprox. | no disponible en la informacion | multilingue | Apache 2.0 | Asistente generalista de mayor capacidad |
| Modelos de QA coreano de 0,5-1B ajustados con LoRA | variable | variable | coreano | variable | Especializacion de dominio similar |

La comparacion cuantitativa con alternativas no esta disponible: el autor no publica resultados frente a otros modelos y no existen benchmarks estandar para esta tarea concreta. La unica referencia objetiva es el propio modelo base sin ajustar, cuyo rendimiento en el corrector del curso no se reporta.

## Limitaciones y advertencias

- El modelo solo responde correctamente dentro del dominio de la Universidad Wonkwang y con el harness concreto para el que fue entrenado; fuera de ese pipeline su comportamiento no esta evaluado.
- La abstención es deficiente: en ambos conjuntos de evaluacion falla los 2 items de tipo unknown (50% de acierto en esa categoria), respondiendo con datos incorrectos cuando deberia rechazar la pregunta.
- Tiende a omitir hechos en preguntas compuestas y a anadir respuestas o fuentes innecesarias, lo que penaliza en el corrector (por ejemplo, devuelve una URL cuando se pide un nombre de servicio).
- Riesgo alto de alucinacion en preguntas fuera del contexto recuperado, como muestran los fallos en fechas y telefonos.
- Dataset de entrenamiento minimo (69 ejemplos), lo que limita la generalizacion y hace probable el sobreajuste a las formulaciones concretas del curso.
- Idioma limitado al coreano; no hay evaluacion en castellano ni en otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5 tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas; aun asi, la calidad no esta validada para produccion.
- Sin descargas ni likes en Hugging Face y con una unica revision publicada; no hay garantia de mantenimiento ni soporte.
- El repositorio incluye solo el GGUF f16; no se publican safetensors del adaptador ni del modelo fusionado, lo que dificulta reentrenamientos a partir del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/syth1230/wku-chatbot
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio del modelo base (GitHub): https://github.com/QwenLM/Qwen2.5
- Ollama (runtime documentado): https://ollama.com
- llama.cpp (compatible con GGUF): https://github.com/ggml-org/llama.cpp
