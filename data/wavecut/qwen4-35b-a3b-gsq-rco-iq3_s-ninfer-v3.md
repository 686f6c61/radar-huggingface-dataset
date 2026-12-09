# WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-v3

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros desarrollado por el equipo Qwen de Alibaba, del que aqui se presenta un artefacto de cuantizacion especifico. La ficha describe el artefacto publicado por WaveCut en Hugging Face, un empaquetado en formato NInfer v3 del GGUF cuantizado a IQ3_S (3,50 bits por peso) que ISTA-DASLab preparo a partir del modelo original. No se trata, por tanto, del modelo base sin cuantizar, sino de una distribucion optimizada para inferencia en hardware de consumo.

El modelo original combina 40 capas (30 de Gated DeltaNet y 10 de atencion dispersa) con 256 expertos enrutados por capa, de los cuales se activan ocho mas un experto compartido por token, lo que resulta en unos 3.000 millones de parametros activos. Incorpora una torre de vision, un bloque MTP (multi-token prediction) y una tabla de embeddings n-gram con hashing. Esta arquitectura hibrida entre atencion lineal y dispersa busca reducir el coste computacional manteniendo capacidad de contexto largo.

La relevancia de este artefacto concreto reside en su empaquetado: un unico fichero de 16,98 GiB que incluye pesos cuantizados, torre de vision, bloque MTP, cabecera de propuesta y un drafter DFlash2 para decodificacion especulativa, pensado para ejecutarse en una RTX 3090 con el motor NInfer-all. Es una pieza de infraestructura de inferencia mas que un modelo nuevo, y su valor depende de ese ecosistema concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 30 capas Gated DeltaNet + 10 capas de atencion dispersa (QSA), con torre de vision y bloque MTP |
| Parametros totales | 35.000 millones (aproximado, segun denominacion del modelo) |
| Parametros activos | Aproximadamente 3.000 millones (8 de 256 expertos enrutados + experto compartido por token) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ3_S global (3,50 bits por peso) con precision mixta por tensor: IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0, BF16 y FP32 segun componente |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NInfer v3 (fichero unico `.ninfer` de 18.232.594.688 bytes / 16,98 GiB); derivado de GGUF |

## Arquitectura y entrenamiento

La arquitectura del modelo base es una mezcla de expertos con 40 capas: 30 capas de Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente) y 10 capas de atencion dispersa (QSA). Cada capa contiene 256 expertos enrutados, de los que se activan ocho por token junto con un experto compartido, dando lugar a unos 3.000 millones de parametros activos sobre 35.000 millones totales. El modelo incluye ademas una tabla de embeddings n-gram con hashing (componente PLE), una torre de vision para entrada image-text-to-text y un bloque MTP con cabecera de propuesta para decodificacion especulativa.

