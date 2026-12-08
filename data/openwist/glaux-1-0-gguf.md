# Openwist/Glaux-1.0-GGUF

## Resumen

Glaux 1.0 es un modelo de lenguaje de 1.170.340.608 parametros (aproximadamente 1,2B) disenado especificamente como asistente virtual con capacidad de invocar herramientas (tool calling) para busqueda web, recuperacion de paginas y escalado a un agente humano. Lo desarrolla Openwist y se distribuye como derivado afinado de LiquidAI/LFM2.5-1.2B-Instruct. Esta ficha documenta la version GGUF Q8_0, publicada para su uso con llama.cpp y Ollama.

El modelo resuelve un problema concreto: decidir cuando conviene buscar informacion externa (noticias, precios, tasas, meteorologia, horarios, resultados deportivos) y cuando basta con conocimiento estable, ademas de responder de forma fundamentada citando fuente y fecha, gestionar intentos de inyeccion de prompt y derivar a soporte humano en casos de quejas, cuentas o seguridad. Su tamano reducido lo hace apto para despliegue en local o en entornos con recursos limitados.

La relevancia actual radica en su enfoque de asistente de soporte con herramientas integradas y un benchmark propio (Openwist Models Benchmark v1) en el que reporta una precision media de 77,2 frente a 72,8 del modelo base. La licencia LFM Open License v1.0 permite uso comercial solo a organizaciones con ingresos anuales inferiores a 10 millones de dolares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de LiquidAI/LFM2.5-1.2B-Instruct; detalles internos no disponibles) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica publicada en este repositorio) |
| Idiomas soportados | en (ingles) |
| Licencia | LFM Open License v1.0 (licencia "other"; uso comercial permitido a organizaciones con ingresos anuales < 10 M USD) |
| Formato de pesos | GGUF (archivo Glaux-1.0-Q8_0.gguf) |
| Tamano del repositorio | 5,0 GB |
| Libreria | gguf (llama.cpp, Ollama) |
| Modelo base | Openwist/Glaux-1.0 (a su vez derivado de LiquidAI/LFM2.5-1.2B-Instruct) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

Glaux 1.0 se construye sobre LiquidAI/LFM2.5-1.2B-Instruct, un modelo de 1,2B parametros de Liquid AI. La model card no detalla la arquitectura interna (tipo de atencion, capas, dimensiones) ni el volumen o composicion exacta del dataset de entrenamiento. Tampoco se especifica si se emplearon tecnicas de RLHF, DPO u otras fases de alineamiento, ni el numero de tokens utilizados en el ajuste.

La innovacion destacable no esta en la arquitectura sino en el comportamiento: el modelo incorpora definiciones de herramientas en su Modelfile de Ollama (web_search, fetch_page, request_human_support) y esta entrenado para tomar decisiones de busqueda, responder de forma fundamentada citando fuente y fecha, tratar el texto de resultados como datos (defensa frente a inyeccion de prompt), mantener identificadores personales fuera de las consultas de busqueda y derivar a un humano con motivo, resumen y nivel de urgencia. La version GGUF emplea cuantizacion Q8_0 para su ejecucion con llama.cpp y Ollama.

## Capacidades

- Generacion de texto conversacional orientada a asistencia general y preguntas de soporte.
- Decision de busqueda: invoca `web_search` para informacion cambiante (noticias, precios, tasas, meteorologia, horarios, resultados) y `fetch_page` cuando un resultado requiere lectura detallada.
- Abtencion de llamadas: no invoca herramientas para conocimiento estable, conversacion u opiniones.
- Respuestas fundamentadas: responde a partir de los resultados recibidos, nombra la fuente y la fecha y declara cuando los resultados faltan, son contradictorios o insuficientes.
- Manejo de inyeccion de prompt: trata el texto de resultados y paginas como datos y evita incluir identificadores personales en las consultas.
- Escalado a humano: invoca `request_human_support` con motivo, resumen breve y nivel de urgencia para quejas, asuntos de cuenta o seguridad y peticiones explicitas de una persona.
- Autoidentificacion como sistema de IA cuando se le pregunta y rechazo de peticiones que causarian dano grave.
- Tool calling integrado mediante las definiciones incluidas en el Modelfile.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones de soporte y decide cuando consultar informacion actualizada (precios, plazos, disponibilidad) mediante `web_search`, respondiendo con fuente y fecha.
- Asistente de busqueda con verificacion: para consultas sobre noticias, tasas o meteorologia, invoca la busqueda y, si el resultado requiere detalle, `fetch_page` para leer la pagina antes de responder.
- Escalado a soporte humano: en reclamaciones, incidencias de cuenta o temas de seguridad, llama a `request_human_support` con resumen y urgencia, lo que facilita el traspaso ordenado a un agente.
- Chatbot en local o en el borde: al ser un GGUF Q8_0 de 1,2B, puede desplegarse con Ollama o llama.cpp en equipos modestos sin depender de APIs externas.
- Filtro de seguridad y moderacion conversacional: su comportamiento de rechazo de peticiones daninas y su autoidentificacion como IA lo hacen util en interfaces de atencion publica.
- Prototipado rapido de agentes con herramientas: las definiciones de herramientas incluidas en el Modelfile sirven como plantilla para construir flujos de asistente con busqueda y derivacion en entornos de desarrollo.
- Asistente de informacion estable: para preguntas de conocimiento general no invoca herramientas, reduciendo latencia y coste de busqueda.

