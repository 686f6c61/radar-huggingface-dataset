# WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-all

## Resumen

Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-all es un artefacto de inferencia derivado de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y unos 3.000 millones de parametros activos, publicado originalmente por Qwen. El artefacto, preparado por el usuario WaveCut, es una reempaquetado en formato GGUF de la cuantizacion GSQ-RCO (3,50 bits por peso) realizada por ISTA-DASLab, adaptada para el motor NInfer-all, un fork de NInfer.

El modelo combina 40 capas (30 de Gated DeltaNet y 10 de atencion dispersa) con 256 expertos enrutados por capa, de los cuales se activan ocho mas un experto compartido por token, ademas de una torre de vision, una tabla de embeddings de n-gramas con hash y un bloque MTP (multi-token prediction) con cabecera de propuesta. El artefacto incluye tambien el borrador DFlash2 de RadixArk para decodificacion especulativa.

Su relevancia radica en que permite ejecutar un MoE multimodal de 35B en GPUs de consumo como la RTX 3090 gracias a la cuantizacion agresiva (IQ3_S en la mayoria de expertos), a costa de requerir un motor de inferencia especifico (NInfer-all) que ningun otro runtime soporta de forma nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 30 capas Gated DeltaNet + 10 capas de atencion dispersa (QSA), con torre de vision, bloque MTP y embeddings PLE por n-gramas |
| Parametros totales | 35B (aproximadamente) |
| Parametros activos | Aproximadamente 3B (8 expertos enrutados + 1 compartido de 256 por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0; media de 3,50 bits por peso; BF16 en router, key/value, indexer, n-gramas y proyecciones a/b de DeltaNet |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con bloques ggml propietarios del fork NInfer-all; matriz de hyper-connection en Q8_0) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con dos tipos de capa: 30 capas de Gated DeltaNet (una variante de attention linear recurrente) y 10 capas de atencion dispersa QSA. Cada capa de MoE dispone de 256 expertos enrutados, de los que se activan ocho mas un experto compartido por token, lo que da un ratio de activacion cercano al 10 % de los 35B totales. Ademas, el modelo incorpora una tabla de embeddings de n-gramas con hash (PLE) para comprimir el vocabulario de entrada, una torre de vision compatible con el pipeline image-text-to-text y un bloque MTP con cabecera de propuesta de 131.072 filas que acelera la generacion mediante decodificacion especulativa.

La cuantizacion GSQ-RCO asigna a cada tensor un tipo ggml bajo un presupuesto de tamano global. Los expertos enrutados se almacenan en formato expert-major (cada experto ocupa un rango contiguo de bytes) con tipos que van desde IQ1_M en una capa de gate/up hasta IQ3_S en la mayoria (27 capas gate/up, 37 down), pasando por IQ2_XXS, IQ2_XS, IQ2_S e IQ3_XXS en el resto. Los expertos compartidos estan en Q8_0, los routers en BF16 (reinterpretando los F32 originales sin perdida) y las proyecciones de hyper-connection en Q8_0. El artefacto incluye el bloque MTP actualizado el 7 de diciembre de 2026 a partir del commit `e45bb952` de Qwen y de la revision `cd2fc3d8` de ISTA-DASLab. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si se emplearon RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva con decodificacion especulativa via MTP (bloque de prediccion multi-token con cabecera de propuesta y borrador DFlash2).
- Razonamiento multimodal image-text-to-text mediante torre de vision integrada.
- Procesamiento de contexto largo gracias a las 30 capas de Gated DeltaNet y a las 10 capas de atencion dispersa.
- Mezcla de expertos con enrutamiento por token (8 de 256 expertos + 1 compartido), lo que reduce el coste computacional por token a unos 3B parametros activos.
- No se menciona soporte explicito de tool calling, function calling ni agentes multi-step en la informacion disponible.
- El pipeline declarado es `image-text-to-text`; no se documentan capacidades de audio.
- No se documentan capacidades multilingues especificas (idiomas: no disponible).

## Casos de uso

