# Xylolabs/Hy4.1-flash-Basalt

## Resumen

Hy4.1-flash-Basalt es un empaquetado en formato NVFP4 del modelo multimodal Tencent Hy4.1-flash, publicado por Xylolabs para su motor de inferencia Basalt. El modelo base es un modelo de lenguaje y vision de tipo MoE (mezcla de expertos) desarrollado por Tencent, con 220B parametros totales (incluidos 64B de parametros Engram) y tan solo 12B parametros activos por token, lo que lo convierte en la variante mas coste-eficiente de la familia Hy hasta la fecha. Acepta entradas de texto e imagen de forma nativa y genera texto con una ventana de contexto de hasta 1M tokens.

La relevancia de este empaquetado concreto radica en que reduce el espacio de almacenamiento a 157.0 GB manteniendo una fidelidad alta respecto a los pesos BF16 originales de Tencent: una divergencia KL media de 0.0217 y un 95.43% de coincidencia Top-1. Segun la model card, es mas compacto que los otros tres packs disponibles y mas cercano al modelo original. Incluye soporte de vision y el drafter DFly2.1 (0.85B parametros) para decodificacion especulativa, y puede ejecutarse en un DGX Spark con 128 GB de memoria, cargando en 37 segundos y generando entre 23 y 45 tok/s en preguntas ordinarias.

El modelo esta orientado a cargas de trabajo de conocimiento cotidiano, desarrollo frontend y uso de ordenador (computer use), y se distribuye bajo la licencia Tencent Hy License, Version 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (42 capas: 1 capa densa + 41 capas MoE) con Hyper-Connections de identidad (iHC) y modulos Engram; encoder de vision SigLIP2-So400m-Patch16-Res512 con proyector MLP; drafter DFly2.1 de 5 capas |
| Parametros totales | 220B (incluidos 64B de parametros Engram) |
| Parametros activos | 12B por token |
| Longitud de contexto | Hasta 1M tokens (configuracion de ejemplo con `--max-context 4096`) |
| Tipos de cuantizacion | NVFP4 (este pack); el autor ofrece tambien GGUF (IQ3_XXS, IQ3_S), NVFP4, INT4, MLX, EXL3, Sushi y Strata |
| Idiomas soportados | No disponible (la model card no detalla la lista de idiomas) |
| Licencia | Tencent Hy License, Version 1.0 (licencia "other") |
| Formato de pesos | Basalt (fichero `Hy4.1-flash-NVFP4.basalt`), 157.0 GB; otros formatos disponibles en GGUF, MLX, EXL3, etc. |

## Arquitectura y entrenamiento

El backbone de lenguaje de Hy4.1-flash consta de 42 capas: una capa feed-forward densa y 41 capas MoE, con conexiones Hyper-Connections de identidad (iHC) para el flujo de informacion entre capas. El modulo Engram aporta 64B de parametros que el motor Basalt puede leer directamente desde disco mediante la opcion `--ple-io direct`. La entrada de imagen se gestiona mediante un encoder de vision adaptado de SigLIP2-So400m-Patch16-Res512, conectado al backbone a traves de un proyector MLP. El modelo incluye ademas un drafter DFly2.1 de 5 capas y 0.85B parametros para decodificacion especulativa, activable o desactivable con `--spec`.

No se dispone de informacion detallada en la model card proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. El empaquetado Basalt aplica cuantizacion NVFP4 sobre los pesos BF16 de Tencent; el autor reporta una divergencia KL media de 0.0217 (0.0386 en WikiText-2, 0.0369 en held-out y 0.0209 en modo thinking) y un 95.43% de coincidencia Top-1 respecto al modelo original.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (la model card reporta KL especifico para thinking).
- Entrada multimodal nativa de texto e imagen (pipeline `image-text-to-text`), con vision activable mediante `--vision dynamic`.
- Desarrollo frontend y tareas de conocimiento cotidiano, segun los apartados destacados por el autor del modelo base.
- Computer use (uso de ordenador), mencionado como mejora clave de la version.
- Decodificacion especulativa mediante el drafter DFly2.1 incluido (0.85B parametros).
- Soporte de agentes y flujos multi-turno con contexto de hasta 1M tokens en el modelo base.
- Soporte de tool calling y function calling: no disponible (no se detalla en la informacion proporcionada).
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de hasta 1M tokens en el modelo base, aunque la configuracion de ejemplo de Basalt limita a 4096 tokens y conviene ajustar `--max-context` segun el caso.
- Asistentes con entrada de imagen: con `--vision dynamic` el modelo acepta imagenes junto con texto, adecuado para tareas de descripcion, extraccion de informacion o QA visual sobre capturas y documentos.
- Desarrollo frontend asistido: el modelo base destaca mejoras especificas en desarrollo frontend, por lo que puede emplearse para generar y revisar componentes de interfaz dentro de un flujo de trabajo de codigo.
- Automatizacion de computer use: el modelo base menciona mejoras en uso de ordenador, lo que permite integrarlo en agentes que interactuan con entornos de escritorio o navegador.
- Procesamiento de conocimiento cotidiano: tareas de resumen, redaccion y respuesta a preguntas generales, donde la model card reporta 23 a 45 tok/s en un DGX Spark.
- Despliegue en hardware de memoria unificada: el pack de 157 GB cabe en un DGX Spark con 128 GB de RAM (segun el autor, carga en 37 segundos), lo que lo hace viable para entornos de investigacion con un solo nodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo publica metricas de fidelidad de la cuantizacion respecto a los pesos BF16 de Tencent:

