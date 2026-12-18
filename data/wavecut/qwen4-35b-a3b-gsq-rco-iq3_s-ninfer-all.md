# WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer.all

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) de 35.000 millones de parametros totales, con unos 3.000 millones activos por token, desarrollado por el equipo Qwen de Alibaba. Emplea una arquitectura hibrida de 40 capas: 30 capas Gated DeltaNet (atencion lineal) y 10 capas de atencion dispersa (QSA), con 256 expertos enrutados por capa, de los que se activan 8 mas un experto compartido. Incluye tambien una torre de vision, un bloque MTP (multi-token prediction) y una tabla de embeddings de n-gramas hasheada.

La ficha corresponde a un artefacto cuantizado publicado por WaveCut sobre el GGUF de ISTA-DASLab: una cuantizacion GSQ-RCO en formato IQ3_S con un promedio de 3,50 bits por peso, orientada a ejecutarse en GPUs de consumo como la RTX 3090. El artefacto esta empaquetado para NInfer-all, un fork del motor de inferencia NInfer, e incluye la torre de vision, el bloque MTP y el drafter DFlash2 de RadixArk.

Su relevancia radica en que demuestra que un MoE de 35.000 millones de parametros con vision y decodificacion especulativa puede ejecutarse en hardware de gama alta de consumo mediante cuantizacion agresiva por tensor y un motor de inferencia especializado. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 30 capas Gated DeltaNet + 10 capas de atencion dispersa (QSA), 40 capas en total |
| Parametros totales | 35.000 millones (aproximado, segun el nombre del modelo) |
| Parametros activos | ~3.000 millones por token (8 de 256 expertos enrutados + 1 compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S promedio (3,50 bits/peso); por tensor: IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0, BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3, libreria `ninfer`) |

## Arquitectura y entrenamiento

El modelo combina dos mecanismos de atencion: 30 capas Gated DeltaNet, un mecanismo de atencion lineal con estado recurrente, y 10 capas de atencion dispersa QSA. El bloque MoE reparte cada capa entre 256 expertos enrutados, activando 8 por token mas un experto compartido, lo que reduce el coste computacional a unos 3.000 millones de parametros activos. Ademas incorpora una tabla de embeddings de n-gramas hasheada (PLE), una torre de vision para entrada image-text-to-text y un bloque MTP con cabeza de propuesta para decodificacion especulativa.

