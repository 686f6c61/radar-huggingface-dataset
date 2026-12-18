# Patriot-OSS/Patriot-Qwen4-35B-A3B-GGUF

## Resumen

Patriot-Qwen4-35B-A3B-GGUF es una cuantizacion GGUF optimizada del modelo Qwen/Qwen4-35B-A3B, publicada por Patriot-OSS. El modelo base es un hibrido MoE con arquitectura Qwen4 que combina 35.000 millones de parametros de mezcla de expertos (3.000 millones activos por token) con una tabla de busqueda n-gram por capa denominada Engram de 20.500 millones de elementos, lo que da un total de 56.376.690.560 elementos en el repositorio. La aportacion principal de esta ficha es reducir la huella de pesos densos residentes en GPU para que el modelo pueda ejecutarse en tarjetas de 6-8 GB de VRAM sin desbordamiento a memoria del sistema.

La cuantizacion parte de los pesos GSQ-RCO IQ3_XXS de ISTA-DASLab y mantiene los 120 tensores de expertos enrutados de forma bit-exacta, mientras comprime selectivamente la ruta densa residente en GPU (proyecciones de atencion, gates del router MoE, expertos compartidos, hyper-connections y LM head) con tipos Q6_K, Q8_0, Q4_K y Q5_K. Ademas incluye un modelo borrador DFlash2 opcional para decodificacion especulativa en formato Q4_K/Q6_K.

El modelo esta orientado a generacion de codigo y flujos agenticos, con licencia Apache-2.0 y compatibilidad con llama.cpp sin modificaciones. La relevancia actual reside en que permite ejecutar un modelo MoE de 35B activos sobre hardware de consumo, algo que la mayoria de builds GGUF de este tamano no consiguen sin recurrir a memoria del sistema o a GPUs de 24 GB o superiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida MoE + Engram (Gated DeltaNet y atencion dispersa completa) |
| Parametros totales | 56.376.690.560 elementos (35B MoE + 20,5B tabla Engram) |
| Parametros activos | 3B por token |
| Longitud de contexto | 64K-128K (segun configuracion y VRAM) |
| Tipos de cuantizacion | IQ3_XXS (expertos enrutados), IQ4_NL (tabla Engram), Q6_K, Q8_0, Q4_K, Q5_K (ruta densa y borrador) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dividido en dos ficheros principales y un borrador DFlash2) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida con 40 capas: 30 capas Gated DeltaNet y 10 capas de atencion completa dispersa. La capa MoE contiene 256 expertos con 8 activos por token, y se complementa con expertos compartidos y mecanismos de hyper-connections. Ademas, incorpora una tabla de busqueda n-gram por capa (Engram) de 20.500 millones de elementos, almacenada en RAM del sistema y no en VRAM, que actua como memoria asociativa por token.

La cuantizacion de Patriot-OSS se apoya en los pesos GSQ-RCO IQ3_XXS de ISTA-DASLab, que usan cuantizacion no uniforme. Los 120 tensores de expertos enrutados se conservan bit-exactos, mientras que la ruta densa residente en GPU se recompone para reducir 275,32 MiB de VRAM estatica y el ancho de banda de lectura por token. El borrador DFlash2 opcional emplea una mezcla Q4_K/Q6_K que reduce 185 MiB de VRAM frente a Q8_0; al ser la decodificacion especulativa verificada contra el modelo objetivo, la salida es 100 % sin perdida.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional con pipeline text-generation.
- Razonamiento y resolucion de problemas en modo conversacional.
- Generacion de codigo, segun indican las etiquetas coding y agentic del repositorio.
- Soporte de flujos agenticos y razonamiento multi-paso, aunque el detalle de tool calling o function calling no esta documentado en la informacion disponible.
- Capacidades multilingues: no disponibles en los metadatos del repositorio.
- Decodificacion especulativa mediante el borrador DFlash2 opcional, con verificacion por el modelo objetivo.
- Ventana de contexto extendida de 64K-128K, condicionada a la VRAM disponible.
- Ejecucion en llama.cpp sin modificaciones (version b13435 o superior) con carga automatica de la tabla Engram.

## Casos de uso