| Metrica | Valor |
|---|---:|
| Tamano | 156.96 GB |
| KL propias respuestas | 0.0217 |
| KL WikiText-2 | 0.0386 |
| KL held-out | 0.0369 |
| KL thinking | 0.0209 |
| Coincidencia Top-1 | 95.43% |
| Carga en DGX Spark | 37 s |
| Throughput en DGX Spark | 23 a 45 tok/s |

El autor indica ademas una divergencia KL media de 0.0295 frente a 0.0330 de los otros packs comparados, sin especificar que pack corresponde a cada cifra.

## Requisitos de hardware

- VRAM/almacenamiento para inferencia: el pack NVFP4 ocupa 157.0 GB en disco; se recomienda un SSD local con al menos 157 GB libres por el acceso directo a las tablas Engram (`--ple-io direct`).
- GPU recomendadas: DGX Spark con 128 GB (probado por el autor, con carga en 37 s y 23 a 45 tok/s). Para GPUs consumer, el autor remite a los ficheros GGUF: `IQ3_XXS` para tarjeta de 24 GB con 64 GB de RAM e `IQ3_S` para tarjeta de 32 GB (este ultimo calculado, no ejecutado).
- Cabe en GPU consumer: no en su forma NVFP4; si mediante las variantes GGUF cuantizadas citadas.
- Opciones de despliegue: motor Basalt 0.11.0 (revision `18ccb20b`, compilado con CUDA 13 en Linux y opcion `-DBASALT_MODELS=hy4flash`); el modelo base de Tencent soporta vLLM y SGLang, aunque no se confirma compatibilidad directa de este pack NVFP4 con esos motores.
- Latencia y throughput estimados: 23 a 45 tok/s en DGX Spark para preguntas ordinarias; con `--spec 8` se activa la decodificacion especulativa y `--spec 0` la desactiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-Basalt (este) | 220B totales / 12B activos | Hasta 1M tokens (base) | NVFP4 Basalt, 157.0 GB | Tencent Hy License 1.0 | Hugging Face, 8076 descargas |
| Hy4.1-flash (Tencent, BF16) | 220B totales / 12B activos | Hasta 1M tokens | BF16 | Tencent Hy License 1.0 | Hugging Face, ModelScope, AtomGit |
| Hy4.1-flash GGUF (Xylolabs) | 220B totales / 12B activos | No disponible | GGUF (IQ3_XXS, IQ3_S) | Tencent Hy License 1.0 | Hugging Face |
| Hy4.1-flash NVFP4 / INT4 / MLX / EXL3 / Sushi / Strata (Xylolabs) | 220B totales / 12B activos | No disponible | Varios | Tencent Hy License 1.0 | Lista en Hugging Face |

No se dispone de informacion sobre modelos comparables de otros fabricantes de la misma clase en la documentacion proporcionada; los unicos datos disponibles corresponden a variantes de cuantizacion del mismo modelo base. La model card menciona otros tres packs con una divergencia KL media de 0.0330, pero sin nombrarlos.

## Limitaciones y advertencias

- La licencia Tencent Hy License, Version 1.0 es una licencia "other" distinta de las licencias open source habituales; conviene revisar las condiciones antes de usar el modelo en produccion o comercialmente.
- El pack NVFP4 requiere el motor Basalt 0.11.0 compilado con CUDA 13 en Linux; puede no integrarse directamente en pilas estandar como vLLM, SGLang o llama.cpp (el modelo base si contempla vLLM y SGLang, pero no se confirma compatibilidad con este pack).
- El acceso directo a las tablas Engram desde disco (`--ple-io direct`) exige un SSD local con al menos 157 GB libres y puede afectar a la latencia.
- La configuracion de ejemplo limita `--max-context` a 4096 tokens, muy lejos de los 1M del modelo base; el contexto efectivo dependera de la configuracion y de la memoria disponible.
- Se desconoce la lista de idiomas soportados, por lo que el rendimiento multilingue no esta documentado.
- No hay datos de benchmarks estandar ni limites de alucinacion/sesgos documentados en la informacion disponible; las unicas metricas son de fidelidad de cuantizacion.
- Las recomendaciones de cuantizacion GGUF para tarjetas de 24 GB e `IQ3_S` para 32 GB estan marcadas por el autor como calculadas, no ejecutadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy4.1-flash-Basalt
- Modelo base Tencent Hy4.1-flash: https://huggingface.co/tencent/Hy4.1-flash
- Lista de variantes de cuantizacion: https://huggingface.co/Xylolabs/models?search=Hy4.1-flash
- Pack GGUF: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Revision Basalt 0.11.0: https://github.com/jesdga95/basalt/tree/18ccb20b15aafc8097c5c0e981a1941edbadda6c
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/hy4.1-flash-basalt/
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
- Web oficial: https://hy.tencent.ai/research/hy4-flash
- GitHub de Tencent Hunyuan: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- README en chino: https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md
