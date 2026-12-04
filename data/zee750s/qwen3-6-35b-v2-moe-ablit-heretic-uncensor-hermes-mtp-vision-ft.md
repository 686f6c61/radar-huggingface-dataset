# zee750s/Qwen3.6-35B-v2-MoE-Ablit-Heretic-Uncensor-Hermes-MTP-Vision-FT

## Resumen

Qwen3.6-35B v2 es un modelo multimodal de tipo image-text-to-text publicado por el usuario zee750s en Hugging Face, derivado mediante fine-tuning del modelo de oktayd/Q36-35B-A3B-Opus4.7-Ablit-Heretic-OBLITERATUS-Hermes-MTP-Vision-FT. Se trata de un transformer de mezcla de expertos (MoE) con aproximadamente 35.107 millones de parametros totales y unos 3.000 millones activos por token, que selecciona 8 de 256 expertos enrutados por token. La arquitectura declarada es `Qwen3_5MoeForConditionalGeneration`, lo que lo situa en la familia Qwen con soporte de vision.

El modelo se presenta como una edicion "abliterated" y "uncensored", es decir, con las capas de rechazo eliminadas o atenuadas mediante tecnicas de abliteration y heretic, orientada a usos conversacionales sin filtros, roleplay, codigo, tool calling y razonamiento. Incorpora ademas la linea "Hermes" y un componente MTP (multi-token prediction), y admite entrada de imagenes junto con texto. El entrenamiento se realizo en tres ejecuciones con un total de 34.000 usos de registros (6.000 + 12.000 + 16.000), combinando material publico seleccionado con datos privados de tematica adulta no distribuidos.

Su relevancia actual reside en que ofrece capacidades multimodales y de agente en un tamano que, aunque no es ligero, resulta desplegable en hardware de gama alta con cuantizacion, bajo licencia Apache 2.0. No obstante, se trata de un modelo de nicho con muy poca traccion (34 descargas, 0 likes en el momento de la consulta) y sin benchmarks publicados, por lo que debe evaluarse con cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`Qwen3_5MoeForConditionalGeneration`) |
| Parametros totales | 35.107.181.936 (~35,1B) |
| Parametros activos | ~3B por token (8 de 256 expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos publicados); GGUF disponible en repositorios hermanos (7 tamanos) |
| Idiomas soportados | no disponible (la model card menciona ejemplos multilingues de caption) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16); GGUF en repositorio Llama/Ollama |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con enrutamiento por token: de 256 expertos enrutados se activan 8 por token, lo que reduce el coste computacional de inferencia frente a un modelo denso de 35B, aunque el peso completo de los expertos debe residir en disco y en RAM/VRAM accesible. La clase de implementacion es `Qwen3_5MoeForConditionalGeneration`, con pipeline image-text-to-text, lo que implica un codificador visual acoplado al decodificador de lenguaje. Incluye un componente MTP (multi-token prediction), segun la nomenclatura del modelo base.

El entrenamiento se estructuro en tres ejecuciones con 6.000, 12.000 y 16.000 usos de registros respectivamente, sumando 34.000 usos. La mezcla cubre conocimiento STEM y razonamiento, codigo, herramientas y agentes, negocios y trabajo cotidiano, vision y documentos (VQA, graficos, OCR, UI, 3D) y estilo conversacional y roleplay. Se incluyen 3.070 usos privados de tematica adulta y 133 usos sinteticos 3D multivista, no distribuidos. La model card no especifica el numero total de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO; el autor advierte que la perdida de entrenamiento y el conteo de registros no equivalen a precision en benchmarks.

## Capacidades

- Generacion de texto conversacional con orientacion a estilo directo, humor y tematica de negocios.
- Razonamiento y explicacion de conceptos cientificos y tecnicos.
- Generacion y depuracion de codigo, con ejemplos de ingenieria de software en el entrenamiento.
- Tool calling / function calling: el modelo emite solicitudes estructuradas y la aplicacion anfitriona ejecuta las herramientas.
- Flujos de agente y razonamiento multi-paso, con ejemplos de agentes y busqueda en el dataset.
- Vision: respuesta a preguntas sobre imagenes, capturas de pantalla, documentos, diagramas, graficos, OCR, UI y escenas 3D.
- Capacidades multilingues parciales (captioning multilingue en el entrenamiento), sin lista oficial de idiomas.
- Modo conversacional sin censura y roleplay, incluido contenido adulto (18+).
- Componente MTP (multi-token prediction) segun la nomenclatura del modelo base.

