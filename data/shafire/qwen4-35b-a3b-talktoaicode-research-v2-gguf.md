# shafire/Qwen4-35B-A3B-TALKTOAICODE-Research-v2-GGUF

## Resumen

TalkToAi Code Research v2 es un ajuste fino (fine-tune) de tipo LoRA fusionado sobre el modelo MoE Qwen4 35B A3B Uncensored de AtomicChat, publicado por el proyecto independiente británico TalkToAi Code bajo el identificador `shafire/Qwen4-35B-A3B-TALKTOAICODE-Research-v2-GGUF`. Se distribuye como un único archivo GGUF de 31,34 GB con el adaptador ya integrado en los pesos, pensado para ejecución local con llama.cpp.

El modelo está orientado a tool calling, razonamiento estructurado con salida JSON y tareas de investigación abierta y seguridad defensiva. Su relevancia actual radica en que mejora de forma medible la fiabilidad del uso de herramientas frente a su modelo base: pasa 19 de 20 casos de tool calling en Windows y Linux, frente a los 14 y 15 del base, y eleva el razonamiento estricto de 2/16 a 9/16 en Windows.

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) con aproximadamente 56,4 mil millones de parámetros totales según los metadatos del Hub, aunque el nombre comercial indica 35B-A3B. El contexto de entrenamiento documentado en la model card es de 8.192 tokens en la configuración de referencia con llama-server.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), segun tags del repositorio |
| Parametros totales | 56.376.690.560 (metadatos del Hub); la nomenclatura comercial indica 35B-A3B |
| Parametros activos | No disponible (la nomenclatura sugiere ~3B activos, sin confirmar en la model card) |
| Longitud de contexto | 8.192 tokens en la configuracion de referencia (`--ctx-size 8192`) |
| Tipos de cuantizacion | GGUF con cuantizacion AD-IQ3_S heredada del modelo base de AtomicChat |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico de 31.343.941.472 bytes, SHA-256 `e741064c73367d850b02d30e7d757fc642990d54cd85d930865238308621ee31`) |

## Arquitectura y entrenamiento

El modelo parte de los pesos Qwen4 35B A3B Uncensored de AtomicChat, una arquitectura de mezcla de expertos con cuantizacion AD-IQ3_S. Sobre esa base se aplicó un ajuste LoRA de rango 8 que actualizó 1.720.320 parámetros de atención durante una época, entrenado en dos GPU Tesla T4 gratuitas de Kaggle. El conjunto de entrenamiento constaba de 353 ejemplos que cubrían razonamiento, evidencia de investigación y llamadas a herramientas de TalkToAi Code, con la pérdida aplicada únicamente a la respuesta final del asistente. La selección de checkpoint se realizó con 35 ejemplos de desarrollo separados, cuya pérdida media descendió de 0,762 a 0,288.

El conjunto de datos incorpora 32 registros procedentes de los contribuidores originales de ResearchForumOnline / OpenZero (2026) bajo licencia CC BY 4.0, según el currículo OpenZero. No se documenta en la model card el uso de RLHF, DPO ni datos adicionales de preentrenamiento. La innovación técnica principal no reside en la arquitectura, sino en el procedimiento de evaluación: un conjunto de 36 preguntas fijado antes del entrenamiento, ejecutado con la misma plantilla de chat y decodificación voraz sobre tres GGUF distintos, con un rubric estricto que verifica rutas de archivo exactas, tipos y valores de argumentos, uso de resultados previos y la decisión de responder directamente en lugar de invocar herramientas.

## Capacidades

- Generación de texto en inglés con modo conversacional.
- Tool calling y function calling: selección de función, generación de argumentos exactos (rutas, texto, puntuación) y uso de resultados devueltos por el host de herramientas.
- Razonamiento estructurado con salida en JSON, evaluado en 16 preguntas de razonamiento.
- Reconocimiento del momento adecuado para dejar de invocar herramientas y responder directamente (3 casos direct-answer superados en ambos sistemas).
- Razonamiento multi-paso: las tareas de varios pasos solo puntúan si todos los pasos son correctos.
- Capacidades de investigación abierta: examinar explicaciones alternativas, construir cronologías a partir de logs de aplicación y revisar parches proponiendo comprobaciones de regresión.
- Seguridad defensiva como dominio declarado en los tags del repositorio.
- Integración con agentes locales (tag `agent-zero`) mediante un host de herramientas compatible.
- Capacidad de lectura real de archivos verificada en demostración: el modelo seleccionó `read_file` con `{"path":"receipt.txt"}` y devolvió el código exacto `fefcbca5f3`.

