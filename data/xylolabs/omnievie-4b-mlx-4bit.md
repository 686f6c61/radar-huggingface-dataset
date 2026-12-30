# Xylolabs/OmniEVIE-4B-MLX-4bit

## Resumen
OmniEVIE-4B-MLX-4bit es la version cuantizada a 4 bits en formato MLX del modelo OmniEVIE-4B, un modelo de recuperacion multimodal multi-vector desarrollado originalmente por Tencent IMA Product Center y Tencent Youtu Lab. Esta variante ha sido producida y publicada por Xylolabs (repositorio `Xylolabs/OmniEVIE-4B-MLX-4bit`) para ejecutarse sobre Apple Silicon mediante la libreria MLX, reduciendo el peso de los pesos de 9,090 GB (BF16 originales) a 3,363 GB. Segun la model card, mantiene el rendimiento de recuperacion con un 80,6 % de hit@1 en recuperacion texto-a-imagen sobre MSCOCO, frente al 79,5 % declarado para los pesos BF16 de Tencent.

El modelo base es un retriever unificado de 4,5 mil millones de parametros que combina vision, texto y video, disenado para tareas de feature-extraction con interaccion tardia (late-interaction) sobre embeddings multi-vector. Su relevancia actual radica en que, segun la model card original, ocupa el puesto 1 en el MMEB-Leaderboard (excluyendo audio) en 190 tareas y ofrece dos modos de operacion: completo, con tokens sin comprimir en 2048 dimensiones, y comprimido, con hasta 128 vectores de 64 dimensiones en int8 por documento.

Esta ficha documenta la variante MLX-4bit de Xylolabs. Los datos de arquitectura, entrenamiento y benchmarks del modelo base proceden de la model card reproducida por el autor de la cuantizacion; los datos propios de la cuantizacion (tamano, metricas de fidelidad y modo de ejecucion) proceden de Xylolabs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 con capas de atencion completa bidireccional; recuperacion multi-vector con proyeccion Prefix-MRL, clustering Ward espaciotemporal (ST-HAC) y puerta de saliencia de consulta aprendida (`query_gate.safetensors`) |
| Parametros totales | 4,5 B (modelo base OmniEVIE-4B, segun la model card original); no disponible el recuento exacto de la variante MLX |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 8K tokens (segun la model card: cabe en 16 GB de memoria unificada con 8K tokens) |
| Tipos de cuantizacion | 4 bits (MLX); existe tambien una variante de 8 bits publicada por el mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (cuantizacion MLX de 4 bits, 3,363 GB); el modelo base esta en BF16 |
| Tarea (pipeline) | feature-extraction |
| Tamano del repositorio | 3,4 GB |
| Modo de ejecucion | Apple Silicon mediante `mlx-vlm` y el paquete `omnievie-mlx` (v0.1.2 o superior) |

## Arquitectura y entrenamiento
OmniEVIE-4B se construye sobre Qwen3.5 e incorpora capas de atencion completa bidireccional, lo que permite representaciones contextuales de cada token tanto para consultas como para documentos. No es un modelo generativo: es un modelo de recuperacion orientado a produccion y evaluacion de embeddings, con un cabezal de proyeccion basado en Prefix-MRL que genera vectores multi-vector. Sobre esa representacion se aplican dos mecanismos propios: clustering Ward espaciotemporal (ST-HAC), que agrupa tokens espacial y temporalmente para soportar la modalidad de video y la compresion, y una puerta de saliencia de consulta aprendida (`query_gate.safetensors`), que pondera los tokens de la consulta en la puntuacion por interaccion tardia.

El modelo ofrece dos modos de recuperacion con el mismo checkpoint. El modo completo conserva todos los tokens en 2048 dimensiones sin compresion; el modo comprimido destila cada documento a un maximo de 128 vectores de 64 dimensiones en int8, con un maximo de 9 472 bytes por registro y aproximadamente 8,82 GiB por millon de registros. Segun la model card original, este ultimo modo recorre un millon de registros en 54,2 ms en un solo hilo de CPU y permite trazar cada resultado hasta la region de la pagina o el segundo del video. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La cuantizacion MLX-4bit de Xylolabs se ha evaluado midiendo la similitud coseno de los embeddings frente a los pesos FP32 de Tencent (0,9356 para tokens de consulta y 0,8860 para tokens de pagina en la variante de 4 bits).

