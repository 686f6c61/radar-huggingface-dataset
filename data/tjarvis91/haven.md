# tjarvis91/Haven

## Resumen

Haven 0.6B es un modelo de lenguaje pequeno de 602.869.248 parametros, desarrollado por Thomas D. Jarvis en JE Horizon LLC para su distribucion Herizon Linux. Su proposito es ofrecer asistencia conversacional en ingles completamente offline sobre CPU, orientada a tareas de sistema Linux, consulta de comandos, seguimiento de correcciones y chat local embebido en aplicaciones. Se publica bajo licencia MIT y en formato transformers/safetensors ademas de GGUF para llama.cpp.

El modelo esta disenado para inferencia en CPU y entornos edge, con variantes GGUF que van desde 1.151,1 MiB en BF16 hasta 300,7 MiB en cuantizacion LAMQ-KL. Su contexto de trabajo en los ejemplos de despliegue es de 4096 tokens. La relevancia actual radica en que cubre el nicho de asistentes locales sin red, sin GPU y con requisitos de disco muy reducidos, un caso de uso creciente en distribuciones Linux y aplicaciones de escritorio.

El autor reporta resultados propios en una evaluacion interna de 560 items (JE Horizon) donde Haven 0.6B obtiene 276/560, por delante de Qwen3 0.6B (263), Qwen2.5 Coder 0.5B (224) y LFM2 700M (223), aunque por detras de referencias mayores como Qwen3.5 0.8B (281) y Llama 3.2 1B (289). Estos datos son internos, no verificados de forma independiente y estan sesgados hacia preguntas especificas de Herizon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (tags: llama, transformers); detalles internos no disponibles |
| Parametros totales | 602.869.248 (aproximadamente 0,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en la configuracion de ejemplo con llama-server (`-c 4096`); maximo nativo no disponible |
| Tipos de cuantizacion | BF16, LAMQ-KL (variantes de 305 MB y 355 MB); otras cuantizaciones GGUF no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como `llama` y `transformers`, lo que indica una arquitectura transformer autoregresiva de tipo Llama, con 602.869.248 parametros. No se proporcionan detalles sobre numero de capas, dimensiones de atencion, tipo de atencion (MHA/GQA), funcion de activacion ni vocabulario. Tampoco se documenta el proceso de entrenamiento: no hay informacion sobre numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO, SFT) ni metodo de destilacion o inicializacion.

La innovacion destacable no esta en la arquitectura sino en el empaquetado y despliegue: el autor publica cuantizaciones propietarias denominadas LAMQ-KL que reducen el peso a 300,7 MiB y 352,2 MiB, aproximadamente una cuarta parte del BF16, manteniendo, segun sus pruebas internas, puntuaciones cercanas al modelo completo (267 y 276 sobre 560 frente a 277 del BF16 en la comparativa RC1). El modelo esta optimizado para ejecucion en CPU con llama.cpp (`-ngl 0`), sin dependencia de GPU.

## Capacidades

- Generacion de texto en ingles con respuestas concisas y directas (por ejemplo, responde "pwd." a la pregunta sobre el comando de directorio actual).
- Asistencia especializada en comandos y consultas de Linux, con un conjunto de evaluacion dedicado de 35 preguntas de Herizon.
- Seguimiento de estado conversacional multi-turno: el autor reporta un 83% de respuestas exactas en una prueba de 100 turnos de seguimiento de estado.
- Gestion de correcciones y actualizacion de valores recordados: 45/60 en la categoria de correcciones de la evaluacion interna.
- Conversacion general en ingles: 74/300 en la categoria de conversacion, el punto mas debil frente a modelos comparables.
- Identidad propia: responde correctamente a preguntas sobre su creador (Thomas D. Jarvis) y sobre JE Horizon LLC.
- Inferencia offline en CPU mediante llama.cpp, con servidor HTTP compatible con la API de chat completions de OpenAI (`/v1/chat/completions`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de terminal Linux offline: el modelo responde consultas puntuales sobre comandos (`pwd`, gestion de ficheros, etc.) en una maquina sin conexion a internet, usando llama-server en loopback y una ventana de 4096 tokens suficiente para el historial de una sesion de shell.
- Chat local embebido en aplicaciones de escritorio: integracion via API compatible con OpenAI en `http://127.0.0.1:8080/v1/chat/completions`, con la cuantizacion de 300,7 MiB para minimizar el peso de la distribucion.
- Asistente de soporte en Herizon Linux RC1: el autor selecciono el build BF16 para el desarrollo de RC1 tras obtener la mejor puntuacion combinada de conversacion y acertar las diez preguntas de identidad.
- Seguimiento de correcciones en conversaciones largas: su 83% en seguimiento de estado y 45/60 en correcciones lo hacen adecuado para tareas donde el usuario corrige datos previos y el modelo debe recordar el valor actualizado.
- Despliegue en entornos edge y sistemas con recursos limitados: con 300,7 MiB de disco y ejecucion en CPU (`-ngl 0`), cabe en dispositivos sin GPU dedicada, como mini-PC, Raspberry Pi o contenedores ligeros.
- Evaluacion y prototipado de asistentes locales: util como baseline reproducible en investigacion sobre modelos pequenos en CPU, con checksums SHA-256 publicados y scripts de descarga y verificacion.
- Servidor de chat personal en red local: el ejemplo de la model card expone un servidor en `127.0.0.1:8080` con interfaz web para conversar sin salir del equipo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) en la evaluacion interna JE Horizon de 560 items:

