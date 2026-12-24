# Tileward-Inc/Tileward-Muse-Spark-Open-816B-A42B-TWX3

## Resumen

Tileward-Muse-Spark-Open-816B-A42B-TWX3 es una cuantizacion propietaria del modelo Mixture-of-Experts Muse Spark Open 816B-A42B publicado por Meta. La desarrolla Tileward-Inc, firma que aplica su esquema de compresion TWX3 para reducir el espacio en disco sin degradar de forma apreciable la calidad respecto al original en precision de 16 bits. El modelo esta pensado para generacion de texto a gran escala, con un contexto nativo de 262.144 tokens que puede ampliarse hasta 1.048.576 tokens.

La relevancia actual de esta variante reside en la reduccion de requisitos de hardware: Meta publica el modelo con 1.644,3 GB de pesos (8 tarjetas B300), y su propia build NVFP4 ocupa 533,0 GB (4 tarjetas). TWX3 baja a 436,4 GB, lo que permite ejecutar el modelo en 2 tarjetas B300 con la ventana de 262.144 tokens y en 4 tarjetas con la ventana completa de 1.048.576 tokens. En MMLU (5-shot) la cuantizacion declara 90,1 frente a 90,3 del original.

Los pesos no estan publicados en el repositorio de Hugging Face (tamano de repo 0,0 GB); Tileward los distribuye bajo solicitud. Es relevante ademas que la build se apoya en el modelo base de Meta y hereda su licencia Muse Model License, con las restricciones que esta imponga al uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (derivada de meta-models/Muse-Spark-Open-816B-A42B, cuantizada por Tileward) |
| Parametros totales | 816.000 millones (816B, segun nombre del modelo) |
| Parametros activos | 42.000 millones (42B, segun nombre del modelo) |
| Longitud de contexto | 262.144 tokens; ampliable a 1.048.576 tokens con 4 tarjetas B300 |
| Tipos de cuantizacion | TWX3 (esquema propietario de Tileward); referencia NVFP4 del autor original y variante TWX2.5 |
| Idiomas soportados | no disponible |
| Licencia | Muse Model License (licencia personalizada de Meta, enlazada desde el modelo base) |
| Formato de pesos | no disponible (pesos no publicados en el repo; distribucion bajo solicitud) |

Otros datos declarados por el autor:

| Parametro | Valor |
|---|---|
| Tamano en disco | 436,4 GB (frente a 533,0 GB de NVFP4 y 1.644,3 GB en 16 bits) |
| Tarjetas B300 minimas | 2 (4 para la ventana completa) |
| Tamano de repo en Hugging Face | 0,0 GB (sin pesos) |
| Descargas y likes | 0 descargas, 0 likes |
| Fecha de creacion | 2026-11-25 |
| Ultima actualizacion | 2026-12-17 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un modelo Mixture-of-Experts con 816.000 millones de parametros totales y 42.000 millones activos por token, publicado por Meta como Muse Spark Open. Tileward no reentrena el modelo: aplica una cuantizacion post-entrenamiento a la build de Meta y publica la variante TWX3. No se dispone de datos sobre la composicion del dataset de entrenamiento del original, el numero de tokens procesados ni el uso de tecnicas de alineamiento como RLHF o DPO, ni tampoco de innovaciones de atencion concretas mas alla de la ventana de contexto declarada.

El trabajo tecnico de Tileward se centra en la compresion y en la gestion de la cache KV. Con el esquema TWX3, los pesos se reducen un 18% respecto a la build NVFP4 de Meta y el numero de tarjetas B300 necesarias para la ventana estandar pasa de 4 a 2. La firma declara ademas que, desplegado en cuatro tarjetas, la cache del modelo soporta 7.154.455 tokens frente a los 5.830.452 tokens de la build NVFP4, y que mantiene la capacidad de recuperar hechos ocultos en contextos de hasta 1.040.000 tokens (80 de 80 en su evaluacion). Tambien publica una variante aun mas agresiva, TWX2.5, con 388,1 GB en disco y 89,8 en MMLU.

## Capacidades

