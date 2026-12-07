# Xylolabs/Ministral-3-14B-Instruct-2512-GGUF

## Resumen

Ministral-3-14B-Instruct-2512 es un modelo de lenguaje de 13.506.073.600 parametros (aproximadamente 13,5 mil millones) desarrollado por Mistral AI, publicado en su version BF16 bajo licencia Apache 2.0. Esta ficha describe concretamente la cuantizacion GGUF realizada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base es de tipo instruct, orientado a conversacion y generacion de texto, y forma parte de la familia Ministral, que Mistral posiciona como modelos compactos de alto rendimiento para despliegue en hardware modesto.

La relevancia de esta publicacion reside en que ofrece una unica cuantizacion IQ4_XS generada con matriz de importancia (imatrix) que reduce el peso a 7,411 GB, lo que permite ejecutar un modelo de casi 14 mil millones de parametros en GPU de consumo como la RTX 4090 o la RTX 3090 con 24 GB de VRAM, manteniendo una ventana de contexto de hasta 64K tokens en ese hardware y de hasta 256K en aceleradores de mayor memoria. La model card reporta una divergencia KL frente a BF16 de 0,011683 en WikiText-2 y un 94,529% de acuerdo top-1, lo que indica una degradacion muy contenida para el nivel de compresion.

El modelo es text-only: la torre de vision del modelo base no se incluye en los ficheros GGUF. Los idiomas declarados oficialmente son ingles y coreano. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales mas alla de las obligaciones de atribucion propias de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Ministral 3 de Mistral AI); detalles finos de atencion no disponibles en la informacion proporcionada |
| Parametros totales | 13.506.073.600 (13,5 mil millones) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | Hasta 256K tokens segun la tabla de hardware; 64K en GPU de 24 GB; 128K en 48 GB |
| Tipos de cuantizacion | IQ4_XS con importance matrix (imat); unico nivel publicado en el repo |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), un fichero por cuantizacion; incluye tokenizer y chat template originales; no incluye torre de vision |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Ministral 3 de Mistral AI, en su variante Instruct con fecha de corte 2512 (diciembre de 2025). La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO; estos datos deben consultarse en la model card del modelo base BF16. Tampoco se especifican innovaciones de atencion (atencion lineal, decodificacion especulativa u otras) en la documentacion disponible de esta cuantizacion.

Lo que si documenta esta publicacion es el proceso de cuantizacion: Xylolabs convirtio los pesos BF16 a GGUF y genero un unico nivel IQ4_XS utilizando una matriz de importancia (imatrix) de 14,84 MB publicada junto al modelo. La cuantizacion IQ4_XS es un esquema de 4 bits con escalas por bloque que, combinado con la imatrix, preserva mejor las activaciones relevantes que una cuantizacion uniforme. El resultado son ficheros de 7,411 GB que incluyen el modelo de lenguaje completo, el tokenizer y la plantilla de chat, pero no la torre de vision del modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat incluida en el fichero GGUF.
- Razonamiento e instrucciones en formato instruct (el modelo base es de tipo Instruct).
- Generacion de codigo y matematicas: capacidad esperable en un modelo instruct de esta familia, aunque no se aportan benchmarks especificos en la informacion disponible.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada para esta cuantizacion; debe verificarse en la model card del modelo base.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Multilingue limitado a ingles y coreano segun los metadatos del repo; no se declaran otros idiomas.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision: no incluida; la torre de vision del modelo base se omite deliberadamente en estos GGUF.
- Audio: no disponible.

## Casos de uso

- Asistente conversacional local en estacion de trabajo: con el fichero IQ4_XS de 7,4 GB se puede ejecutar en una RTX 4090 o RTX 3090 (24 GB) con 64K de contexto usando llama.cpp, lo que permite mantener conversaciones largas con historial extenso sin salir del equipo del usuario.
- Generacion de codigo en entornos con GPU de consumo: el modelo cabe en una unica GPU de 24 GB y puede servirse con `llama-server` para integrarse en editores o pipelines locales de CI/CD, siempre que se validen las capacidades de tool calling en el modelo base antes de depender de ellas.
- Procesamiento de documentos largos: con 128K de contexto en configuraciones de 48 GB (por ejemplo, RTX 6000 Ada o dos GPU de 24 GB) o 256K en H100/H200/B200, el modelo puede resumir o extraer informacion de contratos, informes o expedientes extensos en una sola pasada.
- Atencion al cliente automatizada en ingles o coreano: el modelo declara soporte para ambos idiomas y su ventana de contexto permite gestionar conversaciones multi-turno con historial de soporte adjunto, desplegable en servidores con una sola H100.
- Analisis de repositorios y base de codigo: con contexto de 256K en H100 o superior, es viable cargar fragmentos amplios de codigo fuente para tareas de revision, explicacion o generacion de tests, aunque la ausencia de benchmarks de HumanEval en la informacion disponible obliga a validar la calidad en el dominio concreto.
- Despliegue en hardware Apple Silicon: la tabla del autor indica que un Mac Studio M5 Max o M5 Ultra con memoria unificada puede ejecutar el modelo con 256K de contexto, lo que facilita prototipado y desarrollo en equipos de sobremesa sin GPU dedicada.
- Experimentacion e investigacion: al ser Apache 2.0 y estar disponible en GGUF, sirve como base para estudios de cuantizacion, evaluacion de degradacion por compresion o comparativas de inferencia en CPU, CUDA y Metal.

