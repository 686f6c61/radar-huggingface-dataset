# shafire/Qwen4-35B-A3B-TALKTOAICODE-Research-v2-GGUF

## Resumen

TalkToAi Code Research v2 es un fine-tune de tipo LoRA del modelo Qwen4 35B A3B Uncensored de AtomicChat, desarrollado por el proyecto independiente britanico TalkToAi Code y publicado por el usuario shafire en Hugging Face. Se distribuye como un unico archivo GGUF de 31,34 GB con el adaptador fusionado en los pesos, pensado para ejecucion local con llama.cpp mediante `llama-server`.

El modelo parte de una arquitectura de mezcla de expertos (Mixture-of-Experts, MoE) con 56.376.690.560 parametros totales segun los metadatos del Hub y una ventana de contexto de 8.192 tokens en la configuracion de ejemplo de la model card. El objetivo del fine-tune es mejorar la seleccion y el uso de herramientas (tool calling y function calling) y el razonamiento estructurado en JSON, ademas de reconocer cuando debe responder directamente en lugar de invocar herramientas.

Su relevancia actual radica en la evaluacion publicada por el autor: en un conjunto fijo de 36 preguntas ejecutado con llama.cpp b12969 y decodificacion greedy, Research v2 supera al modelo base de AtomicChat tanto en tool calling como en razonamiento, con 19/20 casos de herramientas superados en Windows y Linux, y 28 y 27 puntos sobre 36 en Windows y Kaggle respectivamente frente a los 16 y 19 del base. El entrenamiento fue minimo (un LoRA de rango 8 sobre 1.720.320 parametros de atencion, 353 ejemplos, una epoca en dos T4 de Kaggle), lo que sugiere una mejora muy eficiente en coste de computo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun los tags y la model card del upstream |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | 3B estimados por el patron A3B del nombre; no disponible como dato explicito del autor |
| Longitud de contexto | 8.192 tokens en la configuracion de ejemplo (`--ctx-size 8192`) |
| Tipos de cuantizacion | AD-IQ3_S heredada del base de AtomicChat; GGUF de 31,34 GB |
| Idiomas soportados | Ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF, archivo unico `Qwen4-TALKTOAICODE-Research-v2.gguf` |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen4 35B A3B en su variante Uncensored de AtomicChat, con arquitectura de mezcla de expertos. El adaptador se entreno como LoRA de rango 8 sobre 1.720.320 parametros de atencion, durante una epoca, en dos GPUs Tesla T4 gratuitas de Kaggle. El conjunto de entrenamiento constaba de 353 ejemplos que cubrian razonamiento, evidencia de investigacion y llamadas a herramientas de TalkToAi; la perdida se aplico unicamente a la respuesta final del asistente. La seleccion de checkpoint se hizo con 35 ejemplos de desarrollo separados, cuya perdida media bajo de 0,762 a 0,288.

El conjunto incluye 32 registros del dataset original OpenZero de contribuyentes de ResearchForumOnline bajo CC BY 4.0. El adaptador quedo fusionado en los pesos y se cuantizo en AD-IQ3_S, reutilizando el esquema de cuantizacion del modelo base de AtomicChat. Los builds de Windows y Kaggle produjeron el mismo archivo de 31.343.941.472 bytes con SHA-256 `e741064c73367d850b02d30e7d757fc642990d54cd85d930865238308621ee31`.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling: seleccion de funcion, argumentos exactos, uso de resultados previos y decision de responder directamente.
- Razonamiento estructurado con salida en JSON (puntuado en la evaluacion del autor con rubrica estricta y con una segunda pasada permisiva).
- Tareas multi-paso con agentes: un caso multi-paso solo puntua si todos los pasos son correctos.
- Integracion con hosts de herramientas locales: en la demo verificada, el modelo eligio `read_file` con `{"path":"receipt.txt"}` y devolvio el codigo exacto leido.
- Enfoque en investigacion abierta y seguridad defensiva: analisis de explicaciones, construccion de lineas temporales a partir de logs y revision de parches con sugerencias de pruebas de regresion.
- No se documentan capacidades de vision, audio ni otros idiomas distintos del ingles.

## Casos de uso

- Agentes locales con acceso a ficheros: el modelo es adecuado para flujos donde un host ejecuta las llamadas (`read_file`, etc.) y el modelo decide que funcion invocar y con que argumentos, gracias a su rendimiento en el rubric de tool calling (19/20).
- Asistentes de desarrollo integrados en llama-server: con la API compatible `/v1` en `127.0.0.1:8080`, se puede conectar un cliente de chat que suministre definiciones de herramientas y reciba resultados.
- Analisis de seguridad defensiva: revision de parches y propuesta de pruebas de regresion; el modelo usa la evidencia proporcionada por las herramientas en su respuesta.
- Investigacion forense a partir de logs: construccion de lineas temporales con llamadas a herramientas que consulten los ficheros de log indicados.
- Automatizacion de decision de uso de herramientas: deteccion de cuando debe responder directamente en lugar de invocar funciones (los tres casos de respuesta directa fueron superados en Windows y Linux).
- Razonamiento reproducido en entornos de bajo coste: el autor demuestra que se puede reproducir la evaluacion sin descargar un modelo, lo que facilita validar la calidad de tool calling en pipelines de CI.
- Prototipado de asistentes de investigacion: examinar explicaciones en competencia y sintetizar evidencia con salida JSON estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card reporta unicamente una evaluacion propia de 36 preguntas fijadas antes del entrenamiento, ejecutadas con llama.cpp b12969, la misma plantilla de chat y decodificacion greedy:

