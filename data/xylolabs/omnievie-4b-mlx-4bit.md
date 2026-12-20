# Xylolabs/OmniEVIE-4B-MLX-4bit

## Resumen

OmniEVIE-4B-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo multimodal de recuperacion tencent/OmniEVIE-4B, publicada por Xylolabs para su ejecucion en Apple Silicon. El modelo original, desarrollado por Tencent IMA Product Center y Tencent Youtu Lab, es un modelo de embeddings multi-vector y multimodal (texto, imagen y documento) de aproximadamente 4,5B de parametros, construido sobre Qwen3.5 con capas de atencion bidireccional completa. Su proposito no es la generacion de texto, sino la recuperacion (retrieval) mediante interaccion tardia tipo MaxSim sobre vectores por token.

La relevancia de esta variante concreta reside en que reduce el peso del checkpoint a 3,36 GB, lo que permite ejecutar el modelo en cualquier Mac con 16 GB de memoria unificada a 8K tokens de contexto, manteniendo una calidad cercana al modelo fp32 original: 79,89 de nDCG@10 en ViDoRe V3 CS frente a los 80,10 de la variante 8-bit, y una similitud coseno de 0,9356 en tokens de consulta respecto al fp32 de Tencent. El pipeline declarado es `feature-extraction` y la libreria es `mlx`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 con capas de atencion bidireccional completa (modelo de embeddings multi-vector, interaccion tardia) |
| Parametros totales | 4,5B (segun model card del modelo base); el recuento de parametros del repo no esta verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8K tokens segun la model card ("at an 8K-token context") |
| Tipos de cuantizacion | 4-bit (MLX); existe variante oficial de Xylolabs en 8-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con NOTICE de Tencent incluido) |
| Formato de pesos | safetensors (formato MLX), repo de 3,4 GB |

## Arquitectura y entrenamiento

El modelo base OmniEVIE-4B se construye sobre Qwen3.5 e incorpora varias innovaciones descritas en su model card: capas de atencion bidireccional completa, proyeccion Prefix-MRL (Matryoshka Representation Learning, con dimensiones truncables de 64 a 1024), clustering espacio-temporal Ward (ST-HAC) y una compuerta de saliencia de consulta aprendida (`query_gate.safetensors`). Un unico checkpoint soporta dos modos de recuperacion: Full, que retiene todos los tokens con precision 2048D sin comprimir (puntuacion 60,68), y Compressed, que destila cada documento en como maximo 128 vectores de 64D en int8 (menos de 9.472 bytes por registro, 8,82 GiB por millon de registros), manteniendo 60,06 y permitiendo barrer un millon de registros en 54,2 ms en un solo hilo de CPU.

La variante MLX 4-bit de Xylolabs es una conversion de pesos a MLX seguida de cuantizacion a 4 bits. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla el procedimiento exacto de cuantizacion mas alla de la referencia al repositorio `tensix-bfp-gptq` de Xylolabs.

## Capacidades

- Recuperacion multimodal: texto, imagen y documento, con vectores multi-vector por token e interaccion tardia (MaxSim).
- Modo de recuperacion comprimido con vectores int8 de 64D y hasta 128 vectores por documento, con trazabilidad del resultado hasta la region de la pagina o el segundo del video.
- Vectores Matryoshka truncables a 64, 128, ..., 1024 dimensiones mediante `truncate_dim`.
- Compuerta de consulta (`QueryGate`) para ponderacion de saliencia.
- Capacidad multilingue: no disponible.
- Tool calling, agentes, generacion de texto, razonamiento y codigo: no aplica; el modelo es de extraccion de caracteristicas, no un modelo generativo.
- Modo "thinking": no aplica.

## Casos de uso

