# WaveCut/Qwen4-35B-A3B-GSQ-RCO-Q3_K-NInfer-all

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, desarrollado por Qwen y cuantizado por ISTA-DASLab. Esta ficha corresponde a un artefacto concreto de terceros: la conversion de WaveCut del GGUF GSQ-RCO Q3_K de ISTA-DASLab (3,50 bits por peso) al formato v3 del motor NInfer-all, un fork de NInfer mantenido por iamwavecut.

El modelo original combina 40 capas (30 Gated DeltaNet y 10 de atencion dispersa QSA) con 256 expertos enrutados por capa, de los cuales ocho mas un experto compartido se activan por token. Incorpora ademas una torre de vision, un bloque MTP (multi-token prediction) para decodificacion especulativa y proyecciones de n-gramas con hashing (PLE). El pipeline declarado es image-text-to-text, por lo que admite entrada multimodal de imagen y texto.

La relevancia de este artefacto es de nicho: solo funciona en NInfer-all (las builds estandar de NInfer rechazan la familia de modelo y los formatos `gguf_*` utilizados) y esta optimizado para ejecutarse en una RTX 4090. No es un checkpoint para uso general con vLLM, llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 30 capas Gated DeltaNet + 10 capas de atencion dispersa QSA; torre de vision; bloque MTP; proyecciones de n-gramas (PLE) con hashing |
| Parametros totales | 35B (familia Qwen4-35B-A3B) |
| Parametros activos | ~3B por token (8 expertos enrutados + 1 compartido, de 256 por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K (3,50 bits por peso); mixta por tensor: Q2_0, Q2_K, Q3_K, Q5_K en expertos; Q8_0 en proyecciones de atencion y Gated DeltaNet; BF16 en KV, indexador, routers y proyecciones PLE; Q6_K en cabeza de salida y tabla de tokens |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3; tamano de repo 18,2 GB, 16,98 GiB como ficheros) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 40 capas con dos tipos de bloque: 30 capas Gated DeltaNet (mecanismo de estado lineal con compuertas) y 10 capas de atencion dispersa QSA. Cada capa contiene 256 expertos enrutados, de los que se activan ocho mas un experto compartido por token, lo que da unos 3B de parametros activos sobre 35B totales. Se anaden una torre de vision (pipeline image-text-to-text), un bloque MTP para decodificacion especulativa y proyecciones de n-gramas con hashing (PLE). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La cuantizacion GSQ-RCO de ISTA-DASLab asigna a cada tensor su tipo ggml bajo un presupuesto de tamano: los expertos enrutados usan Q2_0/Q2_K/Q3_K/Q5_K segun capa y proyeccion (gate y up: Q2_0 en 2 capas, Q2_K en 17, Q3_K en 20, Q5_K en 1; down: Q2_0 en 1, Q2_K en 8, Q3_K en 31), el experto compartido Q8_0, las proyecciones de atencion y DeltaNet Q8_0 con K/V y proyecciones a/b en BF16, y la cabeza de salida Q6_K. El artefacto de WaveCut conserva byte a byte los bloques de las 40 capas y la cabeza de salida, y el motor multiplica los bloques in situ. Incluye drafters nuevos: una cabeza MTP ajustada y DFlash2 de OceanZ, con una cabeza de propuesta de 131.072 filas de la cabeza de salida (los tokens mas frecuentes del corpus de ranking del repositorio NInfer-all).

## Capacidades

- Generacion de texto y razonamiento, con modo de esfuerzo configurable (los benchmarks se midieron en `xhigh`).
- Entrada multimodal imagen-texto (pipeline declarado image-text-to-text, torre de vision incluida).
- Razonamiento matematico y de codigo de alto nivel (ver benchmarks: AIME25, LiveCodeBench v6, DeepSWE 1.1).
- Decodificacion especulativa mediante bloque MTP y DFlash2, con y sin drafts automaticos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de cuantizaciones en RTX 4090: el artefacto esta disenado y probado para NInfer-all en una RTX 4090, por lo que sirve para medir el impacto de Q3_K frente a IQ3_S en perplejidad y velocidad antes de adoptar una cuantizacion en produccion.
- Investigacion sobre decodificacion especulativa: incluye dos drafters (MTP ajustado y DFlash2) y permite comparar velocidad con y sin drafts automaticos en el mismo motor.
- Despliegue local de un MoE de 35B con ~3B activos: con 16,98 GiB de pesos, es una opcion para inferencia en una unica GPU consumer de 24 GB, siempre que se acepte la dependencia de NInfer-all.
- Tareas de razonamiento matematico y cientifico en local: los resultados de AIME25 (94,33) y GPQA-Diamond (87,37) lo sitúan cerca del BF16 original (95,33 y 88,72), util para prototipos de resolucion de problemas sin acceso a la nube.
- Generacion y evaluacion de codigo: LiveCodeBench v6 (71,62) y DeepSWE 1.1 (63,7) lo hacen adecuado para asistencia de codigo en entornos aislados, aunque sin datos de tool calling no se recomienda para pipelines agenticos.
- Analisis de imagenes con texto asociado: al declarar pipeline image-text-to-text y torre de vision, puede emplearse en tareas de descripcion o extraccion de informacion de imagenes, sujeto a validacion propia porque no hay benchmarks multimodales publicados.
- Reproduccion de benchmarks de ISTA-DASLab: permite verificar en NInfer-all las cifras publicadas por el autor de la cuantizacion, aunque la model card advierte de que no se ejecuto ningun benchmark de calidad en NInfer.

