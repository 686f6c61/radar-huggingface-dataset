# ohb0125/wku-chatbot-run06

## Resumen

wku-chatbot-run06 es un ajuste fino mediante LoRA del modelo Qwen2.5-0.5B-Instruct, desarrollado por el usuario ohb0125 en el marco de un proyecto academico de la Universidad Wonkwang (Corea del Sur). El modelo responde preguntas sobre la citada universidad devolviendo una salida JSON breve y estructurada, apoyandose en documentos de referencia que el arnes del proyecto le pasa junto con la consulta. Se trata de un modelo especializado y de dominio muy restringido, no de un asistente generalista.

Tecnicamente es un transformer decoder-only de 494.032.768 parametros (aproximadamente 0,5 mil millones), derivado de la familia Qwen2.5. El ajuste LoRA se aplico sobre siete capas lineales con rango 16, se fusiono con el modelo base y se convirtio a GGUF en precision f16 para su uso con Ollama. El entrenamiento se realizo sobre un conjunto muy pequeno de 84 preguntas etiquetadas, lo que condiciona por completo su alcance y sus garantias de generalizacion.

Su relevancia es limitada fuera del contexto del curso: sirve como ejemplo reproducible de pipeline de ajuste fino orientado a una tarea con formato de salida fijo (JSON con respuestas, fuentes y marca de abilacion), y como caso de estudio de evaluacion por conjuntos (valid y public) con analisis de errores. La licencia Apache 2.0 permite reutilizacion, pero el contenido esta en coreano y circunscrito a hechos sobre una unica institucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste LoRA fusionado |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | GGUF f16 (unico artefacto publicado); no se documentan otras cuantizaciones |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`wku-run-06.gguf`, 994 MB); repo de 1,0 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct (revision `7ae557604adf67be50417f59c2c2f167def9a775`), un transformer decoder-only de la familia Qwen2.5. Sobre el se entreno un adaptador LoRA de rango 16 aplicado a siete capas lineales, que posteriormente se fusiono con los pesos base y se convirtio a GGUF en f16. No se aplicaron tecnicas adicionales de alineacion mas alla del ajuste supervisado sobre el dataset propio; el modelo hereda el post-entrenamiento del base.

El conjunto de entrenamiento consta de 84 preguntas (43 de tipo fact, 20 composite y 21 unknown), con 84 ejemplos efectivos y ninguno descartado. Se entreno durante 5 epocas (105 pasos) con tasa de aprendizaje 0,0002 en GPU CUDA, con un tiempo total de 100,4 segundos y una perdida media de 0,0546. Las preguntas se construyeron a partir de 40 ejemplos iniciales del marco del curso, ampliadas con propuestas de herramientas de IA revisadas y verificadas para no solaparse con el conjunto de evaluacion publica. Los documentos de referencia son cinco (wku-location, wku-values, wku-symbols, wku-history, wku-services) y cubren ubicacion y contacto, lema y objetivos, simbolos, historia inicial y servicios web. El modelo no realiza recuperacion por si mismo: el arnes `src/student_bot` le entrega la pregunta junto con los documentos recuperados.

## Capacidades

- Generacion de respuestas factuales breves en formato JSON con los campos `answers`, `sources` y `abstain`.
- Responder preguntas de tipo fact sobre una unica institucion (Universidad Wonkwang) a partir de documentos de referencia proporcionados.
- Resolver preguntas composite que combinan dos o tres hechos de documentos distintos.
- Abilacion (respuesta "no disponible") ante preguntas fuera del alcance de los documentos, aunque con fiabilidad limitada.
- Citacion de fuentes documentales por identificador (wku-location, wku-values, wku-symbols, wku-history, wku-services).
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue practicamente nula: el entrenamiento y la evaluacion son exclusivamente en coreano.

## Casos de uso

- Demostracion academica de pipeline de ajuste fino: sirve para ilustrar el ciclo completo (dataset, LoRA, fusion, conversion a GGUF, evaluacion por conjuntos) en un curso o taller, dado su bajo coste de entrenamiento (100 segundos en GPU).
- Chatbot de preguntas frecuentes sobre una institucion concreta: integrado con un recuperador que seleccione los cinco documentos de referencia, puede responder consultas de ubicacion, contacto, simbolos e historia con salida JSON parseable.
- Evaluacion de sistemas RAG con formato estricto: el campo `sources` y la marca `abstain` permiten medir automaticamente la precision de citacion y la tasa de abilacion correcta en un banco de pruebas.
- Prototipo de atencion informativa de bajo coste: al ser un modelo de 0,5 B en f16 (994 MB), puede desplegarse en hardware modesto para validar flujos conversacionales antes de escalar a un modelo mayor.
- Generacion de fichas estructuradas a partir de documentacion: el formato JSON de salida encaja en pipelines que necesiten extraer pares pregunta-respuesta-fuente de un corpus cerrado.
- Estudio de errores de citacion: los fallos documentados (atribuir hechos de simbolos a wku-values, por ejemplo) lo convierten en un banco de pruebas para analizar como un modelo pequeno confunde fuentes proximas y disenar mitigaciones.

