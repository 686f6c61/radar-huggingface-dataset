# NoMusic/LSLM-beta

## Resumen

LSLM beta (Logical Small Language Model) es un adaptador LoRA publicado por el usuario NoMusic que convierte IBM Granite 4.2 3B en un asistente especializado en recuperación aumentada (RAG) con citación obligatoria. La idea central es que el modelo no memorice hechos, sino que aprenda a consultarlos en "packs de conocimiento" locales e intercambiables mediante la herramienta `search_knowledge`, respondiendo únicamente a partir de los pasajes recuperados y citando cada dato con la etiqueta `[n]`.

El adaptador es deliberadamente pequeño: 31,1 millones de parámetros entrenables sobre una base de 3B, con un repositorio de 0,2 GB. Se distribuye en dos formatos, safetensors para PEFT/transformers y GGUF para llama.cpp, lo que permite ejecutarlo en hardware de consumo. Según el autor, el modelo LSLM propio (entrenado desde cero para lenguaje y lógica) está en desarrollo y sustituirá a Granite manteniendo la app y los packs.

La relevancia actual está en su enfoque: en lugar de competir en conocimiento paramétrico, el adaptador entrena el comportamiento de "buscar primero, citar siempre y admitir cuando no hay respuesta". En la evaluación del autor sobre 150 conversaciones retenidas, la precisión global pasa del 72 % (base) al 92 % (con adaptador) en llama.cpp con cuantización Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer denso (IBM Granite 4.2 3B) |
| Parametros totales | 31.129.600 (adaptador); base de 3B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 3.072 tokens en entrenamiento; contexto nativo de la base no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (usada en la evaluacion); safetensors en bf16 para PEFT |
| Idiomas soportados | ingles (entrada en otros idiomas, respuesta en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 y dropout 0,05 aplicado sobre todas las proyecciones de atención y MLP del modelo base (`q/k/v/o_proj`, `gate/up/down_proj`). El entrenamiento usó 1.800 conversaciones generadas con llamadas reales a herramientas y resultados de búsqueda extraídos del pack de Simple English Wikipedia: hechos, pasajes contrafactuales editados, preguntas sin respuesta, segundas búsquedas, seguimientos, resúmenes de tema, tareas, charla trivial y preguntas en otros idiomas.

La configuración fue de 1 época, 224 pasos, batch efectivo 8, learning rate 1e-4 con decaimiento coseno, secuencias de hasta 3.072 tokens y bf16, con pérdida calculada solo sobre los tokens que el modelo debe escribir. El entrenamiento se realizó en un MacBook Air M4 de 16 GB con PyTorch sobre Apple Silicon durante unas 11 horas. La pérdida de evaluación en el conjunto retenido bajó de 1,07 a 0,039. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto con recuperación obligatoria: las preguntas factuales se dirigen a la herramienta `search_knowledge` antes de responder.
- Citación sistemática: cada hecho va acompañado de `[n]` apuntando al pasaje de origen.
- Abstención controlada: cuando los packs no contienen la respuesta, el modelo lo declara en lugar de inventar.
- Reintento de búsqueda con otras palabras clave si los primeros resultados son insuficientes.
- Gestión de preguntas de seguimiento manteniendo el hilo de la conversación.
- Tareas simples sin búsqueda: resumir, reescribir y matemáticas sencillas.
- Charla trivial sin activar herramientas.
- Comprensión multilingüe de entrada con respuesta siempre en inglés.
- Integración con tool calling en llama.cpp mediante el adaptador GGUF.

## Casos de uso

- Asistente documental con trazabilidad: desplegado sobre un pack de manuales internos, el modelo responde citando el pasaje exacto, lo que permite auditar cada afirmación en entornos regulados.
- Atención al cliente sobre base de conocimiento: al responder solo desde los packs habilitados y admitir cuando no hay cobertura, reduce respuestas inventadas en consultas de producto o políticas.
- Base para pipelines RAG propios: el adaptador enseña el patrón "buscar, citar, abstenerse", que puede reutilizarse con packs intercambiables sin reentrenar el modelo.
- Verificación de contradicciones: en la evaluación, el caso "el pack contradice la memoria del modelo" mejora del 71 % al 88 %, útil para sistemas donde la fuente documental debe prevalecer sobre el conocimiento paramétrico.
- Despliegue en hardware de consumo: el adaptador GGUF sobre Granite 4.2 3B Q4_K_M cabe en equipos modestos; el autor lo entrenó en un MacBook Air M4 de 16 GB, lo que facilita prototipos locales sin GPU dedicada.
- Asistente de consulta sobre Wikipedia en inglés simple: el pack de entrenamiento procede de Simple English Wikipedia, adecuado para prototipos educativos o de investigación.
- Resumen y reescritura de pasajes recuperados: las tareas sin búsqueda suben del 36 % al 93 %, útil para postprocesar documentos antes de mostrarlos al usuario.

## Benchmarks y rendimiento

Evaluación del autor sobre 150 conversaciones retenidas, base Granite frente a Granite + adaptador, mismos prompts y herramientas, llama.cpp con Q4_K_M:

| Tipo | n | Base | LSLM beta |
|---|---|---|---|
| Hechos del pack | 75 | 80 % | 95 % |
| El pack contradice la memoria del modelo | 17 | 71 % | 88 % |
| Requiere segunda búsqueda | 10 | 0 % | 60 % |
| Tareas (resumir, reescribir, matemáticas simples) | 14 | 36 % | 93 % |
| Resumen de un tema | 2 | 0 % | 100 % |
| Pregunta en otro idioma, respuesta en inglés | 9 | 89 % | 100 % |
| Preguntas de seguimiento | 4 | 100 % | 100 % |
| Charla trivial | 5 | 100 % | 100 % |
| "No está en los packs" | 14 | 100 % | 93 % |
| Total | 150 | 72 % | 92 % |

Con el adaptador, todas las respuestas factuales llevan cita (en la base, el 95 %). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador suma 0,2 GB; la base Granite 4.2 3B en Q4_K_M ronda los 2 GB, por lo que el conjunto completo cabe en GPUs de 4-6 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más (RTX 3060, RTX 4060, RTX 4090); en profesional, A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, y también en CPU o Apple Silicon; el autor entrenó en un MacBook Air M4 de 16 GB.
- Opciones de despliegue: llama.cpp (`llama-server -m granite-4.2-3b-Q4_K_M.gguf --lora lslm-lora-v1.gguf`), PEFT/transformers sobre `ibm-granite/granite-4.2-3b`; vLLM, TGI y Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LSLM beta (este) | 31,1 M de adaptador sobre 3B | 3.072 tokens en entrenamiento | RAG con citación y abstención | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| IBM Granite 4.2 3B (base) | 3B | no disponible | Modelo generalista | Apache 2.0 | Hugging Face, GGUF oficial |
| Alternativas RAG con citación de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros adaptadores RAG en la información proporcionada.

## Limitaciones y advertencias

- Aritmética de varios dígitos: punto débil reconocido; el autor planea añadir una herramienta de calculadora.
- Consejos generales fuera de los packs: el modelo no los cubre bien y puede abstenerse en exceso o responder de forma limitada.
- Idioma: aunque entiende preguntas en otros idiomas, responde siempre en inglés; no hay soporte de salida en castellano.
- Dependencia de los packs: la calidad de las respuestas está acotada por la cobertura y actualidad de los packs habilitados.
- Sesgos: no se documentan sesgos específicos; hereda los del modelo base Granite y los de Simple English Wikipedia (CC BY-SA 4.0).
- Alucinación: mitigada por diseño (abstención y citación), pero la tasa de "no está en los packs" baja del 100 % al 93 %, lo que indica un pequeño margen de respuestas incorrectas.
- Estado beta: el modelo propio LSLM está en desarrollo y este adaptador es una etapa intermedia; la API y los packs pueden cambiar.
- Uso comercial: permitido por Apache 2.0, pero conviene revisar la atribución de los contenidos de Wikipedia en los packs (CC BY-SA 4.0).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NoMusic/LSLM-beta
- Repositorio de la app LSLM (código, instalador y packs): https://github.com/andrewtab4-commits/LSLM
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Base en GGUF: https://huggingface.co/ibm-granite/granite-4.2-3b-GGUF