El artefacto aqui descrito no aporta informacion sobre el entrenamiento del modelo original: no se detalla el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. Lo que si documenta es el proceso de cuantizacion: GSQ cuantiza cada tensor individualmente y RCO asigna a cada tensor su tipo ggml bajo un presupuesto de tamano. Los expertos enrutados conservan sus bloques GGUF originales (mayoritariamente IQ3_S, con algunas capas en IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S e IQ3_XXS), los expertos compartidos van en Q8_0, las proyecciones de hiperconexion se recuantizan a Q8_0 y los enrutadores se guardan en BF16. La innovacion practica del artefacto es la integracion de un drafter DFlash2 de RadixArk (5 capas sobre caracteristicas de las capas 19, 23, 27, 31 y 35, 0,5 GiB en GPU) que permite decodificacion especulativa con `--spec dflash2`.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline declarado es image-text-to-text, con torre de vision en BF16 incluida en el artefacto.
- Procesamiento de imagen y video: el artefacto incorpora las configuraciones de preprocesador de imagen y video de la release.
- Codigo y matematicas: no hay datos especificos en la informacion disponible sobre el rendimiento en estas tareas.
- Decodificacion especulativa mediante el bloque MTP y el drafter DFlash2, que acelera la generacion al proponer tokens que la cabecera completa verifica.
- Embeddings n-gram con hashing (componente PLE) para enriquecer la representacion de tokens frecuentes; la tabla se distribuye por separado.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: el artefacto esta dimensionado para una RTX 3090 (tag `rtx-3090`), con 16,98 GiB de pesos que, junto con el drafter de 0,5 GiB y las activaciones, encajan en 24 GB de VRAM. Adecuado para desarrolladores que quieren ejecutar un MoE de 35B en hardware propio.
- Experimentacion con decodificacion especulativa: el bloque MTP y el drafter DFlash2 permiten medir el impacto del draft-and-verify sobre el throughput en un modelo MoE real.
- Procesamiento de documentos con imagen: al incluir torre de vision y preprocesadores de imagen y video, sirve para tareas de image-text-to-text como descripcion de capturas o extraccion de informacion de documentos escaneados.
- Investigacion sobre cuantizacion de precision mixta: el artefacto documenta tensor a tensor el tipo ggml asignado, lo que lo convierte en un caso de estudio reproducible para evaluar el impacto de IQ1_M a Q8_0 en distintas proyecciones.
- Despliegue de bajo coste en servidores con una sola GPU: al reducir un MoE de 35B a 3B activos y 3,5 bits por peso, permite servir cargas moderadas sin infraestructura multi-GPU.
- Evaluacion comparativa de motores de inferencia: util para contrastar NInfer-all frente a llama.cpp u otras implementaciones sobre los mismos pesos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16,98 GiB para los pesos del fichero `.ninfer`, mas 0,5 GiB del drafter DFlash2, mas la cache KV y activaciones; el objetivo declarado es una RTX 3090 de 24 GB.
- GPU recomendadas: RTX 3090 (objetivo del artefacto); previsiblemente tambien RTX 4090, A100 y H100, aunque no se documenta soporte explicito.
- Cabe en GPU de consumo: si, al menos en RTX 3090 segun el tag del autor; no se confirma para GPUs de 16 GB o menos.
- Opciones de despliegue: exclusivamente el motor NInfer-all (rama `master`, commit `bd95713857`, release 2026-12-06.2). Las builds estandar de NInfer rechazan el fichero, y no se indica compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor menciona el uso de decodificacion especulativa pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B | ~3B | No disponible | BF16 y otras | Apache 2.0 | Hugging Face (Qwen) |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B | ~3B | No disponible | GGUF IQ3_S (3,50 bpw) | Apache 2.0 | Hugging Face |
| Este artefacto (WaveCut, NInfer v3) | 35B | ~3B | No disponible | NInfer v3, precision mixta | Apache 2.0 | Hugging Face |
| Alternativas de otros fabricantes | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del motor NInfer-all: las builds estandar de NInfer rechazan el fichero, y no hay soporte documentado para llama.cpp, vLLM, Ollama ni TGI. Migrar a otro motor requiere volver al GGUF de ISTA-DASLab.
- La tabla n-gram no esta incluida en el fichero: debe descargarse por separado (WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3 o el GGUF de ISTA-DASLab) o el componente PLE no funcionara.
- El bloque MTP se actualizo el 7 de diciembre de 2026; las descargas anteriores contienen la version antigua y deben repetirse. La cache de contexto en disco y los perfiles de expertos guardados con el fichero anterior no son reutilizables.
- Cuantizacion agresiva en algunos tensores (IQ1_M e IQ2_XXS en capas concretas de los expertos): previsible perdida de calidad frente al modelo en BF16, aunque no se publican mediciones.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser una cuantizacion del modelo original, heredaria los del modelo base, que no se documentan aqui.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas soportados: no disponibles.
- Licencia Apache 2.0, que permite uso comercial, pero el artefacto depende de un ecosistema (NInfer-all) cuyo mantenimiento depende de financiacion externa segun el propio autor.
- El autor solicita patrocinio para costear las GPU de desarrollo, lo que introduce un riesgo de continuidad del proyecto.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-v3
- Modelo base GGUF (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla n-gram: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3
- Drafter DFlash2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio NInfer: https://github.com/Neroued/ninfer
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit requerido: https://github.com/iamwavecut/ninfer-all/commit/bd95713857
- Release 2026-12-06.2: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-06.2
- Commit del bloque MTP actualizado: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Paper GSQ (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper RCO (arXiv:2605.00649): https://arxiv.org/abs/2605.00649
- Contacto del autor: https://selit.ski/#contact
