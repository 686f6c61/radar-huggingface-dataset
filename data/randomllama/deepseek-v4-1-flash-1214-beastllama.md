# randomllama/DeepSeek-V4.1-Flash-1214-BeastLlama

## Resumen

BeastLlama-dsv41-1214-v1 es un checkpoint cuantizado en EXL3 de DeepSeek-V4.1-Flash-1214, publicado por el usuario randomllama. Se trata de una cuantizacion SuperV2 StageB orientada a ejecucion en dos NVIDIA DGX Sparks (GB10, 128 GB de memoria unificada cada uno) con enlace RDMA y almacenamiento NVMe local, usando paralelismo tensorial TP=2. El modelo base es un transformer de mezcla de expertos (MoE) de DeepSeek con 106.816.389.330 parametros totales y una longitud de contexto configurada de 1.048.576 tokens.

La relevancia de este release es practica: demuestra que un MoE de mas de 100.000 millones de parametros puede servirse en hardware de escritorio de gama alta (dos Sparks) mediante cuantizacion EXL3 agresiva, manteniendo los 384 expertos enrutados por capa, seleccionando seis por token mas el experto compartido, e incluyendo pesos de vision y de prediccion multi-token nativa. El repositorio ocupa 214,1 GB y los 41 ficheros safetensors suman 213.737.416.248 bytes.

No es un modelo para cargar con Transformers de forma estandar: requiere un runtime EXL3 especifico de DeepSeek V4.1, un empaquetador de rangos para paralelismo tensorial y las tablas Engram originales del modelo base (203.073.077.576 bytes adicionales por nodo). La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), con pesos de vision y prediccion multi-token nativa |
| Parametros totales | 106.816.389.330 |
| Parametros activos | 6 expertos enrutados + 1 experto compartido por token (numero de parametros activos no disponible) |
| Longitud de contexto | 1.048.576 tokens (limite configurado) |
| Tipos de cuantizacion | EXL3 (SuperV2 StageB) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (41 ficheros shardeados, 213.737.416.248 bytes) |

## Arquitectura y entrenamiento

El checkpoint deriva de DeepSeek-V4.1-Flash-1214, un modelo MoE con 384 expertos enrutados por capa de las que se activan seis por token, mas un experto compartido. Esta cuantizacion conserva todos los expertos enrutados en cada capa objetivo, junto con los pesos de vision y los cabezales de prediccion multi-token nativa (MTP). La cuantizacion aplicada es EXL3 en la variante SuperV2 StageB, disenada para reducir el peso de los expertos sin eliminar ninguno, lo que permite mantener la capacidad del modelo base a costa de un mayor requisito de memoria agregada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. Tampoco se detallan innovaciones de atencion mas alla de la mencion en la model card a una atencion comprimida R32 con row-gating para secuencias de 2.048 filas o mas en la version v1.3 del motor, que no forma parte de este repositorio de pesos. El checkpoint incluye dos ficheros pequenos de cabezales draft (K4) para decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento en contexto largo, con ventana configurada de 1.048.576 tokens.
- Capacidades de vision, al conservar los pesos multimodales del modelo base.
- Prediccion multi-token nativa (MTP) y cabezales draft K4 para decodificacion especulativa.
- Soporte de tool calling y uso de herramientas, evaluado en Tool-Eval en modo simulado de cuatro vias.
- Modos de razonamiento con etiquetas think (Thinking) y sin ellas (No-Think), ambos medidos en Tool-Eval.
- Recuperacion multi-salto (two-hop retrieval) verificada de 16K a 128K de profundidad.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia en contexto muy largo: el modelo admite hasta 1.048.576 tokens configurados, lo que permite procesar repositorios completos, expedientes o historiales extensos en una sola pasada sin troceado agresivo.
- Recuperacion multi-salto sobre documentacion tecnica: los resultados de two-hop retrieval 24/24 entre 16K y 128K lo hacen adecuado para preguntas que requieren encadenar referencias entre documentos.
- Agentes con uso de herramientas en entorno controlado: el soporte de tool calling y los modos Thinking/No-Think permiten integrarlo en flujos de automatizacion, siempre con permisos y confirmacion para escrituras, mensajes y transacciones.
- Analisis de imagenes y documentos escaneados: al conservar los pesos de vision, puede extraer informacion de capturas, formularios o diagramas combinada con razonamiento textual.
- Generacion de codigo y prosa estructurada: los caudales medianos medidos (72,72 tok/s en codigo, 48,66 en prosa, 127,31 en salida estructurada) lo sitúan como opcion viable para asistentes de programacion en equipos de dos Sparks.
- Procesamiento por lotes de peticiones largas escalonadas: el benchmark de cuatro peticiones largas escalonadas completo 12/12 con 33,93 s de mediana de tiempo total, util para pipelines nocturnos de analisis documental.
- Evaluacion e investigacion de cuantizacion EXL3: el checkpoint sirve como referencia reproducible para estudiar el impacto de la cuantizacion SuperV2 StageB en un MoE de gran tamano.

