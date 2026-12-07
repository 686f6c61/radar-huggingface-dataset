# WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-v3

## Resumen

DeepSeek-V4.1-Flash-1017 es un modelo de mezcla de expertos (MoE) de 763.000 millones de parametros desarrollado por DeepSeek, del que aqui se presenta un artefacto de inferencia cuantizado en formato NInfer v3. La ficha corresponde a la conversion publicada por WaveCut sobre el GGUF de ISTA-DASLab, con cuantizacion mixta GSQ-RCO IQ1_M que deja el backbone de 551.900 millones de parametros en 1,75 bits por peso. El resultado es un unico fichero de 117,18 GiB que un motor especializado puede servir en una sola GPU de 24 GB manteniendo los expertos enrutados en memoria de host fijada o en streaming desde disco.

El modelo combina 40 bloques con 384 expertos enrutados cada uno (6 activos por token) mas un experto compartido, atencion latente sobre una ventana de 128 posiciones con latentes comprimidos seleccionados por indexer, cuatro hyper-connections en flujo y dos bloques Engram que anaden filas de una tabla de n-gramas de 196.600 millones de parametros. Incorpora ademas una torre de vision que convierte cada imagen en un tramo de posiciones del prompt, por lo que el pipeline declarado es image-text-to-text.

La relevancia de este artefacto es practica: demuestra que un MoE de esta escala puede ejecutarse en hardware de consumo (RTX 3090, 4090, 5090, RTX Pro 6000) con decodificacion especulativa DSpark, reutilizacion de prefijo de prompt, hasta ocho peticiones concurrentes y llamadas a herramientas devueltas como tool calls de OpenAI. La licencia es MIT, lo que facilita su uso comercial, aunque el artefacto depende de una build concreta del motor NInfer y de una descarga separada de la tabla Engram.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion latente, hyper-connections de cuatro flujos y bloques Engram |
| Parametros totales | 763.000 millones (backbone de 551.900 millones cuantizado a 1,75 bpw; tabla Engram de 196.600 millones aparte) |
| Parametros activos | 6 de 384 expertos enrutados por token, mas experto compartido (numero exacto de parametros activos no disponible) |
| Longitud de contexto | Ventana de atencion latente de 128 posiciones mas latentes comprimidos seleccionados por indexer; longitud total de contexto no disponible |
| Tipos de cuantizacion | Mixta: IQ1_S (55 de 80 bancos de expertos), IQ1_M (12), IQ2_XXS (11), IQ2_S (2), Q5_K (expertos compartidos, proyecciones y cabezal), Q8_0 (proyecciones de query y down latentes), FP32 (router, compresores, indexers, hyper-connections, normas, sinks), STQ (drafter DSpark), BF16 (torre de vision) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | NInfer v3 (fichero unico `.ninfer`), derivado de GGUF; tabla Engram en artefacto separado IQ4_NL |

## Arquitectura y entrenamiento

El modelo es un MoE de 40 bloques, cada uno con 384 expertos enrutados de los que se activan 6 por token, acompanados de un experto compartido. La atencion es latente: opera sobre una ventana de 128 posiciones y sobre latentes comprimidos que un indexer selecciona, lo que reduce el coste de atencion en contextos largos. Los cuatro flujos de hyper-connections permiten el intercambio de informacion entre subcapas. Los dos bloques Engram anaden filas de una tabla de n-gramas de 196.600 millones de parametros, identificada por el SHA-256 de sus filas (`36ee7d37…6b41a5`), lo que constituye una forma de memoria parametrica externa al backbone.