- Despliegue local de un MoE multimodal de 35B en una unica RTX 3090: el artefacto ocupa 18,2 GB en disco y esta optimizado para ejecutarse en GPU de 24 GB de VRAM con el motor NInfer-all, permitiendo generacion de texto e imagen a texto sin servidor remoto.
- Decodificacion especulativa acelerada: el bloque MTP con cabecera de propuesta de 131.072 filas y el borrador DFlash2 permiten predecir varios tokens por paso, reduciendo la latencia en tareas de generacion larga como resumenes o redaccion.
- Razonamiento sobre documentos con imagenes: la torre de vision integrada permite procesar capturas de pantalla, diagramas o documentos escaneados junto con texto en un mismo prompt.
- Evaluacion comparativa de cuantizaciones: el artefacto reutiliza los bloques ggml byte a byte del GGUF de ISTA-DASLab (salvo las matrices de hyper-connection), lo que permite medir el impacto de IQ3_S frente a cuantizaciones mayores sobre la misma arquitectura.
- Investigacion sobre attention linear hibrida: las 30 capas de Gated DeltaNet combinadas con 10 de atencion dispersa ofrecen un banco de pruebas para estudiar el equilibrio entre memoria de contexto y calidad en modelos MoE.
- Prototipado con el ecosistema NInfer-all: el artefacto depende del fork `iamwavecut/ninfer-all` (commit `bd95713857`), por lo que sirve para validar despliegues en Docker con `ghcr.io/iamwavecut/ninfer-all:cuda13.4` o `cuda12.9` (Pascal y Volta) y medir throughput en GPUs de consumo.
- Generacion de codigo y matematicas: al ser un modelo de 35B con 3B activos de la familia Qwen, puede emplearse para asistencia a la programacion en local, aunque no se documentan resultados de benchmarks que lo confirmen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 18,2 GB en disco a 3,50 bits por peso; cabe en una GPU de 24 GB de VRAM con overhead de contexto y el borrador DFlash2.
- GPU recomendadas: esta etiquetado explicitamente para RTX 3090; el fork NInfer-all ofrece imagenes Docker con CUDA 13.4 y CUDA 12.9 (esta ultima para Pascal y Volta).
- Compatibilidad con GPU de consumo: si, cabe en una RTX 3090 (24 GB) y presumiblemente en otras GPUs de 24 GB o mas; no se documenta comportamiento en GPUs de 16 GB o menos.
- Opciones de despliegue: unicamente NInfer-all (fork de `iamwavecut/ninfer-all`, rama `master`, commit `bd95713857`, release `2026-12-06.2`). El NInfer upstream rechaza este archivo porque la familia del modelo y los formatos `gguf_*` existen solo en el fork. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el uso de MTP y del borrador DFlash2 sugiere aceleracion por decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-all (este) | 35B / ~3B | no disponible | apache-2.0 | NInfer-all (fork) | Hugging Face, 45.431 descargas, 14 likes |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / ~3B | no disponible | no disponible (el artefacto declara apache-2.0) | GGUF generico (NInfer upstream y otros) | Hugging Face, modelo base de este artefacto |
| Qwen/Qwen4-35B-A3B | 35B / ~3B | no disponible | no disponible | Transformers y otros | Hugging Face, modelo original de Qwen |

La comparativa se limita a las tres variantes de la misma familia presentes en la informacion proporcionada; no se dispone de datos de rendimiento ni de contexto para comparar con modelos de otros proveedores.

## Limitaciones y advertencias

- Dependencia estricta de NInfer-all: el NInfer upstream y otros runtimes (llama.cpp, vLLM, Ollama, TGI) rechazan el archivo, ya que los formatos `gguf_*` y la familia del modelo solo existen en el fork. Sin el commit `bd95713857` o posterior no se puede cargar.
- Cuantizacion muy agresiva: IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S e IQ3_XXS en numerosas capas de expertos pueden degradar la calidad frente al modelo en BF16 o cuantizaciones mayores; no hay benchmarks que cuantifiquen la perdida.
- Fecha y estado del bloque MTP: el bloque se actualizo el 7 de diciembre de 2026; los archivos descargados antes contienen la version antigua y deben volver a descargarse. Las cachés de contexto en disco o perfiles de experto generados con el archivo anterior no son compatibles con el nuevo id de artefacto.
- Hyper-connection re-cuantizada: las matrices de hyper-connection se han re-cuantizado a Q8_0 (el resto de bloques se conservan byte a byte), lo que introduce una diferencia respecto al GGUF original.
- Licencia: el artefacto declara apache-2.0, pero el modelo base y el GGUF de ISTA-DASLab no tienen licencia explicitada en la informacion disponible; conviene verificar los terminos de la familia Qwen4 antes de uso comercial.
- Idiomas y contexto: no disponibles; no se puede garantizar cobertura multilingue ni una ventana de contexto concreta.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones publicadas que lo acoten.
- Proyecto mantenido por un autor individual: la model card indica que NInfer-all depende de financiacion personal para alquilar GPUs, lo que supone un riesgo de continuidad del mantenimiento.
- Sesgos: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-all
- Modelo base (GGUF de ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del bloque MTP actualizado: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit del motor: https://github.com/iamwavecut/ninfer-all/commit/bd95713857
- Release del motor: https://github.com/iamwavecut/ninfer-all/tree/2026-12-06.2
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Repositorio NInfer upstream: https://github.com/Neroued/ninfer
- Papers citados en los tags: arxiv:2604.18556 y arxiv:2605.00649 (no se dispone de sus titulos)
- Contacto del autor para patrocinio: https://selit.ski/#contact