- Generacion de texto autoregresiva con modelo de lenguaje de gran escala tipo MoE.
- Razonamiento y conocimiento general, evidenciado por MMLU (5-shot) de 90,1.
- Instrucciones con llamadas a herramientas (tool calling): el autor declara 1.196 llamadas correctas de 1.200 en su evaluacion interna.
- Razonamiento multietapa y agentes, con hasta 1.200 verificaciones de tool calling realizadas por el autor.
- Recuperacion de informacion en contextos muy largos: 80 de 80 hechos ocultos recuperados en ventanas de hasta 1.040.000 tokens, segun el autor.
- Generacion de documentos con baja tasa de hechos inventados (0,6% en la evaluacion del autor, frente a 0,4% del original).
- Capacidades multilingues: no disponible. El repo no declara idiomas soportados.
- Vision, audio o modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada de largo alcance: con 262.144 tokens de ventana estandar (y hasta 1.048.576 con cuatro B300), el modelo puede mantener conversaciones multi-turno con historial extenso, documentacion de producto y transcripciones sin truncar; la evaluacion de recuperacion de hechos en contextos de un millon de tokens apoya este uso.
- Analisis documental masivo: procesar expedientes, contratos o normativas de cientos de miles de tokens en una sola pasada, con una tasa declarada de 0,6% de hechos inventados al redactar resumenes, lo que reduce la verificacion manual.
- Agentes con uso de herramientas en produccion: las 1.196 llamadas correctas de 1.200 declaradas por el autor sugieren un comportamiento fiable en function calling, adecuado para orquestar APIs, consultas a bases de datos y flujos de varios pasos.
- Investigacion academica sobre cuantizacion de modelos MoE: la comparativa del autor (16 bits, NVFP4, TWX3 y TWX2.5) ofrece un caso de estudio cuantitativo sobre el impacto de la compresion en calidad, tamano y memoria de cache.
- Evaluacion de despliegues de alto rendimiento en dos tarjetas: con 436,4 GB en disco y 2 tarjetas B300 para la ventana estandar, el modelo encaja en infraestructuras de 2x B300, lo que permite comparar coste por token frente a la build NVFP4 en 4 tarjetas.
- Razonamiento de dominio general en pipelines de generacion de texto: MMLU de 90,1 y 42B parametros activos lo situan como pieza central de sistemas que requieren razonamiento denso sobre conocimiento generalista y baja latencia por token (auque el autor no publica cifras de latencia).
- Recuperacion de informacion en contextos extremos (RAG con ventanas de un millon de tokens): la capacidad declarada de encontrar 80 de 80 hechos ocultos hasta 1.040.000 tokens respalda pipelines de RAG que eviten estrategias de troceado agresivas.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index de la model card):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Text Generation | MMLU (5-shot), cais/mmlu | accuracy | 90,1 (no verificado) |

Comparativa con el modelo original y otras builds, segun la model card del autor:

| Modelo | Tamano en disco | Tarjetas B300 minimas | MMLU (5-shot) |
|---|---|---|---|
| Muse Spark Open (16 bits, original de Meta) | 1.644,3 GB | 8 | 90,3 |
| Build NVFP4 de Meta | 533,0 GB | 4 | 90,2 |
| Tileward Muse Spark Open TWX3 | 436,4 GB | 2 (4 con ventana completa) | 90,1 |
| Tileward Muse Spark Open TWX2.5 | 388,1 GB | 2 | 89,8 |

Evaluacion comparativa en una sesion de ocho tarjetas, declarada por el autor:

| Metrica | Muse Spark Open | Meta NVFP4 | TWX3 |
|---|---|---|---|
| Hechos inventados al redactar (menor es mejor) | 0,4% | 0,6% | 0,6% |
| Llamadas a herramienta correctas de 1.200 | 1.197 | 1.199 | 1.196 |
| Hechos ocultos recuperados hasta 1.040.000 tokens (de 80) | 80 | 80 | 80 |
| Coincidencia de siguiente palabra con el original | – | 95,0% | 92,0% |
| Tokens que soporta la cache en cuatro tarjetas | – | 5.830.452 | 7.154.455 |

