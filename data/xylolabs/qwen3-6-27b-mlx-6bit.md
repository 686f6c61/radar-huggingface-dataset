# Xylolabs/Qwen3.6-27B-MLX-6bit

## Resumen

Qwen3.6-27B-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo Qwen3.6-27B de Alibaba Qwen, publicada por Xylolabs. El modelo base es un transformer causal de 27 000 millones de parametros con arquitectura hibrida que combina capas de atencion lineal (Gated DeltaNet) con capas de atencion completa (Gated Attention), organizadas en 16 bloques de cuatro capas cada uno. Esta version cuantizada conserva unicamente la torre de texto: el codificador de vision y la cabeza MTP (multi-token prediction) del modelo original quedan excluidos.

La cuantizacion emplea una calibracion Full-Hessian Block-OBS combinada con GPTQ intra-bloque y reconstruccion por bloques, con un tamano de grupo de 64. El resultado son 6,51 bits efectivos por peso y un repositorio de 21,856 GB, lo que reduce el peso del modelo original en BF16 a menos de la mitad. Las capas de embedding y la cabeza de salida se mantienen en 8 bits, mientras que las 64 capas de atencion y MLP se cuantizan a 6 bits y las normalizaciones permanecen en bfloat16.

El interes de esta publicacion radica en que permite ejecutar un modelo de 27B con contexto nativo de 262 144 tokens en hardware Apple Silicon con memoria unificada, manteniendo una fidelidad alta respecto al modelo BF16 de referencia: 98,25 % de coincidencia top-1 en el conjunto de chat y una divergencia KL de 0,002666 en el mismo conjunto. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Gated Attention (atencion completa), 64 capas |
| Parametros totales | 26 895 993 856 (26,9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262 144 tokens nativo; extensible hasta 1 010 000 |
| Tipos de cuantizacion | 6 bits (6,51 bits efectivos/peso), grupo de 64; embeddings y lm_head en 8 bits; normas en bfloat16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 fragmentos), libreria MLX |
| Dimension oculta | 5120 |
| Capas | 64 (16 x [3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)]) |
| Cabezas de atencion lineal | 48 para V, 16 para QK, dimension 128 |
| Cabezas de atencion completa | 24 para Q, 4 para KV, dimension 256, RoPE 64 |
| Dimension intermedia FFN | 17 408 |
| Vocabulario | 248 320 (con padding) |
| Tamano del repositorio | 21,9 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-27B emplea una arquitectura hibrida poco convencional. De cada cuatro capas, tres son bloques Gated DeltaNet con atencion lineal y una es un bloque Gated Attention con atencion completa. Este diseno reduce el coste cuadratico del mecanismo de atencion en secuencias largas sin renunciar por completo a la atencion densa, lo que explica la ventana de contexto nativa de 262 144 tokens. La dimension oculta es 5120, el FFN intermedio es 17 408 y el vocabulario esta ampliado a 248 320 entradas con padding. El modelo incluye una cabeza MTP entrenada con multiples pasos, orientada a decodificacion especulativa, que esta version cuantizada no incluye.

El entrenamiento del modelo original consta de preentrenamiento y postentrenamiento, e incorpora un codificador de vision en la version completa. La model card del modelo base menciona mejoras especificas en codificacion agentica (flujos de frontend y razonamiento a nivel de repositorio) y una funcionalidad de preservacion del razonamiento entre mensajes historicos. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO. La cuantizacion de Xylolabs se calibro contra la referencia BF16 del modelo base con un paso de 1024, aplicando GPTQ con reconstruccion de bloques y ajuste OBS de Hessiana completa.

## Capacidades

- Generacion de texto conversacional y de formato largo.
- Razonamiento en multiples pasos y preservacion del contexto de razonamiento entre turnos (funcionalidad de thinking preservation del modelo base).
- Codificacion agentica: flujos de trabajo de frontend y razonamiento a nivel de repositorio.
- Capacidad de codigo en general, segun los benchmarks publicados por Qwen para el modelo base.
- Ventana de contexto muy larga: 262 144 tokens nativos, ampliable hasta aproximadamente un millon.
- Capacidades multilingues: no detalladas en la informacion disponible.
- Vision: no incluida en esta cuantizacion (el codificador de vision fue excluido).
- Tool calling y function calling: no confirmado explicitamente en la informacion disponible para esta variante.
- Modo thinking: la model card del modelo base menciona etiquetas think y preservacion del razonamiento; no se detalla el formato exacto en la informacion disponible.

## Casos de uso

- Analisis de repositorios completos: con 262 144 tokens de contexto nativo, el modelo puede ingerir arboles de codigo extensos y razonar sobre dependencias entre modulos, lo que encaja con la mejora declarada en razonamiento a nivel de repositorio.
- Asistencia de desarrollo en local sobre Apple Silicon: al ocupar 21,9 GB en formato MLX 6 bits, cabe en equipos con memoria unificada de 32 GB o superior, permitiendo un asistente de codigo sin conexion.
- Generacion de frontend: la model card del modelo base destaca mejoras en flujos de frontend, por lo que resulta adecuado para generar componentes, maquetacion y logica de interfaz a partir de descripciones.
- Procesamiento de documentos largos: informes, expedientes o transcripciones que superen los 100 000 tokens se pueden analizar en una sola pasada sin fragmentacion, gracias a la ventana extendida.
- Desarrollo iterativo con contexto persistente: la preservacion del razonamiento entre mensajes reduce la repeticion de contexto en sesiones de depuracion o refactorizacion prolongadas.
- Prototipado e investigacion en MLX: al ser una cuantizacion calibrada con metricas de fidelidad publicadas (KL y top-1 frente a BF16), sirve como banco de pruebas para estudiar el impacto de la cuantizacion en modelos hibridos de atencion lineal.
- Despliegue en entornos con restricciones de memoria: la variante de 6 bits ofrece un equilibrio entre calidad (98,25 % top-1 en chat) y huella de memoria, adecuado para estaciones de trabajo sin GPU de datacenter.