El artefacto conserva los bloques ggml de cada tensor byte a byte y el motor multiplica los bloques in situ. Los expertos enrutados se almacenan con un tipo por bloque y proyeccion, con las filas gate seguidas de las filas up para que cada experto sea un rango contiguo de bytes, lo que facilita el streaming. El drafter DSpark de tres bloques (`mtp.0..2`) se toma del pack Sushi STQ de beamster, con palabras trellis de 2 bits por peso en los 128 expertos enrutados de cada bloque y 4 bits en el resto de matrices, mas vectores de signo Hadamard en FP16. La torre de vision y el aligner provienen del `mmproj-...-BF16.gguf` de ISTA-DASLab, con matrices BF16 y parametros de patch embedding, normas y filas aprendidas en FP32. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento expuesto por el motor (etiquetas think gestionadas por NInfer).
- Llamadas a herramientas: las tool calls DSML se devuelven como tool calls con formato OpenAI.
- Salida estructurada (structured output) para integracion en pipelines que requieren JSON u otros esquemas.
- Procesamiento de imagenes mediante la torre de vision, activable con `--vision`, con cada imagen convertida en un tramo de posiciones del prompt.
- Decodificacion especulativa con el drafter DSpark (`--spec dspark`) y con context-lookup drafting.
- Reutilizacion de prefijo de prompt (prompt-prefix reuse), util para conversaciones multi-turno y agentes.
- Hasta ocho peticiones concurrentes por instancia.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con reutilizacion de prefijo de prompt, de modo que el coste de reprocesar el historial se amortiza entre turnos; la ventana latente con indexer permite manejar historiales largos sin crecimiento cuadratico del coste de atencion.
- Generacion de codigo en produccion: al devolver tool calls en formato OpenAI y soportar salida estructurada, puede integrarse en pipelines de CI/CD como agente que invoca linters, ejecuta tests o consulta repositorios.
- Agentes multi-paso: la combinacion de razonamiento, tool calling y hasta ocho peticiones concurrentes permite desplegar varios agentes en una sola GPU de 24 GB, con los expertos enrutados en memoria de host.
- Analisis de documentos con imagenes: la torre de vision convierte capturas, diagramas o formularios en posiciones del prompt, habilitando tareas de extraccion de informacion sobre documentos escaneados.
- Asistente de investigacion con contexto largo: el indexer selecciona latentes comprimidos, lo que hace viable resumir o consultar corpus extensos manteniendo la coherencia entre secciones.
- Despliegue en estaciones de trabajo con GPU de consumo: al caber en RTX 3090, 4090, 5090 o RTX Pro 6000 con streaming de expertos, permite prototipar y servir cargas moderadas sin clúster de datacenter.
- Generacion aumentada por recuperacion (RAG): la reutilizacion de prefijo y la salida estructurada simplifican la insercion de documentos recuperados y la validacion de respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye una imagen comparativa de decodificacion y prefill entre NInfer y Strata sobre el mismo host con RTX 4090, sin cifras textuales.

## Requisitos de hardware

- VRAM estimada: el artefacto completo ocupa 117,18 GiB; con expertos enrutados en memoria de host fijada o en streaming, el motor lo sirve en una sola GPU de 24 GB.
- GPU recomendadas segun la model card: RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000.
- Cabe en GPU de consumo: si, en las tarjetas anteriores, a costa de mantener parte de los expertos en RAM de host y computar una fraccion de ellos en CPU.
- Despliegue: exclusivamente mediante NInfer, en la rama `master` de `iamwavecut/ninfer-all` desde el commit `673e3e618`; las builds estandar de NInfer rechazan el fichero porque la familia de modelo y los formatos `gguf_*` solo existen en esa linea. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en cifras; la model card solo muestra una grafica comparativa sin valores numericos.
- Requiere descarga adicional de la tabla Engram (`WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-v3`) para el funcionamiento completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 GSQ-RCO IQ1_M (este artefacto) | 763.000 M totales, 551.900 M en backbone | Ventana latente de 128 posiciones mas latentes indexados; total no disponible | Mixta IQ1_S/IQ1_M/IQ2_XXS/IQ2_S/Q5_K/Q8_0/FP32/STQ/BF16 | MIT | NInfer v3, build concreta |
| DeepSeek-V4.1-Flash-1017 GSQ-RCO GGUF (ISTA-DASLab) | 763.000 M totales | No disponible | GGUF con tipos por tensor | No disponible en la informacion | GGUF |
| DeepSeek-V4.1-Flash-1017 Sushi STQ 1.75bpw (beamster) | 763.000 M totales | No disponible | STQ trellis, 1,75 bpw | No disponible en la informacion | Pack STQ para NInfer |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de una build no estandar de NInfer: las builds publicadas rechazan el fichero; es necesario compilar `master` desde el commit indicado, lo que complica el despliegue reproducible.
- La cuantizacion a 1,75 bpw en los expertos enrutados (mayoria IQ1_S) implica una perdida de calidad respecto al modelo original en BF16; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- La tabla Engram es una descarga separada; sin ella el modelo no opera con su memoria de n-gramas completa.
- El motor mantiene expertos en memoria de host o los transmite desde disco, por lo que el rendimiento depende fuertemente del ancho de banda PCIe y de la RAM disponible, no solo de la GPU.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos especificos de evaluacion de fidelidad en la informacion disponible.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se puede garantizar calidad fuera de los idiomas del entrenamiento original.
- La licencia MIT del artefacto no exime de verificar las condiciones del modelo base y de los componentes de terceros (pack Sushi STQ de beamster, torre de vision de ISTA-DASLab).
- El autor solicita patrocinio para costear las GPU de desarrollo, lo que sugiere que el mantenimiento del proyecto depende de financiacion externa.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-v3
- Modelo base GGUF (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Modelo original (DeepSeek): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Tabla Engram: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-v3
- Pack Sushi STQ (beamster): https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw
- Motor NInfer: https://github.com/Neroued/ninfer
- Rama NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit de la build requerida: https://github.com/iamwavecut/ninfer-all/commit/673e3e6186e16d145d76ecbfd17d1097c5868a1c
- Contacto del autor: https://selit.ski/#contact
- Paper referenciado (arXiv 2604.18556): https://arxiv.org/abs/2604.18556
- Paper referenciado (arXiv 2605.00649): https://arxiv.org/abs/2605.00649