## Benchmarks y rendimiento

Los datos provienen de la suite SparkModelBench ejecutada el 22 de diciembre de 2026 en dos DGX Sparks locales con relojes de GPU de fabrica, RoCE de doble raiz y esfuerzo `xhigh` donde estaba soportado.

| Medida | Resultado |
|---|---|
| SparkIndex 2.2 global | 75,4402 (primero entre siete entradas en la tabla de dos Sparks) |
| Calidad | 25/25 |
| Fidelidad | 20/20 |
| RigMark Quality | 12/12 comprobaciones de trabajo, 11/12 conversaciones finalizadas |
| Finalizacion de decodificacion | 15/15 |
| Recuperacion two-hop | 24/24 en profundidades de 16K a 128K |
| Prompt NLL | 1,302225 corto; 0,558421 largo 32K; 54.957 tokens puntuados sin valores no finitos |
| Decodificacion mediana (codigo / prosa / estructurado) | 72,72 / 48,66 / 127,31 tokens por segundo |
| Primera salida en frio 32K / 256K | 8,142 / 61,449 segundos |
| Cuatro peticiones largas escalonadas | 12/12 completas en tres rondas puntuadas; 33,93 s de mediana de tiempo total; 17,04 s de primera token mas lenta; 485,17 ms de pausa visible mas larga |
| Tool-Eval cuatro vias (Thinking) | 197/218 con dos avisos |
| Tool-Eval cuatro vias (No-Think) | 207/218 sin avisos |

La conversacion `statement-redact` alcanzo el limite de 300 segundos; el ejecutor registro 304,6 segundos incluyendo la evaluacion. La puntuacion de calidad de RigMark informa por separado de la finalizacion de conversacion. En la version v1.3 del motor, no incluida en este repositorio de pesos, se reporta un prefill en frio de 262K a 5.489 tok/s y needles 24/24 en 97,9 s.

## Requisitos de hardware

- VRAM/memoria: el repositorio de pesos ocupa 214,1 GB; las dos tablas Engram originales suman 203.073.077.576 bytes adicionales por nodo. El objetivo declarado son dos DGX Sparks con 128 GB de memoria unificada cada uno (256 GB agregados) y TP=2.
- GPU recomendadas: NVIDIA DGX Spark (GB10) en configuracion de dos nodos con enlace RDMA rapido y NVMe local. No se documenta soporte en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en ninguna GPU de consumo individual; el diseno exige dos nodos con memoria unificada de 128 GB cada uno.
- Despliegue: runtime EXL3 especifico de DeepSeek V4.1, empaquetador de rangos para paralelismo tensorial y servidor API local segun el quick start del repositorio GitHub. No es compatible con una carga estandar de Transformers, ni se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: decodificacion mediana de 72,72 tok/s en codigo, 48,66 en prosa y 127,31 en salida estructurada; primera salida en frio de 8,142 s a 32K y 61,449 s a 256K. El objetivo interno del laboratorio (10 s de primera token mas lenta, 26 s de mediana, 200 ms de pausa maxima) no se cumplio en esta compilacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BeastLlama-dsv41-1214-v1 (este) | 106.816.389.330 | 1.048.576 | MIT | Hugging Face, 76 descargas | Cuantizacion EXL3 para dos DGX Sparks, TP=2 |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | Hugging Face | Modelo original sin cuantizar; requiere las tablas Engram |
| Otras entradas de SparkModelBench dos Sparks | no disponible | no disponible | no disponible | no disponible | Seis entradas adicionales en la tabla; BeastLlama figura primero a 22 de diciembre de 2026 |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoria fuera de las entradas de SparkModelBench.

