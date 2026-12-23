# sarissio/Qwen4-35B-A3B-RAD

## Resumen

Qwen4-35B-A3B-RAD es una cuantizacion en formato `.rad` del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario sarissio el 22 de diciembre de 2026. Se trata de un modelo de mezcla de expertos (MoE) multimodal de tipo image-text-to-text, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, disenado para leer imagenes, razonar, invocar herramientas y generar codigo. El artefacto concreto es un unico archivo de 41,74 GB (38,87 GiB) en cuantizacion de 4 bits para los expertos y 8 bits para las capas densas.

Su relevancia practica radica en que permite ejecutar un modelo multimodal de 35B con ventana de contexto de 262.144 tokens en una GPU de 32 GB, algo imposible con los pesos en precision completa. El autor reporta velocidades de lectura de hasta 10.000 tokens por segundo y de escritura de 140 tokens por segundo en una Radeon AI PRO R9700, medidas con el motor Radiance y una unica peticion concurrente. El modelo se distribuye bajo licencia Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, transformer con torre de vision |
| Parametros totales | 35B (segun el identificador del modelo) |
| Parametros activos | A3B, aproximadamente 3B activos por token |
| Longitud de contexto | 262.144 tokens (262k) |
| Tipos de cuantizacion | 4 bits en expertos y 8 bits en capas densas (formato `.rad`); el origen GGUF era `UD-Q4_K_M` con proyector `mmproj-BF16` |
| Idiomas soportados | No disponible (la model card no enumera idiomas; se verifica una pregunta en arabe entre las comprobaciones) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rad` (Radiance), archivo unico `qwen4-35b-a3b-q4.rad` de 41,74 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura de mezcla de expertos con 35B de parametros totales y unos 3B activos por token, complementada con un codificador de vision para entrada image-text-to-text. La model card no detalla el numero de expertos, el numero de capas, la dimension oculta ni la composicion del dataset de entrenamiento, y tampoco indica si hubo fases de RLHF o DPO. Tampoco se documenta el numero de tokens de entrenamiento.

El artefacto publicado no es un entrenamiento nuevo, sino una reconversion. El autor partio de `unsloth/Qwen4-35B-A3B-GGUF` (variante `UD-Q4_K_M` mas `mmproj-BF16`, revision `85a51187`), decodifico los pesos y los reescribio como expertos de 4 bits y capas densas de 8 bits mediante Radiance 2.12.0, sin recalibracion nueva. Los pesos del proyector de vision proceden de `mmproj-BF16` y se incluyen en el archivo. Como innovaciones tecnicas del despliegue destacan el uso de cache KV en `i8`, decodificacion especulativa con 2 tokens especulativos y una tabla de n-gramas que puede ubicarse en memoria del sistema (`ngram-placement: ram`).

## Capacidades

- Generacion de texto y razonamiento en modo think, con etiquetas think antes de responder.
- Comprension de imagenes: entrada image-text-to-text con el proyector de vision incluido en los pesos.
- Generacion de codigo, incluida la escritura de funciones Python a partir de una descripcion.
- Tool calling y function calling, con soporte explicito de uso de herramientas.
- Razonamiento multi-paso orientado a agentes, segun la etiqueta `tool-use` y el resumen del autor.
- Capacidades multilingues: se documenta una comprobacion correcta con una pregunta en arabe, aunque no se publica la lista completa de idiomas.
- Ventana de contexto de 262.144 tokens por peticion, validada en las mediciones hasta 231.977 tokens de entrada.
- Generacion de imagenes: la model card menciona una prueba con una imagen generada de dos formas, aunque no detalla el mecanismo.

## Casos de uso

- Agentes de codigo locales: el modelo encaja en un servidor de inferencia local como Sarissio, pensado para agentes de programacion, porque combina tool calling, contexto de 262k y generacion de codigo con un unico archivo que cabe en una GPU de 32 GB.
- Analisis de repositorios completos: con 262.144 tokens de contexto se pueden cargar varios archivos de codigo en una sola peticion; las mediciones del autor muestran 9.000 tokens por segundo de lectura incluso con 231.977 tokens de entrada.
- Revision de documentacion tecnica con imagenes: al ser image-text-to-text, permite pasar capturas de diagramas de arquitectura, esquemas de bases de datos o pantallazos de errores junto con texto para obtener explicaciones o parches.
- Asistencia en tareas de razonamiento con verificacion: el modo think y el soporte de tool calling permiten encadenar un calculo, una consulta a una herramienta y una respuesta final, util en calculadoras financieras o validadores de expresiones.
- Atencion al cliente multilingue de nicho: la ventana larga permite arrastrar historial de conversacion extenso y el modelo responde en idiomas distintos del ingles, aunque la cobertura real de idiomas no esta documentada.
- Prototipado de pipelines multimodales en investigacion: al estar en un formato abierto y con licencia Apache-2.0, sirve para experimentar con entrada de imagen y texto en entornos sin acceso a APIs externas.
- Despliegue en estaciones de trabajo con GPU AMD: las mediciones del autor se hicieron en una Radeon AI PRO R9700 de 32 GB con el motor Radiance, lo que lo hace candidato para entornos Linux con hardware AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo reporta mediciones de velocidad de inferencia en una Radeon AI PRO R9700 de 32 GB con el motor Radiance, una peticion a la vez, sobre codigo de entrada tipo Python y hasta 400 tokens de salida:

| Tokens de prompt | Velocidad de lectura | Velocidad de escritura |
|---:|---:|---:|
| 2.616 | 10.000 tok/s | 140 tok/s |
| 20.659 | 9.700 tok/s | 130 tok/s |
| 82.529 | 9.500 tok/s | 130 tok/s |
| 231.977 | 9.000 tok/s | 129 tok/s |

Configuracion empleada: `max-num-seqs: 12`, `kv-cache-dtype: i8`, `num-speculative-tokens: 2`, `ngram-placement: ram`. Memoria grafica en uso: 31,3 de 31,9 GiB. Como comprobaciones cualitativas se citan un dato factual, una suma, una funcion Python pequena (leida, no ejecutada), una llamada a herramienta, una pregunta en arabe y una imagen generada de dos formas, todas correctas.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 41,74 GB, por lo que no cabe en una GPU de 32 GB junto con la cache KV; el autor indica explicitamente que el archivo es mayor que una tarjeta de 32 GB y que la tabla de n-gramas debe residir en memoria del sistema. En la practica, con `ngram-placement: ram` y cache KV en `i8`, el motor reservo 31,3 de 31,9 GiB en una Radeon AI PRO R9700.
- GPU recomendadas: GPU de 48 GB o mas (A6000, L40S, A100 80 GB, H100) para cargar el archivo completo en VRAM; en 32 GB funciona con la configuracion descrita por el autor y memoria del sistema adicional.
- GPU de consumo: no cabe en tarjetas de 24 GB como la RTX 4090 sin descargar parte de los pesos a RAM, lo que degradaria el rendimiento; no hay mediciones publicadas en ese escenario.
- Opciones de despliegue: motor Radiance (formato nativo `.rad`) y el servidor Sarissio para agentes de codigo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI con este formato; el origen GGUF de Unsloth seria la via para esos motores.
- Latencia y throughput: segun las mediciones del autor, 129-140 tokens por segundo de escritura y 9.000-10.000 tokens por segundo de lectura con una unica peticion. No hay datos de concurrencia: el autor senala que no ha probado doce peticiones simultaneas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RAD (este) | 35B totales, ~3B activos | 262.144 | `.rad` 4/8 bits | Apache-2.0 | Hugging Face, 41,74 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | 262.144 | pesos originales | Apache-2.0 | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales, ~3B activos | 262.144 | GGUF `UD-Q4_K_M` | Apache-2.0 | Hugging Face |

La comparativa se limita al modelo base y a la fuente GGUF, porque no se dispone de datos de rendimiento de ninguno de los tres en benchmarks estandar. Frente al GGUF de origen, este artefacto anade una segunda cuantizacion (4 bits en expertos, 8 bits en densas) y un formato propio del motor Radiance, con el proyector de vision ya integrado. Frente al modelo base, la ventaja es el tamano desplegable en una GPU de 32 GB y la desventaja es la perdida adicional por doble cuantizacion, no medida.

## Limitaciones y advertencias

- Doble cuantizacion: los pesos ya estaban en 4 bits en el GGUF y se recomprimen otra vez; el autor advierte de perdida de calidad frente al GGUF de origen, sin haberla medido ni comparado con el modelo original.
- Sin evaluacion de calidad: no hay benchmarks ni comparativas cuantitativas con el modelo base o el GGUF, por lo que el impacto real de la reconversion es desconocido.
- Concurrencia no verificada: las mediciones son con una peticion a la vez; doce peticiones simultaneas no se han probado, pese a que la configuracion declara `max-num-seqs: 12`.
- Requisito de memoria del sistema: ademas de la GPU, el despliegue necesita RAM para la tabla de n-gramas si se usa `ngram-placement: ram`.
- Idiomas no documentados: la model card no publica la lista de idiomas soportados; solo se cita una comprobacion con una pregunta en arabe.
- Riesgo de alucinacion: no se documenta ningun mecanismo de mitigacion ni evaluacion de factualidad; las comprobaciones del autor son anecdoticas.
- Sesgos: no se describe ningun analisis de sesgos del modelo base ni de la cuantizacion.
- Licencia: Apache-2.0 permite uso comercial, pero el autor aclara que esta build no esta hecha ni respaldada por Qwen ni por Unsloth; conviene revisar la model card original para usos previstos y limitaciones.
- Ecosistema restringido: el formato `.rad` solo es utilizable con el motor Radiance y Sarissio; para otros motores hay que recurrir al GGUF de Unsloth.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sarissio/Qwen4-35B-A3B-RAD
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de origen (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Revision concreta del GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/85a51187d937d87d799be9a10fa30732ee31432c
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Servidor Sarissio: https://sarissio.com
