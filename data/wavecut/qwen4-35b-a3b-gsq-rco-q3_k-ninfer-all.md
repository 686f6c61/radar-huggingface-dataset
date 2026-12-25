# WaveCut/Qwen4-35B-A3B-GSQ-RCO-Q3_K-NInfer-all

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mixture of experts (MoE) desarrollado por Qwen, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Su arquitectura combina 40 capas: 30 de Gated DeltaNet y 10 de atencion dispersa (QSA), con 256 expertos enrutados por capa, de los que se activan ocho mas un experto compartido. Incluye ademas una torre de vision, un bloque MTP y un embedding de n-gramas con hash.

La ficha corresponde a un artefacto cuantizado de terceros: WaveCut publica una conversion para su fork NInfer-all del GGUF Qwen4-35B-A3B GSQ-RCO Q3_K de ISTA-DASLab, con 3,50 bits por peso (16,98 GiB como archivos). GSQ cuantiza cada tensor y RCO asigna a cada tensor su tipo ggml bajo un presupuesto de tamano; el artefacto conserva los bloques de las 40 capas y la cabeza de salida byte a byte y el motor multiplica los bloques in situ.

Es relevante para desarrolladores que quieran ejecutar un modelo multimodal de 35B en una GPU de consumo (el autor lo etiqueta para RTX 4090) con decodificacion especulativa mediante drafter MTP afinado y DFlash2, aunque con una dependencia fuerte de un motor no estandar: las builds de NInfer upstream rechazan este archivo y solo NInfer-all lo soporta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 capas (30 Gated DeltaNet, 10 atencion dispersa QSA), 256 expertos enrutados por capa, 8 activos mas 1 compartido, torre de vision, bloque MTP, embedding de n-gramas con hash |
| Parametros totales | 35B (Qwen4-35B-A3B) |
| Parametros activos | Aproximadamente 3B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GSQ-RCO Q3_K, 3,50 bits por peso. Expertos enrutados: Q2_0, Q2_K, Q3_K y Q5_K segun capa y proyeccion; expertos compartidos Q8_0; proyecciones QSA Q8_0 y BF16; proyecciones Gated DeltaNet Q8_0 y BF16; cabeza de salida Q6_K; tabla de tokens BF16; cabeza de propuesta con 131.072 filas de la cabeza de salida en bloques Q6_K |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, empaquetado como artefacto NInfer v3 (libreria `ninfer`), tamano del repo 18,2 GB |

## Arquitectura y entrenamiento

El modelo es un transformer MoE hibrido en el que la mayoria de las capas (30 de 40) son de Gated DeltaNet, un mecanismo de estado lineal con compuertas, y las 10 restantes usan atencion dispersa (QSA) con indexador BF16. Cada capa de mezcla de expertos tiene 256 expertos enrutados, de los que ocho mas un experto compartido se activan por token, lo que explica la ratio de ~35B totales frente a ~3B activos. Se anaden una torre de vision (el pipeline es `image-text-to-text`), un bloque MTP (multi-token prediction) para decodificacion especulativa y un embedding de n-gramas con hash.

No se dispone en la informacion facilitada de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni uso de RLHF o DPO. Respecto a la cuantizacion, GSQ aplica cuantizacion global escalar por tensor y RCO (budget-constrained assignment) reparte tipos ggml por tensor bajo un presupuesto de tamano total; el reparto resultante de este artefacto deja los expertos enrutados de gate y up en Q2_0 en 2 capas, Q2_K en 17, Q3_K en 20 y Q5_K en 1, y los de down en Q2_0 en 1, Q2_K en 8 y Q3_K en 31. Incorpora drafters nuevos: una cabeza MTP afinada y DFlash2 de OceanZ (frente a la version IQ3_S, que usa el bloque MTP de Qwen del 2026-12-07 y DFlash2 de RadixArk).

## Capacidades

