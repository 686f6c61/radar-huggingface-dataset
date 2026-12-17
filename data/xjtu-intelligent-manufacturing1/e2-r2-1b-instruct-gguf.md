# XJTU-Intelligent-Manufacturing1/E2-R2-1B-Instruct-GGUF

## Resumen

E2-R2-1B-Instruct-GGUF es la version cuantizada en 8 bits (Q8_0) del modelo E2 R2 Instruct de 1B, publicado por XJTU-Intelligent-Manufacturing1. Se trata de una variante incremental construida sobre Qwen3.5-0.8B mediante edicion directa de pesos, sin entrenamiento adicional en la fase de edicion ni en la de cuantizacion. El fichero GGUF es autonomo (941,25 MB), incluye pesos de texto, tokenizador y plantilla de chat, y esta pensado para ejecutarse en CPU o en GPUs con muy poca memoria (2 GB o menos).

La propuesta del modelo es el procesamiento de texto en chino e ingles para tareas acotadas: extraccion de texto corto, localizacion de registros en chino y salidas restringidas (JSON estricto). No incorpora modulos de vision ni de prediccion multi-token, lo que reduce el tamano y el consumo de memoria a cambio de renunciar a capacidades multimodales. La licencia es Apache 2.0.

Su relevancia practica radica en el perfil de despliegue: con 873.946.912 parametros de texto y cuantizacion Q8_0, cabe en entornos sin GPU dedicada y en tarjetas de gama muy baja, con un pico de memoria residente de 1.137 MiB medido en servidor con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-0.8B, modelo incremental por edicion directa de pesos) |
| Parametros totales | 873.946.912 (solo texto; excluye vision y prediccion multi-token) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como limite oficial; las pruebas publicadas usan 1.024 tokens |
| Tipos de cuantizacion | Q8_0 (8 bits); el modelo base existe en BF16 |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico de 941,25 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B y se amplia mediante edicion directa de pesos ejecutada por "GPT-6.3 Astra", reutilizando adaptadores entrenados en una fase previa. Ni la edicion R2 ni la cuantizacion a Q8_0 conllevaron entrenamiento adicional. La variante GGUF omite los modulos de vision y de prediccion multi-token del modelo original, de modo que solo contiene el tronco de texto con 873.946.912 parametros.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La cuantizacion Q8_0 reduce el fichero un 46,5 % respecto al GGUF BF16 de texto (1.760,03 MB frente a 941,25 MB) y el pico de memoria residente del proceso alrededor de un 41 % (1.918 MiB frente a 1.137 MiB) en el mismo servidor con CPU Intel Xeon Silver 4314, llama.cpp b12977, 5 hilos y sin descarga a GPU.

## Capacidades

- Generacion de texto en chino e ingles con plantilla de chat conversacional.
- Localizacion de registros en chino: 53/64 aciertos en el conjunto de pruebas publicado, frente a 51/64 del BF16.
- Salidas restringidas y JSON estricto: 3/5 en el conjunto de pruebas publicado.
- Instrucciones generales sencillas: 3/5 en el conjunto de pruebas publicado.
- Aritmetica cotidiana: 1/5 en el conjunto de pruebas publicado.
- Prediccion de salida de codigo Python: 1/5 en el conjunto de pruebas publicado.
- Modo de razonamiento desactivable mediante el parametro `--reasoning off` de llama.cpp (etiquetas think presentes en el formato de chat).
- Metadatos de identidad embebidos en la plantilla de chat para preguntas de identidad registradas.
- No incluye vision, audio ni prediccion multi-token.

## Casos de uso

- Extraccion de campos de texto corto: el modelo procesa fragmentos breves y devuelve valores concretos con un consumo de memoria de 1.137 MiB en CPU, adecuado para servicios de extraccion por lotes en servidores sin GPU.
- Localizacion de registros en chino: con 53/64 aciertos en el conjunto de pruebas publicado, sirve para tareas de recuperacion de entradas concretas dentro de documentos o tablas en chino, siempre con validacion posterior.
- Generacion de JSON estricto en pipelines: su comportamiento en salidas restringidas (3/5) permite usarlo como generador de payloads estructurados en flujos internos donde el esquema se valida aguas abajo.
- Despliegue en entornos sin GPU: con `-ngl 0` y llama.cpp funciona integramente en CPU, lo que habilita su uso en equipos de oficina, contenedores sin acelerador o dispositivos embebidos.
- Inferencia en GPU de gama muy baja: con `-ngl 12` en Vulkan sobre una GT 1030 de 4 GB (menos de 2 GB disponibles al arranque) los buffers de dispositivo suman unos 530 MiB, por lo que encaja en tarjetas de 2 GB o menos.
- Clasificacion y etiquetado de textos breves: para tareas de asignacion de categoria o etiqueta sobre enunciados cortos en chino o ingles, con generacion limitada a 96 tokens nuevos y temperatura 0.
- Pruebas de concepto de agentes conversacionales: la plantilla de chat incluida y el soporte de llama.cpp permiten montar dialogos multi-turno basicos con contexto de 1.024 tokens en equipos de desarrollo.

