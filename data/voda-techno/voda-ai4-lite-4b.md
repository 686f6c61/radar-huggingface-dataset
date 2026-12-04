# VoDa-Techno/VoDa-AI4-Lite-4b

## Resumen
VoDa-AI4-Lite-4b es un modelo de generacion de texto de la familia VoDa AI4, desarrollado por VoDa-Techno y publicado bajo licencia Apache 2.0. Se presenta como la variante "4b" de una linea de modelos "Lite" orientada a chat instructivo, con enfasis declarado en el seguimiento estricto de instrucciones y en el idioma ruso (aunque tambien declara soporte de ingles). El modelo resuelve el caso de uso de asistentes conversacionales que deben responder de forma breve, literal y en ruso sin introducciones innecesarias.

Un dato relevante y que conviene destacar: pese a la denominacion comercial "4b", el recuento real de parametros en los pesos safetensors es de 333.514.240 (aproximadamente 0,33 mil millones). Es decir, el identificador "4b" no corresponde al numero de parametros del checkpoint publicado. El repositorio ocupa 3,3 GB, lo que sugiere que la mayor parte del peso corresponde a cuantizaciones GGUF y no a los pesos completos en precision alta.

La relevancia del modelo es acotada: se trata de un ajuste fino de un modelo base pequeno, con un conjunto de evaluaciones propio y no estandarizado (17 tareas con autocomprobacion), sin resultados publicados en benchmarks reconocidos como MMLU, HumanEval o GSM8K. Su interes principal esta en el ecosistema ruso y en el despliegue ligero via Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no especifica la arquitectura; por el tamano y el pipeline se infiere un transformer decoder-only, sin confirmacion del autor) |
| Parametros totales | 333.514.240 (segun safetensors; la nomenclatura comercial indica "4b") |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible de forma explicita; el repo incluye formato GGUF y el autor distribuye variantes de 0,3b, 0,8b, 2b, 4b, 9b y 27b (la 4b es la ficha actual) |
| Idiomas soportados | ruso (ru) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tag del repo); el conteo de parametros se obtuvo de safetensors |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna (tipo de transformer, atencion, normalizacion ni posiciones). Tampoco se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de alineacion como RLHF o DPO. Lo unico que se declara es que el modelo ha sido "doobuchena" (ajustado finamente) bajo un perfil de chat propio: un system prompt propio, una plantilla de chat propia y unos parametros de generacion recomendados (temperature 0,7, top_p 0,95, repeat_penalty 1,08).

El autor afirma que el ajuste reduce el tiempo de respuesta un 30 % respecto a la base del mismo tamano, atribuyendolo a que el modelo "no gasta tokens en razonamientos de servicio". No se aporta informacion sobre la base original sobre la que se hizo el ajuste, ni sobre el proceso de construccion del dataset de instrucciones. La model card menciona la existencia de una variante "9b" y de un modelo "VoDa-AI4-Coder:9b" dentro de la misma familia, pero no se documenta su relacion tecnica con esta version de 4b.

## Capacidades
- Generacion de texto conversacional en ruso e ingles, con enfasis declarado en un ruso "vivo" que entiende formulaciones coloquiales y erratas.
- Seguimiento estricto de instrucciones de formato, longitud, tono y estructura (por ejemplo, "12 palabras" o JSON valido sin explicaciones).
- Generacion de codigo en bloques (Python, SQL) y resolucion de tareas de programacion basicas, segun las pruebas propias del autor.
- Generacion de JSON valido para integracion en pipelines.
- Resumen y sintesis de texto ("sokrashchenie teksta").
- Declaracion explicita de honestidad: el autor afirma que el modelo no inventa hechos ni referencias y que indica cuando no dispone de datos.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think (la model card menciona `think:false` en las pruebas, lo que sugiere la existencia de un modo de razonamiento en la familia, pero no se detalla su funcionamiento en esta ficha).

## Casos de uso
- Asistente de chat en ruso para atencion al cliente: el modelo esta ajustado para responder de forma breve y directa, sin formulas de cortesia innecesarias, lo que encaja en interfaces conversacionales donde se prima la concision.
- Generacion de JSON estructurado en pipelines: el autor verifica que produce JSON valido en sus pruebas, por lo que puede emplearse para extraer campos o formatear respuestas de API en flujos automatizados.
- Generacion de codigo en entornos de desarrollo ligero: produce bloques de codigo Python y SQL, adecuado para autocompletado o generacion de snippets en editores o asistentes de bajo consumo.
- Despliegue en dispositivos con recursos limitados: con ~0,33 mil millones de parametros reales y formato GGUF, puede ejecutarse en CPU y en GPUs de gama baja, lo que lo hace apto para prototipos locales y entornos embebidos.
- Resumen y reescritura de textos en ruso: util para tareas de sintesis de documentos o correccion de estilo en aplicaciones editoriales o de gestion documental.
- Educacion y tutoria basica: puede explicar conceptos y resolver problemas sencillos de matematicas y cultura general, segun las pruebas del autor (5/12 en el bloque de matematicas/ruso/cultura en su propio test de 17 tareas).
- Prototipado rapido via Ollama: el autor proporciona el comando `ollama run beebosofficial/VoDa-AI4-Lite:4b`, lo que facilita la experimentacion sin infraestructura dedicada.

