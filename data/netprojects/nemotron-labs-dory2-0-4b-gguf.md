# netprojects/Nemotron-Labs-Dory2.0-4B-GGUF

## Resumen
Nemotron-Labs Dory 2.0 4B es un modelo de lenguaje de NVIDIA de 4.116.202.816 parámetros con una arquitectura poco habitual: un bloque compartido de 24 capas que se ejecuta entre una y cuatro veces por token (modelo "looped"). Esta ficha corresponde a la cuantización GGUF publicada por netprojects (Paris Michalas), un tercero no afiliado a NVIDIA, para su uso con llama.cpp.

La relevancia práctica del modelo reside en que permite ajustar el coste computacional en tiempo de inferencia sin cambiar de checkpoint: con un solo bucle se maximiza la velocidad y con tres o cuatro se prioriza la precisión en tareas de razonamiento, agentes y código. NVIDIA reporta contextos validados de hasta 256K tokens, decodificación con etiquetas think activadas por defecto y soporte de tool calling.

La cuantización de netprojects cubre desde 1,83 GB (IQ3_XXS) hasta 4,39 GB (Q8_0), con Q6_K como opción recomendada (3,43 GB, 97,3 % de coincidencia en el token top frente al BF16 y KL de 0,0030).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con bloque compartido de 24 capas ejecutado en bucle (1 a 4 veces por token); mezcla de capas recurrentes Gated DeltaProduct y 6 capas de atención |
| Parametros totales | 4.116.202.816 |
| Parametros activos | No aplica (no es MoE); el coste efectivo depende del número de bucles configurado |
| Longitud de contexto | Hasta 256K tokens validados por NVIDIA; el ejemplo de llama-server usa 32.768 |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS, Q2_K (los tensores de condicionamiento de bucle y actualización de estado se mantienen en Q8_0 en todos los ficheros) |
| Idiomas soportados | No disponible (la model card no detalla idiomas; el imatrix de calibración incluye varios idiomas) |
| Licencia | openmdw-1.1 (licencia "other" en el Hub) |
| Formato de pesos | GGUF para llama.cpp; existe también versión MLX de 6 bits y el BF16 original de NVIDIA |

## Arquitectura y entrenamiento
Dory 2.0 emplea un bloque compartido de 24 capas que se aplica de una a cuatro veces por cada token, de modo que el mismo checkpoint permite intercambiar velocidad por precisión. Dentro del bloque conviven capas recurrentes Gated DeltaProduct con seis capas de atención clásicas, una combinación híbrida que busca reducir el coste de memoria de la caché KV en secuencias largas. El número de bucles se controla en llama.cpp mediante el parámetro `dory2.num_loops` (valores 1, 2, 3 o 4; NVIDIA recomienda 2 como punto de partida) y existe la opción `dory2.recurrent_kv_cache_mode=str:last_loop` para mantener la caché de atención al tamaño correspondiente a un solo bucle independientemente del número de bucles.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Sí indica que el modelo piensa antes de responder por defecto (etiquetas think) y que soporta tool calling. Las cuantizaciones de netprojects se generaron a partir del GGUF BF16 oficial de NVIDIA (revisión `a08b6fd5`) usando una importance matrix propia de unos 155.000 tokens de prosa, respuestas de chat, código y varios idiomas, calculada a 2 bucles.

## Capacidades
- Generación de texto conversacional con modo de razonamiento activado por defecto (etiquetas think).
- Razonamiento matemático de competición: AIME25, AIME26 e IMO-AnswerBench con resultados altos en configuraciones de 3 y 4 bucles.
- Generación y resolución de código: LiveCodeBench v6, SciCode y SWE-bench Verified.
- Uso de herramientas (tool calling / function calling), verificado en todos los ficheros GGUF publicados.
- Comportamiento agéntico y razonamiento multi-paso: evaluado en τ³-Banking, Terminal-Bench 2.1 y GDPval.
- Contexto largo de hasta 256K tokens validados por NVIDIA.
- Ajuste dinámico de esfuerzo computacional mediante el número de bucles (1 a 4).
- Capacidades multilingües: no disponible como dato explícito, aunque la calibración incluye varios idiomas.
- No se mencionan capacidades de visión ni de audio.

