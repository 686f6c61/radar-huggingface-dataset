# Xylolabs/Ling-3.2-flash-GGUF

## Resumen

Ling-3.2-flash-GGUF es la distribucion en formato GGUF de los pesos cuantizados del modelo inclusionAI/Ling-3.2-flash, publicada por Xylolabs para su uso con llama.cpp (builds b13072 en adelante). El modelo base es un transformer de gran escala con 563.946.483.520 parametros totales segun los metadatos del Hub, orientado a generacion de texto conversacional y multimodal, con soporte declarado de entradas de texto, imagen y video en una ventana de contexto de 1M tokens.

El repositorio incluye seis cuantizaciones (Q4_K_M, IQ4_XS, Q5_K_M, IQ3_M, Q3_K_M y Q8_0) con evaluaciones de perplejidad (KL sobre WikiText-2, chat y held-out) y sidecars de Multi-Token Prediction (MTP) para decodificacion especulativa en llama.cpp. Con 20.873 descargas y licencia MIT, es relevante ahora porque permite ejecutar un modelo de ~564B parametros en hardware con memoria limitada, descargando las capas de expertos enrutados a RAM del host mientras las no-expertas residen en GPU.

La cuantizacion Q4_K_M ocupa 345,84 GB (4,91 bits/peso) y el sidecar MTP Q4_K_M anade 6,20 GB, lo que lo situa en el rango de servidores con GPU de 192 GB o configuraciones hibridas GPU+RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (inferido de la estructura de capas y del uso de expertos enrutados; no se detalla en la informacion disponible) |
| Parametros totales | 563.946.483.520 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | Q4_K_M, IQ4_XS, Q5_K_M, IQ3_M, Q3_K_M, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (multi-split, hasta 8 ficheros en Q4_K_M) |

## Arquitectura y entrenamiento

El modelo base es inclusionAI/Ling-3.2-flash, con 563.946.483.520 parametros totales. Los comandos de ejecucion de la model card emplean `-ot 'exps=CPU'`, lo que indica que la arquitectura contiene capas de expertos enrutados (MoE) que pueden mantenerse en RAM del host mientras las capas no-expertas se cargan en GPU con `-ngl 99`. No se dispone de informacion sobre el numero de parametros activos, el numero de expertos, el dataset de entrenamiento ni si hubo RLHF o DPO.

La innovacion tecnica destacable de esta distribucion es el soporte de Multi-Token Prediction (MTP) mediante sidecars de la capa 72, activables con `--spec-type draft-mtp` en llama.cpp b13072+. Con el sidecar Q4_K_M se reporta un 58,0% de aceptacion y un factor de 1,25x en CPU (de 4,03 a 5,03 tok/s) y un 58,8% de aceptacion y 1,05x en una B200 con 192 GB de RAM (de 14,35 a 15,07 tok/s). El sidecar Q8_0 alcanza un 58,6% de aceptacion y 1,24x en CPU y un 60,8% y 1,01x en la B200.

## Capacidades

- Generacion de texto conversacional (`-cnv` en llama.cpp).
- Entradas multimodales: texto, imagen y video, segun la model card.
- Ventana de contexto de 1M tokens.
- Decodificacion especulativa mediante MTP (sidecars de la capa 72) en llama.cpp.
- Compatible con endpoints (tag `endpoints_compatible`).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con 1M tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de codigo en una sola pasada sin tecnicas de troceado, lo que simplifica pipelines de resumen y extraccion.
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo y, desplegado con llama-server, expone una API compatible con endpoints para integrarse en backends conversacionales.
- Analisis de video e imagen: la entrada multimodal permite describir, resumir o extraer informacion de videos y capturas dentro de flujos de inspeccion de contenido o accesibilidad.
- Inferencia en servidores con memoria limitada: las cuantizaciones IQ3_M (264,06 GB) y Q3_K_M (286,54 GB) permiten ejecutar el modelo en hosts con menos memoria, manteniendo los expertos en RAM y las capas no-expertas en GPU.
- Aceleracion de generacion en produccion: el sidecar MTP Q4_K_M mejora el throughput entre 1,01x y 1,25x segun plataforma, util en servicios de chat con latencia sensible.
- Evaluacion comparativa de cuantizaciones: las metricas KL por cuantizacion (de 0,08702 en Q8_0 a 0,19750 en IQ3_M) permiten elegir el compromiso tamano/calidad adecuado para cada despliegue.
- Generacion de codigo y matematicas: no hay evidencia en la informacion disponible sobre el rendimiento especifico en estas tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si publica metricas de calidad de cuantizacion y de decodificacion especulativa:

| Cuantizacion | Tamano | Bits/peso | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Answers | Rep (16K/32K) |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Q4_K_M | 345,84 GB | 4,91 | 0,052324 | 0,249029 | 0,034438 | 0,11193 | 39/40 | 0 loops |
| IQ4_XS | 317,92 GB | 4,51 | 0,059013 | 0,256225 | 0,039121 | 0,11812 | 39/40 | 0 loops |
| Q5_K_M | 415,23 GB | 5,89 | 0,036748 | 0,218555 | 0,027223 | 0,09418 | 38/40 | 0 loops |
| IQ3_M | 264,06 GB | 3,75 | 0,126236 | 0,391846 | 0,074430 | 0,19750 | 38/40 | 0 loops |
| Q3_K_M | 286,54 GB | 4,06 | 0,097887 | 0,331764 | 0,058487 | 0,16271 | 39/40 | 0 loops |
| Q8_0 | 599,64 GB | 8,51 | 0,030200 | 0,208566 | 0,022288 | 0,08702 | 39/40 | 0 loops |

| Sidecar MTP | Tamano | IQ3_M CPU (b13361) | B200-RAM192 (H200, b13072) |
|---|---:|---|---|
| mtp-Ling-3.2-flash-Q4_K_M.gguf | 6,20 GB | 58,0% accept, 1,25x (4,03 -> 5,03 tok/s) | 58,8% accept, 1,05x (14,35 -> 15,07 tok/s) |
| mtp-Ling-3.2-flash-Q8_0.gguf | 10,07 GB | 58,6% accept, 1,24x (4,03 -> 4,99 tok/s) | 60,8% accept, 1,01x (14,35 -> 14,48 tok/s) |

Preset de hardware probado: Xylolabs B200-RAM192 (B200, 192 GB de RAM, contexto 32K, 344,88 GB, 4,89 bits/peso, Mean KL 0,13852, 38/40 answers, 0 loops).

## Requisitos de hardware

- VRAM/RAM estimada: Q8_0 requiere 599,64 GB; Q5_K_M 415,23 GB; Q4_K_M 345,84 GB; IQ4_XS 317,92 GB; Q3_K_M 286,54 GB; IQ3_M 264,06 GB. El preset probado con B200 usa 344,88 GB con 192 GB de RAM del host.
- Estrategia de despliegue: capas no-expertas en GPU (`-ngl 99`) y expertos enrutados en RAM (`-ot 'exps=CPU'`).
- GPU recomendadas: NVIDIA B200 (preset validado con 192 GB de RAM), NVIDIA H200 (usada en las pruebas MTP con b13072).
- GPU de consumo: el modelo no cabe en GPUs consumer (RTX 4090, 24 GB) por el tamano de las cuantizaciones (minimo 264,06 GB).
- Opciones de despliegue: llama.cpp b13072+ (llama-cli y llama-server), con soporte de `-hf` para descarga directa del repositorio.
- Latencia y throughput: 4,03 tok/s en CPU con IQ3_M (b13361) y 14,35 tok/s en B200-RAM192 (b13072), mejorables con MTP hasta 5,03 tok/s y 15,07 tok/s respectivamente.
- Los ficheros de una cuantizacion deben mantenerse juntos (multi-split de hasta 8 ficheros en Q4_K_M).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia interna, la comparativa entre cuantizaciones del mismo modelo muestra el compromiso tamano/calidad:

| Variante | Tamano | Mean KL | Uso recomendado |
|---|---:|---:|---|
| Q8_0 | 599,64 GB | 0,08702 | Maxima fidelidad, hosts con ~600 GB |
| Q5_K_M | 415,23 GB | 0,09418 | Equilibrio calidad/tamano en servidores grandes |
| Q4_K_M | 345,84 GB | 0,11193 | Preset validado en B200-RAM192 |
| IQ4_XS | 317,92 GB | 0,11812 | Alternativa compacta a Q4_K_M |
| Q3_K_M | 286,54 GB | 0,16271 | Hosts con memoria limitada |
| IQ3_M | 264,06 GB | 0,19750 | Minimo tamano, mayor perdida de calidad |

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bits/peso (IQ3_M y Q3_K_M) degradan notablemente la calidad: Mean KL de 0,19750 y 0,16271 frente a 0,08702 en Q8_0.
- El repositorio ocupa 2.590,4 GB en total; la descarga y el almacenamiento requieren planificacion.
- Requiere llama.cpp b13072 o superior; versiones anteriores no soportan las funciones descritas.
- Los sidecars MTP deben corresponder a la misma cuantizacion y mantenerse junto a los splits.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo.
- La licencia MIT permite uso comercial, pero se recomienda revisar LICENSE y NOTICE del repositorio.
- El soporte multimodal (imagen y video) se declara en la model card, pero no se detalla su implementacion en llama.cpp en la informacion disponible.
- Los benchmarks publicados son metricas de cuantizacion (KL, repeticiones, aceptacion MTP), no evaluaciones de capacidad (MMLU, HumanEval, GSM8K).

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Repositorio Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros de evaluacion referenciados en el repo: BENCHMARKS.md, accuracy-by-size.csv, MANIFEST, REPCHECK-*.tsv, COMMAND-B200-RAM192.txt, LICENSE, NOTICE
