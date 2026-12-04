# VisualInference/Qwen4-35B-A3B-MLX-2bit-24GB

## Resumen

Qwen4-35B-A3B-MLX-2bit-24GB es una cuantizacion mixta en formato MLX del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen y adaptado por VisualInference para ejecutarse en Macs con 24 GB de memoria unificada. Se trata de un modelo de mezcla de expertos (MoE) con arquitectura hibrida de atencion lineal y atencion dispersa, disenado para entrada multimodal (texto, imagen y video) y salida de texto.

El modelo base cuenta con 35.484.178.323 parametros totales segun los safetensors, aunque la model card del autor indica 56.8B de parametros incluyendo una tabla de embeddings n-gram de 20.5B que reside en el layer 2. De esos parametros, aproximadamente 3B estan activos por token gracias al enrutamiento MoE. Esta build concreta mantiene 13.6 GiB de pesos en memoria y lee la tabla n-gram de 9.5 GiB desde el SSD, unas pocas filas por token.

La relevancia de esta build radica en que hace viable un modelo de 35B con capacidades multimodales en hardware Apple Silicon de gama consumer con 24 GB, algo que las builds estandar de 3 o 4 bits no permiten porque cargan la tabla n-gram completa en memoria. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion hibrida lineal/dispersa (transformer) |
| Parametros totales | 35.484.178.323 (35.5B); 56.8B incluyendo tabla n-gram de 20.5B |
| Parametros activos | ~3B por token (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 2-bit (gate/up experts), 3-bit (down experts, tabla n-gram, primeras/ultimas capas), 4-bit (proyecciones atencion lineal, token embedding), 6-bit (atencion dispersa, shared expert, output head), 8-bit (router, gated-residual), bf16 (vision tower, norms) |
| Idiomas soportados | no disponible (la model card demuestra traduccion a espanol y chino) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors + fichero de filas `ple-q3.rows` para la tabla n-gram (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con atencion hibrida: combina capas de atencion lineal con capas de atencion dispersa (sparse attention) e incluye un indexer para el enrutamiento. Una innovacion destacable es la tabla de embeddings n-gram de 20.5B parametros situada en el layer 2, de la que cada token lee 16 filas de aproximadamente 64 bytes cada una. El modelo incorpora ademas proyecciones de residual con compuerta (hyper-connection), un shared expert y un router con su propia compuerta. La torre de vision tiene 0.45B parametros.

Sobre el entrenamiento del modelo base no se proporciona informacion en la documentacion disponible (numero de tokens, composicion del dataset, uso de RLHF/DPO). Esta build concreta aplica cuantizacion afin con redondeo al mas cercano y escalas en bf16, con tamanos de grupo de 64 (2.5 y 3.5 bits por peso efectivos) para los expertos enrutados y de 32 (4 bits por peso) para la tabla n-gram. El drafter MTP de 2B parametros no esta incluido, ya que mlx-vlm no lo carga como parte del modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (thinking) activado por defecto, con `reasoning_effort="high"`; se puede desactivar con `enable_thinking=False` o reducir el esfuerzo.
- Generacion de codigo: la model card verifica la generacion correcta de una funcion de fusion de intervalos superpuestos.
- Razonamiento matematico: resuelve problemas aritmeticos de varios pasos (verificado con un problema de cambio de dinero).
- Entrada de imagen: lectura de texto en imagenes y descripcion de formas y colores (verificado con una imagen de prueba).
- Entrada de video: la model card indica soporte de video como entrada.
- Traduccion multilingue: verificado a espanol y chino.
- Conversacion multi-turno (tag `conversational`).
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.
- No se documenta soporte explicito de agentes o multi-step reasoning mas alla del modo thinking.

## Casos de uso

- Asistente de codigo en local: un desarrollador puede generar, revisar y completar funciones directamente en su Mac sin conexion, aprovechando los 50-56 tok/s de decodificacion y el soporte de razonamiento para tareas de depuracion.
- Procesamiento de documentos con imagenes: extraccion de texto de capturas, formularios o diagramas usando la entrada de imagen y la torre de vision en bf16, util para digitalizar apuntes o facturas.
- Traduccion asistida: el modelo traduce entre idiomas (verificado a espanol y chino) con contexto conversacional, adecuado para borradores de traduccion en un entorno de escritorio.
- Analisis de video corto: descripcion y resumen de contenido audiovisual en local, sin enviar datos a servicios en la nube, gracias al soporte de video como entrada.
- Educacion y tutoria: resolucion paso a paso de problemas matematicos y de logica con el modo thinking activado, mostrando el razonamiento antes de la respuesta.
- Prototipado de aplicaciones multimodales: desarrolladores que quieran validar pipelines image-text-to-text en Apple Silicon antes de desplegar en infraestructura mayor, usando la API de mlx-vlm.
- Privacidad de datos: cualquier flujo de trabajo con informacion sensible (texto, imagenes, video) que deba permanecer en el dispositivo, ya que todo el procesamiento ocurre en local.

## Benchmarks y rendimiento

La model card no presenta resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Indica explicitamente que la perdida en held-out y las puntuaciones de tareas estan pendientes ("coming"). Solo se documentan comprobaciones cualitativas de funcionamiento:

| Comprobacion | Resultado |
|---|---|
| Codigo: fusion de intervalos | correcto, funcion sort-and-sweep idiomatica |
| Razonamiento: 4 boligrafos a 3 $ + 3 cuadernos a 5 $, cambio desde 50 $ (23) | thinking on: 23, correcto; thinking off: escribio 20 y recalculo a 23 |
| Traduccion a espanol y chino | correcta |
| Imagen: leer "MLX 42", nombrar formas y colores | correcto |

Rendimiento medido en un MacBook Pro (M5 Max, 36 GB), mlx 0.32.5, mlx-vlm 0.8.2, greedy, prompt corto:

| Build | Memoria en RAM | Tabla n-gram (SSD) | Decodificacion | Pico de memoria |
|---|---|---|---|---|
| 2bit-24GB (esta) | 13.6 GiB | 9.5 GiB | 50-56 tok/s | 13.8 GiB |
| 4bit-36GB | 22.0 GiB | 11.9 GiB | 48-59 tok/s | 22.2 GiB |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 13.6 GiB de pesos en memoria mas 9.5 GiB de tabla n-gram leida desde SSD; pico medido de 13.8 GiB con prompt corto.
- Hardware objetivo: Macs con 24 GB de memoria unificada (Apple Silicon). La guia de 24 GB se deriva de mediciones en un M5 Max de 36 GB y no se ha ejecutado en un Mac de 24 GB.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato es MLX para Apple Silicon.
- Cabe en GPU consumer de Apple: si, en Macs de 24 GB o mas.
- Opciones de despliegue: mlx-vlm (instalacion desde el repositorio fuente, commit `bb224121` probado); no es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato MLX.
- Almacenamiento: la tabla n-gram debe residir en el SSD interno; el cache de macOS puede descargarla bajo presion de memoria.
- Latencia/throughput: 50-56 tok/s en decodificacion (greedy, prompt corto) en M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-2bit-24GB (esta) | 35.5B (3B activos) | no disponible | MLX safetensors | Apache 2.0 | Mac 24 GB |
| Qwen4-35B-A3B-MLX-3bit-32GB | 35.5B (3B activos) | no disponible | MLX safetensors | Apache 2.0 | Mac 32 GB |
| Qwen4-35B-A3B-MLX-4bit-36GB | 35.5B (3B activos) | no disponible | MLX safetensors | Apache 2.0 | Mac 36 GB |
| Qwen4-35B-A3B (base) | 35.5B (3B activos) | no disponible | safetensors | Apache 2.0 | GPU con memoria suficiente |

Las tres builds MLX comparten el mismo modelo base y difieren en la precision de cuantizacion y el consumo de memoria. La build de 2 bits sacrifica calidad frente a las de 3 y 4 bits a cambio de caber en 24 GB. No se dispone de datos de benchmarks que permitan comparar el rendimiento real entre ellas.

## Limitaciones y advertencias

- La perdida en held-out y las puntuaciones de tareas no se han medido; no hay evidencia cuantitativa de la degradacion por la cuantizacion de 2 bits.
- La guia de 24 GB se deriva de mediciones en un Mac de 36 GB y no se ha validado en un Mac de 24 GB.
- Los expertos en baja precision (2-bit gate/up, 3-bit down) degradan la calidad; el autor recomienda usar una build mayor si hay mas memoria.
- La tabla n-gram se lee desde el SSD y el cache de macOS puede descargarla bajo presion de memoria, lo que puede afectar a la latencia.
- El drafter MTP de 2B parametros no esta incluido, por lo que no se dispone de decodificacion especulativa.
- El modo thinking esta activado por defecto y consume tokens de `max_tokens`; hay que desactivarlo o reducir `reasoning_effort` para respuestas directas.
- Requiere instalar mlx-vlm desde fuente (rama main), no desde PyPI, porque el soporte de Qwen4 y `ple_storage` es posterior a la version 0.8.2.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero las limitaciones de calidad por cuantizacion deben evaluarse antes de usar en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VisualInference/Qwen4-35B-A3B-MLX-2bit-24GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Build de 3 bits para 32 GB: https://huggingface.co/VisualInference/Qwen4-35B-A3B-MLX-3bit-32GB
- Build de 4 bits para 36 GB: https://huggingface.co/VisualInference/Qwen4-35B-A3B-MLX-4bit-36GB
- Runtime mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