## Casos de uso
- Agentes de atención al cliente: el modelo gestiona conversaciones multi-turno con tool calling y un contexto de hasta 256K tokens, lo que permite mantener el historial completo de la sesión y consultar sistemas externos mediante function calling.
- Resolución de incidencias de código en repositorios: con 4 bucles alcanza 65,5 en SWE-bench Verified según NVIDIA, por lo que es adecuado para pipelines que reciben un issue y generan un parche, ejecutando el modelo en local con llama-server.
- Automatización de tareas de terminal y DevOps: Terminal-Bench 2.1 sube de 14,5 (1 bucle) a 30,8 (3 bucles), de modo que puede actuar como agente que ejecuta comandos y corrige errores en entornos acotados.
- Asistente matemático y de razonamiento técnico: AIME25 pasa de 74,8 a 94,6 al aumentar los bucles, lo que permite desplegar un único modelo y subir el número de bucles para consultas complejas y bajarlo para consultas triviales.
- Despliegue en portátiles y equipos sin GPU dedicada: la versión Q4_K_M (2,78 GB) o IQ4_XS (2,40 GB) cabe en memoria RAM de un portátil convencional y mantiene tool calling funcional, útil para prototipos y demos offline.
- Generación de código asistida en el IDE: con Q6_K (3,43 GB) y 2 bucles se obtiene un equilibrio razonable entre latencia y calidad (LiveCodeBench v6 de 72,8 a 2 bucles) para autocompletado y explicación de código en local.
- Evaluación de conocimiento especializado: GPQA alcanza 75,6 con 4 bucles, lo que permite usarlo como base para responder preguntas de nivel posgrado en dominios científicos dentro de un pipeline con verificación posterior.
- Servidor de inferencia con presupuesto de latencia variable: al exponer `dory2.num_loops` como parámetro de arranque, un mismo despliegue puede configurarse en modo rápido (1 bucle) o modo preciso (3-4 bucles) según el SLA del servicio.

## Benchmarks y rendimiento

Resultados publicados en la model card de NVIDIA, comparados por número de bucles:

| Benchmark | 1 bucle | 2 bucles | 3 bucles | 4 bucles |
|---|---|---|---|---|
| GDPval (Elo) | 651 | 878 | 941 | 943 |
| τ³-Banking | 10,7 | 18,4 | 20,0 | 19,7 |
| Terminal-Bench 2.1 | 14,5 | 25,8 | 30,8 | 30,1 |
| HLE | 8,5 | 13,7 | 15,7 | 15,8 |
| GPQA | 65,7 | 72,5 | 74,6 | 75,6 |
| AIME25 | 74,8 | 91,4 | 93,2 | 94,6 |
| AIME26 | 72,8 | 89,6 | 91,4 | 93,4 |
| IMO-AnswerBench | 59,2 | 76,6 | 81,4 | 82,8 |
| SciCode | 20,3 | 32,4 | 35,2 | 35,2 |
| LiveCodeBench v6 | 57,8 | 72,8 | 76,0 | 77,4 |
| SWE-bench Verified | No disponible | No disponible | No disponible | 65,5 |

Fidelidad de las cuantizaciones de netprojects frente al BF16 de NVIDIA (evaluado a 2 bucles con `llama-perplexity` sobre 16 ventanas de 512 tokens de documentos y código no usados en la creación de los ficheros):

