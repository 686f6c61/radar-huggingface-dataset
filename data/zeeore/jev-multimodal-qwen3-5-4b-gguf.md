# ZeeoRe/jev-multimodal-qwen3.5-4b-GGUF

## Resumen

JEV Multimodal Qwen3.5-4B GGUF es una familia de pesos cuantizados en formato GGUF publicada por el usuario ZeeoRe, derivada del punto de control nativo Qwen/Qwen3.5-4B (4.207.724.037 parametros). A diferencia de un modelo generativo convencional, este checkpoint esta especializado en toma de decisiones multimodal: recibe texto, imagenes y fotogramas de video y devuelve directamente cuatro tipos de respuesta estructurada (`choice` de seleccion unica, `noul` de tipo si/no, `score` de puntuacion ordenada y `box` de localizacion de una sola caja) sin generar tokens de respuesta. Es decir, actua como un clasificador y localizador de "sistema uno": rapido, de un solo paso y con salida tipada.

El modelo resuelve el problema de convertir un LLM multimodal en un componente de decision determinista y de baja latencia, en lugar de un generador de texto libre. Para ello requiere un runtime especifico, llama.cpp-jev (un fork de llama.cpp con API `/v1/systemone` y `/v1/multimodal`), y un proyector visual separado (`mmproj`) que debe cargarse junto con los pesos del lenguaje. La relevancia actual esta en su uso como enrutador, filtro o motor de grounding dentro de pipelines de agentes, donde generar texto seria un coste innecesario.

La ficha cubre el repositorio GGUF (7780 descargas, licencia Apache 2.0, idiomas en y zh). Los datos de arquitectura interna del modelo base no estan detallados en la informacion disponible; se documentan los que si aparecen (tamano, contexto de servicio, cuantizaciones y metricas de evaluacion del autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B) con proyector visual separado; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 4.207.724.037 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor `-c` en el ejemplo de servicio del autor) |
| Tipos de cuantizacion | Q4_K_M, Q8_0, Q4_0, Q3_K_M, IQ3_XXS, IQ2_XS, Q1_0 mixed; proyectores visuales mmproj-Q8_0, mmproj-BF16, mmproj-Q4_0 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (lenguaje) + GGUF separado para el proyector visual (mmproj) |

## Arquitectura y entrenamiento

El repositorio contiene unicamente pesos cuantizados en GGUF derivados de Qwen/Qwen3.5-4B, con un proyector visual independiente que se carga mediante `--mmproj`. El modelo acepta entradas de texto, imagen y video (este ultimo requiere FFmpeg en el `PATH` y compilacion con `-DMTMD_VIDEO=ON`). La innovacion principal es el modo de salida: en lugar de decodificar tokens de respuesta, el modelo emite directamente decisiones tipadas (`choice`, `noul`, `score`, `box`) con esquema forzado mediante la cabecera `X-Laya-Response-Schema: typesafe`. Las respuestas `box` incluyen coordenadas normalizadas en `[0, 1]` y una confianza de localizacion.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO o ajuste supervisado especifico para la tarea de decision. El autor menciona tecnicas de cuantizacion con `imatrix` (matriz de importancia) entre las etiquetas del repositorio, lo que sugiere calibracion de la cuantizacion para preservar la precision de las decisiones. La evaluacion se realizo sobre una misma particion de confirmacion de 2.386 registros repartidos en 27 suites.

## Capacidades

- Decision de seleccion unica (`choice`) sobre un conjunto de opciones dado.
- Preguntas de tipo si/no (`noul`) con respuesta booleana.
- Puntuacion ordenada (`score`) para rankings o evaluaciones graduadas.
- Localizacion de una sola caja (`box`) en imagen, con coordenadas normalizadas y confianza de localizacion.
- Procesamiento de texto, imagenes y fotogramas de video.
- Salida estructurada sin generacion de tokens de respuesta (latencia reducida frente a decodificacion generativa).
- API compatible con endpoints (`endpoints_compatible`) y esquema tipado forzado.
- Capacidades multilingues limitadas a ingles y chino.
- No se documentan en la informacion disponible capacidades de tool calling, agentes multi-paso, modo thinking ni audio.

## Casos de uso

- Enrutamiento de tickets de soporte: usar `choice` para clasificar un mensaje entrante en categorias (facturacion, envio, cuenta) sin generar texto, reduciendo coste y latencia en el triaje previo a un agente generativo.
- Filtro de moderacion binario: usar `noul` para decidir si un mensaje o imagen cumple una politica concreta antes de publicarlo.
- Grounding visual en interfaces: usar `box` para localizar un elemento (boton, campo, producto) en una captura de pantalla o fotograma y devolver coordenadas normalizadas que alimenten un automatismo de clic o recorte.
- Priorizacion de colas: usar `score` para ordenar incidencias por urgencia o relevancia y alimentar un sistema de despacho.
- Analisis de video por fotogramas: extraer frames con FFmpeg y consultar al modelo por decisiones de presencia, calidad o localizacion de objetos en cada frame.
- Verificacion en pipelines de datos: comprobar de forma determinista si un par texto-imagen cumple un criterio (por ejemplo, si la imagen corresponde a la descripcion) antes de indexarlo.
- Asistencia a agentes como subcomponente de decision: integrar el endpoint `/v1/systemone` como "sistema uno" rapido que resuelve decisiones simples y delega en un LLM generativo solo los casos ambiguos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre una particion de confirmacion de 2.386 registros y 27 suites. H es la media armonica de la exactitud de decision y la precision de caja unica con IoU >= 0.5; ΔH es la diferencia en puntos porcentuales respecto al control de esa cuantizacion.

