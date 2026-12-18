# WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer.all

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, desarrollado por Qwen. Esta ficha corresponde a una cuantizacion concreta: el artefacto IQ2_S de GSQ-RCO publicado por WaveCut, derivado del GGUF de ISTA-DASLab, que reduce el peso medio a 2,75 bits por parametro y ocupa 44,4 GB en disco. El modelo incluye torre de vision, bloque MTP con cabeza de propuesta y un drafter DFlash2 de RadixArk.

El artefacto solo funciona con NInfer-all, el fork de NInfer mantenido por iamwavecut; las compilaciones estandar de NInfer rechazan el archivo porque la familia de modelo y los formatos `gguf_*` solo existen en ese fork. La relevancia practica es que permite ejecutar un MoE multimodal de 35B con 3B activos en una GPU de consumo como la RTX 3090, a costa de una precision muy agresiva en los expertos enrutados (tipos IQ1_S a IQ3_S) y de depender de un motor de inferencia no estandar.

La cuantizacion GSQ cuantiza cada tensor de forma individual y RCO asigna a cada tensor su tipo ggml bajo un presupuesto de tamano; el motor multiplica los bloques in situ sin descomprimirlos. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 30 capas Gated DeltaNet y 10 capas de atencion dispersa (QSA), con torre de vision y bloque MTP |
| Parametros totales | 35B (aproximado, segun el autor) |
| Parametros activos | ~3B (8 de 256 expertos enrutados mas 1 experto compartido por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0, BF16, FP32 (mixta por tensor; media de 2,75 bits por peso) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3) |
| Tamano del repositorio | 44,4 GB |
| Pipeline | image-text-to-text |
| Motor de inferencia | NInfer-all (fork de iamwavecut), commit `bd95713857` o posterior |

## Arquitectura y entrenamiento

El modelo combina dos mecanismos de secuencia: 30 capas de Gated DeltaNet (una familia de modelos de estado recurrente con compuertas) y 10 capas de atencion dispersa QSA. El bloque MoE tiene 256 expertos enrutados por capa, de los que se activan 8 mas un experto compartido, lo que da unos 3B parametros activos sobre 35B totales. Ademas incorpora un embedding de n-gramas con hash (proyecciones PLE), una torre de vision para entrada image-text-to-text y un bloque MTP (multi-token prediction) con cabeza de propuesta para decodificacion especulativa.

