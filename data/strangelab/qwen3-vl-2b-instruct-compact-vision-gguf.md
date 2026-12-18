# strangelab/Qwen3-VL-2B-Instruct-Compact-Vision-GGUF

## Resumen

`strangelab/Qwen3-VL-2B-Instruct-Compact-Vision-GGUF` es un paquete GGUF de cuantizacion reducida del modelo multimodal Qwen3-VL-2B-Instruct de Alibaba Qwen, orientado a reconocimiento de escritura manuscrita y OCR en equipos con poca memoria. Mantiene el modelo de lenguaje en Q4_K_M (el oficial de Qwen) y sustituye el proyector de vision por una cuantizacion Q5_K_M mas pequena, reduciendo la descarga a 1.417 MB (1,41 GB) frente a los 1.552 MB del par oficial Q4_K_M + Q8_0. La variante esta pensada para ejecutarse en llama.cpp sobre portatiles Apple Silicon (probado en un Apple M4 con 24 GB) y en plugins tipo Obsidian o dispositivos reMarkable.

El modelo base tiene 1.720.574.976 parametros (~1,7B) y arquitectura Qwen3-VL, un transformer multimodal con torre de vision y proyector hacia el modelo de lenguaje. El paquete incluye el `mmproj` (proyector multimodal) necesario para procesar imagenes junto con texto, y se distribuye bajo licencia Apache 2.0. Su relevancia practica esta en ofrecer una alternativa de bajo consumo para transcribir notas manuscritas en local sin depender de la nube, con un coste de calidad medido y documentado frente al par oficial y frente a otras cuantizaciones de la comunidad.