| Modelo | Specialist /100 | State /100 | Corrections /60 | Conversation /300 | Total /560 |
|---|---:|---:|---:|---:|---:|
| Haven 0.6B | 74 | 83 | 45 | 74 | 276 |
| Qwen3 0.6B | 42 | 69 | 10 | 142 | 263 |
| Qwen2.5 Coder 0.5B | 37 | 73 | 24 | 90 | 224 |
| LFM2 700M | 46 | 55 | 15 | 107 | 223 |
| Qwen3.5 0.8B (referencia) | no disponible | no disponible | no disponible | no disponible | 281 |
| Llama 3.2 1B (referencia) | no disponible | no disponible | no disponible | no disponible | 289 |

Comparativa RC1 por build del propio modelo:

| Build | Specialist /100 | State /100 | Corrections /60 | Conversation /300 | Total /560 |
|---|---:|---:|---:|---:|---:|
| BF16 | 74 | 83 | 45 | 75 | 277 |
| LAMQ-KL 305 | 69 | 82 | 48 | 68 | 267 |
| LAMQ-KL 355 | 75 | 82 | 47 | 72 | 276 |

Metrica agregada del model-index: 49,29% de tasa de acierto combinada en la evaluacion de 560 items y 83% de respuestas exactas en seguimiento de estado de 100 turnos. No hay resultados publicados en benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta pensado para CPU (`-ngl 0`). En BF16 ocupa 1.151,1 MiB de disco; en LAMQ-KL, 300,7 MiB o 352,2 MiB.
- Memoria RAM: debe sumarse el runtime y la cache de contexto a los tamanos de fichero indicados; el autor no publica cifras exactas de RAM total.
- GPU recomendadas: no aplica; no se documenta aceleracion por GPU. Cualquier CPU x86 moderna con llama.cpp deberia poder ejecutarlo, aunque no hay datos de latencia por CPU.
- Cabe en GPU consumer: si, pero el caso de uso declarado es CPU; no se reportan pruebas en RTX 4090 ni similares.
- Opciones de despliegue: llama.cpp (`llama-server`), con API compatible con OpenAI; pesos transformers/safetensors para uso con la libreria transformers; el tag `text-generation-inference` aparece en los metadatos del Hub, pero no hay instrucciones de despliegue con TGI. No se mencionan Ollama ni vLLM.
- Latencia y throughput: no disponibles. La model card solo indica que el servidor se lanza con `-np 1` (una ranura paralela) y contexto de 4096.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado JE Horizon /560 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Haven 0.6B | 0,6B | 4096 (ejemplo) | 276 | MIT | Hugging Face (safetensors, GGUF) |
| Qwen3 0.6B | 0,6B | no disponible | 263 | no disponible | no disponible |
| Qwen2.5 Coder 0.5B | 0,5B | no disponible | 224 | no disponible | no disponible |
| LFM2 700M | 0,7B | no disponible | 223 | no disponible | no disponible |
| Qwen3.5 0.8B | 0,8B | no disponible | 281 | no disponible | no disponible |
| Llama 3.2 1B | 1B | no disponible | 289 | no disponible | no disponible |

Nota: la comparativa procede de la evaluacion interna del autor, mezcla precisiones distintas y favorece a Haven por incluir 35 preguntas especificas de Herizon y 10 sobre su propia identidad. En conversacion abierta, Qwen3 0.6B supera claramente a Haven (142 frente a 74 sobre 300).

## Limitaciones y advertencias

- Sesgo de evaluacion: los benchmarks son internos, no verificados y estan sesgados hacia el dominio de Herizon Linux; el propio autor reconoce que el conjunto especialista favorece a su modelo.
- Conversacion abierta debil: 74/300 en la categoria de conversacion, muy por debajo de Qwen3 0.6B (142/300); no es adecuado como asistente generalista.
- Solo ingles: el modelo no soporta castellano ni otros idiomas.
- Riesgo de alucinacion: como modelo de 0,6B, la fiabilidad en conocimiento factual fuera de su dominio de entrenamiento es limitada; no hay datos de tasas de alucinacion.
- Contexto corto: 4096 tokens en la configuracion documentada, insuficiente para documentos largos o conversaciones extensas sin resumen.
- Sin capacidades avanzadas: no se documenta tool calling, agentes, vision, audio ni modo de razonamiento; para flujos agenticos o de codigo complejo no es la opcion adecuada.
- Cuantizaciones propietarias: las variantes LAMQ-KL no son cuantizaciones GGUF estandar y su compatibilidad fuera de llama.cpp no esta documentada; el autor advierte que los ficheros antiguos sin `-KL-` son builds distintos.
- Licencia MIT: permisiva para uso comercial, sin restricciones declaradas, pero sin garantias de ningun tipo.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion ni soporte de la comunidad.
- Verificacion de integridad: el autor publica checksums SHA-256; conviene verificarlos antes de desplegar, como muestra su propio script.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/Haven
- Pesos transformers (safetensors): https://huggingface.co/tjarvis91/Haven/resolve/main/model.safetensors
- GGUF BF16: https://huggingface.co/tjarvis91/Haven/resolve/main/gguf/Haven-0.6B-BF16.gguf
- GGUF LAMQ-KL 305 MB: https://huggingface.co/tjarvis91/Haven/resolve/main/gguf/Haven-0.6B-LAMQ-KL-305MB.gguf
- Directorio de formatos GGUF: https://huggingface.co/tjarvis91/Haven/tree/main/gguf
- Checksums SHA-256: https://huggingface.co/tjarvis91/Haven/raw/main/gguf/SHA256SUMS
- Pruebas y benchmarks: https://huggingface.co/tjarvis91/Haven/tree/main/benchmarks
- Resultados de modelos evaluados: https://huggingface.co/tjarvis91/Haven/blob/main/benchmarks/results/evaluated_models_560.json
- Herizon Linux: https://jehorizon.com/herizon-linux/
- llama.cpp: https://github.com/ggml-org/llama.cpp