La cuantizacion GSQ-RCO del GGUF base asigna a cada tensor un tipo ggml bajo un presupuesto de tamano. En este artefacto se conservan los bloques ggml byte a byte, salvo las matrices de hiperconexion, que se recuantizan a Q8_0. Los expertos enrutados usan mayoritariamente IQ3_S (27 de 40 capas en gate/up y 37 en down), con capas concretas en IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S e IQ3_XXS. Los expertos compartidos, los routers y las proyecciones PLE se mantienen en BF16 o Q8_0. El bloque MTP se actualizo el 7 de diciembre de 2026 con los pesos publicados por Qwen ese dia. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35.000 millones de parametros con ~3.000 millones activos.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) gracias a la torre de vision incluida en el artefacto.
- Decodificacion especulativa mediante el bloque MTP con cabeza de propuesta y el drafter DFlash2 de RadixArk.
- Atencion lineal (Gated DeltaNet) en 30 de las 40 capas, orientada a eficiencia en contextos largos.
- Atencion dispersa (QSA) en 10 capas para recuperacion precisa de informacion.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en RTX 3090: el artefacto esta disenado y probado para ejecutarse en una RTX 3090 con cuantizacion IQ3_S (3,50 bits/peso), lo que permite desplegar un MoE de 35.000 millones de parametros en 24 GB de VRAM.
- Asistente multimodal en escritorio: la inclusion de la torre de vision permite construir un asistente local que responde preguntas sobre imagenes sin depender de APIs externas.
- Generacion de texto acelerada con decodificacion especulativa: el bloque MTP y el drafter DFlash2 reducen la latencia por token al proponer y verificar borradores, adecuado para aplicaciones interactivas.
- Procesamiento de documentos largos: las 30 capas Gated DeltaNet de atencion lineal reducen el coste computacional en secuencias largas, util para resumen y extraccion sobre documentos extensos.
- Investigacion en cuantizacion de MoE: el artefacto documenta tipo por tipo cada tensor (IQ1_M a Q8_0), lo que lo convierte en una referencia para estudiar el impacto de la precision mixta en modelos de mezcla de expertos.
- Evaluacion de motores de inferencia: al requerir NInfer-all (no compatible con NInfer upstream), sirve para probar el soporte de formatos `gguf_*`, bloques en sitio y decodificacion especulativa en ese fork.
- Despliegue en contenedor: la imagen `ghcr.io/iamwavecut/ninfer-all` permite ejecutar el artefacto en entornos Docker sin compilar el motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 54,2 GB, pero el artefacto IQ3_S a 3,50 bits/peso sobre 35.000 millones de parametros ronda los 15-16 GB de pesos; con la torre de vision, el bloque MTP y el drafter DFlash2, se estima un uso de 18-22 GB en inferencia.
- GPU recomendada: RTX 3090 (24 GB), segun la etiqueta `rtx-3090` de la model card.
- Cabe en GPU de consumo: si, en RTX 3090 y GPUs con 24 GB o mas de VRAM; no cabe en GPUs de 16 GB o menos con esta cuantizacion.
- Opciones de despliegue: exclusivamente NInfer-all (fork de `iamwavecut/ninfer-all`, rama `master`), desde sus releases o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Los builds de NInfer upstream rechazan el archivo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B GSQ-RCO GGUF (ISTA-DASLab) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face (GGUF base) |
| Este artefacto (WaveCut, IQ3_S, NInfer v3) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face, solo con NInfer-all |

Los tres comparten arquitectura y pesos base; la diferencia esta en el formato y el motor: el original en pesos sin cuantizar, el de ISTA-DASLab en GGUF generico y este en un artefacto NInfer v3 con bloques ggml en sitio y soporte de MTP y DFlash2.

## Limitaciones y advertencias

- Compatibilidad restringida: el archivo solo funciona con NInfer-all; los builds de NInfer upstream lo rechazan porque la familia del modelo y los formatos `gguf_*` solo existen en el fork.
- Cuantizacion agresiva: los expertos enrutados usan IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS e IQ3_S, lo que puede degradar la calidad frente a pesos BF16, especialmente en razonamiento y matematicas.
- Bloque MTP actualizado: los archivos descargados antes del 7 de diciembre de 2026 contienen el bloque MTP antiguo y deben descargarse de nuevo; el ID del artefacto es nuevo, por lo que las caches de contexto en disco y los perfiles de expertos previos se reinician.
- Idiomas soportados no documentados en la informacion disponible.
- Sin datos de benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; aplican los riesgos habituales de un modelo de lenguaje cuantizado.
- Licencia Apache 2.0: permite uso comercial, pero el artefacto depende de un fork mantenido por un autor individual que solicita patrocinio para costear las GPU; conviene evaluar el riesgo de mantenimiento a largo plazo.
- Longitud de contexto no disponible, lo que impide garantizar el comportamiento en secuencias largas.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer.all
- GGUF base (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit de compatibilidad: https://github.com/iamwavecut/ninfer-all/commit/bd95713857
- Release 2026-12-06.2: https://github.com/iamwavecut/ninfer-all/tree/2026-12-06.2
- NInfer upstream: https://github.com/Neroued/ninfer
- Commit de actualizacion del bloque MTP: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Contacto del autor: https://selit.ski/#contact
- Papers referenciados en los tags: arxiv:2604.18556 y arxiv:2605.00649