## Benchmarks y rendimiento
La model card incluye dos conjuntos de mediciones propias, no estandarizados. Se reproducen tal cual, sin validacion independiente.

Pruebas de 6 tareas (Python, SQL, analisis de bug, explicacion, JSON, resumen de texto), mismo hardware, `think:false`:

| Modelo | Tiempo medio | Codigo en bloque | Respuesta en ruso | JSON valido |
|---|---|---|---|---|
| base 4b | 2152 ms | 2/2 | 4/5 | 1/1 |
| VoDa-AI4-Lite:4b | 1523 ms | 2/2 | 5/5 | 1/1 |
| base 9b | 7076 ms | 2/2 | 4/5 | 1/1 |
| VoDa-AI4-Lite:9b | 5067 ms | 2/2 | 4/5 | 1/1 |

"VoDa II Test" (17 tareas con autocomprobacion; `think:false`, temperature 0,1):

| Modelo | Programacion | Matematicas / ruso / cultura | Total |
|---|---|---|---|
| qwen3.8:27b | 4/5 | 7/12 | 11/17 |
| VoDa-AI4-Coder:9b | 4/5 | 7/12 | 11/17 |
| VoDa-AI4-Lite:9b | 3/5 | 5/12 | 8/17 |

No se han publicado resultados en benchmarks reconocidos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras anteriores son mediciones internas del autor y no permiten comparacion directa con modelos de referencia de la industria.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial. Con 333 millones de parametros reales, una cuantizacion de 4 bits ocuparia del orden de 0,2 GB de pesos, y en FP16 unos 0,7 GB; a ello hay que sumar la cache KV, cuyo tamano depende de una longitud de contexto no declarada.
- GPU recomendadas: al ser un modelo de menos de 1 GB en pesos, cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en iGPU y CPU. No requiere A100 ni H100.
- Cabe en GPU consumer: si, con amplio margen. La restriccion practica sera la memoria del sistema y el contexto, no el tamano del modelo.
- Opciones de despliegue: Ollama (comando oficial proporcionado por el autor), llama.cpp (por el formato GGUF) y, en general, cualquier runtime compatible con GGUF. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput estimados: el autor reporta 1523 ms de media en sus 6 tareas de prueba en su hardware; no se especifica la GPU ni el contexto empleado, por lo que la cifra no es extrapolable.

## Comparativa con modelos similares
La informacion disponible no incluye comparaciones con modelos de terceros de la misma categoria salvo la referencia interna a `qwen3.8:27b` en el test propio del autor (que no es una comparativa de especificaciones). Se ofrece una comparativa limitada con las variantes de la propia familia y con la referencia externa mencionada:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VoDa-AI4-Lite-4b | 333.514.240 (real) | no disponible | Apache 2.0 | Hugging Face, Ollama | Ficha actual |
| VoDa-AI4-Lite:9b | no disponible | no disponible | Apache 2.0 (presumible, no confirmado) | Ollama | Variante mayor de la familia |
| VoDa-AI4-Coder:9b | no disponible | no disponible | no disponible | Ollama | Orientado a codigo |
| qwen3.8:27b | 27b (nominal) | no disponible | no disponible | no disponible | Referencia del test del autor |

No se dispone de datos verificables para comparar con alternativas de otros fabricantes en parametros, contexto, rendimiento o licencia. Se indica "no disponible" en los campos no documentados.

## Limitaciones y advertencias
- El identificador "4b" no coincide con el recuento real de parametros (333 millones). Cualquier estimacion de capacidad basada en el nombre comercial sera erronea; conviene tratar el modelo como un modelo sub-1B.
- No hay informacion publica sobre la arquitectura, el dataset de entrenamiento ni el proceso de alineacion, lo que impide evaluar riesgos de sesgo de forma fundamentada.
- Riesgo de alucinacion: el autor afirma que el modelo "no inventa hechos ni referencias", pero esta es una declaracion del fabricante sin validacion independiente. En un modelo de este tamano el riesgo de alucinacion en tareas de conocimiento factual es alto.
- Limitaciones de idioma: solo se declaran ruso e ingles. El rendimiento en castellano no esta documentado y no deberia asumirse.
- Limitaciones de contexto: la longitud de contexto no se declara, lo que impide planificar casos de uso con documentos largos o conversaciones multi-turno extensas.
- Los benchmarks presentados son internos, con 6 y 17 tareas respectivamente, y no siguen protocolos estandarizados; no son comparables con resultados publicados de MMLU, HumanEval o GSM8K.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero el autor no ofrece garantias sobre el origen de los datos de entrenamiento ni sobre posibles reclamaciones de terceros.
- El modelo tiene 0 likes y 1544 descargas en el momento de la consulta, lo que indica una adopcion muy limitada y escasa validacion por parte de la comunidad.
- La model card esta redactada integramente en ruso y contiene errores tipograficos (por ejemplo, `think:false` aparece como `	hink:false` en una tabla), lo que sugiere una revision editorial limitada.

## Enlaces
- Hugging Face: https://huggingface.co/VoDa-Techno/VoDa-AI4-Lite-4b
- Ollama (comando indicado por el autor): `ollama run beebosofficial/VoDa-AI4-Lite:4b`
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