El artefacto de WaveCut conserva los bloques ggml del GGUF de ISTA-DASLab byte a byte, salvo las matrices de hyper-connection, que se recuantizan a Q8_0 con el redondeo de referencia de ggml. Los expertos enrutados usan tipos muy bajos: gate y up en IQ1_S (3 capas), IQ1_M (3), IQ2_XXS (15), IQ2_XS (9), IQ2_S (3) e IQ3_S (7); down en IQ2_XXS (3), IQ2_XS (10), IQ2_S (9), IQ3_XXS (2) e IQ3_S (16). Los expertos compartidos, routers, proyecciones de n-gramas y proyecciones a/b de GDN se mantienen en BF16 o Q8_0. La cabeza de propuesta usa 131.072 filas de la cabeza de salida en bloques Q5_K, correspondientes a los tokens mas frecuentes del corpus de ranking del repositorio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El bloque MTP se actualizo el 7 de diciembre de 2026 con los pesos publicados por Qwen ese dia (commit `e45bb952`), tomados del GGUF actualizado de ISTA-DASLab (revision `cd2fc3d8`); el resto de pesos no cambio.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con ~3B activos.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de vision incluida en el archivo.
- Decodificacion especulativa con bloque MTP y cabeza de propuesta, mas drafter DFlash2 de RadixArk.
- Ejecucion de multiplicaciones de matrices directamente sobre bloques cuantizados en formato ggml (sin descompresion previa).
- Soporte de cuantizacion mixta por tensor con presupuesto de tamano (GSQ-RCO).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: el artefacto ocupa 44,4 GB y esta etiquetado para RTX 3090; con 2,75 bits por peso y ~3B activos por token permite ejecutar un MoE de 35B en una unica GPU de 24 GB si el motor gestiona la carga de expertos por rangos contiguos de bytes, como hace NInfer-all con el layout expert-major.
- Prototipado de modelos multimodales en local: al incluir la torre de vision, se puede alimentar imagen y texto en un flujo image-text-to-text sin depender de APIs externas, util para pruebas de concepto de descripcion de imagenes o extraccion de informacion de documentos.
- Evaluacion de tecnicas de cuantizacion extrema: el artefacto sirve como banco de pruebas para medir la degradacion de un MoE de 35B cuando los expertos enrutados bajan a IQ1_S/IQ2_XXS, comparando contra el GGUF de referencia de ISTA-DASLab.
- Investigacion en decodificacion especulativa: el bloque MTP con cabeza de propuesta de 131.072 filas y el drafter DFlash2 permiten estudiar el impacto de la prediccion multi-token en latencia y tasa de aceptacion sobre un modelo hibrido Gated DeltaNet + atencion dispersa.
- Despliegue en entornos con presupuesto de memoria muy ajustado: para cargas por lotes pequenos donde el coste de VRAM es la restriccion principal, la representacion de 2,75 bits por peso reduce el espacio frente a cuantizaciones Q4_K/Q5_K del mismo modelo.
- Experimentacion con arquitecturas hibridas SSM/atencion: las 30 capas Gated DeltaNet y 10 capas QSA hacen del modelo un caso de estudio para medir el comportamiento de modelos de estado recurrente combinados con atencion dispersa en tareas de contexto largo, siempre que se verifique la longitud de contexto soportada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 44,4 GB en disco; con 2,75 bits por peso y ~3B parametros activos, la VRAM necesaria depende de si el motor mantiene todos los expertos residentes (del orden de 44 GB) o los carga por rangos contiguos de bytes bajo demanda (el autor etiqueta el artefacto para RTX 3090, 24 GB).
- GPU recomendadas: RTX 3090 segun las etiquetas del autor; no se especifican otras. Para mantener todos los pesos residentes harian falta GPUs de 48 GB o mas (A6000, A100 80 GB, H100).
- Cabe en GPU de consumo: si, en RTX 3090 segun el autor, con el motor NInfer-all y su gestion expert-major.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut/ninfer-all), desde sus releases de GitHub o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las compilaciones estandar de NInfer rechazan el archivo; no hay soporte indicado para llama.cpp, vLLM, Ollama ni TGI.
- Version minima del motor: commit `bd95713857` de NInfer-all; release 2026-12-06.2 para la version inicial y build compatible 2026-12-17.4 tras la actualizacion del bloque MTP.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|---|
| WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer.all (este) | 35B | ~3B | no disponible | Apache 2.0 | GGUF / NInfer-all | 2,75 bits por peso, 44,4 GB, vision + MTP + DFlash2 |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B | ~3B | no disponible | no disponible | GGUF | Modelo base de esta cuantizacion; sin el empaquetado NInfer v3 |
| Qwen/Qwen4-35B-A3B | 35B | ~3B | no disponible | no disponible | pesos originales | Modelo original de Qwen; bloque MTP actualizado el 2026-12-07 |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas entre estas variantes.

## Limitaciones y advertencias

- Compatibilidad restringida: el archivo solo funciona con NInfer-all; las compilaciones estandar de NInfer lo rechazan porque la familia de modelo y los formatos `gguf_*` no existen aguas arriba. Esto limita el despliegue a un fork mantenido por un unico autor.
- Cuantizacion muy agresiva: los expertos enrutados usan IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS e IQ3_S, con una media de 2,75 bits por peso; es esperable degradacion de calidad frente al modelo original, aunque no se han publicado mediciones en la informacion disponible.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; debe evaluarse empiricamente dada la cuantizacion extrema.
- Sesgos conocidos: no disponible.
- Longitud de contexto e idiomas soportados: no disponible; no se debe asumir ningun valor sin verificar la model card del modelo base.
- Actualizacion del bloque MTP: los archivos descargados antes del 7 de diciembre de 2026 contienen el bloque MTP antiguo y deben descargarse de nuevo; el identificador del artefacto cambio, por lo que las caches de contexto en disco y los perfiles de expertos grabados con el archivo anterior se invalidan.
- Dependencia de infraestructura del autor: el proyecto NInfer-all se financia con alquileres de GPU pagados por el propio mantenedor, que solicita patrocinio a largo plazo; existe riesgo de continuidad del soporte.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el GGUF de ISTA-DASLab tienen licencias no indicadas en la informacion disponible y conviene verificarlas antes de un despliegue comercial.
- No hay soporte documentado para motores de despliegue estandar (vLLM, llama.cpp, Ollama, TGI), lo que complica la integracion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer.all
- Modelo base (GGUF de ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del bloque MTP actualizado: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Release 2026-12-06.2: https://github.com/iamwavecut/ninfer-all/tree/2026-12-06.2
- Commit bd95713857: https://github.com/iamwavecut/ninfer-all/commit/bd95713857
- Repositorio NInfer original: https://github.com/Neroued/ninfer
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all
- Contacto del autor (patrocinio): https://selit.ski/#contact
- Articulos referenciados en las etiquetas: arXiv:2604.18556 y arXiv:2605.00649