- Asistente de programacion local en equipos de desarrollo con GPU de 8 GB: el modelo puede generar y completar codigo con contexto de 64K en una RTX 4060 8 GB, manteniendo los expertos calientes en cache de VRAM y la tabla Engram en RAM del sistema.
- Agente de automatizacion de tareas sobre repositorios: con soporte agentico y contexto largo, puede encadenar pasos de lectura de ficheros, edicion y verificacion en pipelines locales sin depender de la nube.
- Chat conversacional multi-turno con memoria extensa: la ventana de 64K-128K permite mantener historiales largos y documentacion de referencia en el prompt, util en atencion tecnica o soporte interno.
- Analisis de codigo y revision en CI/CD: puede integrarse en scripts de llama.cpp o servidores compatibles para revisar diffs y sugerir correcciones en un entorno local con 32 GB de RAM.
- Prototipado de aplicaciones agenticas en portatiles o equipos gaming: la combinacion de MoE con 3B activos y el borrador DFlash2 reduce la latencia en hardware de consumo, facilitando pruebas de agentes sin GPUs de datacenter.
- Generacion de documentacion tecnica y explicaciones de codigo: el contexto largo y la naturaleza conversacional permiten resumir ficheros extensos y producir guias o comentarios a partir de fuentes primarias.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse integramente en local con licencia Apache-2.0, es adecuado para tareas donde los datos no pueden salir de la organizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona mediciones en una RTX 4060 8 GB (por ejemplo, 58,2 tok/s a 64K y 57+ tok/s de forma general), pero no se incluye la tabla completa de resultados en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: 1.550 MiB de huella GPU para el modelo principal (ruta densa) mas 224,5 MiB para el borrador DFlash2, con los expertos enrutados y la tabla Engram mapeados en RAM del sistema.
- RAM del sistema: 32 GB recomendados; 24 GB como minimo con mmap sobre NVMe rapido.
- GPU recomendadas: RTX 4060 8 GB como referencia verificada; tarjetas de 6-8 GB en general; GPUs de 24 GB o superiores pueden alojar mas expertos calientes en VRAM y aumentar el rendimiento.
- Cabe en GPU de consumo: si, en RTX 4060 8 GB y tarjetas equivalentes de 6-8 GB, siempre que se cumpla el requisito de RAM del sistema.
- Opciones de despliegue: llama.cpp b13435 o superior sin modificaciones; Ollama y otros frontends basados en llama.cpp no estan verificados en la informacion disponible.
- Latencia y throughput estimados: 57+ tok/s y 58,2 tok/s a 64K en RTX 4060 8 GB con Windows 11, 32 GB DDR4 e Intel Core i5-13400F, segun la model card.
- Almacenamiento: 27,0 GB de tamano total del repositorio; fichero principal dividido en 15,25 GB y 11,52 GB, mas borrador de 246,3 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Patriot-Qwen4-35B-A3B-GGUF | 56,4B totales / 3B activos | 64K-128K | Apache-2.0 | GGUF en Hugging Face | Optimizado para 6-8 GB VRAM |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 56,4B totales / 3B activos | no disponible | no disponible | GGUF en Hugging Face | Base de la cuantizacion; ruta densa sin optimizar para VRAM baja |
| Qwen/Qwen4-35B-A3B | 56,4B totales / 3B activos | no disponible | no disponible | Pesos originales en Hugging Face | Modelo base sin cuantizar |
| Otros builds GGUF de Qwen4-35B-A3B | 56,4B totales / 3B activos | no disponible | no disponible | GGUF en Hugging Face | Orientados a GPUs de 24-48 GB segun la model card |

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion disponible sobre sesgos del modelo base ni de la cuantizacion.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; al ser un modelo conversacional de proposito general, el riesgo existe y debe mitigarse con verificacion externa.
- Limitaciones de contexto o idioma: los idiomas soportados no estan disponibles en los metadatos; el contexto maximo de 128K depende de la VRAM y la RAM disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar el fichero NOTICE del repositorio para las atribuciones de Qwen, ISTA-DASLab, Unsloth AI y RadixArk.
- Requisito de RAM: la tabla Engram de 11,52 GB y los expertos enrutados de 11,55 GB se mapean en RAM del sistema; con menos de 24 GB puede haber degradacion severa por paginacion.
- Dependencia de version: la model card indica compatibilidad con llama.cpp b13435 o superior sin modificaciones; versiones anteriores pueden no cargar correctamente la tabla Engram.
- El borrador DFlash2 es opcional; sin el, el rendimiento en tok/s puede ser menor, aunque no se especifica la cifra.
- Los resultados de rendimiento publicados corresponden a una unica configuracion (RTX 4060 8 GB, Windows 11); no hay datos para Linux, otras GPUs ni otros backends.
- No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Patriot-OSS/Patriot-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Release de llama.cpp b13435: https://github.com/ggml-org/llama.cpp/releases/tag/b13435
- Articulos referenciados en los tags: arxiv:2604.18556 y arxiv:2605.00649 (sin enlace directo proporcionado en la informacion disponible)
