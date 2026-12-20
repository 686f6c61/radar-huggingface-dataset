# Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw

## Resumen
Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw es una cuantizacion de 4 bits por peso (4bpw) del modelo multimodal Qwen4-35B-A3B de Qwen, realizada con la herramienta Sushi STQ de Xylolabs y orientada a Apple Silicon. El paquete incluye el tronco de lenguaje, la torre de vision, el drafter MTP y un conjunto de embeddings n-gram (`ngram-00010`), con un tamano de repositorio de 22,6 GB y un objetivo declarado de 32 GB o mas de memoria unificada en Apple Silicon.

El modelo base es un MoE disperso de la serie Qwen4, con arquitectura hibrida de atencion lineal y atencion dispersa y una ventana de contexto nativa de 1.000.000 de tokens segun la documentacion de Qwen. La cuantizacion reduce los pesos a 18,671 GiB en GPU y 16,263 GB en shards enrutados, manteniendo una divergencia KL media de 0,044292 frente a BF16 sobre WikiText-2, chat y texto reservado.

Su relevancia actual reside en que permite ejecutar un MoE multimodal de gran contexto en equipos con memoria unificada limitada, a costa de una perdida de precision medible y documentada por el autor.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (atencion lineal + atencion dispersa) del modelo base Qwen4-35B-A3B; cuantizacion STQ 4bpw |
| Parametros totales | 35B (segun el identificador del modelo base; no verificado en la ficha) |
| Parametros activos | A3B, aproximadamente 3B activos (segun el identificador del modelo base) |
| Longitud de contexto | 1.000.000 de tokens nativa (documentacion de Qwen4) |
| Tipos de cuantizacion | STQ 4bpw (pack Sushi); el autor publica tambien variantes de 3bpw y 2,25bpw |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (requiere `sushi` de beamivalice/sushi, formato PAIR1/SPEC1) |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de Qwen4-35B-A3B: un transformer de mezcla de expertos con atencion hibrida que combina atencion lineal con atencion dispersa, lo que reduce la huella de cache KV y acelera la inferencia en secuencias largas. Qwen indica que la arquitectura incorpora embeddings n-gram para mejorar la calidad sin coste adicional de computo ni memoria de acelerador. El modelo base es multimodal (pipeline image-text-to-text) e incluye un drafter MTP, lo que sugiere soporte de decodificacion especulativa en el propio modelo.