## Casos de uso

- Agentes locales con tool calling: el modelo selecciona funciones y construye argumentos con rutas y valores exactos, lo que permite integrarlo en un host de herramientas que ejecute las llamadas y devuelva los resultados a la conversación. Su tasa de 19/20 en el rubric estricto lo hace adecuado para flujos donde un argumento mal formado rompe el pipeline.
- Automatización de lectura de archivos en escritorio: la demostración verificada de `read_file` sobre `receipt.txt` muestra que puede recuperar contenido exacto de un archivo indicado por el usuario, útil en asistentes locales que operan sobre documentos del sistema.
- Análisis de logs y construcción de cronologías: el modelo puede recibir evidencia de logs de aplicación a través de herramientas y ensamblar una secuencia temporal, un caso de uso de investigación y seguridad defensiva declarado explícitamente por el autor.
- Revisión de parches y propuesta de pruebas de regresión: con acceso al código mediante herramientas, el modelo revisa un parche y sugiere comprobaciones de regresión, aprovechando su entrenamiento en razonamiento estructurado.
- Evaluación de explicaciones alternativas: en tareas de investigación abierta, el modelo compara hipótesis competidoras y emite una respuesta en JSON con la conclusión, adecuado para pipelines que consumen salida estructurada.
- Ejecución local sin conexión: al distribuirse como un único GGUF de 31,34 GB y ejecutarse con llama.cpp (`llama-server`), encaja en entornos con requisitos de privacidad donde no se permite enviar datos a APIs externas.
- Integración en clientes de chat compatibles con la API OpenAI: el servidor expone `http://127.0.0.1:8080/v1`, por lo que cualquier cliente compatible puede conectarse y suministrar definiciones de herramientas.

## Benchmarks y rendimiento

Los resultados publicados por el autor comparan tres GGUF con llama.cpp b12969, la misma plantilla de chat y decodificación voraz, sobre 36 preguntas fijadas antes del entrenamiento:

| Modelo | Razonamiento Windows | Herramientas Windows | Razonamiento Kaggle | Herramientas Kaggle |
|---|---:|---:|---:|---:|
| Runtime (pesos AtomicChat) | 2/16 | 14/20 | 4/16 | 15/20 |
| Research original | 5/16 | 14/20 | 6/16 | 12/20 |
| Research v2 | 9/16 | 19/20 | 8/16 | 19/20 |

En una segunda pasada de puntuación que acepta un valor JSON correcto dentro de un bloque de código o en su propia línea dentro de prosa, Research v2 obtiene 9/16 en Windows y 8/16 en Kaggle, frente a 6/16 y 8/16 del base AtomicChat. El modelo supera los cuatro casos de seguimiento de herramientas y los tres casos de respuesta directa en ambos sistemas. El paper señala un fallo compartido de puntuación y analiza el efecto del formato JSON sobre las puntuaciones de razonamiento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 31,34 GB en disco; con cuantización AD-IQ3_S el peso en memoria es de ese orden, por lo que se requiere aproximadamente 32 GB de VRAM para carga completa en GPU, más margen para la caché KV.
- GPU recomendadas: el entrenamiento se realizó en Tesla T4 (16 GB), aunque la inferencia del GGUF completo no cabe en una sola T4. Para carga completa se necesitan GPU de 32 GB o más, como A100 40 GB, H100 o RTX 6000 Ada. El autor probó la ejecución en Windows con Vulkan y en Linux con CUDA.
- Cabe en GPU de consumo: no en configuraciones de 8-16 GB a menos que se use descarga parcial a CPU (`--fit on` en llama-server permite ajustar automáticamente la distribución entre GPU y CPU).
- Opciones de despliegue: llama.cpp con `llama-server` (versión b12969 probada), compatible con la API OpenAI en `/v1`; el tag `llama-cpp` confirma el soporte. No se documenta soporte de vLLM, TGI u Ollama en la model card.
- Comando de referencia: `llama-server -m Qwen4-TALKTOAICODE-Research-v2.gguf --jinja --ctx-size 8192 --parallel 1 --fit on --host 127.0.0.1 --port 8080`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling (Windows/Kaggle) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Research v2 (este) | 56,4B totales (MoE) | 8.192 tokens | 19/20 y 19/20 | Apache 2.0 | GGUF único, 31,34 GB |
| Research original | 56,4B totales (MoE) | No disponible | 14/20 y 12/20 | Apache 2.0 | GGUF (repositorio base) |
| Runtime AtomicChat Qwen4 35B A3B Uncensored | 56,4B totales (MoE) | No disponible | 14/20 y 15/20 | Apache 2.0 | GGUF con cuantizacion AD-IQ3_S |