| Cuantizacion | Proyector | Tamano total (GiB) | Exactitud decision | Caja Acc@0.5 | H publicado | ΔH (pp) |
|---|---|---:|---:|---:|---:|---:|
| Q4_K_M | mmproj-Q8_0 | 3.021 | 81,10 % | 88,30 % | 84,55 % | +0,65 |
| Q8_0 | mmproj-Q8_0 | 4.747 | 81,49 % | 87,34 % | 84,31 % | +0,10 |
| Q4_0 | mmproj-Q8_0 | 2.843 | 81,16 % | 87,66 % | 84,28 % | +0,12 |
| Q3_K_M | mmproj-BF16 | 2.927 | 81,10 % | 87,82 % | 84,33 % | +1,00 |
| IQ3_XXS | mmproj-BF16 | 2.452 | 80,04 % | 87,50 % | 83,61 % | +0,03 |
| IQ2_XS | mmproj-Q4_0 | 1.844 | 75,54 % | 85,42 % | 80,18 % | +1,06 |
| Q1_0 mixed | mmproj-Q4_0 | 1.641 | 34,63 % | 9,62 % | 15,05 % | +10,32 |

No se han publicado en la informacion disponible resultados de benchmarks generativos estandar (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada: entre aproximadamente 1,6 GiB (Q1_0 mixed) y 4,7 GiB (Q8_0) para el conjunto lenguaje + proyector segun la tabla del autor.
- Cabe en GPU de consumo: si, practicamente cualquier GPU con 6-8 GB de VRAM puede ejecutar Q4_K_M o Q8_0; las variantes IQ2_XS y Q1_0 mixed caben en GPUs de 3-4 GB.
- GPU recomendadas: RTX 3060/4060 o superiores para Q4_K_M y Q8_0; A100/H100 no son necesarias dado el tamano, aunque pueden aportar mayor throughput en servicio concurrente.
- Inferencia en CPU: soportada compilando con `-DGGML_CUDA=OFF` y lanzando con `-ngl 0`.
- Despliegue: exclusivamente mediante llama.cpp-jev (fork con endpoints `/v1/systemone` y `/v1/multimodal`), compilado con `-DMTMD_VIDEO=ON` si se necesita video. No se documenta soporte en vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el autor justifica el diseno por la ausencia de generacion de tokens, pero no aporta cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JEV Multimodal Qwen3.5-4B GGUF | 4,21 B | 32.768 | Decision multimodal tipada (choice/noul/score/box) | Apache 2.0 | GGUF en HF, runtime llama.cpp-jev |
| Qwen3.5-4B (base) | 4,21 B | no disponible en la informacion | LLM multimodal generativo | no disponible en la informacion | HF |
| Modelos de grounding visual (p. ej. familia Grounding DINO) | no disponible | no disponible | Deteccion y localizacion de cajas | variable | variable |

No se dispone en la informacion proporcionada de resultados comparativos directos con alternativas de la misma categoria; la comparativa se limita a la relacion con su modelo base y a categorias funcionales afines.

## Limitaciones y advertencias

- Solo soporta ingles y chino; el rendimiento en castellano no esta evaluado.
- La cuantizacion Q1_0 mixed degrada gravemente el rendimiento (34,63 % de exactitud de decision y 9,62 % en cajas): no es apta para produccion.
- El modelo no es generativo: no produce texto libre, por lo que no sirve para tareas de redaccion, resumen o dialogo abierto.
- Requiere un runtime especifico (llama.cpp-jev en un commit concreto) y un proyector visual emparejado; usar otro runtime o un mmproj distinto puede alterar los resultados.
- Riesgo de alucinacion en las decisiones y en las coordenadas de caja; conviene validar la confianza de localizacion antes de actuar sobre ella.
- Sesgos no documentados en la informacion disponible; al derivar de un modelo base sin detalle de datos de entrenamiento, no se pueden evaluar sesgos de dominio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener terminos propios que conviene revisar antes de desplegar.
- El repositorio ocupa 69,7 GB por incluir todas las cuantizaciones; conviene descargar solo los archivos necesarios.
- El endpoint de servicio usa cabeceras y esquemas propios (`X-Laya-Response-Schema`), lo que implica adaptar el cliente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ZeeoRe/jev-multimodal-qwen3.5-4b-GGUF
- Checkpoint nativo: https://huggingface.co/ZeeoRe/jev-multimodal-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Runtime llama.cpp-jev: https://github.com/2351548518/llama.cpp-jev
- Ejemplos de API: https://github.com/2351548518/llama.cpp-jev/blob/f4f439f1679239e87c44a93b7d9b5ce74864b92a/tools/server/README.md#post-v1systemone-typesafe-compatible-system-one-api
- Resultados de evaluacion: evaluation/gguf-comparison.json (dentro del repositorio)