Esta ficha corresponde a la cuantizacion, no al entrenamiento del modelo base. Xylolabs convierte y cuantiza los pesos de Qwen/Qwen4-35B-A3B (revision `e45bb9529f`) con Sushi STQ a 4 bits por peso, preservando el tronco de lenguaje, la torre de vision, el drafter MTP y diez ficheros n-gram (`ngram-00000` a `ngram-00009`) que deben descargarse del repositorio original y verificarse con `ngram-upstream.sha256`. No se dispone de datos sobre el corpus de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generacion de texto y razonamiento conversacional en el modelo base Qwen4-35B-A3B.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`), con torre de vision incluida en el pack.
- Contexto nativo de hasta 1.000.000 de tokens, segun la documentacion de Qwen4.
- Capacidades agenticas de largo horizonte declaradas por Qwen para la serie Qwen4 (tareas sostenidas y flujos de trabajo prolongados).
- Generacion de codigo, incluido desarrollo frontend y herramientas creativas, segun la documentacion del modelo base.
- Razonamiento con niveles de esfuerzo de thinking diferenciados (documentacion de Qwen4); el pack no detalla la implementacion concreta de las etiquetas think.
- Decodificacion especulativa mediante el drafter MTP incluido.
- Soporte de tool calling: no disponible en la informacion proporcionada para esta cuantizacion concreta.

## Casos de uso
- Asistente local en Apple Silicon: el pack esta pensado para equipos con 32 GB o mas de memoria unificada; con 18,671 GiB de pesos en GPU cabe en un Mac de gama alta y permite inferencia sin conexion con `sushi serve`.
- Analisis de documentos extensos: la ventana nativa de 1.000.000 de tokens del modelo base permite cargar informes, contratos o bases de codigo completas en una sola pasada, con menor huella de cache KV gracias a la atencion lineal.
- Procesamiento de imagenes y texto combinados: la torre de vision incluida permite tareas de descripcion, extraccion de informacion de capturas o revision de interfaces a partir de imagenes.
- Desarrollo frontend asistido: el modelo base declara mejoras en codigo para entregables visuales y creativos; la cuantizacion permite iterar en local sin depender de la nube.
- Agentes de largo horizonte en local: el contexto de un millon de tokens y el drafter MTP facilitan tareas multi-paso con historial largo, aunque el rendimiento agentico degradado por la cuantizacion debe validarse.
- Evaluacion e investigacion de cuantizacion: el autor publica divergencia KL y acuerdo top-1 frente a BF16, lo que permite usar este pack como referencia reproducible en estudios de compresion de MoE.
- Despliegue en entornos con memoria restringida: las variantes de 3bpw y 2,25bpw del mismo autor ofrecen alternativas cuando 18,671 GiB no caben, con perdida de precision documentada.

## Benchmarks y rendimiento
El autor publica metricas de fidelidad frente a BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Pack | Pesos GPU | Shards enrutados | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Texto reservado KL / top-1 |
|---|---:|---:|---:|---|---|---|
| Xylolabs 4bpw | 18,671 GiB | 16,263 GB | 0,044292 | 0,053673 / 90,27% | 0,025427 / 92,50% | 0,053775 / 88,80% |
| Xylolabs 3bpw | 14,919 GiB | 12,235 GB | 0,072025 | 0,089854 / 87,72% | 0,042563 / 90,48% | 0,083656 / 86,00% |
| Xylolabs 2,25bpw | 12,106 GiB | 9,215 GB | 0,130726 | 0,161252 / 83,91% | 0,084552 / 87,54% | 0,146374 / 80,66% |

El autor advierte que los packs por debajo de 4,5 bpw estan pensados para entornos con memoria limitada. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- Memoria unificada: objetivo declarado de 32 GB o mas en Apple Silicon; pesos GPU de 18,671 GiB y shards enrutados de 16,263 GB.
- GPU recomendadas: no disponible para CUDA; el pack esta orientado a Apple Silicon con `sushi`.
- Cabe en consumer GPU: no disponible; el autor no documenta ejecucion en GPUs NVIDIA o AMD.
- Opciones de despliegue: `sushi serve` (beamivalice/sushi, formato Qwen4 STQ PAIR1/SPEC1) sobre Apple Silicon; el modelo base es compatible con Transformers, vLLM, SGLang y TokenSpeed, pero la cuantizacion STQ no declara compatibilidad con esos motores.
- Latencia y throughput: no disponibles.
- Nota de despliegue: es necesario descargar el pack y ademas los ficheros `model-00001` a `model-00010` del repositorio Qwen/Qwen4-35B-A3B (revision `e45bb9529f2e6c3f4c2c91984926a3e1619f296d`), renombrarlos a `ngram-00000..00009` y verificar su SHA-256 antes de servir.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw | 35B totales, ~3B activos | 1.000.000 tokens (modelo base) | STQ 4bpw, safetensors, `sushi` | apache-2.0 | Hugging Face, 229 descargas |
| Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw | 35B totales, ~3B activos | 1.000.000 tokens (modelo base) | STQ 3bpw, safetensors, `sushi` | apache-2.0 | Hugging Face |
| Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw | 35B totales, ~3B activos | 1.000.000 tokens (modelo base) | STQ 2,25bpw, safetensors, `sushi` | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales, ~3B activos | 1.000.000 tokens | BF16, Transformers, vLLM, SGLang | apache-2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo autor y al modelo base, unicas alternativas con datos en la informacion proporcionada. No hay datos de modelos comparables de otros fabricantes.

## Limitaciones y advertencias
- La cuantizacion a 4bpw introduce divergencia medible: KL media de 0,044292 y acuerdo top-1 del 88,80% en texto reservado frente a BF16; no es equivalente al modelo original.
- El autor indica que los packs por debajo de 4,5 bpw estan destinados a entornos con memoria limitada y no a maxima fidelidad.
- Requiere la herramienta `sushi` y Apple Silicon; no se documenta soporte para vLLM, SGLang, llama.cpp, Ollama ni TGI con este formato.
- El proceso de despliegue exige descargar y renombrar ficheros n-gram del repositorio upstream y verificar checksums; un error en este paso impide cargar el modelo.
- La ficha no declara idiomas soportados; el multilingueismo debe verificarse empíricamente.
- El conteo de parametros (35B totales, ~3B activos) proviene del identificador del modelo base y no esta verificado en la ficha.
- No hay datos de sesgos ni de tasas de alucinacion especificos de esta cuantizacion.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar los terminos del modelo base Qwen/Qwen4-35B-A3B y del repositorio beamivalice/sushi.
- El rendimiento agentico y de tool calling no esta validado en la informacion disponible para esta variante cuantizada.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta Sushi: https://github.com/beamivalice/sushi
- Guia de ejecucion de Model Zoo: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-sushi-stq-4bpw/
- Variante 3bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw
- Variante 2.25bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw
- Repositorio de referencia de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Ficha de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
