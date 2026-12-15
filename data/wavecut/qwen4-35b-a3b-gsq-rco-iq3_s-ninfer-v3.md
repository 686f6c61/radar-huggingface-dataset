# WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-v3

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y unos 3.000 millones activos por token, desarrollado por Qwen (Alibaba). Emplea una arquitectura hibrida de 40 capas: 30 capas Gated DeltaNet (atencion lineal recurrente) y 10 capas de atencion dispersa (QSA), con 256 expertos enrutados por capa, de los que se activan ocho mas un experto compartido, e incluye un modulo MTP (multi-token prediction) y una torre de vision.

Este artefacto concreto, publicado por WaveCut, es una cuantizacion mixta IQ3_S (3,50 bits por peso) generada con el metodo GSQ-RCO de ISTA-DASLab y empaquetada en formato v3 para NInfer-all, un fork de NInfer. El objetivo es ejecutar un MoE de 35B con capacidad de vision y decodificacion especulativa en una unica GPU de consumo, en concreto una RTX 3090 (24 GB de VRAM), algo que con pesos BF16 seria inviable.

Su relevancia radica en que combina tres tecnicas poco habituales: cuantizacion por tensor con presupuesto de tamano (RCO), decodificacion especulativa mediante el bloque MTP y un drafter DFlash2 de RadixArk, y un motor de inferencia especializado que multiplica los bloques ggml in situ. La licencia Apache 2.0 y las mas de 25.000 descargas lo situan como una opcion practica para despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 30 capas Gated DeltaNet + 10 capas de atencion dispersa (QSA), con bloque MTP y torre de vision |
| Parametros totales | 35B |
| Parametros activos | ~3B (8 expertos enrutados + 1 compartido de 256 por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S global (3,50 bpw) con precision mixta por tensor: IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0, BF16 y FP32 segun componente |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3, repo de 54,2 GB) |

## Arquitectura y entrenamiento

El modelo combina dos mecanismos de atencion en 40 capas: 30 capas Gated DeltaNet, un mecanismo de atencion lineal con estado recurrente que reduce el coste de contexto largo, y 10 capas de atencion dispersa (QSA). Cada capa MoE dispone de 256 expertos enrutados, de los que se activan ocho por token, mas un experto compartido. Ademas incorpora un embedding de n-gramas con hash (proyecciones PLE), una torre de vision para entrada image-text-to-text y un bloque MTP con cabeza de propuesta que permite decodificacion especulativa.

La cuantizacion proviene de ISTA-DASLab: GSQ cuantiza cada tensor de forma individual y RCO asigna a cada tensor un tipo ggml bajo una restriccion de tamano global. El artefacto de WaveCut preserva los bloques ggml byte a byte, salvo las matrices de hiperconexion, que se recuantizan a Q8_0. Los expertos enrutados usan IQ1_M a IQ3_S segun capa y proyeccion (gate/up IQ3_S en 27 de 40 capas; down IQ3_S en 37 de 40), los expertos compartidos Q8_0, y routers, normas y controles GDN en BF16/FP32. La cabeza de propuesta toma las 131.072 filas mas frecuentes de la cabeza de salida.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en un MoE de 35B con ~3B activos.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante la torre de vision incluida en el archivo.
- Decodificacion especulativa nativa: bloque MTP con cabeza de propuesta y drafter DFlash2 de RadixArk, que verifica los borradores contra la cabeza completa.
- Eficiencia en contexto largo gracias a las 30 capas Gated DeltaNet de atencion lineal.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en una RTX 3090: el artefacto esta disenado y probado para 24 GB de VRAM con 3,50 bits por peso, lo que permite ejecutar un MoE de 35B en hardware de consumo sin depender de la nube.
- Asistentes multimodales de escritorio: la torre de vision integrada permite responder preguntas sobre imagenes y capturas en flujos locales con privacidad de datos.
- Generacion de texto acelerada con decodificacion especulativa: el bloque MTP y el drafter DFlash2 reducen el numero de pasos de decodificacion, util en aplicaciones interactivas sensibles a la latencia.
- Procesamiento de documentos largos: las capas Gated DeltaNet mantienen coste reducido en secuencias extensas, adecuado para resumen y extraccion sobre documentos de muchas paginas (la longitud exacta de contexto no esta disponible).
- Experimentacion en investigacion sobre cuantizacion extrema: el artefacto sirve para evaluar el impacto de IQ1_M a IQ3_S por capa y proyeccion en la calidad de un MoE, comparando con el GGUF base de ISTA-DASLab.
- Prototipado de pipelines de vision-lenguaje en entornos con GPU unica: integrable mediante el motor NInfer-all o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~20-24 GB para el artefacto IQ3_S (3,50 bpw sobre 35B parametros, mas torre de vision, bloque MTP y drafter); el repo completo ocupa 54,2 GB en disco.
- GPU objetivo: RTX 3090 (24 GB), segun la propia model card; no se confirman otras GPU.
- GPU de datacenter (A100, H100): compatibles a nivel de VRAM, pero el artefacto solo funciona con NInfer-all, no con vLLM, llama.cpp, Ollama ni TGI.
- Motor de despliegue: exclusivamente NInfer-all (rama `master` de iamwavecut/ninfer-all), desde el commit `bd95713857` o la release `2026-12-06.2`; tambien via Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estandar de NInfer rechazan el archivo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-v3 | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face, solo NInfer-all | Cuantizacion IQ3_S con MTP y vision |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face | GGUF base del que deriva este artefacto |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | no disponible | Hugging Face | Pesos originales del modelo |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- Dependencia de motor: el archivo solo funciona con NInfer-all; NInfer estandar, llama.cpp, vLLM, Ollama y TGI no lo soportan.
- Cuantizacion agresiva: los expertos enrutados llegan a IQ1_M e IQ2_XXS en varias capas, lo que puede degradar la calidad frente al modelo original en tareas sensibles.
- Actualizacion del bloque MTP: los archivos descargados antes del 7 de diciembre de 2026 contienen el bloque antiguo y deben volver a descargarse; las caches de contexto en disco y los perfiles de expertos previos no son reutilizables.
- Riesgo de alucinacion y sesgos: no hay informacion publicada en la model card; debe asumirse el comportamiento tipico de un modelo de lenguaje sin evaluacion especifica.
- Idiomas soportados y longitud de contexto: no disponibles, lo que impide garantizar cobertura multilingue o ventanas concretas.
- Licencia Apache 2.0: permite uso comercial, pero el proyecto pide patrocinio para mantener los alquileres de GPU; no es una restriccion legal.
- Proyecto mantenido por un unico desarrollador (WaveCut) con financiacion incierta, lo que supone riesgo de continuidad para produccion.

## Enlaces

- https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-v3
- https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- https://huggingface.co/Qwen/Qwen4-35B-A3B
- https://github.com/iamwavecut/ninfer-all
- https://github.com/iamwavecut/ninfer-all/releases/latest
- https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-06.2
- https://github.com/iamwavecut/ninfer-all/commit/bd95713857
- https://github.com/Neroued/ninfer
- https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- https://arxiv.org/abs/2604.18556
- https://arxiv.org/abs/2605.00649