La ficha se apoya en los datos publicados por el autor en la model card: evaluacion sobre 41 paginas manuscritas en ingles del conjunto GNHK, con metricas de error de caracteres (CER), palabras omitidas, paginas descartadas y tiempo mediano por pagina en llama.cpp b13368.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal con torre de vision y proyector `mmproj`) |
| Parametros totales | 1.720.574.976 (~1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF: LM en Q4_K_M, proyector en Q5_K_M (paquete compacto); el autor compara tambien con Q8_0, Q3 + Q8, Q4 + F16 y PenHour |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |
| Tamano del repo | 1,4 GB |
| Tamano del paquete compacto | 1.416.712.032 bytes (~1,42 GB) |
| Modelo base | Qwen/Qwen3-VL-2B-Instruct |
| Libreria | gguf |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-2B-Instruct es un transformer multimodal de Qwen (Alibaba) con un codificador de vision y un proyector que mapea las representaciones visuales al espacio del modelo de lenguaje. El paquete de `strangelab` no reentrena el modelo: es una cuantizacion GGUF con un proyector de vision reducido (Q5_K_M) junto al LM oficial Q4_K_M, pensada para minimizar el peso en disco y en memoria a costa de una pequena perdida de calidad en OCR. No se proporcionan datos sobre el corpus de entrenamiento del modelo base, el numero de tokens ni si hubo RLHF/DPO; esa informacion no esta disponible en la fuente consultada.

La innovacion del paquete es de empaquetado y evaluacion: el autor mide el compromiso entre tamano y calidad sobre 41 paginas manuscritas en ingles, comparando el par compacto con el par oficial Q4_K_M + Q8_0, con la cuantizacion Q3 + Q8 de John1604, con Q4 + F16 y con los ajustes propios de PenHour. Tambien documenta una estrategia de reintento de paginas truncadas que reduce las palabras omitidas. Se ejecuta con llama.cpp (build b13368 en las pruebas) y soporta el formato `mmproj` para entrada de imagenes.

## Capacidades

- Generacion de texto e image-text-to-text: responde a prompts que combinan una imagen y texto.
- OCR y reconocimiento de escritura manuscrita en ingles (caso principal evaluado por el autor).
- Transcripcion de notas manuscritas por pagina, con manejo de paginas largas y truncadas (reintento documentado).
- Conversacion multimodal multi-turno (tag `conversational`).
- Integracion en flujos de notas: tags `obsidian` y `remarkable` indican uso previsto con plugins de toma de notas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado (`language: en`).
- Modo thinking, vision adicional, audio: no disponible en la informacion proporcionada (el modelo base es vision-language; no se detallan otras modalidades).

## Casos de uso

- Digitalizacion de notas manuscritas en Obsidian: el paquete esta etiquetado para este flujo y se ejecuta en local con llama.cpp; el autor reporta un CER del 8,85 % en el par compacto sobre 41 paginas GNHK, adecuado para convertir cuadernos en texto editable sin subir imagenes a la nube.
- OCR en dispositivos reMarkable: el tag `remarkable` y el tamano de 1,42 GB permiten ejecutar la transcripcion en un portatil cercano o en el propio flujo de sincronizacion, con un tiempo mediano de 8,2 s por pagina en un Apple M4.
- Pipeline de archivado de documentos escaneados: el modelo procesa imagen + texto y devuelve transcripciones; conviene combinar con reintento de paginas truncadas, que en las pruebas redujo las palabras omitidas de 146 a 106 en el par compacto.
- Asistente de accesibilidad para lectura de notas: al ser multimodal y conversacional, puede responder preguntas sobre el contenido de una fotografia de apuntes, con la limitacion de que solo se declara ingles.
- Prototipado de aplicaciones vision-language en equipos consumer: con 1,42 GB de pesos cabe en portatiles con 8-16 GB de RAM unificada, lo que facilita pruebas de concepto sin GPU dedicada.
- Evaluacion comparativa de cuantizaciones: el paquete incluye metricas detalladas (CER, palabras omitidas, paginas descartadas, tiempo por pagina) que sirven como referencia para decidir entre el par compacto y el oficial Q4 + Q8.
- Procesamiento por lotes de cuadernos en ingles: el throughput medido (mediana de 8,2 s por pagina en M4) permite estimar tiempos de ejecucion para lotes de decenas o cientos de paginas antes de desplegar.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre GNHK English test (41 paginas manuscritas, llama.cpp b13368, Apple M4, 24 GB). No verificados (`verified: false`). No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Configuracion | Bytes del par | CER (%) | Palabras omitidas (de 1551) | Paginas descartadas (de 41) | Mediana s/pagina |
|---|---|---|---|---|---|
| Compact Q4 + Q5 | 1.416.712.032 | 8,8507 | 146 | 1 | 8,204 |
| Official Q4 + Q8 | 1.552.463.168 | 8,6776 | 142 | 1 | 8,630 |
| John1604 Q3 + Q8 | 1.384.592.704 | 13,9049 | 216 | 2 | 6,489 |
| PenHour in plugin | 828.584.608 | 20,2746 | 287 | 3 | 5,255 |
| Official Q4 + F16 | 1.926.804.800 | 8,7007 | 143 | 1 | 7,312 |
| PenHour own settings | 828.584.608 | 8,8507 | 180 | 0 | 4,590 |

Reintento solo de paginas truncadas:

| Configuracion | Palabras omitidas tras reintento | Ediciones de palabra | Ediciones de caracter |
|---|---|---|---|
| Compact Q4 + Q5 | 106 | 127 | 570 |
| Official Q4 + Q8 | 102 | 122 | 555 |
| John1604 Q3 + Q8 | 107 | 152 | 684 |

Concordancia entre el par compacto y el oficial Q8: 19 transcripciones identicas de 40 paginas devueltas por ambos. El autor indica que el par compacto necesito 15 ediciones de caracter adicionales frente al oficial y que ambos descartaron la misma pagina.

## Requisitos de hardware

- VRAM/RAM estimada: ~1,42 GB para los pesos del par compacto (1.416.712.032 bytes); el par oficial ocupa ~1,55 GB. Con overhead de llama.cpp y buffers de vision, se recomienda al menos 4 GB de memoria disponible.
- GPU recomendadas: no se especifican en la fuente; el autor valida en Apple M4 con 24 GB de memoria unificada. Por tamano, cualquier GPU con 4 GB o mas de VRAM es suficiente.
- Cabe en GPU consumer: si, incluidas GPUs de gama baja y portatiles con memoria unificada; no se enumeran modelos concretos.
- Opciones de despliegue: llama.cpp (build b13368 en las pruebas), con soporte `mmproj` para vision; no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: mediana de 8,204 s por pagina en el par compacto y 8,630 s en el oficial sobre Apple M4 (41 paginas GNHK); PenHour con sus ajustes logra 4,590 s por pagina.
- Almacenamiento: ~1,4 GB para el repo completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER GNHK (%) | Bytes del par | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Compact Q4 + Q5 (este) | ~1,7B | no disponible | 8,8507 | 1.416.712.032 | apache-2.0 | Hugging Face |
| Official Q4 + Q8 | ~1,7B | no disponible | 8,6776 | 1.552.463.168 | apache-2.0 | Hugging Face |
| John1604 Q3 + Q8 | ~1,7B | no disponible | 13,9049 | 1.384.592.704 | no disponible | Hugging Face |
| PenHour in plugin | ~1,7B | no disponible | 20,2746 | 828.584.608 | no disponible | Hugging Face |
| Official Q4 + F16 | ~1,7B | no disponible | 8,7007 | 1.926.804.800 | apache-2.0 | Hugging Face |

Todas las variantes comparadas derivan del mismo modelo base Qwen3-VL-2B-Instruct; la comparativa es de cuantizacion y empaquetado, no de arquitectura. No se dispone de datos de modelos de otros autores fuera de las variantes citadas por el autor.

## Limitaciones y advertencias

- Solo se declara ingles (`language: en`); el rendimiento en otros idiomas no esta documentado.
- El paquete compacto pierde calidad frente al oficial: 15 ediciones de caracter adicionales en 41 paginas y 4 palabras omitidas mas en el primer intento; el autor recomienda el par oficial si hay espacio.
- Riesgo de alucinacion y errores de transcripcion: CER del 8,85 % en manuscrito ingles; no se han evaluado otros dominios (documentos impresos, tablas, formulas).
- Se descarto 1 pagina de 41 en las pruebas del par compacto y del oficial; el manejo de paginas truncadas requiere reintentos explicitos.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`); las pruebas se hicieron en una unica configuracion (llama.cpp b13368, Apple M4).
- No se documentan sesgos, comportamiento en produccion, soporte de tool calling ni contexto maximo; hay que validarlos antes de un despliegue real.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-VL-2B-Instruct.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un paquete reciente (creado en diciembre de 2026) sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/Qwen3-VL-2B-Instruct-Compact-Vision-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Cuantizacion alternativa citada (John1604): https://huggingface.co/John1604/Qwen3-VL-2B-Instruct-gguf
- Dataset de evaluacion GNHK page-level: https://huggingface.co/datasets/radhakrishnadeshpande/gnhk-pagelevel
- llama.cpp: https://github.com/ggml-org/llama.cpp