## Benchmarks y rendimiento

Resultados de ISTA-DASLab sobre los GGUF, medidos en esfuerzo `xhigh` con la tabla de n-gramas en BF16. Errores estandar de unos 2 puntos en AIME25 y GPQA-Diamond, y una sola semilla en DeepSWE 1.1 (0,9 puntos por tarea). No se ejecuto ningun benchmark de calidad en NInfer.

| Benchmark | GSQ-RCO Q3_K (este fichero) | GSQ-RCO IQ3_S | Original BF16 |
|---|---:|---:|---:|
| AIME25 | 94,33 | 94,33 | 95,33 |
| GPQA-Diamond | 87,37 | 86,20 | 88,72 |
| LiveCodeBench v6 | 71,62 | 72,19 | 70,86 |
| DeepSWE 1.1 | 63,7 | 61,1 | 62,8 |
| Media de los cuatro | 79,26 | 78,46 | 79,44 |

Rendimiento relativo en NInfer frente a IQ3_S: la perplejidad en contexto de 40 KB es un 0,5% mayor; decodifica un 7% mas lento sin drafts y un 2% mas lento con drafts automaticos. Ambos builds tienen 3,50 bits por peso y 16,98 GiB como ficheros.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 16,98 GiB; con cache KV y buffers de runtime, el objetivo declarado es una RTX 4090 (24 GB). No hay cifras oficiales de VRAM total pico.
- GPU recomendadas: RTX 4090 (unica GPU mencionada en la model card); no se documentan resultados en A100, H100 ni otras.
- Cabe en GPU consumer: si, en RTX 4090 segun el autor; no hay datos para GPUs de 16 GB o menos.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de iamwavecut/ninfer-all), desde sus releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Verificado con la release 2026-12-15.1. Las builds estandar de NInfer rechazan el fichero; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en valores absolutos; solo se indica que es un 7% mas lento sin drafts y un 2% mas lento con drafts automaticos que el build IQ3_S.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GSQ-RCO Q3_K (este fichero) | 35B totales / ~3B activos | no disponible | Media de 79,26 en los cuatro benchmarks | Apache 2.0 | GGUF para NInfer-all |
| GSQ-RCO IQ3_S | 35B totales / ~3B activos | no disponible | Media de 78,46 | Apache 2.0 | GGUF para NInfer-all |
| Qwen4-35B-A3B BF16 | 35B totales / ~3B activos | no disponible | Media de 79,44 | Apache 2.0 | Checkpoint original de Qwen |

No se dispone de datos de otros modelos de la misma categoria fuera de la familia Qwen4-35B-A3B.

## Limitaciones y advertencias

- Dependencia exclusiva de NInfer-all: las builds estandar de NInfer rechazan este fichero y no hay soporte en vLLM, llama.cpp, Ollama ni TGI. Esto limita el despliegue a un unico motor mantenido por un desarrollador individual.
- Proyecto con financiacion precaria: el autor declara que paga las GPU de su bolsillo y busca patrocinadores a largo plazo, lo que supone un riesgo de mantenimiento.
- Cuantizacion agresiva: 3,50 bits por peso con expertos en Q2_0 y Q2_K en varias capas; la perplejidad es un 0,5% mayor que IQ3_S y la media de benchmarks queda 0,18 puntos por debajo del BF16, dentro del ruido declarado.
- Evaluacion limitada: no se ejecuto ningun benchmark de calidad en NInfer; las cifras proceden de ISTA-DASLab con errores estandar de ~2 puntos en AIME25 y GPQA-Diamond y una sola semilla en DeepSWE 1.1.
- Sin datos de sesgos, alucinacion, idiomas soportados, longitud de contexto, tool calling ni capacidades agenticas en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el artefacto hereda las condiciones del modelo base y de la cuantizacion de ISTA-DASLab; conviene revisar ambas fichas antes de produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria practicamente nula.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-Q3_K-NInfer-all
- Modelo base cuantizado (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build hermano GSQ-RCO IQ3_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-all
- NInfer-all (repositorio): https://github.com/iamwavecut/ninfer-all
- NInfer-all (releases): https://github.com/iamwavecut/ninfer-all/releases/latest
- Release verificada 2026-12-15.1: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-15.1
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor para patrocinio: https://selit.ski/#contact
- Papers citados en los tags (no verificados en la informacion proporcionada): arXiv:2604.18556 y arXiv:2605.00649