## Capacidades
- Recuperacion multimodal unificada: texto-a-imagen, texto-a-documento, texto-a-video y combinaciones con contextos visuales.
- Interaccion tardia multi-vector (late-interaction) con puntuacion basada en maxsim entre vectores de consulta y documento.
- Dos modos de recuperacion por documento: modo completo (todos los tokens, 2048D) y modo comprimido (hasta 128 x 64D int8 por registro).
- Busqueda a gran escala: el modo comprimido permite barrer un millon de registros en decenas de milisegundos por hilo de CPU, segun la model card original.
- Localizacion de evidencia: trazabilidad de cada resultado hasta la region de la pagina o el segundo exacto del video.
- Soporte multimodal de imagen y video con agrupacion espacio-temporal (ST-HAC) para la parte visual.
- Extraccion de embeddings de consulta y documento, con soporte para lotes de consultas y documentos en la API de Python de `omnievie-mlx`.
- No se documentan capacidades de generacion de texto, razonamiento libre, codigo, matematicas ni tool calling; la tarea declarada es feature-extraction y el modelo no esta pensado como generador.

## Casos de uso
- Busqueda de documentos empresariales en paginas escaneadas: el modelo generaria embeddings de paginas completas y consultas textuales, devolviendo las paginas mas relevantes y la region exacta de la pagina donde aparece la evidencia.
- Recuperacion texto-a-imagen en catalogos y archivos digitales: permitiria localizar imagenes a partir de descripciones en lenguaje natural con un rendimiento declarado de 80,6 % hit@1 en MSCOCO.
- Localizacion de evidencia en videos: gracias al clustering espacio-temporal y la trazabilidad, se podria apuntar al segundo exacto de un clip donde ocurre un gesto o evento consultado.
- Busqueda a escala de millones de registros en infraestructura modestia: el modo comprimido (maximo 9 472 bytes por registro, 8,82 GiB por millon) permitiria desplegar un indice de un millon de documentos en una maquina con memoria estandar y barrido en 54,2 ms por hilo de CPU.
- Sistemas RAG multimodales sobre documentacion tecnica: los embeddings multi-vector servirian como capa de recuperacion previa a un modelo generador, aportando contexto visual y textual con ubicacion precisa.
- Aplicaciones locales en Apple Silicon: la cuantizacion a 4 bits (3,363 GB) permitiria ejecutar recuperacion multimodal en Macs con memoria unificada, con 8K tokens de contexto dentro de 16 GB.
- Evaluacion offline de recuperacion: el modelo puede usarse como generador de embeddings para medir nDCG@10 o hit@1 de corpus propios frente a modelos de referencia (ViDoRe V3, Wiki-SS-NQ, MSCOCO).

## Benchmarks y rendimiento
La model card de Xylolabs publica las siguientes metricas para las cuantizaciones MLX. La metrica "coseno" compara los embeddings con los pesos FP32 de Tencent.

| Cuantizacion | Tamano (GB) | ViDoRe V3 CS nDCG@10 | MSCOCO t2i hit@1 (%) | Wiki-SS-NQ hit@1 (%) | Coseno tokens consulta | Coseno tokens pagina |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 3,363 | 79,89 | 80,6 | 85,4 | 0,9356 | 0,8860 |
| Xylolabs MLX 8-bit | 5,147 | 80,10 | 80,2 | 85,6 | 0,9948 | 0,9526 |

Referencia citada en la model card: los pesos BF16 de Tencent (9,090 GB) alcanzan un 79,5 % de hit@1 en MSCOCO t2i.

Segun la model card original del modelo base, OmniEVIE-4B ocupa el puesto 1 en el MMEB-Leaderboard (excluyendo audio) en 190 tareas, con puntuaciones de 84,70 en Visual Doc, 52,97 en Text y 54,14 en Agent, y 60,68 en modo completo y 60,06 en modo comprimido. No se detallan en la informacion proporcionada los resultados por tarea de ese leaderboard ni benchmarks adicionales como MMLU, HumanEval o GSM8K, que no aplican a un modelo de feature-extraction.