| Fichero | Tamano | Coincidencia en token top | KL vs BF16 |
|---|---|---|---|
| Q8_0 | 4,39 GB | 98,8 % | 0,0004 |
| Q6_K (recomendado) | 3,43 GB | 97,3 % | 0,0030 |
| Q5_K_M | 3,09 GB | 96,0 % | 0,0071 |
| Q4_K_M | 2,78 GB | 92,7 % | 0,0246 |
| IQ4_XS | 2,40 GB | 92,0 % | 0,0354 |
| Q3_K_M | 2,30 GB | 87,2 % | 0,0888 |
| IQ3_XXS | 1,83 GB | 81,6 % | 0,1754 |
| Q2_K | 1,85 GB | 77,8 % | 0,2610 |

## Requisitos de hardware
- VRAM estimada para inferencia: entre 1,83 GB y 4,39 GB solo para los pesos según la cuantización, más la caché KV y el estado recurrente. Con `dory2.recurrent_kv_cache_mode=str:last_loop` la caché de atención se mantiene al tamaño de un bucle.
- GPU recomendadas: no hay datos específicos de NVIDIA para esta cuantización; por tamaño de pesos, cualquier GPU con 6 GB o más de VRAM puede ejecutar las cuantizaciones Q4_K_M e inferiores, y 8 GB o más para Q6_K y Q8_0.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060 de 12 GB, RTX 4060 Ti de 8-16 GB o RTX 4090, y también en Apple Silicon mediante los builds MLX de 6 bits o el backend Metal de llama.cpp.
- Opciones de despliegue: llama.cpp (con el soporte de Dory 2.0 de la PR 32766, aún no en release, o la rama `nemotron-academia` del fork de shan18), llama-server con `--jinja --reasoning on -fa on`, y MLX en Apple Silicon. No se mencionan soportes de vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles. El coste computacional escala aproximadamente con el número de bucles configurado, por lo que 1 bucle es la opción más rápida y 4 la más lenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento matemático | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs Dory 2.0 4B (4 bucles) | 4,12B | 256K | AIME25 94,6 | openmdw-1.1 | GGUF, MLX, BF16 |
| Nemotron-Labs Dory 2.0 4B (1 bucle) | 4,12B | 256K | AIME25 74,8 | openmdw-1.1 | GGUF, MLX, BF16 |
| Alternativas de 4B con contexto largo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparativa se limita a las dos configuraciones del propio modelo.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; la model card no documenta sesgos.
- Riesgo de alucinación: no cuantificado en la información disponible. El modo de razonamiento activado por defecto incrementa el número de tokens generados y, con ello, el coste y la latencia.
- Limitaciones de contexto e idioma: el contexto validado por NVIDIA es de 256K tokens, pero el ejemplo de despliegue usa 32.768; no hay listado explícito de idiomas soportados.
- Restricciones de licencia: openmdw-1.1; conviene revisar sus términos antes de uso comercial. La cuantización la publica un tercero (netprojects) no afiliado a NVIDIA, por lo que la licencia aplicable al modelo base y a la cuantización debe verificarse.
- Requisito de software: el soporte de Dory 2.0 en llama.cpp está en la PR 32766 y no en una release estable, por lo que es necesario compilar una rama concreta (commit `c7a2009584dce855eb7dece379010e89f1ceb521`).
- Configuración de bucles: el GGUF de NVIDIA usa 4 bucles por defecto; si no se fija `dory2.num_loops` explícitamente, el rendimiento y la latencia pueden no coincidir con lo esperado.
- Cuantizaciones agresivas: Q3_K_M, IQ3_XXS y Q2_K degradan notablemente la fidelidad (KL de 0,0888 a 0,2610 y coincidencia en token top por debajo del 88 %), por lo que no son recomendables para tareas de razonamiento o agentes.
- Los tensores de condicionamiento de bucle y actualización de estado se mantienen en Q8_0 en todos los ficheros, lo que añade unos 0,1 GB por fichero respecto a una cuantización uniforme.

## Enlaces
- Repositorio GGUF: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- GGUF BF16 oficial de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Builds MLX de 6 bits: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-6bit
- PR de soporte en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32766
- Fork de llama.cpp con la rama nemotron-academia: https://github.com/shan18/llama.cpp
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Sitio del autor de la cuantización: https://netprojects.com
