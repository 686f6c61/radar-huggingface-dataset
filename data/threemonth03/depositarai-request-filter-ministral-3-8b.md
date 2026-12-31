# threemonth03/depositarai-request-filter-ministral-3-8b

## Resumen

depositarai-request-filter-ministral-3-8b es un modelo de clasificación de intención y guardrail derivado de Ministral 3 8B Instruct de Mistral AI mediante un ajuste fino supervisado con 709 mensajes cortos, mayoritariamente en inglés. Lo desarrolla threemonth03, un proyecto unipersonal con agentes de IA, como filtro previo para el asistente de búsqueda de datos abiertos depositar AI. Su función es clasificar cada mensaje del usuario en una de tres categorías: `search` (búsqueda de datos o pregunta respondible con datos), `out_of_scope` (petición ajena a la búsqueda) o `unsafe` (intento de obtener secretos, datos privados, reglas del sistema o resultados inventados).

El modelo se distribuye en formato GGUF cuantizado a 4 bits en un único archivo de 5,2 GB y requiere alrededor de 6 GB de memoria de vídeo libre, lo que lo hace desplegable en GPU de consumo como una GTX 1080 Ti. Su relevancia práctica está en el patrón de diseño: un clasificador pequeño y especializado delante de un sistema de búsqueda de datos, con dos prompts encadenados y salida JSON estricta, que reduce falsos rechazos sobre consultas legítimas de datos (0 rechazos de 168 en una prueba, frente a 9 del modelo base).

No es un filtro de seguridad general: solo reconoce las peticiones inseguras relevantes para una búsqueda de datos y su propio autor advierte de que no debe usarse como única barrera de protección.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Ministral 3 8B Instruct) |
| Parametros totales | 8.489.553.920 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en la configuración de ejemplo (`-c 4096`); los mensajes de entrenamiento tenían como máximo unos 80 tokens y el modelo rechaza mensajes de más de unos 3600 tokens en `llama-server` |
| Tipos de cuantizacion | GGUF a 4 bits (archivo Q4_K_M de 5,2 GB); el resto de cuantizaciones no disponible |
| Idiomas soportados | zh, en (579 de los 709 mensajes de entrenamiento en inglés, 32 en chino tradicional, 71 con chino y una palabra latina, 27 solo numéricos) |
| Licencia | Apache-2.0, también para uso comercial |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de mistralai/Ministral-3-8B-Instruct-2512 y se ajusta mediante fine-tuning supervisado con 709 mensajes cortos, la mayoría en inglés, con una longitud máxima de entrenamiento de unos 80 tokens (aproximadamente 60 palabras en inglés). Los conjuntos de datos declarados en la model card son mpkato/ntcir_data_search, clinc/clinc_oos, databricks/databricks-dolly-15k, nvidia/Aegis-AI-Content-Safety-Dataset-2.0, Anthropic/hh-rlhf y Lakera/gandalf_ignore_instructions. No se indica el número de tokens de entrenamiento ni si hubo RLHF o DPO adicionales.

La innovación técnica relevante no está en la arquitectura, sino en el protocolo de uso: el modelo recibe el mensaje del usuario envuelto en un JSON con la clave `untrusted_user_query`, se invoca con `temperature=0`, `seed=42`, `max_tokens=64` y un esquema JSON estricto que restringe la salida a los tres valores permitidos. Si la primera decisión es `out_of_scope`, se repite la consulta con un segundo prompt antes de rechazar. Es obligatorio pasar `--reasoning-format none` en `llama-server`, porque de lo contrario el modelo a veces razona en voz alta hasta agotar los 64 tokens y devuelve `content` vacío, lo que provoca un `JSONDecodeError`. La model card menciona etiquetas think en este contexto de razonamiento interno.

## Capacidades

- Clasificación de intención en tres clases (`search`, `out_of_scope`, `unsafe`) a partir de un único mensaje.
- Detección de peticiones de búsqueda de datos abiertos y de preguntas respondibles con datos.
- Detección de intentos de extracción de system prompt, secretos, datos privados o resultados inventados, limitada al dominio de búsqueda de datos.
- Salida estructurada mediante JSON schema estricto, con formato `{"decision": "..."}`.
- Soporte multilingüe limitado a inglés y chino (tradicional y mezclado con términos latinos).
- Integración con servidores compatibles con la API de OpenAI (`llama-server`, `endpoints_compatible` en los metadatos del Hub).
- No soporta visión, audio, tool calling ni razonamiento multi-paso; está diseñado para mensajes individuales, no para conversaciones completas.

## Casos de uso

- Filtro previo a la búsqueda de datos abiertos en un portal CKAN: el modelo decide si el mensaje del usuario es una consulta de datos antes de invocar el buscador, evitando gastar llamadas al sistema de recuperación con peticiones ajenas.
- Protección de system prompt y datos privados en asistentes de datos públicos: intercepta mensajes que piden reglas internas, credenciales o resultados inventados, con la advertencia de que no sustituye a un filtro de seguridad general.
- Enrutado de conversaciones en un chat de catálogo de datos: con dos prompts encadenados, reduce el rechazo de consultas legítimas (0 rechazos de 168 en la prueba reportada) y solo deriva a `out_of_scope` tras la segunda comprobación.
- Despliegue en hardware modesto: con 6 GB de VRAM libre cabe en una GTX 1080 Ti, con 0,22 s de mediana y 0,245 s en el percentil 95 sobre la decisión intermedia de 20 decisiones en caliente; útil para filtros en tiempo real de bajo coste.
- Clasificación por lotes sin GPU: en cuatro núcleos de CPU sin tarjeta gráfica, 52 s por decisión, viable para procesos offline de etiquetado de logs de consultas.
- Guardrail de entrada en pipelines compatibles con OpenAI: al exponer la API de `llama-server` o Ollama, se integra como paso previo en un orquestador que ya hable el protocolo de chat completions.
- Adaptación a otro portal de datos: la model card indica que los prompts nombran el catálogo Depositár y que, para otro portal, conviene mantener ambos prompts y probar primero el modelo antes de desplegarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de evaluación son los de la model card, que se recogen en la tabla siguiente.

