# OpenTARS/Gargantua-2

## Resumen

Gargantua 2 es un modelo de lenguaje de 2B parámetros derivado de Qwen3.5-2B (Apache-2.0), afinado por MastLLM para el asistente de escritorio openTARS. Su propósito es actuar como motor local de un agente capaz de abrir programas, escribir, hacer clic, buscar en la web, ejecutar comandos y leer capturas de pantalla. Se distribuye en formato GGUF (Q4_0 para el modelo y Q8_0 para el proyector de visión), lo que permite ejecutarlo en hardware de consumo modesto.

El modelo combina capacidades de tool calling, acciones de texto y percepción visual en un único paquete de ~1,88 mil millones de parámetros. Su relevancia radica en que demuestra que un modelo pequeño, cuantizado a 4 bits y ejecutable en una GPU de 6 GB como la RTX 3050, puede cubrir tareas de agente de escritorio con latencias de ~0,4 s por petición en las pruebas internas del autor.

La ficha se basa exclusivamente en la información disponible en la model card y los metadatos del repositorio. Los datos de arquitectura interna, composición del dataset de entrenamiento y benchmarks públicos no están disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B); no se detalla en la información disponible |
| Parámetros totales | 1.881.825.088 (~1,88B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de llama-server de la model card) |
| Tipos de cuantización | Q4_0 (modelo, 1,2 GB) y Q8_0 (proyector de visión, 0,36 GB) |
| Idiomas soportados | Portugués (pt) e inglés (en) según los tags de la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | Qwen/Qwen3.5-2B |
| Tamaño del repositorio | 2,8 GB |
| Despliegue | llama.cpp (llama-server), Ollama |

## Arquitectura y entrenamiento

Gargantua 2 parte de Qwen3.5-2B y ha sido afinado por MastLLM sobre datos propios de tool-use, acciones de texto y pantalla, incluyendo ejemplos de código. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifica la arquitectura interna más allá de su origen en Qwen3.5.

La innovación destacable no está en la arquitectura sino en el empaquetado: un modelo de 2B con proyector de visión separado (mmproj) en cuantización Q8_0, pensado para ejecución local en GPU de consumo. El autor recomienda muestreo con temperatura 0,4, top_p 0,8, top_k 20 y repeat_penalty 1,05, y la aplicación openTARS envía `think=false` para este modelo, lo que sugiere que el modelo base dispone de modo de razonamiento con etiquetas think que aquí se desactiva.

## Capacidades

- Generación de texto y acciones de texto: reescritura, resumen, traducción, preguntas sobre el texto e ignorar instrucciones ocultas en el contenido.
- Tool calling / elección de herramienta: selección de la herramienta adecuada entre un conjunto de opciones (21/21 en las pruebas del autor).
- Control de escritorio: abrir programas, escribir, hacer clic y ejecutar comandos.
- Búsqueda web como acción del agente.
- Visión: lectura de capturas de pantalla mediante el proyector mmproj (con debilidad reconocida ante texto pequeño).
- Reconocimiento de entidades inexistentes: responde que no las conoce en lugar de inventarlas (16/16 en las pruebas del autor).
- Corrección de premisas falsas en la pregunta (4/6 en las pruebas del autor).
- Capacidades multilingües limitadas a portugués e inglés según los tags.
- Integración con endpoints compatibles (tag `endpoints_compatible`).

## Casos de uso