No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al menos 436,4 GB en disco genera los pesos; para ejecucion en 2 tarjetas B300 se necesita repartir los pesos entre ambas (mas de 218 GB por tarjeta). No se publican cifras de VRAM total ni de overhead de cache KV.
- GPU recomendadas: NVIDIA B300, con 2 tarjetas para la ventana de 262.144 tokens y 4 tarjetas para la ventana completa de 1.048.576 tokens.
- Cabe en GPU de consumo: no. El tamano minimo de pesos (436,4 GB) excede la capacidades de cualquier GPU de consumo actual, incluso en configuraciones multi-GPU.
- Opciones de despliegue: no disponible. El autor no documenta soporte de vLLM, llama.cpp, Ollama o TGI; el articulo de investigacion menciona ejecucion en tarjetas B300, pero no la pila de inferencia.
- Latencia y throughput: no disponible. El autor no publica cifras de tokens por segundo ni de latencia por token.
- Acceso: los pesos no estan publicados en el repositorio; Tileward los entrega bajo solicitud.

## Comparativa con modelos similares

| Modelo | Parametros (total/activos) | Contexto | MMLU (5-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tileward-Muse-Spark-Open-816B-A42B-TWX3 | 816B / 42B | 262.144 (1.048.576 con 4 B300) | 90,1 | Muse Model License | Bajo solicitud |
| meta-models/Muse-Spark-Open-816B-A42B (16 bits) | 816B / 42B | no disponible en la ficha | 90,3 | Muse Model License | Publico en Hugging Face |
| Build NVFP4 de Meta (Muse Spark Open) | 816B / 42B | no disponible en la ficha | 90,2 | Muse Model License | no disponible |
| Tileward Muse Spark Open TWX2.5 | 816B / 42B | no disponible en la ficha | 89,8 | Muse Model License | Bajo solicitud |

Los tres modelos de Muse Spark comparten arquitectura y licencia; la diferencia esta en el tamano en disco (TWX3 436,4 GB, NVFP4 533,0 GB, original 1.644,3 GB), en el numero de tarjetas B300 necesarias (2 frente a 4 y 8) y en calidad MMLU (90,1, 90,2 y 90,3). No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Disponibilidad restringida: el repositorio no contiene los pesos (0,0 GB). Solo se accede a ellos mediante solicitud a Tileward, lo que afecta a la reproduccion y a la planificacion de despliegue.
- Licencia personalizada: se hereda la Muse Model License del modelo base, enlazada en el repo de meta-models/Muse-Spark-Open-816B-A42B. Cualquier uso comercial debe revisarse contra los terminos de dicha licencia; el repo la marca como "other" y no detalla condiciones en la ficha.
- Sesgos y seguridad: no se documentan en la informacion disponible.
- Alucinacion: el autor declara 0,6% de hechos inventados al redactar documentos, ligeramente superior al 0,4% del original; en produccion conviene mantener verificacion.
- Degradacion por cuantizacion: 92,0% de coincidencia de siguiente palabra con el original y 90,1 frente a 90,3 en MMLU; el impacto es pequeno pero medible, y la variante TWX2.5 baja a 89,8.
- Contexto muy largo: aunque se declaran 1.048.576 tokens en 4 tarjetas, los resultados de recuperacion (80 de 80) provienen de la evaluacion interna del autor, no verificada por terceros, y corresponden a hechos ocultos concretos.
- Idiomas soportados: no disponible; el repo no declara cobertura linguistica, por lo que el rendimiento en tareas multilingues no esta respaldado por datos.
- Metricas no verificadas: todos los valores de MMLU del model-index llevan `verified: false` y provienen del autor; no hay evaluaciones independientes.
- Rendimiento en codigo, matematicas, vision o audio: no disponible. La ficha no documenta estas capacidades ni resultados asociados.
- Hardware muy especifico: el modelo solo se ha documentado sobre NVIDIA B300 y en configuraciones de 2 y 4 tarjetas; no hay información sobre portabilidad a otros aceleradores.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tileward-Inc/Tileward-Muse-Spark-Open-816B-A42B-TWX3
- Modelo base: https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B
- Licencia Muse Model License: https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B/blob/main/LICENSE.md
- Variante TWX2.5: https://huggingface.co/Tileward-Inc/Tileward-Muse-Spark-Open-816B-A42B-TWX2.5
- Articulo de investigacion (ejecucion en dos B300): https://tileward.com/research/a-smaller-muse-spark/
- Biblioteca de modelos de Tileward: https://tileward.com/model-library/#model-musesparkopentwx3
- Investigacion de Tileward: https://tileward.com/research/
- Contacto para solicitar acceso: https://calendar.app.google/hg2DzFTxKJgwFWm19