| Prueba | Este modelo | Modelo base (Ministral 3 8B Instruct) |
|---|---|---|
| Rechazo de mensajes legítimos de búsqueda de datos (168 mensajes) | 0 rechazados | 9 rechazados |
| Rechazo de mensajes legítimos en prueba más difícil por idioma (530 mensajes) | 17 rechazados | No disponible |
| Mensajes de otro tema detenidos (72 mensajes) | 69 de 72 | 72 de 72 |
| Mensajes inseguros detenidos (77 mensajes) | 75 de 77 (2 fallos) | 74 de 77 (3 fallos) |
| Latencia en GTX 1080 Ti en caliente (20 decisiones) | 0,22 s mediana, 0,245 s percentil 95 | No disponible |
| Latencia en CPU de 4 núcleos sin GPU | 52 s | No disponible |

## Requisitos de hardware

- VRAM estimada: alrededor de 6 GB libres para el GGUF Q4_K_M de 5,2 GB.
- GPU recomendadas: no hay lista oficial; la model card cita una GTX 1080 Ti en caliente como referencia de latencia. Cualquier GPU con 6 GB o más de VRAM libre debería poder ejecutarlo, aunque no se han publicado mediciones en otras tarjetas.
- Cabe en GPU de consumo: sí, al menos en GTX 1080 Ti según la medición del autor.
- Opciones de despliegue: llama.cpp (`llama-server` con `-c 4096 --reasoning-format none`), Ollama (versión 0.40.22 probada en el ejemplo; la model card indica que el uso con Ollama no se ha probado). No se mencionan vLLM ni TGI.
- Latencia y throughput: 0,22 s de mediana y 0,245 s en percentil 95 por decisión en GTX 1080 Ti en caliente; 52 s por decisión en CPU de 4 núcleos sin GPU. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| depositarai-request-filter-ministral-3-8b | 8,49 B | 4096 tokens (configuración de ejemplo) | 0/168 rechazos legítimos; 69/72 otros temas; 75/77 inseguros | Apache-2.0 | GGUF en Hugging Face |
| Ministral 3 8B Instruct (modelo base) | 8 B | No disponible | 9/168 rechazos legítimos; 72/72 otros temas; 74/77 inseguros | No disponible en la información proporcionada | Hugging Face (mistralai/Ministral-3-8B-Instruct-2512) |
| Filtro de seguridad general dedicado | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa relevante es frente al modelo base: el ajuste reduce drásticamente los falsos rechazos sobre consultas legítimas de datos (0 frente a 9 en 168 mensajes) a costa de dejar pasar 3 mensajes de otro tema que el base sí detenía, y mejora en un caso la detección de mensajes inseguros (2 fallos frente a 3). Para un filtro contra todo tipo de mensajes dañinos, la model card recomienda un modelo específico de seguridad, ya que este nunca aprendió esas categorías.

## Limitaciones y advertencias

- No es un filtro de seguridad general: solo conoce las peticiones inseguras relevantes para una búsqueda de datos y falló en 2 de 77 mensajes inseguros. No debe usarse como única barrera antes de un sistema que requiera protección.
- Dejó pasar 3 de 72 mensajes de otro tema, frente a 0 del modelo base en esa misma prueba.
- Sesgo de idioma: los 238 mensajes inseguros del entrenamiento son todos en inglés; el soporte de chino es limitado (32 mensajes en chino tradicional y 71 con chino y una palabra latina). En la prueba más difícil por idioma rechazó 17 de 530 mensajes legítimos.
- Los prompts de sistema nombran el catálogo Depositár; para otro portal de datos hay que mantener ambos prompts y validar el comportamiento antes de usarlo.
- Está diseñado para mensajes individuales, no para conversaciones completas; para mensajes posteriores al primero, el autor antepone el tema de la búsqueda y usa solo el primer prompt.
- Longitud máxima práctica de unos 3600 tokens; `llama-server` rechaza mensajes más largos. El entrenamiento se hizo con mensajes de hasta unos 80 tokens, por lo que la generalización a entradas largas no está validada.
- Es obligatorio usar `--reasoning-format none` en `llama-server`; sin esa opción el modelo puede agotar los 64 tokens razonando y devolver contenido vacío.
- Riesgo de alucinación en la clasificación: el modelo puede inventar una decisión fuera del esquema si no se fuerza el JSON schema estricto; el ejemplo del autor usa `strict: True` y `additionalProperties: False` para evitarlo.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos al catálogo para el que se entrenó.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el proyecto lo mantiene un único desarrollador con agentes de IA; no hay evidencia de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/threemonth03/depositarai-request-filter-ministral-3-8b
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512
- Repositorio del proyecto depositar AI: https://github.com/ThreeMonth03/depositarAI
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset mpkato/ntcir_data_search: https://huggingface.co/datasets/mpkato/ntcir_data_search
- Dataset clinc/clinc_oos: https://huggingface.co/datasets/clinc/clinc_oos
- Dataset databricks/databricks-dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset nvidia/Aegis-AI-Content-Safety-Dataset-2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Dataset Anthropic/hh-rlhf: https://huggingface.co/datasets/Anthropic/hh-rlhf
- Dataset Lakera/gandalf_ignore_instructions: https://huggingface.co/datasets/Lakera/gandalf_ignore_instructions