- Generacion de texto y razonamiento de tipo modelo fronterizo, con modo de esfuerzo configurable (`xhigh` en las evaluaciones citadas).
- Capacidad multimodal de imagen a texto: la arquitectura incluye torre de vision y el pipeline declarado es `image-text-to-text`.
- Razonamiento matematico y cientifico (AIME25, GPQA-Diamond).
- Generacion de codigo y tareas de ingenieria de software (LiveCodeBench v6, DeepSWE 1.1).
- Decodificacion especulativa: soporta drafters, tanto manuales como automaticos, mediante la cabeza MTP y DFlash2.
- Soporte de metadatos `mtp`, `dflash2` y `mixed-precision` orientados a acelerar la inferencia.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local multimodal en una RTX 4090: el artefacto ocupa 16,98 GiB, de modo que se puede cargar un MoE de 35B con vision en una GPU de 24 GB de VRAM y obtener respuestas sobre imagenes junto con texto, con decodificacion especulativa activada por MTP y DFlash2.
- Evaluacion comparativa de tecnicas de cuantizacion: util para investigadores que quieran contrastar Q3_K frente a IQ3_S a igual presupuesto (3,50 bits por peso), ya que el autor reporta que el promedio de cuatro benchmarks difiere en 0,8 puntos y la perplejidad de 40 KB sube un 0,5%.
- Asistente de programacion y resolucion de problemas de ingenieria de software: las puntuaciones de LiveCodeBench v6 (71,62) y DeepSWE 1.1 (63,7) del GGUF indican rendimiento competitivo para generacion y depuracion de codigo, aunque inferior al BF16 en LiveCodeBench.
- Razonamiento matematico y cientifico en tareas de investigacion: con AIME25 en 94,33 y GPQA-Diamond en 87,37, el modelo es apto para pipelines internos de resolucion de problemas formales siempre que se toleren los errores de medida (~2 puntos de error estandar).
- Investigacion sobre decodificacion especulativa con drafters: el artefacto incluye cabezas de propuesta alternativas (MTP afinada y DFlash2), lo que permite medir el distinto impacto en velocidad (el autor reporta 7% mas lento sin drafts y 2% mas lento con drafts automaticos frente a IQ3_S).
- Despliegue en infraestructura CI/CD o entornos con contenedores: existe una imagen Docker (`ghcr.io/iamwavecut/ninfer-all:cuda13.4`, y `cuda12.9` para Pascal y Volta) que facilita ejecutar el motor y el modelo de forma reproducible en maquinas con GPU NVIDIA.
- Pruebas de regresion de ecosistemas de motores: util como caso de prueba de compatibilidad de formatos `gguf_*` nuevos y de la libreria `ninfer`, dado que las builds de NInfer upstream rechazan este archivo.

## Benchmarks y rendimiento

Resultados de ISTA-DASLab sobre los GGUF, medidos a esfuerzo `xhigh` con la tabla de n-gramas BF16:

| Benchmark | GSQ-RCO Q3_K (este archivo) | GSQ-RCO IQ3_S | Original BF16 |
|---|---:|---:|---:|
| AIME25 | 94,33 | 94,33 | 95,33 |
| GPQA-Diamond | 87,37 | 86,20 | 88,72 |
| LiveCodeBench v6 | 71,62 | 72,19 | 70,86 |
| DeepSWE 1.1 | 63,7 | 61,1 | 62,8 |
| Promedio de los cuatro | 79,26 | 78,46 | 79,44 |