## Benchmarks y rendimiento

Datos de fidelidad de la cuantizacion publicados por Xylolabs, medidos contra la referencia Qwen3.6-27B en BF16 con paso de 1024:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8 bits | 28,580 | 0,002949 | 98,00 | no disponible | no disponible | 0,001016 | 98,56 | 7/7 |
| MLX 6 bits (esta) | 21,856 | 0,005205 | 97,56 | 0,002666 | 98,25 | 0,003258 | 98,03 | 7/7 |
| MLX 4 bits | 15,495 | 0,028544 | 93,56 | no disponible | no disponible | 0,036375 | 94,11 | 7/7 |
| MLX 3 bits | 13,401 | 0,081288 | 88,78 | 0,115968 | 88,80 | 0,114786 | 88,72 | 6/7 |

La model card del modelo base incluye una comparativa de benchmarks de lenguaje frente a Qwen3.5-27B, Qwen3.5-397B-A17B, Gemma4-31B, Claude 4.5 Opus y Qwen3.6-35B-A3B, pero los valores numericos no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 22 GB solo para los pesos; con overhead de ejecucion y cache KV para contexto largo, se recomienda un minimo de 32 GB.
- Hardware objetivo: Apple Silicon con memoria unificada (series M1/M2/M3/M4 Pro, Max y Ultra). La libreria MLX no esta pensada para GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple con 32 GB o mas de memoria unificada. No es desplegable en GPU NVIDIA mediante MLX.
- Opciones de despliegue: `mlx-lm` (generacion por linea de comandos y API Python). No es compatible directamente con vLLM, TGI, llama.cpp u Ollama, que requieren formatos distintos (el modelo base en BF16 si es compatible con Transformers, vLLM, SGLang y KTransformers).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Para contexto de 262 144 tokens, la cache KV crece de forma significativa; conviene planificar memoria adicional o usar tecnicas de compresion de cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B-MLX-6bit (esta) | 26,9B | 262 144 (ext. 1 010 000) | MLX safetensors 6 bits | Apache 2.0 | Hugging Face |
| Qwen3.6-27B (BF16) | 27B | 262 144 (ext. 1 010 000) | safetensors BF16 | Apache 2.0 | Hugging Face, vLLM, SGLang |
| Xylolabs MLX 8 bits | 27B | 262 144 | MLX safetensors 8 bits | Apache 2.0 | Hugging Face |
| Xylolabs MLX 4 bits | 27B | 262 144 | MLX safetensors 4 bits | Apache 2.0 | Hugging Face |
| Qwen3.6-35B-A3B | 35B (MoE, 3B activos) | no disponible | safetensors | no disponible | Hugging Face |

Las variantes de 8 y 4 bits de Xylolabs ofrecen el mismo contexto y licencia, con un intercambio claro entre tamano y fidelidad: 8 bits alcanza 98,56 % top-1 en held-out frente a 98,03 % de 6 bits, mientras que 4 bits cae a 94,11 %.

## Limitaciones y advertencias

- Solo texto: el codificador de vision y la cabeza MTP fueron eliminados, por lo que no hay capacidades multimodales ni decodificacion especulativa con MTP.
- Dependencia de MLX: no se puede ejecutar en GPU NVIDIA ni en la mayoria de stacks de servidor; el despliegue queda restringido al ecosistema Apple.
- Perdida de fidelidad respecto a BF16: aunque pequena (KL de 0,002666 en chat), existe degradacion medible, especialmente en tareas sensibles a la precision numerica.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de alucinacion para esta cuantizacion.
- Sesgos: no se documentan en la informacion disponible; se heredan los del modelo base.
- Idiomas: la lista de idiomas soportados no esta disponible; conviene validar el comportamiento en castellano antes de produccion.
- Contexto largo: aunque el modelo admite 262 144 tokens nativos, el rendimiento efectivo en ventanas muy largas no esta cuantificado en la informacion disponible, y la memoria necesaria para la cache KV puede ser elevada.
- Uso comercial: permitido bajo Apache 2.0, pero conviene revisar los terminos del modelo base Qwen3.6-27B por si existieran condiciones adicionales no reflejadas en la informacion disponible.
- Repositorio con cero descargas y cero likes en el momento de la consulta: no hay validacion de la comunidad sobre esta cuantizacion concreta.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Blog de Qwen3.6-27B: https://qwen.ai/blog?id=qwen3.6-27b
- Qwen Chat: https://chat.qwen.ai
- Repositorio de la herramienta de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md en el repositorio de Hugging Face
