# Xylolabs/Ling-3.2-flash-GGUF

## Resumen

Ling-3.2-flash-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Ling-3.2-flash de inclusionAI, publicada por Xylolabs para su uso con llama.cpp (build b13072 en adelante). El modelo base es un modelo de lenguaje de gran escala con 563.946.483.520 parametros en pesos completos (unos 564.000 millones) que acepta entradas de texto, imagen y video dentro de una ventana de contexto de 1M de tokens.

La relevancia de esta publicacion reside en que permite ejecutar un modelo de ese tamano en hardware que no encaja en una sola GPU: el repositorio ofrece cuantizaciones desde IQ3_M (264,06 GB) hasta Q8_0 (599,64 GB), con validacion de calidad frente al modelo original (KL de WikiText-2, KL de chat y KL en conjunto held-out) y sidecars MTP para decodificacion especulativa. Incluye ademas una guia explicita de colocacion por hardware: desde un equipo con 24 GB de GPU y 256 GB de RAM hasta B200, B300 y H200.

El repositorio acumula 27.481 descargas y 3 likes, ocupa 2.590,4 GB y se distribuye bajo licencia MIT, la misma del modelo upstream. La actualizacion mas reciente es del 24 de diciembre de 2026, apenas dos semanas despues de su creacion, lo que indica un ritmo de mantenimiento activo (quants adicionales, informes de verificacion de repeticiones y manifiestos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo MoE segun la referencia a capas de expertos enrutadas y a "expert layers" en la guia de despliegue) |
| Parametros totales | 563.946.483.520 (563,95 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (segun la model card del modelo base); ventana operativa validada de 16K/32K en las pruebas de repeticion y 32K en el perfil B200-RAM192 |
| Tipos de cuantizacion | Q4_K_M (345,84 GB, 4,91 bits/peso), IQ4_XS (317,92 GB, 4,51 bits/peso), Q5_K_M (415,23 GB, 5,89), IQ3_M (264,06 GB, 3,75), Q3_K_M (286,54 GB, 4,06), Q8_0 (599,64 GB, 8,51). Incluye sidecars MTP en Q4_K_M (6,20 GB) y Q8_0 (10,07 GB) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (multishard, hasta 8 ficheros en Q4_K_M), mas sidecars MTP en GGUF |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos (MoE), deducible de que la documentacion indica explicitamente el offload selectivo de expertos enrutados a RAM del host (`-ot 'exps=CPU'`) mientras las capas no-expertas se mantienen en GPU. Los 563.946.483.520 parametros corresponden a los pesos totales almacenados; el numero de parametros activos por token no se detalla en la informacion disponible. No se dispone de datos sobre composicion del dataset, numero de tokens de entrenamiento, metodologia de postentrenamiento (RLHF, DPO u otras) ni detalles del encoder multimodal, salvo la confirmacion de que el modelo acepta entrada de texto, imagen y video.

La innovacion tecnica destacable en esta distribucion es el soporte de decodificacion especulativa con sidecares MTP (multi-token prediction) de capa 72. Segun las mediciones del repositorio, el sidecar Q4_K_M alcanza una tasa de aceptacion del 58,0% y una aceleracion de 1,25x en CPU con IQ3_M (de 4,03 a 5,03), y del 58,8% con 1,05x en NVIDIA H200 con B200-RAM192 (de 14,35 a 15,07). El sidecar Q8_0 logra 58,6% y 1,24x en CPU, y 60,8% y 1,01x en H200. Las cuantizaciones emplean calibracion con imatrix, y el autor reporta metricas de fidelidad frente al modelo original: KL sobre WikiText-2, KL por peticiones de chat, KL en un conjunto held-out y una prueba de coherencia de respuestas (39/40 aciertos en Q4_K_M, Q3_K_M y Q8_0; 38/40 en Q5_K_M e IQ3_M).

## Capacidades

- Generacion de texto conversacional: el repositorio se etiqueta como "conversational" y el quickstart emplea el modo chat de `llama-cli` (`-cnv`).
- Entrada multimodal: texto, imagen y video, segun la declaracion literal de la model card del modelo base.
- Razonamiento de contexto largo: ventana de 1M tokens a nivel de modelo; las pruebas del repositorio validan 16K/32K sin bucles de repeticion.
- Capacidades de codigo y agentes: la model card propone un flujo de trabajo para agentes de programacion ("Give your coding agent this prompt"), y el modelo upstream se distribuye con pipeline de generacion de texto.
- Decodificacion especulativa via MTP: los sidecars permiten acelerar la inferencia integrandolos en un caso real de uso.
- Compatibilidad con endpoints: el repositorio esta marcado como `endpoints_compatible`, lo que permite servirlo a traves de una API compatible con OpenAI usando `llama-server`.
- No se documentan en la informacion disponible capacidades especificas de tool calling, function calling, audio o patrones de pensamiento explicito.

## Casos de uso

- Analisis de documentos extensos: con una ventana de 1M tokens y perfil validado a 32K, el modelo puede resumir y consultar repositorios documentales completos en una sola pasada sin fragmentacion ni perdida de referencias cruzadas.
- Revision de video e imagen con texto asociado: al aceptar texto, imagen y video, sirve para generar descripciones, extraer informacion estructurada de fotogramas o auditar contenido audiovisual combinado con instrucciones textuales.
- Asistente de programacion sobre repositorios grandes: la ventana de contexto permite cargar varios modulos simultaneamente, y la guia de arranque para agentes de codigo en `llama-server` facilita su integracion como servidor local compatible con API OpenAI.
- Servicio de chat autoalojado bajo demanda: desplegado como `llama-server` en un nodo con B200/B300 y RAM de 192 GB, atiende conversaciones multi-turno con KV cache de 32K y decodificacion especulativa para reducir la latencia percibida.
- Ejecucion en infraestructura restringida por presupuesto: las variantes IQ3_M (264 GB) e IQ4_XS (318 GB) permiten servir el modelo en hosts con CPU y 128-256 GB de RAM y una GPU de 24 GB mediante offload parcial de expertos, con un coste de calidad medido y publicado.
- Procesado por lotes offline de texto y multimedia: con throughput medido en CPU (4,03 tok/s en IQ3_M con MTP apagado) y en H200 (14,35 tok/s en B200-RAM192), resulta adecuado para tareas nocturnas de generacion de informes o etiquetado masivo donde el coste se amortiza frente a APIs externas.
- Validacion de pipelines antes de migrar a GPU: los informes de KL y los datos `accuracy-by-size.csv` permiten elegir la cuantizacion minima aceptable para cada tolerancia de calidad, evitando desplegar 600 GB cuando 264 GB bastan para el caso de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El repositorio si publica metricas de fidelidad de la cuantizacion frente al modelo original y mediciones de la decodificacion especulativa:

| Cuantizacion | Tamano | Bits/peso | KL WikiText-2 | KL chat | KL held-out | KL medio | Respuestas coherentes |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q4_K_M | 345,84 GB | 4,91 | 0,052324 | 0,249029 | 0,034438 | 0,11193 | 39/40 |
| IQ4_XS | 317,92 GB | 4,51 | 0,059013 | 0,256225 | 0,039121 | 0,11812 | 39/40 |
| Q5_K_M | 415,23 GB | 5,89 | 0,036748 | 0,218555 | 0,027223 | 0,09418 | 38/40 |
| IQ3_M | 264,06 GB | 3,75 | 0,126236 | 0,391846 | 0,074430 | 0,19750 | 38/40 |
| Q3_K_M | 286,54 GB | 4,06 | 0,097887 | 0,331764 | 0,058487 | 0,16271 | 39/40 |
| Q8_0 | 599,64 GB | 8,51 | 0,030200 | 0,208566 | 0,022288 | 0,08702 | 39/40 |

| Sidecar MTP | Tamano | CPU IQ3_M (build b13361) | NVIDIA H200 con B200-RAM192 (build b13072) |
|---|---:|---|---|
| mtp-Ling-3.2-flash-Q4_K_M.gguf | 6,20 GB | 58,0% aceptacion, 1,25x (4,03 -> 5,03) | 58,8% aceptacion, 1,05x (14,35 -> 15,07) |
| mtp-Ling-3.2-flash-Q8_0.gguf | 10,07 GB | 58,6% aceptacion, 1,24x (4,03 -> 4,99) | 60,8% aceptacion, 1,01x (14,35 -> 14,48) |

## Requisitos de hardware

- VRAM y RAM necesarias: la cuantizacion minima publicada, IQ3_M, pesa 264,06 GB; la recomendada en calidad, Q4_K_M, 345,84 GB; Q8_0 llega a 599,64 GB. Hay que anadir espacio para la KV cache y el sidecar MTP (6,20 o 10,07 GB).
- Configuraciones recomendadas por el autor: 24 GB de GPU con 256 GB o mas de RAM (offload parcial); H100 de 80 GB con 192 GB de RAM; 128 GB de RAM con B200 o B300; 192 GB de RAM con H200 o superior; NVIDIA H200 de 141 GB con 192 GB de RAM; B200 de 180 GB con perfil B200-RAM192 (344,88 GB) validado a 32K; B300 de 288 GB con IQ3_M en una sola GPU.
- GPU de consumo: no se recomienda ninguna RTX para ejecutar el modelo completo. Un equipo con RTX 4090 o similar solo puede actuar como combinacion de GPU de 24 GB mas 256 GB o mas de RAM del sistema, con decodificacion muy limitada por el ancho de banda de la CPU.
- Opciones de despliegue: `llama-cli` en modo conversacion y `llama-server` para servir la API, ambos sobre llama.cpp build b13072 o superior (b13361 para las pruebas del sidecar MTP). vLLM, Ollama y TGI no aparecen documentados en la informacion disponible.
- Comandos de referencia: `llama-cli -m Ling-3.2-flash-Q4_K_M-00001-of-00008.gguf -ngl 99 -ot 'exps=CPU' -c 4096 -cnv` para decodificacion plana, y `llama-server` con `-md mtp-Ling-3.2-flash-Q4_K_M.gguf --spec-type draft-mtp` para decodificacion especulativa.
- Latencia y throughput medidos: 4,03 tok/s en CPU con IQ3_M y MTP apagado (5,03 tok/s con MTP activado); 14,35 tok/s en un nodo NVIDIA H200 con perfil B200-RAM192 y MTP apagado (15,07 tok/s con MTP activado). Hay que mantener todos los shards juntos y prever la memoria para la KV cache y el sidecar.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada: no hay benchmarks de tareas, no se conocen parametros activos ni arquitectura exacta del modelo, y no se han aportado descripciones de alternativas de inclusionAI u otros laboratorios de la misma categoria. Los unicos terminos de comparacion son las propias cuantizaciones del repositorio entre si:

| Criterio | IQ3_M | Q4_K_M | Q8_0 |
|---|---:|---:|---:|
| Tamano | 264,06 GB | 345,84 GB | 599,64 GB |
| KL medio | 0,19750 | 0,11193 | 0,08702 |
| Respuestas coherentes | 38/40 | 39/40 | 39/40 |
| Perfil de hardware | 24 GB GPU + 256 GB RAM, H100 + 192 GB | B200 + 192 GB RAM | No documentado |
| Uso recomendado | Hosts limitados en memoria | Equilibrio calidad/tamano | Maxima fidelidad |

## Limitaciones y advertencias

- Riesgo de alucinacion: como en cualquier modelo de generacion de texto de este tamano, no se documenta mitigacion especifica en la informacion disponible; la ausencia de benchmarks de tareas impide estimar la tasa de error factual.
- Sesgos conocidos: no disponibles. La model card no incluye evaluaciones de sesgo, toxicidad ni seguridad.
- Idioma: no se declara la lista de idiomas soportados. Aunque el modelo acepta entradas en varios idiomas, la calidad por idioma no esta cuantificada en la documentacion.
- Contexto: la ventana declarada de 1M tokens es una capacidad del modelo base, pero las pruebas publicadas en este repositorio solo validan 16K/32K sin bucles de repeticion y el perfil B200-RAM192 esta confirmado a 32K. Usar 1M en produccion exigiria una KV cache muy superior a la considerada en las guias de hardware.
- Infraestructura: los tamanos son de decenas o cientos de gigabytes; en la mayoria de configuraciones el modelo no cabe en GPU dedicada y depende de RAM del host, con un factor de penalizacion importante en las cuantizaciones por debajo de 4,5 bits/peso (IQ3_M, Q3_K_M), que el autor etiqueta explicitamente como destinadas a hosts limitados en memoria.
- Licencia: MIT, sin restricciones de uso comercial segun la informacion disponible, pero el repositorio remite a los ficheros LICENSE y NOTICE, que pueden contener atribuciones o condiciones adicionales no incluidas en esta ficha.
- Compatibilidad: la model card exige llama.cpp b13072 o superior (b13361 para el flujo de sidecars MTP); versiones anteriores no estan soportadas.
- Integridad: los quants son multishard (hasta 8 ficheros en Q4_K_M) y hay que mantenerlos juntos; mezclar shards de cuantizaciones distintas producira errores.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md (relativo al repo): https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv (relativo al repo): https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF/blob/main/accuracy-by-size.csv
- LICENSE (relativo al repo): https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF/blob/main/LICENSE
- NOTICE (relativo al repo): https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF/blob/main/NOTICE
- Informe de repeticiones Q4_K_M (relativo al repo): https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF/blob/main/REPCHECK-Q4_K_M.tsv
- Perfil B200-RAM192 (relativo al repo): https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF/blob/main/B200-RAM192-FIT.json
- Comando de referencia B200-RAM192 (relativo al repo): https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF/blob/main/COMMAND-B200-RAM192.txt
