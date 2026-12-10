# Xylolabs/gemma-4-26B-A4B-GGUF

## Resumen

Xylolabs/gemma-4-26B-A4B-GGUF es una cuantizacion en formato GGUF del modelo base google/gemma-4-26B-A4B, publicado por el usuario Xylolabs. No se trata de un modelo entrenado desde cero, sino de una conversion de pesos a Q4_K_M (con matriz de importancia o imatrix) pensada para ejecucion en llama.cpp sobre CUDA, Metal o CPU. El modelo base es un Gemma 4 de Google con 25.233.142.046 parametros totales y una designacion "A4B" que sugiere una arquitectura de mezcla de expertos con aproximadamente 4.000 millones de parametros activos por token, aunque este dato no se confirma de forma explicita en la informacion disponible.

La relevancia de esta publicacion es practica: reduce el peso del modelo a 16,78 GB en el fichero principal, lo que permite ejecutarlo en una unica GPU de consumo como una RTX 4090 o RTX 3090 de 24 GB, o incluso en equipos con memoria unificada como un Mac Studio. Ademas incluye ficheros de proyeccion multimodal (mmproj) en BF16 y Q8_0, lo que indica que el modelo base conserva capacidades de vision. La model card reporta metricas de fidelidad frente a BF16 (KL y top-1 sobre WikiText-2), lo que aporta trazabilidad sobre la perdida de calidad introducida por la cuantizacion.

La licencia declarada es Apache 2.0, heredada del release original de Google, y el modelo se distribuye con fecha de creacion en noviembre de 2026 y actualizacion en diciembre de 2026. El repositorio acumula 2080 descargas y 2 likes en el momento de la consulta. Los idiomas declarados en las etiquetas son ingles y coreano, aunque la model card no detalla la composicion linguistica del entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Gemma 4 (designacion A4B, presumiblemente MoE con ~4B activos; no confirmado en la informacion disponible) |
| Parametros totales | 25.233.142.046 |
| Parametros activos | no disponible (la designacion A4B sugiere ~4B activos, sin confirmacion explicita) |
| Longitud de contexto | hasta 256K segun la tabla de hardware de la model card; 64K en GPUs de 24 GB |
| Tipos de cuantizacion | Q4_K_M (con imatrix); proyeccion multimodal en BF16 y Q8_0 |
| Idiomas soportados | en, ko (segun etiquetas de Hugging Face) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b8730 o superior) |

## Arquitectura y entrenamiento

Esta publicacion no entrena el modelo, sino que cuantiza el checkpoint google/gemma-4-26B-A4B. La arquitectura subyacente corresponde a la familia Gemma 4 de Google, descrita en el informe tecnico arXiv:2607.02770 (Gemma 4 Technical Report, 2026). La nomenclatura "26B-A4B" indica 26.000 millones de parametros totales con aproximadamente 4.000 millones activos, un patron tipico de mezcla de expertos (MoE) en el que solo una fraccion de los parametros se activa por token. La informacion proporcionada no detalla el numero de expertos, la estrategia de enrutamiento ni la composicion exacta del dataset de entrenamiento.

El proceso de cuantizacion aplicado por Xylolabs emplea Q4_K_M con una matriz de importancia (imatrix), un fichero auxiliar de 55,66 MB que guia la asignacion de bits hacia los pesos mas sensibles. La model card documenta una revision del 3 de diciembre de 2026 que sustituyo el fichero Q4_K_M original: la divergencia KL sobre WikiText-2 bajo de 0,050081 a 0,007356, la KL en datos de chat de 0,032554 a 0,003755 y la KL en conjunto held-out de 0,057491 a 0,009609. Esta mejora sustancial indica un reajuste del proceso de cuantizacion, presumiblemente mediante la imatrix anadida en la misma fecha. No se mencionan innovaciones de decodificacion especulativa ni atencion lineal especificas de esta conversion.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Gemma 4.
- Capacidades multimodales: el repositorio incluye ficheros mmproj (BF16 de 1,195 GB y Q8_0 de 0,806 GB), lo que habilita entrada de imagenes mediante llama-mtmd-cli.
- Ejecucion en llama.cpp sobre CUDA, Metal y CPU, con soporte de cuantizacion de bajo nivel.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Idiomas declarados: ingles y coreano.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes multi-paso, modo de razonamiento explicito (etiquetas think) ni audio.

## Casos de uso