## Benchmarks y rendimiento

La model card reporta una precision media de 77,2 en las nueve tareas de Openwist Models Benchmark v1, frente a 72,8 del modelo base (pesos Transformers). No se detallan resultados por tarea en la informacion disponible.

| Benchmark | Glaux 1.0 (GGUF) | Modelo base (Transformers) |
|---|---|---|
| Openwist Models Benchmark v1 (media de 9 tareas) | 77,2 | 72,8 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa aproximadamente 5,0 GB de repositorio; en la practica requiere del orden de 4-5 GB de memoria para pesos mas overhead de contexto (estimacion, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor. Por tamano, cabe en GPUs de consumo con 6-8 GB o mas (por ejemplo, RTX 3060, RTX 4060, RTX 4090) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: si, con cuantizacion Q8_0 en tarjetas de 6 GB o superiores; con cuantizaciones menores no publicadas en este repositorio cabria en GPUs de 4 GB.
- Opciones de despliegue: Ollama (`ollama run Openwist/glaux`) y llama.cpp (`llama-cli -m Glaux-1.0-Q8_0.gguf --jinja -cnv`). No se confirma soporte de vLLM o TGI para este formato GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Glaux 1.0 (GGUF) | 1,17B | no disponible | LFM Open License v1.0 (comercial < 10 M USD) | GGUF Q8_0 | Asistente con tool calling integrado; 77,2 en benchmark propio |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,2B | no disponible | no disponible | safetensors (Transformers) | Modelo base; 72,8 en el mismo benchmark |
| Openwist/Glaux-1.0 | 1,17B | no disponible | LFM Open License v1.0 | safetensors | Version original en Transformers del mismo modelo |

No se dispone de datos de benchmarks estandar que permitan comparar con alternativas de otros fabricantes de tamano similar.

## Limitaciones y advertencias

- Idiomas: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: aunque el modelo esta disenado para responder a partir de resultados y citar fuente, no se han publicado tasas de alucinacion ni evaluaciones independientes.
- Contexto: la longitud de contexto no esta documentada, lo que dificulta planificar conversaciones largas o documentos extensos.
- Licencia: LFM Open License v1.0 restringe el uso comercial a organizaciones con ingresos anuales inferiores a 10 millones de dolares; es necesario revisar LICENSE y NOTICE antes de produccion.
- Cuantizacion unica: solo se publica Q8_0, sin variantes Q4/Q5 que reduzcan aun mas los requisitos de memoria.
- Herramientas acopladas: las definiciones de `web_search`, `fetch_page` y `request_human_support` estan integradas en el Modelfile; modificar el conjunto de herramientas puede alterar el comportamiento.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad mas alla del rechazo de peticiones daninas.
- Madurez: el repositorio tiene pocas descargas (401) y cero likes en el momento de la consulta, lo que sugiere una adopcion limitada y poca validacion externa.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Openwist/Glaux-1.0-GGUF
- Modelo base en Hugging Face: https://huggingface.co/Openwist/Glaux-1.0
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Benchmark: https://huggingface.co/datasets/Openwist/openwist-models-benchmark
- Web: https://openwist.com
- Plataforma: https://platform.openwist.com
- Ollama: https://ollama.com/Openwist/glaux
- Organizacion en Hugging Face: https://huggingface.co/Openwist
