# PabloFelipeLourenco/Qwen2.5-0.5B-Instruct-GGUF

## Resumen

Qwen2.5-0.5B-Instruct-GGUF es una cuantización comunitaria del modelo Qwen2.5-0.5B-Instruct, desarrollado originalmente por Alibaba Cloud (equipo Qwen). El repositorio lo publica PabloFelipeLourenco como parte de una práctica académica (RA3 de 2.º de DAM) y ofrece dos ficheros GGUF listos para inferencia local: Q8_0 (675,71 MB) y Q4_K_M (387,81 MB). El modelo base es un transformer decoder-only de 494.032.768 parámetros (aproximadamente 0,5 mil millones), diseñado para instrucciones conversacionales y generación de texto en contextos con recursos limitados.

La relevancia de esta ficha reside en que permite ejecutar un modelo de instrucciones en hardware de consumo muy modesto: el autor lo validó en una CPU AMD Ryzen 5 7535HS con GPU integrada Radeon 660M y 16 GB de RAM, obteniendo 50,6 tokens/s con Q8_0 y 36,3 tokens/s con Q4_K_M. Es una opción realista para prototipado, docencia, asistentes locales y entornos sin GPU dedicada, aunque su tamaño implica limitaciones claras en razonamiento complejo, matemáticas y código.

El modelo conserva la licencia Apache 2.0 del original, lo que facilita su uso comercial y su integración en productos. No obstante, al tratarse de una cuantización de un modelo de 0,5B, no debe confundirse con las variantes mayores de la familia Qwen2.5 (7B, 14B, 32B, 72B), que sí compiten en tareas de razonamiento avanzado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la validacion del autor uso 2048 tokens) |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (generadas desde GGUF F16) |
| Idiomas soportados | Espanol (es) e ingles (en), segun los tags del repositorio |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ficheros qwen05-Q8_0.gguf y qwen05-Q4_K_M.gguf) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2.5 de Alibaba Cloud. Esta ficha no dispone de detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset ni las técnicas de alineación (RLHF, DPO) empleadas en el modelo original; esa información pertenece a la model card de Qwen/Qwen2.5-0.5B-Instruct y no se incluye en la información proporcionada.

El proceso de esta ficha es exclusivamente de cuantización: el autor descargó los pesos originales en safetensors, los convirtió a GGUF F16 con `convert_hf_to_gguf.py` y generó las variantes Q8_0 y Q4_K_M con `llama-quantize`. La validación se realizó en LM Studio 3.14.0, sobre CPU con 6 hilos, contexto de 2048 tokens, temperatura 0 y máximo de 200 tokens por respuesta. No se documentan innovaciones arquitectónicas adicionales ni modificaciones sobre el modelo base.

## Capacidades

- Generación de texto conversacional y respuesta a instrucciones en español e inglés.
- Razonamiento básico y respuesta a preguntas generales, con limitaciones propias de un modelo de 0,5B.
- Generación de código sencillo, aunque el propio autor advierte que puede cometer errores.
- Cálculos aritméticos simples, con riesgo de error en operaciones complejas.
- Ejecución local en CPU mediante LM Studio, llama.cpp u otros runners compatibles con GGUF.
- Exposición mediante API compatible con OpenAI (según la model card).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Docencia y prácticas de cuantización: el repositorio sirve como ejemplo reproducible de conversión de safetensors a GGUF y generación de cuantizaciones Q8_0 y Q4_K_M con llama.cpp, adecuado para asignaturas de despliegue de IA.
- Asistente local en equipos sin GPU dedicada: con Q4_K_M (387,81 MB) y 36,3 tokens/s en CPU, puede integrarse en portátiles modestos para tareas de chat y borradores.
- Prototipado rápido de interfaces conversacionales: gracias a la API compatible con OpenAI, se puede conectar a frameworks de chat sin cambiar el código de cliente.
- Clasificación y extracción de texto simple: para etiquetado de mensajes, resúmenes cortos o reformulación de frases en español e inglés en pipelines de bajo coste.
- Generación de texto de relleno y plantillas: útil para crear descripciones, respuestas FAQ o textos auxiliares donde no se requiere alta precisión.
- Entornos educativos con recursos limitados: permite a estudiantes experimentar con inferencia LLM en un Ryzen 5 con 16 GB de RAM, sin depender de servicios en la nube.
- Pruebas de integración en CI: al ser un GGUF pequeño, se puede usar como modelo de sustitución en tests automatizados de aplicaciones que consumen APIs compatibles con OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor aporta una validación propia con ocho preguntas y comprobación por palabras clave:

