# sjoe1244/gemma-4-31b-it-heretic-ara-exl3-6.0bpw-h8

## Resumen

Esta ficha describe `sjoe1244/gemma-4-31b-it-heretic-ara-exl3-6.0bpw-h8`, una cuantizacion EXL3 realizada con ExLlamaV3 sobre el modelo `trohrbaugh/gemma-4-31b-it-heretic-ara`, que a su vez es una version "decensored" (abliterated) del modelo multimodal `google/gemma-4-31b-it` de Google. El autor de la cuantizacion es el usuario de Hugging Face `sjoe1244`, mientras que la abliteracion original corresponde a `trohrbaugh` mediante la herramienta Heretic (metodo Arbitrary-Rank Ablation, ARA) en las capas 2 a 60.

El modelo conserva la arquitectura multimodal del Gemma 4 original: un decodificador de lenguaje mas un codificador de vision para entrada de imagen, con un contexto declarado de 175.104 tokens en la configuracion de referencia de TabbyAPI. La cuantizacion mantiene el decodificador a 6.0 bits por peso (bpw), la cabeza de salida (`lm_head`) a 8 bpw y el codificador de vision a 6 bpw, lo que reduce el peso del repositorio a 53,4 GB.

Su relevancia practica es doble: por un lado, permite ejecutar un modelo de gran contexto y capacidad multimodal en una unica GPU de consumo de gama alta (RTX 5090 de 32 GB) mediante TabbyAPI y ExLlamaV3; por otro, al estar abliterated, elimina en gran medida el filtrado de seguridad del modelo original, lo que lo hace util para experimentacion sobre alineamiento y generacion sin rechazos, pero tambien conlleva riesgos importantes de contenido sensible. Los parametros totales registrados en safetensors son 13.338.816.748, dato que conviene contrastar con la nomenclatura "31b" del nombre del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de lenguaje + codificador de vision), base Gemma 4 |
| Parametros totales | 13.338.816.748 (segun safetensors); el nombre comercial indica "31b", discrepancia no aclarada por el autor |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 175.104 tokens (configuracion de referencia en TabbyAPI) |
| Tipos de cuantizacion | EXL3: decodificador 6.0 bpw, `lm_head` 8 bpw, vision 6 bpw; codebook mul1; output scales auto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (formato EXL3 de ExLlamaV3) |
| Libreria | exllamav3 (version 1.6.9 o superior) |
| Tamano del repositorio | 53,4 GB |
| Calibracion | 250 filas x 2048 columnas (mezcla de calibracion incluida en exllamav3) |
| Pipeline | image-text-to-text |
| Descargas / likes | 66 / 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 4 en su variante instruct y multimodal: un transformer decodificador para el lenguaje y un codificador de vision que procesa imagenes de entrada y las proyecta en el espacio del decodificador, habilitando la tarea image-text-to-text. El modelo base `google/gemma-4-31b-it` fue entrenado por Google; no se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni los detalles de RLHF/DPO del original.

La modificacion principal respecto al modelo original es la abliteracion realizada con Heretic v1.2.0+custom mediante el metodo Arbitrary-Rank Ablation (ARA) sobre las capas 2 a 60, que elimina direcciones de rechazo del espacio de activaciones. Segun la model card del autor de la abliteracion, el resultado presenta una divergencia KL de 0,0120 frente al original y reduce los rechazos de 98 a 5 sobre 100 peticiones de prueba. Sobre esa version, `sjoe1244` aplica una cuantizacion EXL3 con ExLlamaV3 1.6.9, manteniendo el decodificador a 6.0 bpw, la cabeza de salida a 8 bpw y el codificador de vision a 6 bpw. Gemma 4 no incorpora una cabeza MTP (multi-token prediction) de borrador integrada, por lo que no hay decodificacion especulativa nativa en este paquete.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto muy amplia (hasta 175.104 tokens en la configuracion de referencia).
- Entrada de imagen (image-text-to-text): el codificador de vision se puede cargar o descargar segun necesidad (`vision: true` o `vision: false` en TabbyAPI).
- Razonamiento y respuesta a instrucciones heredados del modelo instruct de Gemma 4.
- Generacion sin rechazos en la mayoria de peticiones (5 de 100 segun la model card del modelo base abliterated), incluida la generacion de contenido sensible.
- Soporte de conversacion y plantillas de chat propias de Gemma 4.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada (la model card no menciona etiquetas think).

## Casos de uso