## Casos de uso

- Asistente de atencion al cliente multimodal: el modelo puede procesar capturas de pantalla o documentos enviados por el usuario junto con texto para resolver incidencias, aprovechando su pipeline image-text-to-text y su capacidad conversacional multi-turno.
- Generacion de codigo en produccion: con soporte de tool calling, puede integrarse en pipelines de CI/CD para proponer parches, generar tests o consultar APIs externas mediante funciones definidas por la aplicacion.
- Analisis de documentos y OCR: extraccion de informacion de facturas, graficos o interfaces de usuario a partir de imagenes, adecuado por el entrenamiento especifico en VQA documental, charts y UI.
- Agentes de investigacion y busqueda: el modelo puede encadenar pasos de razonamiento y llamadas a herramientas de busqueda, gracias a los ejemplos de agentes y search incluidos en el entrenamiento.
- Creacion de contenido y escritura asistida: redaccion con tono configurable (profesional, casual, directo) y orientacion a negocios, marketing y estrategia.
- Roleplay y entretenimiento conversacional: la ausencia de capas de rechazo y el entrenamiento en personalidad permiten personajes y narrativas sin filtros, con la advertencia de contenido adulto.
- Prototipado local de asistentes multimodales: al publicarse en bf16 y con variantes GGUF, permite experimentar en estaciones de trabajo con GPU de gama alta sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 70 GB solo para pesos (el repositorio ocupa 71,9 GB), mas overhead de activaciones y cache KV; requiere multiples GPU o GPU con 80 GB.
- Cuantizaciones GGUF: el autor publica siete tamanos en repositorios hermanos (Llama/Ollama), lo que permite ajustar el modelo a VRAM menor, aunque no se detallan los bits exactos en la informacion disponible.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para bf16; en consumer, una RTX 4090 (24 GB) solo seria viable con cuantizacion agresiva y posible offload a RAM.
- Despliegue: transformers (libreria declarada), llama.cpp y Ollama mediante los repositorios GGUF; vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.6-35B v2 (este) | ~35,1B | ~3B | no disponible | Si | Apache 2.0 | Hugging Face (34 descargas) |
| Modelo base oktayd/Q36-35B-A3B-Opus4.7-Ablit-Heretic-OBLITERATUS-Hermes-MTP-Vision-FT | ~35B | ~3B | no disponible | Si | no disponible | Hugging Face |
| Qwen3 MoE de referencia (familia Qwen) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones verificadas de alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- Modelo "abliterated" y "uncensored": se han eliminado o atenuado las capas de rechazo, por lo que puede generar contenido ofensivo, ilegal o danino sin filtros; no es apto para aplicaciones dirigidas al publico general sin moderacion externa.
- Contenido adulto (18+) en el entrenamiento: requiere controles de edad y politicas de uso en cualquier despliegue publico.
- Riesgo elevado de alucinacion: el autor advierte explicitamente que puede cometer errores o repetirse y que las respuestas importantes deben verificarse.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a modelos de referencia.
- Idiomas y longitud de contexto no documentados: no se puede garantizar cobertura multilingue ni ventanas largas.
- Licencia Apache 2.0 sobre los pesos, pero las licencias de los datasets de origen no quedan sustituidas por la del modelo; el uso comercial debe revisarse caso por caso.
- Traccion muy baja (34 descargas, 0 likes) y publicacion reciente: escasa validacion por la comunidad.
- El tamano completo de 35B exige hardware de gama alta; la cuantizacion degrada calidad y no convierte el modelo en uno de 3B en terminos de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/zee750s/Qwen3.6-35B-v2-MoE-Ablit-Heretic-Uncensor-Hermes-MTP-Vision-FT
- Modelo base: https://huggingface.co/oktayd/Q36-35B-A3B-Opus4.7-Ablit-Heretic-OBLITERATUS-Hermes-MTP-Vision-FT
- Repositorio GGUF/Llama: https://huggingface.co/oktayd/Qwen3.6-35B-v2-MoE-Ablit-Heretic-Uncensor-Hermes-MTP-Vision-Llama
- Repositorio Ollama: https://huggingface.co/oktayd/Qwen3.6-35B-v2-MoE-Ablit-Heretic-Uncensor-Hermes-MTP-Vision-Ollama
- Coleccion v2: https://huggingface.co/collections/oktayd/qwen36-35b-v2-moe-uncensor-hermes-editions-6a9bcf212c664f52217f7ec5