## Benchmarks y rendimiento

Resultados publicados por el autor en el mismo servidor (CPU Intel Xeon Silver 4314, llama.cpp b12977, 5 hilos, `-ngl 0`, contexto de 1.024 tokens, modo de razonamiento desactivado, generacion codiciosa, maximo 96 tokens nuevos por respuesta):

| Prueba | BF16 texto GGUF | Q8_0 texto GGUF |
|---|---:|---:|
| Tamano de fichero (MB decimales) | 1.760,03 | 941,25 |
| Pico de memoria residente (MiB) | 1.918 | 1.137 |
| Localizacion de registros en chino | 51/64 | 53/64 |
| Instrucciones generales | 4/5 | 3/5 |
| JSON estricto | 3/5 | 3/5 |
| Aritmetica cotidiana | 1/5 | 1/5 |
| Prediccion de salida Python | 1/5 | 1/5 |
| Total 20 preguntas de respuesta corta | 9/20 | 8/20 |
| Respuestas truncadas | 0 | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las pruebas de GPU (Vulkan, GT 1030 de 4 GB) solo verifican que el modelo arranca y ejecuta, no su calidad.

## Requisitos de hardware

- Memoria en CPU: pico residente medido de 1.137 MiB con llama.cpp y 5 hilos; el fichero GGUF ocupa 941,25 MB.
- GPU de gama muy baja: con `-ngl 12` en Vulkan, los buffers de dispositivo (modelo, cache KV, estado recurrente y buffer de computo) suman unos 530 MiB; con `-ngl 99` (29/29 capas descargadas) suman unos 931 MiB.
- Cabe en GPU consumer de 2 GB como punto de partida segun el autor, aunque la verificacion fisica se hizo en una GT 1030 de 4 GB con menos de 2 GB disponibles al arranque; una tarjeta fisica de 2 GB no esta verificada.
- Opciones de despliegue: llama.cpp (probado con b12977 y b13368), con soporte de CPU pura (`-ngl 0`) y descarga parcial o total a GPU via Vulkan.
- Comando de referencia en CPU: `llama-cli -m E2-R2-1B-Instruct-Q8_0.gguf -ngl 0 -t 5 -c 1024 -b 128 -ub 64 --reasoning off --temp 0`.
- Latencia y throughput: no disponibles; las pruebas publicadas no reportan tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| E2-R2-1B-Instruct-GGUF (Q8_0) | 873.946.912 (texto) | 1.024 tokens en pruebas | Apache 2.0 | GGUF | Base Qwen3.5-0.8B, solo texto, zh/en |
| E2-R2-1B-Instruct-BF16 | no disponible (incluye vision y multi-token) | no disponible | Apache 2.0 | BF16 | Version sin cuantizar del mismo modelo |
| Qwen3.5-0.8B | 0,8B (aproximado) | no disponible | no disponible en la informacion | no disponible | Modelo base sobre el que se construye E2 R2 |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Rendimiento bajo en matematicas (1/5) y en prediccion de codigo Python (1/5): no es adecuado para tareas de calculo o generacion de codigo sin verificacion.
- Riesgo de alucinacion en contenidos tecnicos: el propio autor recomienda verificar matematicas, codigo y JSON.
- Identidad: si se omite la plantilla de chat, el modelo puede identificarse como Qwen; la identidad E2 R2 solo se inyecta a traves de la plantilla embebida.
- Contexto efectivo limitado: las evaluaciones se hicieron con 1.024 tokens y no se documenta una longitud maxima oficial.
- Solo chino e ingles; no hay soporte declarado de otros idiomas.
- Sin capacidades multimodales: la variante GGUF omite vision y prediccion multi-token.
- Sin entrenamiento adicional tras la edicion de pesos ni tras la cuantizacion, lo que limita la correccion de comportamientos no deseados.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones adicionales, pero conviene revisar NOTICE y LICENSE del repositorio.
- El autor advierte de que el rendimiento varia segun el backend y el tipo de pregunta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-Instruct-GGUF
- Pesos Q8_0: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-Instruct-GGUF/resolve/main/E2-R2-1B-Instruct-Q8_0.gguf
- Modelo base BF16: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-Instruct-BF16
- Guia de uso bilingue: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-Instruct-GGUF/blob/main/USER_GUIDE_ZH_EN.md
- Registro de evaluacion: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-Instruct-GGUF/blob/main/evaluation/comparison.json
- Detalles de cuantizacion: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-Instruct-GGUF/blob/main/quantization.json
- Registro de modificaciones: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-Instruct-GGUF/blob/main/MODIFICATIONS.md
- Licencia: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-Instruct-GGUF/blob/main/LICENSE
- Aviso de origen: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-Instruct-GGUF/blob/main/NOTICE
- Sumas de verificacion: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-Instruct-GGUF/blob/main/SHA256SUMS.txt
- llama.cpp (release b13368): https://github.com/ggml-org/llama.cpp/releases/tag/b13368