| Modelo | Razonamiento Windows | Herramientas Windows | Razonamiento Kaggle | Herramientas Kaggle |
|---|---:|---:|---:|---:|
| Runtime (pesos AtomicChat) | 2/16 | 14/20 | 4/16 | 15/20 |
| Research original | 5/16 | 14/20 | 6/16 | 12/20 |
| Research v2 | 9/16 | 19/20 | 8/16 | 19/20 |

Segun el autor, en la segunda pasada permisiva de razonamiento (aceptando JSON valido en bloque de codigo o en linea propia), Research v2 obtuvo 9/16 en Windows y 8/16 en Kaggle, frente a 6/16 y 8/16 del base de AtomicChat. El total sobre 36 fue de 28 en Windows y 27 en Kaggle para Research v2, frente a 19/18 del Research original y 16/19 del base. En la comparativa de herramientas el autor indica ademas que Research v2 paso 19 de 20 casos tanto en Windows como en Linux.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF de 31,34 GB (cuantizacion AD-IQ3_S) requiere al menos ~31 GB de VRAM para cargar pesos completos en GPU; en CPU/mixto, la RAM disponible debe cubrir el mismo tamano mas el contexto.
- GPU recomendadas: no disponibles en la model card; las pruebas del autor se ejecutaron en Windows con Vulkan y en Kaggle con Tesla T4 (CUDA) para entrenamiento. No se especifica la GPU usada en Windows.
- Uso en GPU consumer: no se aportan datos; 31 GB excede la VRAM de una RTX 4090 (24 GB) en carga completa de pesos, por lo que no consta que quepa integro en GPUs consumer habituales.
- Despliegue: llama.cpp (probado con llama.cpp b12969 en Windows Vulkan y Linux CUDA) mediante `llama-server -m Qwen4-TALKTOAICODE-Research-v2.gguf --jinja --ctx-size 8192 --parallel 1 --fit on --host 127.0.0.1 --port 8080`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling (20 casos, Windows/Kaggle) | Razonamiento (16 casos, Windows/Kaggle) | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| TalkToAi Research v2 | 56,38B totales (MoE A3B) | 8.192 (config. ejemplo) | 19/20 · 19/20 | 9/16 · 8/16 | Apache-2.0 | GGUF unico en Hugging Face |
| TalkToAi Research original | 56,38B totales (MoE A3B) | 8.192 (config. ejemplo) | 14/20 · 12/20 | 5/16 · 6/16 | Apache-2.0 | GGUF en Hugging Face |
| AtomicChat Qwen4 35B A3B Uncensored (base) | 56,38B totales (MoE A3B) | no disponible | 14/20 · 15/20 | 2/16 · 4/16 | Apache-2.0 | GGUF en Hugging Face |

Las cifras de contexto de los dos modelos comparados se asumen equivalentes al compartir el mismo base; no se especifican en la model card de v2.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el uso en castellano u otros idiomas no esta documentado.
- Las evaluaciones publicadas proceden del propio autor, con conjuntos pequenos (36 y 20 casos) y rubrica propia; no hay validacion independiente con benchmarks estandar.
- El autor reconoce un fallo de puntuacion compartido entre variantes y analiza el efecto del formato JSON sobre las puntuaciones de razonamiento; el rubric estricto penaliza puntuacion y formato exactos.
- La cuantizacion AD-IQ3_S es agresiva (IQ3), por lo que puede introducir perdida de precision frente a pesos de mayor resolucion.
- El etiquetado "uncensored" del base de AtomicChat implica que el finetune no incorpora filtros de seguridad; es responsabilidad del desplegador aplicar controles.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse las condiciones CC BY 4.0 de los 32 registros del dataset OpenZero incluidos en el entrenamiento (atribucion).
- La ventana de contexto de la configuracion de ejemplo es de 8.192 tokens; no se documenta soporte de ventanas mas largas.
- El proyecto es independiente y de autor unico (33.746 descargas, 1 me gusta); no hay garantias de mantenimiento continuado.
- Para tool calling es obligatorio que el cliente suministre las definiciones de herramientas y ejecute las funciones; el modelo por si solo no ejecuta ninguna herramienta.

## Enlaces

- [Hugging Face: shafire/Qwen4-35B-A3B-TALKTOAICODE-Research-v2-GGUF](https://huggingface.co/shafire/Qwen4-35B-A3B-TALKTOAICODE-Research-v2-GGUF)
- [Descarga directa del GGUF](https://huggingface.co/shafire/Qwen4-35B-A3B-TALKTOAICODE-Research-v2-GGUF/resolve/main/Qwen4-TALKTOAICODE-Research-v2.gguf?download=true)
- [Modelo base: shafire/Qwen4-35B-A3B-TALKTOAICODE-Research-GGUF](https://huggingface.co/shafire/Qwen4-35B-A3B-TALKTOAICODE-Research-GGUF)
- [TalkToAi Code en GitHub](https://github.com/ResearchForumOnline/TalkToAi-Code)
- [Paper: When should a local model stop calling tools? (PDF)](https://huggingface.co/shafire/Qwen4-35B-A3B-TALKTOAICODE-Research-v2-GGUF/resolve/main/talktoai-qwen4-paired-evaluation-1.0.pdf)
- [Paper en GitHub (Markdown)](https://github.com/ResearchForumOnline/research/blob/main/papers/talktoai-qwen4-paired-evaluation-1.0.md)
- [Artefactos y scores reproducibles](https://github.com/ResearchForumOnline/research/tree/main/artifacts/talktoai-qwen4-paired-evaluation-1.0)
- [Card del dataset OpenZero](https://github.com/ResearchForumOnline/research-datasets/blob/main/cards/openzero-original-research-v1.md)
- [Licencia del dataset (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)