## Benchmarks y rendimiento

Los unicos datos disponibles son las evaluaciones internas del proyecto con su propio corrector (100 puntos maximo), no benchmarks estandar.

| Conjunto | Preguntas | Total | fact | composite | unknown |
|---|---:|---:|---:|---:|---:|
| valid | 20 | 92,27 | 100,00 | 86,33 | 75,00 |
| public | 20 | 87,67 | 95,00 | 78,33 | 75,00 |

Distribucion de fallos en el conjunto public: 1 fallo de tipo "respondio cuando debia abstenerse" (public-18, -5,00 puntos en la media), 2 de omision o respuesta superflua (public-13 y public-15, -2,80) y 6 de fuente omitida o superflua (public-07, 08, 09, 13, 14 y 16, -4,53). En el conjunto valid: 1 fallo de abilacion (valid-20, -5,00), 2 de hecho (-1,60) y 3 de fuente (-1,13). No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1 GB para el GGUF f16 publicado; si se generan cuantizaciones Q8_0 o Q4_K_M a partir del modelo fusionado, el peso se reduce aproximadamente a 0,5-0,3 GB, mas la memoria de contexto.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente; tambien funciona en CPU dada la carga de 0,5 B de parametros.
- Cabe holgadamente en tarjetas consumer como RTX 3060, RTX 4060, RTX 4090 o incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: Ollama (version documentada 0.40.21, con el GGUF `wku-run-06.gguf`), llama.cpp para el formato GGUF, y vLLM o TGI si se sirve el modelo fusionado en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento completo tardo 100,4 segundos en una GPU CUDA no especificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| wku-chatbot-run06 | 494 M | no disponible | ko | Apache 2.0 | Ajuste LoRA de dominio cerrado, salida JSON |
| Qwen2.5-0.5B-Instruct | 494 M | 32 768 tokens (segun documentacion publica de Qwen) | multilingue | Apache 2.0 | Modelo base, proposito general |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32 768 tokens (segun documentacion publica de Qwen) | multilingue | Apache 2.0 | Alternativa de mayor capacidad para ajuste de dominio |
| SmolLM2-360M-Instruct | 360 M | 8 192 tokens (segun documentacion publica) | ingles principalmente | Apache 2.0 | Alternativa de tamano similar para tareas acotadas |

La comparativa con el modelo base es la mas informativa: wku-chatbot-run06 sacrifica generalidad y multilingueismo a cambio de un formato de salida estricto y un rendimiento alto en su conjunto cerrado de 20 preguntas. Frente a un modelo mayor como Qwen2.5-1.5B-Instruct, la diferencia de capacidad es notable, aunque para esta tarea concreta el cuello de botella esta en la calidad del recuperador y en la confusion entre fuentes documentales, no en el tamano del modelo.

## Limitaciones y advertencias

- Alcance extremadamente restringido: solo responde sobre la Universidad Wonkwang y solo con los cinco documentos de referencia; fuera de ese dominio su comportamiento no esta caracterizado.
- Entrenamiento con 84 ejemplos, lo que implica alto riesgo de sobreajuste y baja generalizacion a formulaciones no vistas; los resultados de valid y public no deben extrapolarse.
- Tasa de abilacion incorrecta del 25 % en ambos conjuntos (1 de 4 preguntas unknown respondida con un hecho inventado o mal atribuido): riesgo claro de alucinacion en preguntas fuera de alcance.
- Confusion sistematica entre fuentes proximas: en seis preguntas publicas atribuye hechos de wku-symbols o wku-history a wku-values, lo que degrada la trazabilidad de las citas.
- Omision de hechos en preguntas composite (public-13 y public-15), con respuestas incompletas pese a no abstenerse.
- Idioma limitado al coreano; no hay evidencia de funcionamiento en castellano ni en otros idiomas.
- Dependencia del arnes: el modelo espera que se le entreguen los documentos recuperados; sin recuperador externo no dispone de conocimiento fiable.
- Licencia Apache 2.0 permite uso comercial, pero el contenido factual sobre la institucion debe verificarse de forma independiente antes de cualquier despliegue en produccion.
- El repositorio registra 0 descargas y 0 likes, sin validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ohb0125/wku-chatbot-run06
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Ollama (runtime documentado): https://ollama.com
- No se han encontrado en la busqueda web papers, blogs ni demos adicionales asociados a este modelo.