Los tres modelos comparten pesos base y plantilla de chat, por lo que la comparativa es directamente controlada. No se dispone de datos de modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo está documentado para inglés (`en`); no se garantiza un rendimiento correcto en castellano ni en otros idiomas.
- El rubric estricto penaliza errores de puntuación y rutas: el paper menciona un fallo compartido de puntuación que afecta a la puntuación de razonamiento, lo que indica sensibilidad al formato exacto de la salida.
- La puntuación de razonamiento estricto es de 9/16 en Windows y 8/16 en Kaggle: más de la mitad de las preguntas de razonamiento no se superan con el criterio más exigente, por lo que no es fiable como motor de razonamiento puro sin validación posterior.
- El conjunto de entrenamiento es pequeño (353 ejemplos) y el ajuste LoRA tiene rango 8, lo que limita la generalización fuera de los dominios entrenados (tool calling, investigación, seguridad defensiva).
- El modelo base está etiquetado como "uncensored"; no se documentan evaluaciones de seguridad ni de sesgos en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo incorpora 32 registros de OpenZero bajo CC BY 4.0, cuya atribución debe conservarse.
- El nombre comercial indica 35B-A3B mientras que los metadatos del Hub registran 56,4B parámetros totales; conviene verificar la arquitectura real antes de planificar el despliegue.
- La ejecución local requiere un `llama-server` compatible con Qwen4 y la plantilla Jinja (`--jinja`); clientes que no suministren definiciones de herramientas correctamente formadas degradarán el comportamiento de tool calling.
- La ventana de contexto de referencia es de 8.192 tokens; no se documenta soporte de contextos mayores en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shafire/Qwen4-35B-A3B-TALKTOAICODE-Research-v2-GGUF
- Descarga directa del GGUF: https://huggingface.co/shafire/Qwen4-35B-A3B-TALKTOAICODE-Research-v2-GGUF/resolve/main/Qwen4-TALKTOAICODE-Research-v2.gguf?download=true
- Modelo base (Research original): https://huggingface.co/shafire/Qwen4-35B-A3B-TALKTOAICODE-Research-GGUF
- TalkToAi Code en GitHub: https://github.com/ResearchForumOnline/TalkToAi-Code
- Paper de evaluación emparejada (PDF): https://huggingface.co/shafire/Qwen4-35B-A3B-TALKTOAICODE-Research-v2-GGUF/resolve/main/talktoai-qwen4-paired-evaluation-1.0.pdf
- Paper en GitHub: https://github.com/ResearchForumOnline/research/blob/main/papers/talktoai-qwen4-paired-evaluation-1.0.md
- Artefactos para reproducir las puntuaciones: https://github.com/ResearchForumOnline/research/tree/main/artifacts/talktoai-qwen4-paired-evaluation-1.0
- Currículo OpenZero: https://github.com/ResearchForumOnline/research-datasets/blob/main/cards/openzero-original-research-v1.md
- Licencia del dataset (CC BY 4.0): https://creativecommons.org/licenses/by/4.0/
