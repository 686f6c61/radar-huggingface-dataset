# Xylolabs/AREX-2-MLX-4bit

## Resumen

AREX-2-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo BAAI/AREX-2, publicada por Xylolabs para su ejecucion en Apple Silicon. El modelo base emplea la arquitectura qwen3_5 (segun los tags del repositorio) y cuenta con 26.895.993.856 parametros totales, lo que lo situa en la categoria de modelos densos de gran tamano. Esta version reduce el peso a 15,49 GB, lo que permite su despliegue en equipos Mac con memoria unificada desde 24 GB.

La relevancia de esta ficha radica en que ofrece una alternativa practica para desarrolladores que trabajan en entornos macOS y necesitan ejecutar un modelo de ~27B parametros sin infraestructura GPU dedicada. La cuantizacion mezcla precisiones de 4, 6 y 8 bits con calibracion OBS (Hessian-based) y mantiene normas, escalas y sesgos en BF16, lo que preserva una fidelidad notable respecto a la referencia BF16.

La licencia Apache 2.0 facilita el uso comercial, aunque el modelo base BAAI/AREX-2 no expone en la informacion disponible detalles sobre su entrenamiento, idiomas o datos de composicion. Esta ficha se centra en las caracteristicas verificables de la cuantizacion y advierte explicitamente cuando un dato no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5, segun tags) |
| Parametros totales | 26.895.993.856 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 32K segun hardware (8K en 24 GB) |
| Tipos de cuantizacion | 4-bit mixta (4/6/8-bit affine, grupo g=64), normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), ~15,5 GB de repo |

## Arquitectura y entrenamiento

El modelo base BAAI/AREX-2 se etiqueta con la familia qwen3_5, lo que sugiere una arquitectura transformer derivada del linaje Qwen 3.5. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se confirma si emplea atencion lineal, decodificacion especulativa u otras innovaciones.

La aportacion tecnica de esta publicacion es la cuantizacion: Xylolabs aplica una estrategia mixta de 4, 6 y 8 bits con calibracion OBS basada en la matriz Hessiana, manteniendo en BF16 las normas, escalas y sesgos. El resultado es un modelo de 15,49 GB que alcanza una divergencia KL media de 0,023979 y un acuerdo top-1 del 93,31% frente a la referencia BF16 en WikiText-2, y de 0,047571 / 92,84% en prosa reservada (held-out).

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y respuesta a instrucciones, heredado del modelo base BAAI/AREX-2.
- Ejecucion local en Apple Silicon mediante la libreria MLX.
- Soporte de contexto largo de hasta 32K tokens en equipos con 36 GB o mas de memoria unificada.
- Cuantizacion mixta que preserva capas sensibles en mayor precision (6/8 bits) para mantener calidad.
- No se dispone de informacion sobre tool calling, function calling, vision, audio, modo thinking ni capacidades de agente en la documentacion proporcionada.

## Casos de uso

- Asistente de desarrollo en local para Mac: el modelo se ejecuta con `mlx_lm.generate` en un MacBook Pro de 36 GB o mas, permitiendo autocompletado y generacion de codigo sin conexion a la nube, con un contexto de hasta 32K tokens para archivos grandes.
- Prototipado rapido de aplicaciones conversacionales: al caber en 24 GB de memoria unificada (con contexto de 8K), sirve para validar prompts y flujos de dialogo en un Mac mini antes de desplegar en produccion.
- Procesamiento de documentos largos: con 32K de contexto en equipos de 36-128 GB, se pueden resumir o extraer informacion de contratos, informes o articulos sin truncar el contenido.
- Generacion de texto asistida en escritura tecnica: el modelo puede redactar borradores de documentacion o articulos en local, manteniendo la confidencialidad del contenido al no salir del equipo.
- Investigacion sobre cuantizacion: el repositorio incluye BENCHMARKS.md y graficos de KL/top-1, lo que lo convierte en un caso de estudio para evaluar el impacto de la cuantizacion OBS mixta en modelos de ~27B.
- Despliegue en estaciones de trabajo Mac Studio: con 128-256 GB de memoria unificada se puede servir el modelo a varios usuarios o procesos concurrentes manteniendo 32K de contexto, adecuado para entornos de laboratorio o pequenos equipos.
- Evaluacion comparativa de modelos base: al estar disponible tambien la version de 8 bits (28,58 GB), permite medir el trade-off calidad/espacio en un mismo hardware antes de elegir la variante definitiva.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 4-bit OBS (esta ficha) | 15,49 GB | 0,023979 | 93,31% | 0,047571 | 92,84% |
| MLX 8-bit | 28,58 GB | 0,001616 | 98,42% | 0,001663 | 98,80% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 15,49 GB de pesos; en la practica se recomienda al menos 24 GB de memoria unificada para contexto de 8K.
- Equipos compatibles segun el autor: MacBook Pro, Mac mini (24 GB, contexto 8K), MacBook Pro (36 GB, 32K), MacBook Pro/Mac mini (48 GB, 32K), MacBook Pro/Mac Studio (64 GB, 32K), Mac Studio (128 GB, 32K), Mac Studio Ultra (256 GB, 32K).
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada; no aplica a GPU NVIDIA/AMD en esta variante MLX.
- Cabe en GPU de consumo: si, en equipos Apple con 24 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx_lm` (libreria MLX); no se indica soporte para vLLM, llama.cpp, Ollama o TGI en esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Xylolabs/AREX-2-MLX-4bit | ~26,9B | hasta 32K | MLX safetensors | Apache 2.0 | Hugging Face |
| Xylolabs/AREX-2-MLX-8bit | ~26,9B | hasta 32K | MLX safetensors | Apache 2.0 | Hugging Face |
| BAAI/AREX-2 (base) | ~26,9B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento de tareas para comparar con modelos de la misma categoria; la comparativa se limita a formato, tamano y licencia.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de fidelidad: 93,31% de acuerdo top-1 en WikiText-2 y 92,84% en prosa reservada, con divergencia KL no nula; para tareas sensibles a la precision puede ser preferible la variante de 8 bits.
- Solo es ejecutable en Apple Silicon mediante MLX; no es compatible con CUDA ni con herramientas como vLLM o llama.cpp.
- El contexto maximo depende del hardware: 8K en equipos de 24 GB y 32K en equipos de 36 GB o mas.
- No se dispone de informacion sobre sesgos, idiomas soportados ni tasas de alucinacion del modelo base BAAI/AREX-2.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base BAAI/AREX-2, cuya licencia no se detalla en la informacion disponible.
- El repositorio tiene un numero muy bajo de descargas (59) y cero likes, por lo que la validacion comunitaria es limitada.
- No se confirma soporte de tool calling, agentes ni modo thinking; no debe asumirse en produccion sin pruebas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/AREX-2-MLX-4bit
- Variante de 8 bits: https://huggingface.co/Xylolabs/AREX-2-MLX-8bit
- Modelo base: https://huggingface.co/BAAI/AREX-2
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (incluido en el repositorio del modelo): https://huggingface.co/Xylolabs/AREX-2-MLX-4bit/blob/main/BENCHMARKS.md