- Automatización de escritorio local: el modelo puede interpretar una orden en lenguaje natural y traducirla en acciones concretas (abrir una aplicación, escribir texto, hacer clic) gracias a su entrenamiento específico en acciones de texto y control de interfaz.
- Asistente de productividad con visión: leer una captura de pantalla y responder preguntas sobre ella, útil para resumir ventanas, extraer información de diálogos o verificar el estado de una aplicación, con la salvedad de que el texto pequeño se lee mal.
- Reescritura y resumen de textos en local: las pruebas internas cubren reescritura, resumen y traducción con 76/76 aciertos, lo que lo hace adecuado para procesar documentos sin enviar datos a la nube.
- Agente de búsqueda web: selecciona la herramienta de búsqueda y formula consultas como parte de un flujo multi-paso, con latencia de ~0,4 s por petición en una RTX 3050.
- Ejecución de comandos en terminal: puede proponer y ejecutar comandos dentro de un pipeline de agente, adecuado para entornos controlados donde se valide la salida antes de ejecutarla.
- Filtrado de inyección de instrucciones: su capacidad de ignorar instrucciones ocultas en el texto lo hace útil como capa de saneamiento en aplicaciones que procesan contenido de terceros.
- Asistente de código ligero: la model card menciona ejemplos de código en el entrenamiento, por lo que puede emplearse para completar o explicar fragmentos pequeños, aunque no hay benchmarks públicos que lo respalden.
- Despliegue en hardware modesto: al caber en 6 GB de VRAM en Q4_0, sirve para prototipos de agentes en portátiles o equipos de gama de entrada sin GPU dedicada de gama alta.

## Benchmarks y rendimiento

Los únicos datos disponibles son las pruebas internas del autor, ejecutadas con la aplicación openTARS en una RTX 3050 de 6 GB el 9 de noviembre de 2026. No son benchmarks públicos.

| Prueba | Resultado |
|---|---|
| Acciones de texto (reescribir, resumir, traducir, preguntar sobre el texto, ignorar instrucciones ocultas) | 76/76 |
| Elección de tool-call (21 casos), tiempo por petición en GPU | 21/21, 0,4 s |
| Preguntas sobre personas y cosas inexistentes (en la app) | 16/16 responde que no lo sabe |
| Corrección de premisa falsa en la pregunta (modelo plano, 6 casos) | 4/6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~1,2 GB para el modelo Q4_0 más ~0,36 GB para el proyector de visión Q8_0; en la práctica, con contexto de 8192 tokens y caché KV, el consumo es mayor, pero cabe holgadamente en 6 GB.
- GPU recomendadas: RTX 3050 6 GB (probada por el autor), cualquier GPU consumer con 6 GB o más (RTX 3060, RTX 4060, RTX 4090); en A100/H100 el modelo es sobredimensionado para su tamaño.
- Cabe en GPU consumer: sí, en tarjetas con 6 GB o más; también puede ejecutarse en CPU con llama.cpp, aunque la latencia será mayor.
- Opciones de despliegue: llama.cpp (`llama-server`) con `--mmproj` para visión, Ollama (`ProjectOpenTARS/Gargantua-2:latest`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: ~0,4 s por petición de tool-call en RTX 3050 6 GB según el autor; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gargantua 2 | ~1,88B | 8192 (ejemplo de la card) | Apache-2.0 | GGUF | Afinado para agente de escritorio con visión y tool-use |
| Qwen3.5-2B (base) | ~2B | no disponible | Apache-2.0 | safetensors y otros | Modelo base sin el afinado de agente |
| Alternativas de 2B con visión y tool-use | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información sobre otros modelos de la misma categoría con la que establecer una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Puede equivocarse en hechos; la aplicación openTARS añade avisos y verificaciones web para compensarlo.
- Debilidad reconocida en la lectura de texto pequeño en capturas de pantalla.
- Corrección de premisas falsas limitada: 4/6 en las pruebas del autor con el modelo plano.
- Idiomas soportados limitados a portugués e inglés según los tags; el castellano no figura explícitamente.
- Sesgos conocidos: no se documentan en la model card.
- Riesgo de alucinación: presente y reconocido por el autor, aunque mitigado en parte por su comportamiento ante entidades inexistentes.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen3.5-2B también es Apache-2.0, por lo que no hay restricciones adicionales conocidas.
- Los benchmarks son internos y no reproducibles de forma independiente; no deben tomarse como referencia pública.
- El contexto de 8192 tokens es el del ejemplo de despliegue, no una especificación oficial del modelo.
- La fecha de creación del repositorio (2026-11-01) y la del modelo base deben verificarse en el repositorio oficial antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/OpenTARS/Gargantua-2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Página del proyecto openTARS: https://mastllm.github.io/OpenTARS/
- Perfil del autor en Hugging Face: https://huggingface.co/Mast-LLM
- Ollama: `ProjectOpenTARS/Gargantua-2:latest`