## Requisitos de hardware
- La cuantizacion de 4 bits ocupa 3,363 GB de pesos; la de 8 bits, 5,147 GB.
- Segun la model card, un contexto de 8K tokens cabe en 16 GB de memoria unificada, lo que permite ejecutar el modelo en Macs Apple Silicon con 16 GB o mas.
- Ejecucion prevista en Apple Silicon mediante MLX; no se documenta soporte para GPU NVIDIA en esta variante.
- No se han publicado GPU recomendadas, latencias de inferencia ni throughput de embeddings por segundo en la informacion disponible.
- El modelo base (BF16, 9,090 GB) se puede ejecutar con el stack de Tencent; esta variante MLX no es directamente portable a vLLM, llama.cpp, Ollama ni TGI, segun la informacion disponible.
- La busqueda sobre indice comprimido se realiza en CPU: la model card original cita 54,2 ms para barrer un millon de registros en un solo hilo de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Rendimiento citado | Licencia |
|---|---|---:|---|---|---|
| Xylolabs/OmniEVIE-4B-MLX-4bit | 4,5 B (base) | 8K tokens | MLX 4-bit, 3,363 GB | MSCOCO t2i hit@1 80,6 %; ViDoRe V3 CS nDCG@10 79,89 | Apache 2.0 |
| Xylolabs/OmniEVIE-4B-MLX-8bit | 4,5 B (base) | 8K tokens | MLX 8-bit, 5,147 GB | MSCOCO t2i hit@1 80,2 %; ViDoRe V3 CS nDCG@10 80,10 | Apache 2.0 |
| tencent/OmniEVIE-4B | 4,5 B | 8K tokens | BF16, 9,090 GB | MSCOCO t2i hit@1 79,5 %; MMEB-Leaderboard #1 excluyendo audio | Apache 2.0 |

No se dispone en la informacion proporcionada de datos sobre otros retrievers multimodales comparables (por ejemplo, modelos de la familia ColPali o similares) ni de susmetricas en los mismos conjuntos, por lo que no se incluye una comparativa frente a ellos.

## Limitaciones y advertencias
- La cuantizacion a 4 bits degrada la fidelidad de los embeddings: la similitud coseno frente a FP32 es de 0,9356 en tokens de consulta y 0,8860 en tokens de pagina, lo que puede afectar a tareas de recuperacion fina sobre corpus muy especificos.
- El recuento de parametros y las capacidades descritas corresponden al modelo base OmniEVIE-4B; el recuento de la variante MLX no esta verificado en la informacion disponible.
- No se documentan los idiomas soportados; no hay garantia de buen rendimiento en castellano ni en otros idiomas distintos de los usados en los conjuntos de evaluacion.
- El modelo es de feature-extraction y no de generacion: no ofrece respuestas en lenguaje natural, razonamiento libre ni tool calling.
- La ventana de contexto de 8K tokens limita el tamano de los documentos o videos que se pueden codificar de una sola vez; los documentos mas largos requeriran troceado y agregacion externa.
- Los datos de rendimiento del leaderboard (puesto 1 en MMEB, 190 tareas) proceden de la model card original y no se han reproducido en la informacion proporcionada.
- Esta variante solo esta preparada para MLX y Apple Silicon; su uso en entornos Linux con GPU NVIDIA o en otros servicios de inferencia no esta documentado y requerira conversion o el uso del modelo base BF16.
- Riesgo de alucinacion no aplicable como tal por ser un modelo de embeddings, pero existe riesgo de emparejamientos erroneos cuando las consultas son ambiguas o los documentos tienen contenido visual muy denso.
- La licencia Apache 2.0 permite uso comercial, pero la model card incluye un aviso de terceros de Tencent; conviene revisar `LICENSE.txt` y `NOTICE` antes de redistribuir.
- En produccion conviene validar el rendimiento de la cuantizacion de 4 bits sobre el corpus propio frente a la de 8 bits y frente al modelo base.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/OmniEVIE-4B-MLX-4bit
- Variante de 8 bits: https://huggingface.co/Xylolabs/OmniEVIE-4B-MLX-8bit
- Modelo base: https://huggingface.co/tencent/OmniEVIE-4B
- Repositorio omnievie-mlx: https://github.com/XylolabsInc/omnievie-mlx
- Guia de ejecucion de Model Zoo: https://modelzoo.xylolabs.com/m/omnievie-4b-mlx-4bit/
- Codigo y CLI del modelo base: https://github.com/Tencent/OmniEVIE
- Informe tecnico: https://arxiv.org/abs/2611.32203
- Leaderboard MMEB: https://huggingface.co/spaces/TIGER-Lab/MMEB-Leaderboard
- Benchmarks del autor de la cuantizacion: https://huggingface.co/Xylolabs/OmniEVIE-4B-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/OmniEVIE-4B-MLX-4bit/blob/main/LICENSE.txt
- Avisos de terceros (Tencent): https://huggingface.co/Xylolabs/OmniEVIE-4B-MLX-4bit/blob/main/NOTICE
