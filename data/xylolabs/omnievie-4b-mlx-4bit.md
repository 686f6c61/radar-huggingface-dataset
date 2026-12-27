# Xylolabs/OmniEVIE-4B-MLX-4bit

## Resumen
OmniEVIE-4B-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo OmniEVIE-4B de Tencent (IMA Product Center y Youtu Lab), un modelo unificado de recuperacion multimodal multi-vector con arquitectura basada en Qwen3.5. No es un modelo generativo: su pipeline es `feature-extraction` y produce representaciones vectoriales de consultas y documentos (imagenes, paginas, video) para tareas de recuperacion de informacion, con interaccion tardia (late-interaction) tipo MaxSim.

El modelo original tiene 4,5B de parametros y ocupa 9,09 GB en BF16; esta version cuantizada reduce el peso a 3,363 GB manteniendo un rendimiento equivalente o superior en las metricas publicadas (80,6% hit@1 en MSCOCO text-to-image frente a 79,5% del BF16 de Tencent, y 79,89 de nDCG@10 en ViDoRe V3 CS). Su relevancia actual radica en que permite ejecutar un modelo de recuperacion multimodal de vanguardia (top 1 del MMEB-Leaderboard excluyendo audio) en equipos Apple Silicon con memoria unificada moderada: un contexto de 8K tokens cabe en 16 GB.