- Despliegue local en una unica GPU de consumo: con 6.0 bpw el modelo cabe en una RTX 5090 de 32 GB y se sirve con TabbyAPI y ExLlamaV3 1.6.9, lo que permite tener un asistente conversacional multimodal en hardware propio sin depender de la nube.
- Analisis de documentos con imagenes: al aceptar entrada image-text-to-text, se puede usar para extraer informacion de capturas, diagramas o formularios escaneados y responder preguntas sobre ellos en una misma conversacion de contexto largo.
- Investigacion sobre alineamiento y seguridad: la version abliterated permite estudiar el comportamiento del modelo sin filtrado de seguridad, comparar respuestas frente al Gemma 4 original y medir el efecto de la ablacion (KL 0,0120, rechazos 5/100).
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido narrativo que el modelo original rechazaria por politicas de seguridad, con control humano posterior.
- Procesamiento de conversaciones largas: la ventana de 175.104 tokens permite resumir, buscar o razonar sobre transcripciones, expedientes o bases de codigo extensas en una sola pasada.
- Evaluacion de cuantizaciones EXL3: sirve como referencia practica para medir la perdida de calidad entre BF16 y 6.0 bpw en tareas de lenguaje y vision, util para decidir el nivel de cuantizacion en produccion.
- Prototipado de asistentes multimodales en local: integracion en TabbyAPI con `cache_mode: "8,6"` para equilibrar precision de cache KV y consumo de VRAM en flujos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor de la abliteracion es la divergencia KL frente al modelo original (0,0120) y la tasa de rechazos (5 de 100 frente a 98 de 100 del original).

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 53,4 GB; en la configuracion de referencia el autor lo ejecuta en una RTX 5090 de 32 GB con `cache_mode: "8,6"` y vision activada, por lo que el consumo real depende del contexto y del modo de cache KV.
- GPU recomendadas: RTX 5090 (32 GB) como referencia declarada; GPU profesionales con 40-80 GB (A100, H100) para contextos largos o mayor paralelismo.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB segun el autor; en GPU de 24 GB no hay confirmacion y probablemente requiera reducir contexto o desactivar vision.
- Opciones de despliegue: TabbyAPI con ExLlamaV3 1.6.9 o superior (unica via documentada); no se mencionan llama.cpp, Ollama, vLLM ni TGI para este formato EXL3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| gemma-4-31b-it-heretic-ara-exl3-6.0bpw-h8 (este) | 13.338.816.748 (safetensors) | 175.104 | EXL3 6.0 bpw / 8 bpw head | Apache 2.0 | Abliterated, vision, solo ExLlamaV3 |
| trohrbaugh/gemma-4-31b-it-heretic-ara (BF16) | no disponible | no disponible | BF16 | Apache 2.0 | Modelo base sin cuantizar, mayor VRAM |
| google/gemma-4-31b-it | no disponible | no disponible | BF16 y otras | Licencia Gemma 4 | Original con filtrado de seguridad |
| Otras cuantizaciones EXL3 de Gemma 4 | no disponible | no disponible | EXL3 variable | segun autor | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo esta abliterated: el filtrado de seguridad se ha eliminado en gran medida, por lo que puede generar contenido sensible, ofensivo o inapropiado; la responsabilidad de uso recae en el desplegador.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Discrepancia entre el nombre "31b" y los 13.338.816.748 parametros registrados en safetensors; conviene verificar el dato antes de dimensionar infraestructura.
- Idiomas soportados no documentados; el rendimiento fuera del ingles y otros idiomas mayoritarios de Gemma 4 no esta garantizado.
- Dependencia estricta de ExLlamaV3 1.6.9 o superior y de TabbyAPI; no hay soporte documentado para otros runners.
- La licencia Apache 2.0 se declara junto a un enlace a la licencia de Gemma 4 de Google; es necesario revisar los terminos de uso comercial de Gemma 4, que pueden imponer restricciones adicionales.
- El contexto de 175.104 tokens solo es viable con suficiente VRAM y un modo de cache KV adecuado; reducirlo afecta a la calidad en tareas de contexto largo.
- El modelo tiene muy poca traccion (66 descargas, 0 likes) y no cuenta con validacion independiente de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sjoe1244/gemma-4-31b-it-heretic-ara-exl3-6.0bpw-h8
- Modelo base abliterated: https://huggingface.co/trohrbaugh/gemma-4-31b-it-heretic-ara
- Modelo original de Google: https://huggingface.co/google/gemma-4-31b-it
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Heretic: https://github.com/p-e-w/heretic
- Metodo Arbitrary-Rank Ablation (ARA): https://github.com/p-e-w/heretic/pull/211
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