## Limitaciones y advertencias

- Release experimental: el propio autor lo califica como tal y advierte de que la puntuacion de SparkModelBench no certifica uso autonomo de herramientas, cargas de trabajo de dia completo ni equivalencia con cuatro Sparks.
- Objetivos de latencia incumplidos: los objetivos internos de 10 s de primera token mas lenta, 26 s de mediana y 200 ms de pausa maxima no se alcanzaron en esta compilacion.
- Contexto completo sin verificar: la recuperacion se evaluo hasta 128K (mediana de prompt renderizado de 72.325 tokens) y el prefill hasta 256K; la precision en el limite configurado de 1.048.576 tokens queda sin probar.
- Riesgo en uso de herramientas: en Tool-Eval el modelo puede actuar antes de recibir el resultado de una herramienta requerida. Toda accion real debe estar permisada y las escrituras, mensajes y transacciones deben exigir confirmacion.
- Dependencia de infraestructura: requiere runtime EXL3 de DeepSeek V4.1, empaquetador de rangos y las tablas Engram originales en cada nodo; una carga estandar de Transformers no reproduce el entorno.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Licencia MIT: permite uso comercial, pero el modelo base y las tablas Engram externas pueden tener condiciones propias no detalladas aqui.

## Enlaces

- Hugging Face: https://huggingface.co/randomllama/DeepSeek-V4.1-Flash-1214-BeastLlama
- Repositorio GitHub: https://github.com/random-llama/DeepSeek-V4.1-Flash-1214-BeastLlama
- Release v1.3: https://github.com/random-llama/DeepSeek-V4.1-Flash-1214-BeastLlama/releases/tag/v1.3
- Quick start en dos DGX Sparks: https://github.com/random-llama/DeepSeek-V4.1-Flash-1214-BeastLlama/blob/main/README.md#quick-start-on-two-dgx-sparks
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Envio de benchmark (PR #164): https://github.com/Enntity/sparkmodelbench/pull/164
- Resultados originales: https://github.com/Enntity/sparkmodelbench/blob/13805ee71e384d45d202e584f51c7bc9cb9d4488/leaderboard/runs/deepseek-v41-flash-1214-beastllama-c66a-tp2/result.json
- Configuracion de servicio (RECIPE): https://github.com/Enntity/sparkmodelbench/blob/13805ee71e384d45d202e584f51c7bc9cb9d4488/leaderboard/runs/deepseek-v41-flash-1214-beastllama-c66a-tp2/RECIPE.md
- Tablero SparkModelBench dos Sparks: https://enntity.github.io/sparkmodelbench/?tier=tp2-256gb&model=DeepSeek-V4.1-Flash
- PR #205 de SparkModelBench (v1.2): https://github.com/Enntity/sparkmodelbench/pull/205
- Ejecucion ReceiptBench v1.2.1: https://receiptbench.dev/run/0d4bf7fd-36ec-4ca5-9588-d00760c4c1a4
- Documentacion de puntuacion RigMark Quality: https://github.com/Enntity/sparkmodelbench/blob/479627b0a8669e0df210e1c8685c459108a57f62/README.md#reading-quality-and-prompt-nll
