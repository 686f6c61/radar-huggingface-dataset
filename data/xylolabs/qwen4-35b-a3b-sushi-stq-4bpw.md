# Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw

## Resumen

Qwen4-35B-A3B-Sushi-STQ-4bpw es una cuantizacion de 4 bits por peso (4 bpw) del modelo multimodal Qwen4-35B-A3B, publicada por Xylolabs el 5 de diciembre de 2026. El modelo base, desarrollado por el equipo Qwen, es un transformer de mezcla de expertos (MoE) con 35 000 millones de parametros totales y aproximadamente 3000 millones de parametros activos, que procesa tanto texto como imagenes (pipeline image-text-to-text). La version cuantizada emplea el formato Sushi STQ (PAIR1/SPEC1) de Xylolabs y conserva el tronco de lenguaje, la torre de vision, el borrador MTP y los embeddings n-gram (ngram-00010 incluido).

El modelo resulta relevante porque el Qwen4 base tiene una ventana de contexto nativa de 1 000 000 de tokens, gracias a una arquitectura hibrida de atencion lineal y atencion dispersa con embeddings n-gram, y esta cuantizacion reduce su huella de pesos a 18,671 GiB (frente al BF16) para que pueda ejecutarse en equipos Apple Silicon con 32 GB o mas de memoria unificada. Es, por tanto, una opcion practica para despliegues locales en portatiles y estaciones Apple, manteniendo una fidelidad alta frente a BF16: una divergencia KL media de 0,044292 y una tasa de coincidencia top-1 del 88,80 % en texto retenido segun las mediciones del autor. Se publica bajo licencia Apache-2.0 y lleva 293 descargas en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion lineal + atencion dispersa, embeddings n-gram) con torre de vision y borrador MTP |
| Parametros totales | 35B (segun nomenclatura del modelo base; no verificado) |
| Parametros activos | 3B (segun nomenclatura A3B; no verificado) |
| Longitud de contexto | 1 000 000 tokens (nativa del modelo base) |
| Tipos de cuantizacion | 4 bpw; formato Sushi STQ (PAIR1/SPEC1) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (pack de ~22,6 GB; pesos en GPU 18,671 GiB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es el Qwen4 MoE, descrito en la model card del modelo base como un hibrido de atencion lineal y atencion dispersa, orientado a secuencias largas. Esta combinacion reduce el coste de inferencia y la huella de la cache KV, lo que permite la ventana nativa de 1 000 000 de tokens. Ademas incorpora embeddings n-gram (mejora de calidad sin coste extra de computo ni memoria) y una torre de vision para entrada multimodal, junto con un borrador MTP (multi-token prediction) para decodificacion especulativa.

La cuantizacion STQ de Sushi produce un pack que incluye el tronco de lenguaje, la torre de vision, el borrador MTP y el fichero ngram-00010; los ficheros ngram-00000 a ngram-00009 deben descargarse del repositorio upstream Qwen/Qwen4-35B-A3B (revision e45bb9529f2e6c3f4c2c91984926a3e1619f296d) y renombrarse antes de servir. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni metodos de alineamiento (RLHF/DPO) en la informacion proporcionada para la cuantizacion; la model card del base menciona post-entrenamiento sin detallar volumen.

## Capacidades

- Generacion de texto conversacional en pipeline image-text-to-text.
- Entrada multimodal: procesamiento de imagenes junto con texto (torre de vision incluida en el pack).
- Ventana de contexto larga: hasta 1 000 000 tokens nativos en el modelo base.
- Razonamiento agéntico de largo horizonte, segun las notas del modelo base (Qwen4 esta orientado a asistencia de conocimiento y tareas sostenidas).
- Generacion de codigo, con enfasis del modelo base en desarrollo frontend, modelado 3D y desarrollo de juegos.
- Decodificacion especulativa mediante borrador MTP incluido en el pack.
- Modo de pensamiento (thinking) con niveles de esfuerzo regulables, segun la documentacion del modelo base.
- Tool calling y function calling: no confirmado en la informacion disponible para esta cuantizacion; la API oficial Qwen Cloud menciona herramientas integradas para el modelo base.
- Idiomas: no disponibles (no se listan en la model card de la cuantizacion).
- Audio: no disponible.

## Casos de uso

- Asistencia local en portatiles Apple Silicon: con 18,671 GiB de pesos en GPU y aproximadamente 32 GB de memoria unificada, el modelo puede ejecutarse con `sushi serve` en un Mac con Apple Silicon, sirviendo directamente un pack de pares PAIR1/SPEC1 sin depender de la nube.
- Analisis de documentos largos: una ventana nativa de 1 000 000 tokens permite resumir, buscar y razonar sobre libros completos, expedientes o bases de codigo extensas en una sola pasada, algo poco frecuente en modelos ejecutables en cliente.
- Flujos de trabajo multimodales: con la torre de vision incluida, puede responder preguntas sobre capturas de pantalla, diagramas o fotografias y vincularlas con texto de entrada.
- Impacto minimo en texto generado: la fidelidad frente a BF16 (tasa de coincidencia top-1 del 92,50 % en chat) hace viable sustituir el modelo de 16 bits por esta cuantizacion en pipelines de generacion conversacional sin reentrenar.
- Desarrollo de software asistido: el modelo base enfatiza codigo para entregables visuales (frontend, 3D, juegos); esta version permite iterar sobre prototipos localmente sin enviar codigo propietario a terceros.
- Prototipado de agentes: el borrador MTP incluido acelera la decodificacion especulativa, que resulta util en bucles de agente con muchas llamadas cortas y repetidas.
- Evaluacion de modelos cuantizados: la publicacion de metricas KL y top-1 por tipo de tarea (WikiText-2, chat y texto retenido) permite usar este pack como referencia de calidad frente a los packs de 3 bpw y 2,25 bpw del mismo autor.

## Benchmarks y rendimiento

La model card reporta divergencia KL frente a BF16 en tres conjuntos (WikiText-2, chat y texto retenido). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Pack | Pesos en GPU | Shards enrutados | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Texto retenido KL / top-1 |
|---|---:|---:|---:|---|---|---|
| Xylolabs 4bpw (este modelo) | 18,671 GiB | 16,263 GB | 0,044292 | 0,053673 / 90,27 % | 0,025427 / 92,50 % | 0,053775 / 88,80 % |
| Xylolabs 3bpw | 14,919 GiB | 12,235 GB | 0,072025 | 0,089854 / 87,72 % | 0,042563 / 90,48 % | 0,083656 / 86,00 % |
| Xylolabs 2,25bpw | 12,106 GiB | 9,215 GB | 0,130726 | 0,161252 / 83,91 % | 0,084552 / 87,54 % | 0,146374 / 80,66 % |

Los tres packs se marcan como "por debajo de 4,5 bpw" y pensados para entornos con memoria limitada.

## Requisitos de hardware

- VRAM/memoria unificada: por los pesos en GPU (18,671 GiB) mas cache KV y overhead, el objetivo declarado es 32 GB o mas de memoria unificada en Apple Silicon.
- GPU Apple Silicon recomendadas: equipos Mac con 32 GB o mas (por ejemplo, MacBook Pro o Mac Studio de gama alta); el autor fija ese suelo como requisito.
- GPU NVIDIA: no hay informacion disponible en la fuente sobre ejecucion en CUDA; el pack requiere el servidor `sushi` (beamivalice/sushi), orientado a Apple Silicon.
- Despliegue: `sushi serve` con el pack descargado mas los ficheros ngram-00000 a ngram-00009 del repositorio Qwen/Qwen4-35B-A3B (revision e45bb9529f) y verificacion con `shasum -a 256 -c ngram-upstream.sha256`. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI para este formato concreto; la model card del base cita Transformers, vLLM, SGLang y TokenSpeed para el modelo sin cuantizar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad vs BF16 (KL media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen4-35B-A3B Sushi-STQ 4bpw (este) | 35B MoE | 1M | 0,044292 | Apache-2.0 | Hugging Face, 18,671 GiB en GPU |
| Xylolabs Qwen4-35B-A3B Sushi-STQ 3bpw | 35B MoE | 1M | 0,072025 | Apache-2.0 | Hugging Face, 14,919 GiB en GPU |
| Xylolabs Qwen4-35B-A3B Sushi-STQ 2.25bpw | 35B MoE | 1M | 0,130726 | Apache-2.0 | Hugging Face, 12,106 GiB en GPU |
| Qwen/Qwen4-35B-A3B (BF16, base) | 35B MoE | 1M | referencia | Apache-2.0 (modelo base) | Hugging Face, formato Transformers/vLLM/SGLang |

No se dispone en la informacion proporcionada de comparativas con modelos de otros proveedores de tamano o tararea equivalentes.

## Limitaciones y advertencias

- Es una cuantizacion de 4 bits: existe perdida de calidad frente a BF16 (KL media 0,044292; top-1 del 88,80 % en texto retenido), por lo que tareas muy sensibles a la fidelidad exacta deben validarse antes de produccion.
- Requiere el servidor `sushi` (beamivalice/sushi, STQ PAIR1/SPEC1) en Apple Silicon; no es un artefacto de pesos estandar de Transformers ni de llama.cpp, por lo que su portabilidad a otras plataformas no esta garantizada.
- El pack no es autocontenido: el fichero ngram-00010 viene incluido, pero ngram-00000 a ngram-00009 deben descargarse del repositorio Qwen/Qwen4-35B-A3B y renombrarse, con verificacion de checksums SHA-256.
- Los idiomas soportados no se listan en la model card; el autor no documenta cobertura multilingue para el pack (el modelo base, segun notas Qwen, si es multilingue, pero no se detalla).
- La nota del autor advierte que los packs por debajo de 4,5 bpw estan pensados para entornos con memoria limitada, con el coste de calidad asociado.
- No hay informacion sobre tool calling, agentes o modo thinking en el pack cuantizado; debe verificarse con pruebas propias.
- El recuento de parametros (35B totales, 3B activos) procede de la nomenclatura del modelo base y no ha sido verificado.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base tambien es Apache-2.0; revisar las notas del modelo base sobre terminos de la API Qwen Cloud si se opta por esa via.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) para este pack.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Pack 3bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw
- Pack 2.25bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-sushi-stq-4bpw/
- Servidor sushi: https://github.com/beamivalice/sushi
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BLOG Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (overview del modelo base): https://www.qwencloud.com/models/qwen4-35b-a3b
- Snippets de ejecucion y BENCHMARKS.md incluidos en la model card del repositorio.