## Benchmarks y rendimiento

La model card del autor solo publica metricas de fidelidad de la cuantizacion frente al modelo BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K u otros).

| Metrica (frente a BF16) | IQ4_XS-imat |
|---|---|
| Tamano del fichero | 7,411 GB |
| WikiText-2 KL | 0,011683 |
| WikiText-2 top-1 | 94,529% |
| Held-out KL | 0,011220 |
| Held-out top-1 | 94,784% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 7,4 GB solo para los pesos en IQ4_XS; el consumo total depende de la longitud de contexto y del cache KV. La tabla del autor asocia 24 GB a 64K de contexto, 48 GB a 128K y 80 GB o mas a 256K.
- GPU recomendadas segun el autor: RTX 4090 / RTX 3090 (24 GB, 64K de contexto), RTX 5090 (32 GB, 64K), RTX 6000 Ada o 2 x 24 GB (48 GB, 128K), H100 (80 GB, 256K), RTX PRO 6000 Blackwell (96 GB, 256K), H200 (141 GB, 256K), B200 (192 GB, 256K), B300 (288 GB, 256K).
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y RTX 5090, con 64K de contexto segun la tabla del autor.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y Mac Studio M5 Ultra (256 GB y 512 GB) aparecen soportados con 256K de contexto.
- Opciones de despliegue: llama.cpp (compilacion con `-DGGML_CUDA=ON` para NVIDIA; soporte Metal y CPU), usando `llama-cli` o `llama-server` con el flag `--jinja`. Se requiere el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior. No se mencionan otras opciones como vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La informacion proporcionada no incluye datos de rendimiento de tareas del modelo base ni de alternativas, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad. Las cifras de contexto de los modelos comparables no estan confirmadas en la informacion disponible y se marcan como tales.

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Ministral-3-14B-Instruct-2512 (esta cuantizacion, Xylolabs) | 13,5 mil millones | Hasta 256K segun hardware; 64K en 24 GB | Apache 2.0 | GGUF IQ4_XS-imat, 7,4 GB |
| Ministral-3-14B-Instruct-2512-BF16 (Mistral AI) | 13,5 mil millones | No disponible en la informacion proporcionada | Apache 2.0 | Safetensors BF16 |
| Mistral Small (familia de Mistral AI) | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible |
| Llama 3.1 8B Instruct (Meta) | 8 mil millones | No disponible en la informacion proporcionada | Licencia comunitaria de Meta | Safetensors, GGUF de terceros |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer una comparacion de rendimiento entre estos modelos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al ser un modelo entrenado principalmente con datos web, es esperable que herede sesgos de dichos datos, pero no se aportan analisis especificos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo instruct, puede producir contenido plausible pero incorrecto, especialmente en dominios especializados.
- Limitaciones de contexto: aunque la tabla del autor indica hasta 256K tokens, el contexto efectivo depende de la VRAM disponible; con 24 GB el limite practico es 64K. Ademas, la calidad en contextos muy largos no esta validada con benchmarks en esta publicacion.
- Limitaciones de idioma: solo se declaran ingles y coreano; el rendimiento en castellano no esta garantizado ni documentado.
- Sin vision: la torre de vision del modelo base no se incluye, por lo que estos GGUF no pueden procesar imagenes.
- Tool calling y modo agente: no confirmados para esta cuantizacion; conviene validarlos contra el modelo base antes de usarlos en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones de atribucion y aviso de licencia; no se imponen restricciones adicionales conocidas.
- Caveat de produccion: solo se publica un nivel de cuantizacion (IQ4_XS-imat); si se necesita mayor fidelidad o menor tamano, no hay alternativas en este repo. La fidelidad medida (KL 0,0117, top-1 94,5%) es buena pero no identica a BF16, lo que puede importar en tareas sensibles.
- Requiere una version concreta de llama.cpp (commit `cd959bae...` o posterior); versiones anteriores pueden no cargar el fichero correctamente.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-GGUF
- Modelo base BF16: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Licencia en el repo: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-GGUF/blob/main/LICENSE
- Benchmarks completos de cuantizaciones: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-GGUF/blob/main/BENCHMARKS.md
- Matriz de importancia: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-GGUF/blob/main/Ministral-3-14B-Instruct-2512.imatrix
- Repositorio de llama.cpp (commit recomendado): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de Xylolabs (herramientas de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