| Modelo | RAM (MiB) | Tokens/s medios | Aciertos |
|---|---|---|---|
| Q8_0 | 0,9 | 50,61666667 | 8/8 |
| Q4_K_M | 0,7 | 36,30666667 | 8/8 |

Estos datos corresponden a una CPU AMD Ryzen 5 7535HS con 6 hilos, contexto de 2048 tokens y temperatura 0. No son comparables con benchmarks académicos y la propia model card advierte que la comprobación por palabras clave no garantiza respuestas completamente correctas.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M ocupa 387,81 MB en disco y Q8_0 675,71 MB; la validación reporta 0,7 MiB y 0,9 MiB de RAM respectivamente (cifra probablemente expresada en GB en la práctica, según el contexto del equipo).
- GPU recomendadas: no se requieren; el autor validó en CPU. Cualquier GPU consumer con soporte para llama.cpp (por ejemplo, RTX 3060 o superior) puede ejecutarlo, pero no hay datos de rendimiento en GPU en la información disponible.
- Cabe en GPU consumer: sí, por tamaño (menos de 1 GB), en prácticamente cualquier GPU con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: LM Studio (versión 3.14.0 usada por el autor), llama.cpp, y cualquier runtime compatible con GGUF y API OpenAI. No se documenta vLLM ni TGI para este formato.
- Latencia y throughput: 50,6 tokens/s con Q8_0 y 36,3 tokens/s con Q4_K_M en CPU de 6 hilos, según la validación del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-GGUF (esta ficha) | 494 M | No disponible | Apache 2.0 | GGUF (Q8_0, Q4_K_M) | Hugging Face, comunidad |
| Qwen2.5-0.5B-Instruct (original) | 494 M | No disponible en esta ficha | Apache 2.0 | Safetensors | Hugging Face, oficial |
| SmolLM2-360M-Instruct | 360 M | No disponible | Apache 2.0 | Safetensors, GGUF | Hugging Face, oficial |
| Llama 3.2 1B Instruct | 1,24 B | 128 K (según model card oficial) | Llama 3.2 Community License | Safetensors, GGUF | Hugging Face, oficial |

La comparativa se limita a datos de catálogo; no se dispone de benchmarks comparativos en la información proporcionada. Frente a SmolLM2-360M, esta cuantización ofrece más parámetros y soporte declarado de español; frente a Llama 3.2 1B, es más pequeña y con licencia Apache 2.0 más permisiva, pero con menor capacidad esperada.

## Limitaciones y advertencias

- Modelo muy pequeño (0,5B): puede cometer errores en cálculos, preguntas complejas y generación de código, tal como advierte el autor.
- La validación se basa en ocho preguntas con comprobación por palabras clave; no garantiza corrección semántica ni robustez en producción.
- Riesgo de alucinación inherente a modelos de esta escala, especialmente en dominios especializados.
- Contexto validado de solo 2048 tokens; no se documenta la longitud máxima real del modelo base en esta ficha.
- Idiomas declarados: español e inglés; no hay evidencia de calidad en otros idiomas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es una publicación académica sin validación comunitaria amplia.
- Aunque la licencia es Apache 2.0, conviene revisar la licencia del modelo base Qwen2.5-0.5B-Instruct para confirmar condiciones de uso comercial.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento extendido; no debe asumirse en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PabloFelipeLourenco/Qwen2.5-0.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