La cuantizacion la publica Xylolabs, un tercero, bajo licencia Apache 2.0, con libreria `omnievie-mlx` y soporte para `mlx-vlm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 con capas de atencion bidireccional completa, proyeccion Prefix-MRL, clustering espacio-temporal Ward (ST-HAC) y query gate aprendido |
| Parametros totales | 4,5B (segun la model card del modelo base); el recuento del repo no esta verificado |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 8K tokens (cabe en 16 GB de memoria unificada) |
| Tipos de cuantizacion | 4 bits (MLX); existe tambien una version de 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 3,4 GB; peso declarado de 3,363 GB |

## Arquitectura y entrenamiento
El modelo base OmniEVIE-4B esta construido sobre Qwen3.5 con capas de atencion bidireccional completa, lo que permite representar documentos y consultas como secuencias de vectores por token en lugar de un unico vector pooling. Incorpora tres componentes propios: proyeccion Prefix-MRL, clustering jerarquico espacio-temporal Ward (ST-HAC) para comprimir documentos y un query saliency gate aprendido (`query_gate.safetensors`) que pondera la relevancia de los tokens de consulta.

El checkpoint sirve dos modos de recuperacion: modo Full, que conserva todos los tokens en precision sin comprimir de 2048 dimensiones, y modo Compressed, que destila cada documento en como maximo 128 vectores de 64 dimensiones en int8 (menos de 9.472 bytes por registro, 8,82 GiB por millon de registros). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion a 4 bits realizada por Xylolabs conserva una similitud coseno de 0,9356 en tokens de consulta y 0,8860 en tokens de documento frente a los pesos FP32 de Tencent.

## Capacidades
- Recuperacion multimodal texto-imagen, texto-documento y texto-video mediante embeddings multi-vector con interaccion tardia (MaxSim).
- Codificacion de consultas (`encode_query`) y documentos (`encode_document`, que acepta imagenes) de forma separada.
- Modo Full con tokens sin comprimir a 2048 dimensiones y modo Compressed con hasta 128 vectores int8 de 64 dimensiones por documento.
- Trazabilidad de resultados: cada coincidencia puede rastrearse hasta la region de la pagina o el segundo del video de origen.
- Busqueda a escala de millones de registros: barrido de 1M de registros en 54,2 ms en un solo hilo de CPU (modo comprimido).
- Capacidad de razonamiento de recuperacion sobre tablas densas, clips de video y documentos de varias paginas (el modelo lidera las categorias Visual Doc, Text y Agent del MMEB-Leaderboard).
- No es un modelo generativo: no produce texto libre ni tiene soporte de tool calling por si mismo.
- Capacidades multilingues: no disponible.

## Casos de uso
- Busqueda documental empresarial: indexar paginas escaneadas en modo Compressed (menos de 9,5 KB por registro) y recuperar la region exacta de la pagina que contiene la respuesta a una consulta en lenguaje natural.
- Recuperacion texto-imagen para catalogos: usar hit@1 del 80,6% en MSCOCO para localizar imagenes a partir de descripciones textuales en sistemas de gestion de activos digitales.
- Busqueda sobre video: localizar el segundo concreto de un clip de dos minutos donde aparece una accion o un objeto descrito en la consulta, gracias a la trazabilidad por region temporal.
- Recuperacion aumentada para agentes: servir como capa de recuperacion de un agente RAG multimodal que consulta tablas, figuras y documentos tecnicos antes de responder.
- Analisis de documentacion financiera o legal: el modelo lidera la categoria Visual Doc (84,70), lo que lo hace adecuado para localizar clausulas enterradas entre paginas o celdas concretas de tablas densas.
- Despliegue en portatiles Apple Silicon: al caber un contexto de 8K tokens en 16 GB de memoria unificada, permite prototipar o ejecutar localmente motores de busqueda multimodal sin GPU dedicada.
- Filtrado y deduplicacion de corpus multimodales: generar embeddings comprimidos int8 para agrupar o comparar imagenes y paginas a gran escala con un coste de almacenamiento de 8,82 GiB por millon de registros.

## Benchmarks y rendimiento

| Cuantizacion | Tamano (GB) | ViDoRe V3 CS nDCG@10 | MSCOCO t2i hit@1 (%) | Wiki-SS-NQ hit@1 (%) | Coseno tokens de consulta | Coseno tokens de pagina |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 3,363 | 79,89 | 80,6 | 85,4 | 0,9356 | 0,8860 |
| Xylolabs MLX 8-bit | 5,147 | 80,10 | 80,2 | 85,6 | 0,9948 | 0,9526 |
| Tencent BF16 (referencia) | 9,090 | no disponible | 79,5 | no disponible | referencia | referencia |

Datos adicionales del modelo base: posicion 1 del MMEB-Leaderboard excluyendo audio sobre 190 tareas, con 84,70 en Visual Doc, 52,97 en Text y 54,14 en Agent; 60,68 en modo Full (2048D) y 60,06 en modo Compressed.

## Requisitos de hardware
- Memoria: un contexto de 8K tokens cabe en 16 GB de memoria unificada en Apple Silicon.
- Peso en disco y memoria para los pesos: 3,363 GB en 4 bits (5,147 GB en la variante de 8 bits).
- Hardware objetivo: chips Apple Silicon (M1 y posteriores con 16 GB o mas); el formato MLX no esta pensado para GPU NVIDIA.
- No cabe en GPUs consumer NVIDIA por formato (MLX es especifico de Apple Silicon); para NVIDIA habria que usar los pesos del modelo base en otro runtime.
- Opciones de despliegue: `mlx-vlm` junto con `omnievie-mlx` (version v0.1.2); no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta cuantizacion.
- Latencia y throughput: barrido de 1 millon de registros en 54,2 ms en un solo hilo de CPU en modo Compressed (dato del modelo base).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y tamano | Licencia | Rendimiento destacado |
|---|---|---|---|---|---|
| Xylolabs OmniEVIE-4B-MLX-4bit | 4,5B | 8K tokens | MLX safetensors, 3,363 GB | Apache 2.0 | MSCOCO hit@1 80,6%; ViDoRe V3 79,89 |
| Xylolabs OmniEVIE-4B-MLX-8bit | 4,5B | 8K tokens | MLX safetensors, 5,147 GB | Apache 2.0 | MSCOCO hit@1 80,2%; ViDoRe V3 80,10 |
| Tencent OmniEVIE-4B (BF16) | 4,5B | no disponible | safetensors, 9,090 GB | Apache 2.0 | MSCOCO hit@1 79,5% |

Otros modelos comparables de recuperacion multimodal multi-vector: no disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Es un modelo de extraccion de caracteristicas, no generativo: no responde preguntas ni genera texto; requiere un pipeline de recuperacion alrededor.
- La cuantizacion a 4 bits degrada la similitud coseno de los tokens frente a FP32 (0,8860 en documentos), lo que puede afectar a tareas de reordenacion fina.
- La longitud de contexto es de 8K tokens, inferior a la de muchos modelos generativos actuales; documentos muy largos requeriran troceado.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente portable a CUDA.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para estimar pesos o VRAM.
- No hay informacion sobre sesgos, idiomas soportados ni tasas de alucinacion (al no ser generativo, el riesgo de alucinacion se traslada al sistema que consume los resultados).
- La licencia Apache 2.0 permite uso comercial, pero deben conservarse `LICENSE.txt` y el `NOTICE` de Tencent.
- Es una cuantizacion de terceros (Xylolabs), no publicada por el autor original; conviene validar en el dominio propio antes de produccion.

## Enlaces
- Hugging Face (cuantizacion 4 bits): https://huggingface.co/Xylolabs/OmniEVIE-4B-MLX-4bit
- Hugging Face (cuantizacion 8 bits): https://huggingface.co/Xylolabs/OmniEVIE-4B-MLX-8bit
- Modelo base: https://huggingface.co/tencent/OmniEVIE-4B
- Repositorio del modelo original: https://github.com/Tencent/OmniEVIE
- Repositorio de la cuantizacion MLX: https://github.com/XylolabsInc/omnievie-mlx
- Informe tecnico: https://arxiv.org/abs/2611.32203
- MMEB-Leaderboard: https://huggingface.co/spaces/TIGER-Lab/MMEB-Leaderboard
- Guia de ejecucion de Xylolabs: https://modelzoo.xylolabs.com/m/omnievie-4b-mlx-4bit/
- Repositorio de utilidades de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
