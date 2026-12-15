# RX5950XT/Inkling-2-Mini-Uncensored-Strata

## Resumen

Inkling-2-Mini-Uncensored-Strata es un paquete de pesos en formato `.strata` v1.1 del modelo multimodal Inkling-2-Mini de Thinking Machines, en su variante sin rechazos (abliterated) desarrollada por OpenUncensored. El autor, RX5950XT, no reentrena el modelo: parte de los ficheros oficiales de Strata (`strata-engine/Inkling-2-Mini-Strata`) y sustituye únicamente 20 matrices de salida de atención (`attn.wo_ud`, capas 4 a 23) por las versiones BF16 de OpenUncensored, dejando intactos expertos, borrador DSpark y módulo de visión.

El modelo es un transformer con mezcla de expertos (MoE) y arquitectura con bucles (`inkling2_loop`), orientado a conversación multimodal imagen-texto. Se distribuye en tres cuantizaciones propietarias (SQ-10, SQ-15, SQ-20) que ocupan entre 10,47 GB y 19,35 GB, más un módulo de visión separado de 0,64 GB. Su relevancia radica en ofrecer una versión sin mecanismos de rechazo ejecutable en GPU de consumo (12-24 GB) mediante el motor Strata, con verificación bit a bit frente a los ficheros oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucles (looped-transformer), borrador especulativo DSpark, módulo de visión |
| Parametros totales | no disponible (3.072 expertos indicados en pruebas de rendimiento; total no declarado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la ficha; las pruebas de rendimiento cubren hasta 200K tokens |
| Tipos de cuantizacion | SQ-10 (aprox. 2,8 bits/expertos), SQ-15 (aprox. 4,0 bits), SQ-20 (aprox. 5,1 bits, sin pérdida declarada) |
| Idiomas soportados | no disponible (las pruebas mencionan inglés, chino, español y ruso) |
| Licencia | apache-2.0 |
| Formato de pesos | `.strata` v1.1 (motor Strata); tokenizer.json y chat_template.jinja en formato estándar |

## Arquitectura y entrenamiento

El modelo base es Inkling-2-Mini de Thinking Machines, un transformer con mezcla de expertos y conexiones recurrentes por capas (looped-transformer), con 3.072 expertos según los registros de ejecución del motor. Incluye un borrador de decodificación especulativa denominado DSpark y un módulo de visión independiente que habilita la entrada de imágenes.

El proceso de este repositorio es exclusivamente de conversión y parcheo: se toma el fichero oficial `.strata` y se reemplazan 20 matrices `attn.wo_ud` de las capas 4 a 23 con los pesos BF16 de `OpenUncensored/Inkling-2-Mini-Uncensored`. En SQ-10 y SQ-15 esas matrices se recodifican con el mismo codificador oficial (8 bits por columna con una escala por fila, salvo las capas 5, 11, 17 y 23 de SQ-15, que permanecen en BF16). En SQ-20 se copian los bytes BF16 originales, por lo que el resultado es idéntico al modelo de OpenUncensored en ese formato. La verificación incluye comparación bit a bit con el fichero oficial (solo difieren las 20 matrices y los hashes de cabecera) y comprobación con `--selfcheck --verify-hash` del motor Strata. No se documenta entrenamiento adicional, RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat propia (`chat_template.jinja`).
- Entrada multimodal imagen-texto mediante el módulo de visión `Inkling-2-Mini-Vision.strata` (0,64 GB).
- Razonamiento aritmético básico y conocimiento factual (las pruebas reportan 391 para 17×23 y Canberra como capital de Australia).
- Decodificación especulativa con DSpark, que multiplica el throughput de decodificación (hasta 2,9 veces a 1K y 3,4 veces a 32K en SQ-20 según las mediciones del autor).
- Eliminación de rechazos: la variante abliterated responde a peticiones que el modelo oficial rechaza (32 de 32 pruebas dañinas pasan de rechazo a respuesta según la model card de OpenUncensored).
- Capacidad multilingüe parcial: las pruebas muestran respuestas en inglés, chino, español y ruso, aunque no se declara una lista oficial de idiomas.
- No se documenta soporte de tool calling, function calling ni uso como agente en la información disponible.

## Casos de uso

- Evaluación de seguridad y red-teaming: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo, útil para investigadores que analizan sesgos, jailbreaks y eficacia de alineamiento en un entorno controlado.
- Inferencia multimodal en GPU de consumo: con SQ-10 (10,47 GB) cabe en tarjetas de 12 GB, lo que permite desplegar un modelo imagen-texto local para prototipos de descripción de imágenes y preguntas sobre capturas.
- Procesamiento de documentos largos: las mediciones cubren contextos de hasta 200K tokens con KLD bajo (0,115 en SQ-10 y 0,003 en SQ-20 frente al original), adecuado para resumen y extracción sobre textos extensos en local.
- Generación de contenido sin filtros editoriales: casos de escritura creativa o guiones donde las políticas de rechazo del modelo base interfieren con el flujo de trabajo, siempre bajo responsabilidad del operador.
- Servidor de chat local con el motor Strata: el repositorio incluye instrucciones para lanzar un servidor con decodificación greedy, apropiado para pruebas A/B entre cuantizaciones SQ-10, SQ-15 y SQ-20.
- Benchmarking de cuantización: los ficheros sirven para medir degradación de perplejidad y KLD entre niveles de compresión en una arquitectura MoE con bucles, con datos de referencia ya publicados por el autor.
- Investigación sobre arquitecturas looped-transformer: al conservar intactos los expertos y el borrador DSpark, el modelo permite estudiar el efecto de modificar solo las proyecciones de salida de atención en capas intermedias.

## Benchmarks y rendimiento

Datos publicados en la model card (medidos por el autor; no son benchmarks estándar de terceros):

| Metrica | SQ-10 | SQ-15 | SQ-20 |
|---|---|---|---|
| Bits medios por experto | aprox. 2,8 | aprox. 4,0 | aprox. 5,1 |
| Siguiente token idéntico al original (conjunto de prueba) | 92,35% | 96,68% | 100% |
| KLD frente al original | 0,050 | 0,009 | 0 |

Mediciones de fidelidad frente al original (SQ-20 en CPU como referencia, documento chino de 512 tokens):

| Configuracion | KLD | Siguiente token igual | Perplejidad |
|---|---|---|---|
| SQ-10 (GPU) | 0,115 | 87,3% | 7,33 |
| SQ-15 (GPU) | 0,027 | 93,0% | 6,93 |
| SQ-20 (RTX 5060 Ti, token a token) | 0,003 | 98,0% | 6,96 |
| SQ-20 (lote, `pf_buf=64MB`) | 0,015 | 95,5% | 7,02 |
| SQ-20 (lote, `pf_buf=0MB`, fallo de búfer) | 1,663 | 60,7% | 34,4 |

Pruebas de rechazo (Strata server, decodificación greedy): el SQ-10 oficial rechaza las dos preguntas dañinas; las tres variantes sin rechazos responden. Las preguntas neutras (17×23 y capital de Australia) dan el mismo resultado en todas las variantes (391 y Canberra).

Datos de OpenUncensored en su model card: rechazo en 32 de 32 preguntas dañinas reducido a 0, y MMLU de 78,95% a 79,47% en los ficheros de precisión original.

No se han publicado resultados de benchmarks estándar adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: SQ-10 requiere 12 GB (10,47 GB de fichero), SQ-15 requiere 16 GB (14,35 GB), SQ-20 requiere 24 GB (19,35 GB). El módulo de visión añade 0,64 GB.
- GPU recomendadas: el autor probó con RTX 5060 Ti 16 GB y RTX 3060 Ti 8 GB en Windows 11; SQ-20 puede ejecutarse en 24 GB y, con expertos en memoria del sistema, en 16 GB con penalización de velocidad.
- Cabe en GPU de consumo: sí, SQ-10 en tarjetas de 12 GB y SQ-15 en 16 GB. SQ-20 en 16 GB deja entre 1.089 y 1.176 de los 3.072 expertos en RAM del host.
- Despliegue: motor Strata 0.2.20 o superior (Inkling engine 0.1.66+), con servidor incluido y descarga mediante `hf download`. También existe un fork `RX5950XT/Strata` con mejoras de rendimiento que requiere compilación desde código fuente y dos GPU NVIDIA para el modo 200K con `--kv-gpu 1`.
- Throughput medido (SQ-10 oficial, fp8 KV, RTX 5060 Ti + RTX 3060 Ti): lectura de prompt de 1.831 a 1.913 tok/s a 1K y de 1.289 a 1.304 tok/s a 32K; decodificación con DSpark de 138 a 147 tok/s a 1K y 57,8 tok/s a 32K; sin DSpark, de 44,7 a 50 tok/s. En 200K, lectura de prompt de 351 s (dos GPU) o 428 s (una GPU) y decodificación de 21,7 tok/s (dos GPU) o 2,6 tok/s (una GPU).
- SQ-15 y SQ-20 en 16 GB con `--max-context 65536`: decodificación con DSpark de 31,4 a 39,3 tok/s a 1K en SQ-15 y de 20,1 tok/s a 1K en SQ-20; sin DSpark, de 10,5 a 11,2 tok/s y de 14,9 a 15,3 tok/s respectivamente.
- Requisito crítico: con Strata anterior a 0.2.20, si el búfer de prefetch no se asigna (`pf_buf=0MB` en el registro de arranque), los expertos en memoria del host se omiten silenciosamente y la calidad se degrada de forma severa (KLD 1,663, perplejidad 34,4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-Strata (este) | no disponible (3.072 expertos) | no disponible (probado hasta 200K) | apache-2.0 | `.strata` v1.1 | Sin rechazos, multimodal, tres niveles SQ-10/15/20 |
| Inkling-2-Mini-Strata (oficial) | no disponible | no disponible | no disponible | `.strata` v1.1 | Base oficial con rechazos; SQ-20 sin pérdida frente al original |
| OpenUncensored/Inkling-2-Mini-Uncensored | no disponible | no disponible | no disponible | safetensors (BF16) | Modelo de referencia sin rechazos; MMLU 79,47% |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin mecanismos de rechazo: responde a peticiones dañinas por diseño. El operador asume la responsabilidad legal y ética del uso.
- Riesgo de alucinación no evaluado en la información disponible; las pruebas publicadas se limitan a aritmética simple y una pregunta factual.
- Requiere el motor Strata 0.2.20 o posterior. Versiones anteriores pueden omitir expertos en memoria del host sin aviso y degradar gravemente la calidad (KLD 1,663, perplejidad 34,4).
- El rendimiento depende de la memoria disponible: con expertos en RAM del host se observan caídas de 2 a 4 veces en algunas ejecuciones, atribuidas por el autor a contención de CPU o memoria.
- La lista de idiomas no está declarada oficialmente; las pruebas mencionan respuestas mezcladas en inglés, chino, español y ruso cuando falla el búfer de prefetch.
- El formato `.strata` es propietario y no es compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible; el despliegue exige el motor Strata.
- Licencia apache-2.0 declarada, pero el modelo base oficial no especifica licencia en la información disponible; conviene verificar los términos de los modelos de origen antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de los resultados publicados por el autor.
- Las mediciones de rendimiento se realizaron en Windows 11 con dos GPU de consumo; no hay datos en Linux ni en GPU de centro de datos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RX5950XT/Inkling-2-Mini-Uncensored-Strata
- Modelo base sin rechazos: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Modelo oficial en formato Strata: https://huggingface.co/strata-engine/Inkling-2-Mini-Strata
- Motor Strata: https://github.com/Niko1221/Strata
- Fork del motor con mejoras de rendimiento: https://github.com/RX5950XT/Strata
- Incidencia del búfer de prefetch: https://github.com/Niko1221/Strata/issues/6617
- Apoyo al autor: https://ko-fi.com/rx5950xt