- Inferencia local en estacion de trabajo con GPU de consumo: con 16,78 GB en Q4_K_M, el modelo cabe en una RTX 4090 o RTX 3090 de 24 GB y permite generar texto con hasta 64K de contexto, lo que lo hace adecuado para prototipado y desarrollo sin depender de la nube.
- Procesamiento de documentos largos: la tabla de hardware indica soporte de 256K de contexto en GPUs de 48 GB o mas (H100, RTX 6000 Ada, Mac Studio con memoria unificada), lo que permite resumir o extraer informacion de contratos, informes o expedientes extensos en una sola pasada.
- Analisis de imagenes en local: mediante el fichero mmproj y llama-mtmd-cli, el modelo puede recibir imagenes junto con texto, util para clasificacion de capturas, descripcion de diagramas o extraccion de datos de documentos escaneados sin enviar datos a terceros.
- Despliegue en hardware Apple Silicon: la model card lista Mac Studio M5 Max y M5 Ultra con memoria unificada de 128 a 512 GB, escenario en el que el modelo corre integramente en Metal con contexto completo de 256K, adecuado para equipos de investigacion sin GPU dedicada.
- Evaluacion de cuantizaciones y benchmarking interno: las metricas KL y top-1 publicadas sobre WikiText-2, chat y held-out permiten a un equipo comparar la fidelidad de esta conversion frente a otras alternativas Q4 antes de adoptarla en produccion.
- Generacion de texto en coreano e ingles: al estar etiquetado para ambos idiomas, sirve para tareas de redaccion, traduccion asistida o atencion al cliente en esos mercados, siempre que se valide la calidad real por idioma.
- Servicio de inferencia en un unico H100 o H200: con 80 a 141 GB de VRAM y contexto de 256K, el modelo puede atender cargas concurrentes moderadas en un solo nodo, simplificando la infraestructura frente a despliegues multi-GPU.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K), sino metricas de fidelidad de la cuantizacion frente al modelo en BF16 sobre WikiText-2:

| Metrica | Q4_K_M (Xylolabs) |
|---|---|
| Tamano | 16,783 GB |
| WikiText-2 KL | 0,007356 |
| WikiText-2 top-1 | 96,735 % |
| Chat KL | 0,003755 |
| Chat top-1 | 97,761 % |
| Held-out KL | 0,009609 |
| Held-out top-1 | 96,480 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16,78 GB para el fichero Q4_K_M; anadir 0,806 a 1,195 GB si se usa la proyeccion multimodal.
- GPU recomendadas segun la model card: RTX 4090 o RTX 3090 (24 GB, contexto 64K); RTX 5090 (32 GB, 256K); RTX 6000 Ada o 2 x 24 GB (48 GB, 256K); H100 (80 GB, 256K); RTX PRO 6000 Blackwell (96 GB, 256K); H200 (141 GB, 256K); B200 (192 GB, 256K); B300 (288 GB, 256K).
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y RTX 5090 con el fichero Q4_K_M.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y M5 Ultra (256 o 512 GB), todos con contexto de 256K.
- Opciones de despliegue: llama.cpp b8730 o superior (llama-completion, llama-mtmd-cli para multimodal). No se documentan en la informacion disponible integraciones con vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-GGUF (esta ficha) | 25,23B totales | hasta 256K | GGUF Q4_K_M | Apache 2.0 | Cuantizacion con imatrix; KL 0,007356 en WikiText-2 |
| google/gemma-4-26B-A4B | 25,23B totales | no disponible | safetensors (BF16) | Apache 2.0 | Modelo base original; referencia de calidad completa |
| Otras cuantizaciones GGUF del mismo modelo base | 25,23B totales | hasta 256K | GGUF | Apache 2.0 | No disponibles en la informacion proporcionada |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento funcional con alternativas de la misma categoria. La comparacion se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion: aunque la KL reportada es baja (0,007356 en WikiText-2), el modelo no es identico al BF16 y puede degradarse en tareas sensibles a precision numerica, como matematicas o generacion de codigo.
- Idiomas limitados: las etiquetas solo declaran ingles y coreano; el rendimiento en castellano no esta documentado y debe validarse empiricamente antes de usarlo en produccion.
- Sesgos: no se documentan en la informacion disponible evaluaciones de sesgo del modelo base ni de esta cuantizacion.
- Riesgo de alucinacion: inherente a los modelos generativos; no se aportan tasas de alucinacion medidas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card advierte que el modelo primario no incluye fichero legal raiz y que el LICENSE del repositorio contiene el texto estandar de Apache Software Foundation; conviene revisar el NOTICE para conocer el alcance de la referencia.
- Dependencia de version: requiere llama.cpp b8730 o superior; versiones anteriores pueden no cargar correctamente los pesos.
- Contexto variable segun hardware: los 256K solo estan garantizados en GPUs de 48 GB o mas y en equipos con memoria unificada grande; en 24 GB el contexto se limita a 64K.
- Sin datos de tool calling ni agentes: no se confirma soporte de function calling, lo que limita su uso en pipelines de agentes sin validacion previa.
- Popularidad baja: 2 likes y 2080 descargas en el momento de la consulta; no es una conversion ampliamente validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Informe tecnico Gemma 4: https://arxiv.org/abs/2607.02770
- Release de llama.cpp b8730: https://github.com/ggml-org/llama.cpp/releases/tag/b8730
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia en el repositorio: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-GGUF/blob/main/LICENSE
