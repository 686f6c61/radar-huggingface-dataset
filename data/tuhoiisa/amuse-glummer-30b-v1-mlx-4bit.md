# tuhoiisa/Amuse-Glummer-30B-v1-MLX-4bit

## Resumen

Amuse-Glummer-30B-v1-MLX-4bit es una cuantizacion en 4 bits del modelo multimodal TheDrummer/Amuse-Glummer-30B-v1, publicada por el usuario tuhoiisa y pensada para ejecutarse en Apple Silicon mediante la libreria MLX. El modelo base es un modelo de vision-lenguaje (pipeline image-text-to-text) orientado a tareas agenticas, generacion de codigo, conversacion y roleplay, con soporte declarado de imagenes y video.

La ficha corresponde a una conversion cuantizada, no a un entrenamiento nuevo: se ha aplicado cuantizacion afin de 4 bits con `group_size=64` al modelo de lenguaje, mientras que el codificador de vision y el proyector se mantienen en BF16 dentro del propio checkpoint, sin necesidad de un archivo `mmproj` separado. El resultado ocupa aproximadamente 18,2 GiB repartidos en 4 shards safetensors, lo que permite cargarlo en equipos Apple con 24 GB o mas de memoria unificada.

Su relevancia practica es que acerca un modelo de 30B parametros multimodal a hardware de consumo Apple (Mac con chip serie M), un escenario donde las alternativas en formato GGUF o safetensors completos resultan inviables por tamano. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal vision-lenguaje (transformer; detalles internos no disponibles) |
| Parametros totales | No disponible (el nombre indica 30B, dato no verificado en la informacion proporcionada) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit affine, `group_size=64` (modelo de lenguaje); vision encoder y projector en BF16 |
| Idiomas soportados | Ingles y multilingue (segun metadatos del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (4 shards, ~18,2 GiB), formato MLX |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base (tipo de transformer, atencion, capas, dimensiones) ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card de esta conversion solo documenta el proceso de cuantizacion: cuantizacion afin de 4 bits con `group_size=64` para el modelo de lenguaje y mantencion en BF16 del codificador de vision y el proyector, todo empaquetado en el mismo checkpoint.

La innovacion tecnica destacable de esta ficha es precisamente el formato: al usar MLX y `mlx-vlm`, el modelo se ejecuta de forma nativa en Apple Silicon aprovechando la memoria unificada, y al incluir el proyector visual dentro del checkpoint se simplifica el despliegue (no hace falta gestionar un `mmproj` aparte como ocurre en el ecosistema GGUF/llama.cpp). El modelo base declara capacidades de vision y video, aunque no se detalla el mecanismo de procesamiento de video.

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text).
- Procesamiento de imagenes y, segun los tags del repo, tambien video.
- Capacidades agenticas y de razonamiento multi-paso (tag `agentic`).
- Generacion de codigo (tag `coding`).
- Roleplay y conversacion creativa (tags `roleplay`, `rp`, `conversational`).
- Soporte multilingue declarado, con ingles como idioma principal.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede recibir una imagen junto con una pregunta y responder en local sin conexion, aprovechando la cuantizacion de 4 bits para caber en 24 GB de memoria unificada.
- Analisis de capturas y documentos escaneados: extraccion de informacion de imagenes (facturas, graficos, interfaces) combinada con generacion de texto, util para flujos de trabajo personales o de oficina en equipos Apple.
- Generacion de codigo asistida: el tag `coding` y la naturaleza conversacional permiten usarlo como asistente de programacion en editores que hablen con servidores locales compatibles con MLX.
- Roleplay y narrativa interactiva: los tags `roleplay` y `rp` indican que el modelo base esta ajustado para personajes y conversaciones largas, un caso de uso tipico de modelos TheDrummer.
- Agentes conversacionales con entrada visual: el tag `agentic` y el soporte de imagenes permiten construir agentes que interpretan el estado de una pantalla o un entorno visual y deciden acciones.
- Prototipado de aplicaciones de vision-lenguaje en Apple Silicon: al ejecutarse con `mlx-vlm` y LM Studio/oMLX, sirve para validar ideas de producto antes de pasar a infraestructura GPU en la nube.
- Analisis de video (segun tags): resumen o descripcion de clips en local, aunque no se documenta el limite de duracion ni el muestreo de frames.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 24 GB o mas; 32 GB o mas para contextos largos (segun la model card).
- Tamano en disco: aproximadamente 18,2 GiB en 4 shards safetensors.
- Hardware objetivo: Apple Silicon (chips serie M) con MLX; no es un formato pensado para GPU NVIDIA.
- Cabe en Mac de consumo con 24 GB (por ejemplo, MacBook Pro/Air con M2 Pro o superior y 24 GB); en equipos de 16 GB no hay margen suficiente.
- Opciones de despliegue: `mlx-vlm` (CLI y libreria), LM Studio (backend MLX) y oMLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amuse-Glummer-30B-v1-MLX-4bit (esta ficha) | ~30B (segun nombre, no verificado) | No disponible | MLX 4-bit, Apple Silicon | Apache 2.0 | Hugging Face |
| TheDrummer/Amuse-Glummer-30B-v1 (base) | ~30B (segun nombre) | No disponible | Safetensors completos | Apache 2.0 | Hugging Face |
| Alternativas comparables de 30B multimodal | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada, por lo que la comparativa se limita al modelo base del que deriva esta cuantizacion.

## Limitaciones y advertencias

- Es una cuantizacion de 4 bits: cabe esperar cierta perdida de calidad frente al modelo base en tareas sensibles (matematicas, codigo complejo, instrucciones largas), aunque no se cuantifica en la model card.
- El modelo base esta orientado a roleplay y conversacion; puede presentar sesgos propios de datos creativos y de internet, no documentados.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo acoten.
- La longitud de contexto no esta documentada, lo que dificulta planificar cargas de trabajo con entradas largas.
- El soporte multilingue se declara en metadatos, pero el idioma principal es el ingles; el rendimiento en castellano no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento originales, no detallados aqui.
- El formato MLX solo es utilizable en Apple Silicon; no hay version GGUF ni safetensors estandar en este repo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: es una conversion reciente y sin validacion comunitaria.
- El recuento de parametros del nombre (30B) no esta verificado y no debe usarse para inferir VRAM o tamano de pesos.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/tuhoiisa/Amuse-Glummer-30B-v1-MLX-4bit
- Modelo base: https://huggingface.co/TheDrummer/Amuse-Glummer-30B-v1
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Apoyo al autor de la conversion: https://buymeacoffee.com/tuhoiisa
