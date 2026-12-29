# webmp3/Sakura-Sage-A1.5-27B-GGUF

## Resumen

Sakura-Sage-A1.5-27B-GGUF es una cuantizacion comunitaria en formato GGUF del modelo InternScience/Sage-A1.5-27B, realizada por el usuario webmp3 y alojada en Hugging Face. El modelo base es un transformer de 27.8 mil millones de parametros con arquitectura identificada como `qwen35`, orientado a tareas conversacionales, razonamiento, programacion y uso con herramientas (tool calling). El repositorio ofrece seis niveles de cuantizacion entre 10.9 GB y 29.0 GB, pensados para facilitar el despliegue en GPU de consumo y servidores de gama media.

No se trata de un lanzamiento oficial del autor upstream: la model card indica explicitamente que es una cuantizacion independiente de la comunidad y que la licencia y atribucion son las del modelo original (Apache 2.0). El repositorio incluye tambien el proyector de vision `Sage-A1.5-27B-mmproj.gguf` (0.9 GB) copiado sin modificaciones del repositorio GGUF F16 original, lo que permite entrada de imagenes mediante `llama-mtmd-cli`, aunque la model card advierte que la entrada de imagenes no ha sido probada en esta release.

Su relevancia actual radica en la combinacion de un modelo de ~27B con capacidad de agente (benchmarks como GAIA, BrowseComp, SWE-bench Pro o Agents' Last Exam) y un empaquetado ligero para inferencia local con llama.cpp, LM Studio u Ollama. Los benchmarks publicados corresponden al modelo original de InternScience y no se han medido sobre los archivos cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, identificada como `qwen35` (detalle de capas y atencion no disponible) |
| Parametros totales | 27.320.697.856 (~27.8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K y Q8_0 (GGUF); proyector de vision en F16 |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado desde GGUF F16; el modelo original se distribuye en safetensors) |

Tamano de cada archivo y ahorro respecto al original F16 (54.7 GB):

| Cuantizacion | Tamano | Reduccion |
|---|---:|---:|
| Q2_K | 10.9 GB | 80 % |
| Q3_K_M | 13.5 GB | 75 % |
| Q4_K_M | 16.8 GB | 69 % |
| Q5_K_M | 19.5 GB | 64 % |
| Q6_K | 22.4 GB | 59 % |
| Q8_0 | 29.0 GB | 47 % |

Otros datos del repositorio: tamano total 113.1 GB, 5.144 descargas, 1 like, creado el 2026-12-22 y actualizado el 2026-12-28. El pipeline no esta indicado ("no disponible"); los tags incluyen "conversational" y "endpoints_compatible".

## Arquitectura y entrenamiento

La arquitectura es un transformer identificado en la model card como `qwen35`, con 27.8 B de parametros en el modelo original. No se proporciona informacion sobre el numero de capas, dimension de atencion, mecanismo de atencion lineal o decodificacion especulativa, ni sobre la composicion del dataset de entrenamiento, el numero de tokens o el uso de RLHF/DPO. Tampoco se detalla el proceso de cuantizacion mas alla de indicar que se parte de `InternScience/Sage-A1.5-27B-F16-GGUF` (archivo `Sage-A1.5-27B-F16.gguf`) y que la estructura GGUF es valida y se ha probado una inferencia real con cada archivo en llama.cpp.

El autor de la cuantizacion indica que no reclama ningun benchmark de codigo, perplejidad o puntuacion de calidad sobre los archivos cuantizados; los numeros de rendimiento incluidos en la ficha son los publicados por InternScience para el modelo original. La copia del proyector de vision del repositorio original sugiere capacidad multimodal en el modelo base, pero la model card advierte de que la entrada de imagenes no se ha probado en esta release.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento y resolucion de tareas complejas (evidenciado por benchmarks como GAIA, MLE-Lite y FrontierScience).
- Programacion e ingenieria de software (SWE-bench Pro, SWE-bench Multilingual, SciCode, DeepSWE).
- Uso de herramientas y razonamiento multi-paso orientado a agentes (HLE w/ tools, Agents' Last Exam, BrowseComp).
- Capacidad multimodal de entrada de imagenes mediante el proyector `Sage-A1.5-27B-mmproj.gguf`, con la salvedad de que no ha sido probada en esta cuantizacion.
- Compatible con servidor OpenAI (`llama-server /v1`) y con clientes compatibles con la API de OpenAI.
- No se documentan modos de pensamiento extendido, audio ni otras capacidades especiales.

## Casos de uso

- Agentes de automatizacion web: el modelo base destaca en BrowseComp (85.6) y GAIA (93.2), por lo que puede emplearse como motor de razonamiento en agentes que navegan y sintetizan informacion de multiples fuentes, combinado con tool calling mediante `llama-server`.
- Asistente de programacion local: con SWE-bench Pro de 62.9 y SWE-bench Multilingual de 78.6 en el modelo original, es adecuado para revision de codigo, generacion de parches y tareas de mantenimiento integradas en el flujo de desarrollo; la cuantizacion Q4_K_M cabe en 24 GB.
- Analisis cientifico y matematico asistido: las puntuaciones en FrontierScience-Olympiad (80.0), FrontScience-Research (43.4) y MatTools (59.1) lo hacen util para asistencia en problemas cientificos y formulacion de hipotesis, en entornos con datos sensibles que no pueden salir a la nube.
- Agentes de linea de comandos para tareas de administracion: Agents' Last Exam (ALE-CLI) de 26.2 sugiere capacidad para operar terminales y herramientas de sistema mediante function calling, con validacion humana.
- Atendimiento al cliente en ingles y chino: soporte bilingue en y zh con formato conversacional, desplegable en servidor Ollama o llama.cpp detras de una API compatible con OpenAI.
- Investigacion academica con modelos abiertos: licencia Apache 2.0 y pesos GGUF permiten experimentar con tecnicas de cuantizacion, evaluacion de degradacion por cuantizacion y comparativas con el modelo original F16.
- Prototipado de aplicaciones con entrada de imagen: el proyector de vision incluido permite experimentar con preguntas sobre imagenes con `llama-mtmd-cli`, aunque la model card no ha validado esta capacidad en los archivos cuantizados.

## Benchmarks y rendimiento

Los datos corresponden al modelo original InternScience/Sage-A1.5-27B, publicados por su autor; no se han medido sobre las cuantizaciones de este repositorio. Las columnas Qwen3.8-27B, Kimi-K3, GLM-5.3 y GPT-5.6-sol son modelos de referencia, varios de ellos mucho mas grandes.

| Benchmark | Sage-A1.5-27B | Sage-A1.5 | Qwen3.8-27B | Kimi-K3 | GLM-5.3 | GPT-5.6-sol |
|---|---:|---:|---:|---:|---:|---:|
| GAIA | 93.2 | 95.2 | 87.4 | 92.2 | 92.2 | 88.3 |
| BrowseComp | 85.6 | 81.7 | 80.3 | 91.2 | 76.2 | 90.4 |
| XBench-DS-2510 | 90.0 | 92.0 | 80.0 | 85.0 | 84.0 | 90.0 |
| MLE-Lite | 77.3 | 65.2 | 65.9 | 72.7 | 72.7 | 77.3 |
| SciCode | 44.8 | 44.3 | 41.2 | 58.7 | 59.0 | 56.1 |
| SWE-bench Pro | 62.9 | 61.2 | 61.7 | 63.3 | 64.6 | 64.6 |
| SWE-bench Multilingual | 78.6 | 72.7 | 73.8 | 80.8 | 81.3 | 74.1 |
| DeepSWE | 61.1 | 14.2 | 42.2 | 67.5 | 66.9 | 72.7 |
| IFBench | 73.5 | 81.6 | 79.5 | 72.1 | 53.4 | 72.7 |
| AA-LCR | 83.2 | 81.0 | 82.0 | 88.7 | 79.7 | 84.0 |
| FrontierScience-Olympiad | 80.0 | 81.0 | 59.0 | 69.0 | 67.0 | 73.0 |
| FrontierScience-Research | 43.4 | 48.3 | 10.0 | 21.7 | 16.7 | 26.7 |
| HiPhO | 41.8 | 45.3 | 37.1 | 42.4 | 39.7 | 46.2 |
| HLE w/ tools | 60.5 | 55.1 | 34.3 | 56.0 | 62.5 | 64.5 |
| CMT | 76.0 | 80.0 | 12.0 | 34.0 | 40.0 | 50.0 |
| Agents' Last Exam (ALE-CLI) | 26.2 | 19.1 | 16.0 | 27.6 | 28.5 | 28.6 |
| ChemCOTBench | 68.5 | 66.5 | 77.2 | 82.5 | 78.3 | 77.9 |
| MatTools | 59.1 | 42.6 | 34.9 | 24.3 | 53.2 | 45.6 |

No hay benchmark medido sobre los archivos GGUF de este repositorio. La model card indica que, salvo los valores medidos que se listan, no se reclama ningun resultado de calidad.

## Requisitos de hardware

VRAM y GPU segun los datos de la model card (calculados con todas las capas en GPU, `-ngl 99`, y un minimo de 2 GiB reservados para contexto y buffers; contextos largos requieren mas):

| Archivo | Pesos en GPU | GPU minima | Margen para contexto |
|---|---:|---|---:|
| Q2_K | 9.7 GiB | 12 GB (RTX 3060 12 GB, RTX 4070) | 2.3 GiB |
| Q3_K_M | 12.1 GiB | 16 GB (RTX 4060 Ti 16 GB, RX 7800 XT) | 3.9 GiB |
| Q4_K_M | 15.0 GiB | 24 GB (RTX 3090 / 4090, RX 7900 XTX) | 9.0 GiB |
| Q5_K_M | 17.4 GiB | 24 GB (RTX 3090 / 4090, RX 7900 XTX) | 6.6 GiB |
| Q6_K | 19.9 GiB | 24 GB (RTX 3090 / 4090, RX 7900 XTX) | 4.1 GiB |
| Q8_0 | 25.8 GiB | 32 GB (RTX 5090) | 6.2 GiB |

- Entrada de imagen: necesita 0.9 GiB adicionales por el proyector de vision.
- En GPU con menos VRAM de la indicada, se puede reducir `-ngl` para dejar capas en RAM del sistema, con una penalizacion importante de rendimiento.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`, `llama-server` con API compatible OpenAI en `/v1`), LM Studio y Ollama (`ollama run hf.co/webmp3/Sakura-Sage-A1.5-27B-GGUF:Q2_K`). Es necesario un build de llama.cpp que soporte la arquitectura `qwen35`; ni LM Studio ni Ollama han sido probados por el autor de la cuantizacion.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

Comparamos el modelo base Sage-A1.5-27B con referencias de la tabla de benchmarks del autor original. Los datos de parametros, contexto y licencia de los modelos de referencia no estan disponibles en la informacion proporcionada.

| Modelo | Parametros | Contexto | GAIA | SWE-bench Pro | HLE w/ tools | Licencia | Disponibilidad GGUF |
|---|---|---|---|---|---|---|---|
| Sage-A1.5-27B | 27.8 B | no disponible | 93.2 | 62.9 | 60.5 | Apache 2.0 | Si (cuantizacion Q2_K a Q8_0) |
| Qwen3.8-27B | no disponible | no disponible | 87.4 | 61.7 | 34.3 | no disponible | no disponible |
| Kimi-K3 | no disponible | no disponible | 92.2 | 63.3 | 56.0 | no disponible | no disponible |
| GLM-5.3 | no disponible | no disponible | 92.2 | 64.6 | 62.5 | no disponible | no disponible |

Sage-A1.5-27B presenta ventaja clara frente a Qwen3.8-27B en GAIA (93.2 frente a 87.4), HLE con herramientas (60.5 frente a 34.3) y MatTools (59.1 frente a 34.9), mientras que queda ligeramente por debajo de Kimi-K3 y GLM-5.3 en SWE-bench Pro (62.9 frente a 63.3 y 64.6). El autor original advierte de que las tres ultimas columnas corresponden a modelos mucho mas grandes.

## Limitaciones y advertencias

- Cuantizacion no oficial: la model card declara que es un trabajo independiente y no un lanzamiento del autor upstream; la calidad puede degradarse respecto al modelo F16, especialmente en Q2_K y Q3_K_M.
- No hay benchmark, perplejidad ni puntuacion de calidad medidos sobre los archivos GGUF.
- Entrada de imagen sin probar: el proyector de vision se copia del repositorio original, pero la model card indica que la entrada de imagenes no ha sido testada en esta release.
- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta documentado.
- Compatibilidad de software: requiere una version de llama.cpp que soporte la arquitectura `qwen35`; el soporte en LM Studio y Ollama no ha sido probado por el autor.
- Riesgo de alucinacion: no documentado en la informacion disponible; debe tenerse en cuenta en cualquier uso de produccion, especialmente en agentes con acceso a herramientas.
- Sesgos: no se publica informacion sobre sesgos del modelo base ni datos de alineacion.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero conviene revisar los terminos del modelo y del repositorio original.
- Contexto: la longitud de contexto del modelo no se indica; el `llama-server` de ejemplo usa `-c 8192`, valor que es una eleccion del ejemplo y no una especificacion del modelo.
- Consumo de recursos: el repo ocupa 113.1 GB en total; descargar solo el archivo de cuantizacion deseado.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/webmp3/Sakura-Sage-A1.5-27B-GGUF
- Modelo original: https://huggingface.co/InternScience/Sage-A1.5-27B
- Repositorio GGUF F16 original (origen de la cuantizacion y del proyector de vision): https://huggingface.co/InternScience/Sage-A1.5-27B-F16-GGUF
- Benchmarks y metodo del modelo original: https://huggingface.co/InternScience/Sage-A1.5-27B#performance