ADVERTENCIA: no se ejecuto ningun benchmark de calidad en NInfer. Los errores estandar reportados son de aproximadamente 2 puntos en AIME25 y GPQA-Diamond, y DeepSWE 1.1 se midio con una unica semilla, con tareas que valen 0,9 puntos cada una. En velocidad, el autor indica que este archivo decodifica un 7% mas lento sin drafts y un 2% mas lento con drafts automaticos frente a IQ3_S, y que la perplejidad de 40 KB en NInfer es un 0,5% mayor.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos suman 16,98 GiB como archivos; con los buffers de ejecucion y el contexto, la carga real supera esos 16,98 GiB, por lo que encaja con holgura en GPUs de 24 GB y queda ajustado en GPUs menores.
- GPU recomendadas: el autor lo etiqueta explicitamente para RTX 4090. La imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda12.9` cubre arquitecturas Pascal y Volta (por ejemplo, GTX 1080 y V100), y la `cuda13.4` es la recomendada para generaciones mas nuevas. No se han publicado medidas para A100 ni H100.
- Cabe en consumer GPU: si, en la RTX 4090 de 24 GB, segun la etiqueta del autor; no hay datos para el resto de tarjetas de consumo.
- Opciones de despliegue: NInfer-all (fork de NInfer, rama `master`), desde sus releases de GitHub o mediante la imagen Docker indicada. Las builds de NInfer upstream rechazan este archivo; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se proporcionan numeros absolutos. Solo hay comparativas relativas: 7% mas lento sin drafts y 2% mas lento con drafts automaticos respecto al artefacto IQ3_S.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B GSQ-RCO Q3_K (este archivo) | 35B totales / ~3B activos | No disponible | Promedio de 4 benchmarks: 79,26 | Apache 2.0 | Repo NInfer v3, solo con NInfer-all |
| Qwen4-35B-A3B GSQ-RCO IQ3_S | 35B totales / ~3B activos | No disponible | Promedio de 4 benchmarks: 78,46 | Apache 2.0 (repo derivado) | GGUF estandarizable, 16,98 GiB |
| Qwen4-35B-A3B original BF16 | 35B totales / ~3B activos | No disponible | Promedio de 4 benchmarks: 79,44 | Apache 2.0 | Disponible en Qwen/Qwen4-35B-A3B |

La comparativa con modelos de otros desarrolladores (por ejemplo, otros MoE de ~35B) no esta disponible en la informacion facilitada.

## Limitaciones y advertencias

- Dependencia de motor: el archivo solo funciona en NInfer-all (fork de iamwavecut/NInfer). Las builds de NInfer upstream lo rechazan porque la familia de modelos y los formatos `gguf_*` solo existen en el fork; el autor lo convirtio y verifico con la release 2026-12-15.1. Para produccion sin riesgo, conviene fijar esa release o una posterior verificada.
- Riesgo de alucinacion: no se han publicado evaluaciones de alineacion ni de resistencia a alucinacion, y el modelo no tiene benchmarks de calidad medidos en NInfer.
- Dispersion estadistica de las metricas: errores estandar de aproximadamente 2 puntos en AIME25 y GPQA-Diamond y una unica semilla para DeepSWE 1.1 hacen que diferencias de 0,8 puntos entre cuantizaciones deban interpretarse con cautela.
- Cuantizacion agresiva: los expertos enrutados estan en Q2_0 y Q2_K en parte de las capas, lo que penaliza ligeramente la perplejidad (+0,5% a 40K) y el rendimiento frente al BF16 (0,18 puntos de promedio).
- Idiomas soportados: no disponibles en la informacion facilitada, por lo que no se puede garantizar el comportamiento multilingue.
- Licencia Apache 2.0: permisiva para uso comercial, pero el modelo base (Qwen4-35B-A3B) y el GGUF de ISTA-DASLab mantienen sus propios terminos; verificar la cadena completa antes de distribuir.
- El autor declara que paga las GPUs de pruebas de su bolsillo, por lo que la disponibilidad y el mantenimiento del fork pueden depender de financiacion externa; esto supone un riesgo de continuidad para un despliegue en produccion.
- No hay datos de latencia absoluta ni de comportamiento con ventanas largas, por lo que el rendimiento en produccion debe medirse localmente.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-Q3_K-NInfer-all
- Modelo base GGUF (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Artefacto alternativo IQ3_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-all
- Motor NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Release de verificacion: https://github.com/iamwavecut/ninfer-all/tree/2026-12-15.1
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
- Papers referenciados en los tags: arXiv 2604.18556 y arXiv 2605.00649