- Busqueda documental en corpus tecnicos: el modelo permite indexar paginas de documentacion (por ejemplo, ViDoRe V3 CS) y recuperar la pagina relevante con nDCG@10 de 79,89, integrandose en un pipeline de RAG sobre PDFs.
- Recuperacion texto-imagen: con hit@1 de 80,6 en MSCOCO t2i, es adecuado para buscadores de imagenes por descripcion textual en catalogos o archivos multimedia.
- Busqueda de pasajes en Wikipedia o bases de conocimiento: con hit@1 de 85,4 en Wiki-SS-NQ, sirve como retriever en sistemas de preguntas y respuestas con contexto documental.
- Indexacion a gran escala en local: el modo comprimido (menos de 9.472 bytes por registro) permite mantener un indice de un millon de registros en 8,82 GiB y barrerlo en 54,2 ms en un solo hilo de CPU, viable en un portatil Mac.
- Analisis de video con trazabilidad: la compresion ST-HAC y la trazabilidad hasta el segundo del video permiten localizar el fragmento exacto que respalda una consulta en clips de dos minutos.
- Prototipado y evaluacion en Apple Silicon: al caber en un Mac de 16 GB de memoria unificada, permite probar pipelines de retrieval multimodal sin GPU dedicada antes de desplegar la version completa en servidor.
- Sistemas de evidencia para agentes: la puntuacion de 54,14 en la categoria Agent del MMEB lo hace util como modulo de recuperacion de evidencia en flujos de agentes multi-paso.

## Benchmarks y rendimiento

Datos publicados en la model card (MaxSim completo de 2048 dimensiones):

| Formato | Tamano | ViDoRe V3 CS nDCG@10 | MSCOCO t2i hit@1 | Wiki-SS-NQ hit@1 | Coseno query-token vs Tencent fp32 | Coseno page-token vs Tencent fp32 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 3,36 GB | 79,89 | 80,6 | 85,4 | 0,9356 | 0,8860 |
| Xylolabs MLX 8-bit | 5,15 GB | 80,10 | 80,2 | 85,6 | 0,9948 | 0,9526 |

Resultados del modelo base OmniEVIE-4B en el MMEB-Leaderboard (excluyendo audio): primer puesto global con 60,68 en modo Full y 60,06 en modo Compressed; primer puesto en Visual Doc (84,70), Text (52,97) y Agent (54,14). No se han publicado en la informacion disponible resultados de benchmarks generativos como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM/memoria: 3,36 GB de pesos en 4-bit; la model card indica que cabe en cualquier Mac con 16 GB de memoria unificada a 8K tokens de contexto.
- GPU recomendadas: Apple Silicon con memoria unificada (requisito de MLX); no se documenta soporte para GPU NVIDIA ni CUDA.
- Cabe en GPU consumer: si, en Mac con 16 GB o mas de memoria unificada; no hay datos para GPUs consumer de NVIDIA.
- Opciones de despliegue: MLX mediante `mlx-vlm` y el paquete `omnievie-mlx` (v0.1.2); no se documentan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponible para inferencia del modelo; si se conoce el barrido de un millon de registros en 54,2 ms en un hilo de CPU para el modo comprimido del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs OmniEVIE-4B MLX 4-bit | 4,5B | 8K | ViDoRe V3 CS 79,89; MSCOCO t2i 80,6; Wiki-SS-NQ 85,4 | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs OmniEVIE-4B MLX 8-bit | 4,5B | 8K | ViDoRe V3 CS 80,10; MSCOCO t2i 80,2; Wiki-SS-NQ 85,6 | Apache 2.0 | Hugging Face (MLX) |
| tencent/OmniEVIE-4B (fp32) | 4,5B | no disponible | MMEB 60,68 (Full) / 60,06 (Compressed) | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de recuperacion multimodal en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de extraccion de caracteristicas (embeddings), no un modelo generativo: no debe usarse para generar texto, codigo ni respuestas.
- La cuantizacion a 4 bits degrada la fidelidad de los vectores respecto al fp32 original (coseno de 0,8860 en tokens de pagina), lo que puede afectar a tareas de recuperacion muy sensibles.
- Solo funciona en Apple Silicon via MLX; no hay soporte documentado para CUDA ni para despliegue en servidores x86 con GPU.
- El recuento de parametros del repositorio no esta verificado; no se debe inferir el tamano de los pesos a partir de el.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion (no aplica al ser un modelo de embeddings).
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el NOTICE de Tencent incluido en el repositorio.
- La longitud de contexto de 8K limita el tamano de las paginas o documentos indexados en una sola pasada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/OmniEVIE-4B-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/OmniEVIE-4B-MLX-8bit
- Modelo base: https://huggingface.co/tencent/OmniEVIE-4B
- Repositorio MLX: https://github.com/XylolabsInc/omnievie-mlx
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/omnievie-4b-mlx-4bit/
- Codigo y CLI del modelo base: https://github.com/Tencent/OmniEVIE
- Informe tecnico: https://arxiv.org/abs/2611.32203
- Leaderboard MMEB: https://huggingface.co/spaces/TIGER-Lab/MMEB-Leaderboard
