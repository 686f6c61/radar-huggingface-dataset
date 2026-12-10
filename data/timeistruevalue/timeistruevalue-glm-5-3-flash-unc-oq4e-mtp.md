# timeistruevalue/timeistruevalue-glm-5.3-flash-UNC-oq4e-mtp

## Resumen

timeistruevalue-glm-5.3-flash-UNC-oq4e-mtp es una cuantizacion de 4 bits del modelo GLM-5.3-Flash Uncensored, publicada por el usuario timeistruevalue y optimizada especificamente para Apple Silicon mediante la herramienta oMLX. Parte de la version FP8 sin censura de dealignai, que a su vez deriva del GLM-5.3-Flash original de zai-org. No se trata de un modelo nuevo, sino de un artefacto de pesos reempaquetado para inferencia local en Mac con silicio de Apple.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) de arquitectura `glm5_next`, con aproximadamente 321.000 millones de parametros totales y unos 18.000 millones activos por token. Incorpora una torre de vision y una ventana de contexto de hasta 1.048.576 tokens, ademas de una cabeza de prediccion multi-token (MTP) que acelera la decodificacion especulativa. La cuantizacion ocupa 186,4 GB en 35 shards safetensors, con 4,64 bits efectivos por peso.

Su relevancia actual reside en dos factores. Primero, demuestra que es posible ejecutar un MoE de mas de 300.000 millones de parametros en hardware de consumo profesional (un Mac Studio M3 Ultra de 512 GB) con velocidades de decodificacion de 50-54 tokens por segundo en peticion unica. Segundo, corrige un fallo conocido de oMLX que dejaba sin calibrar la cabeza MTP en builds anteriores, lo que degradaba la aceptacion de borradores especulativos. El resultado es un artefacto muy especializado, con licencia MIT, pero de nicho: solo util en el ecosistema MLX de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE `glm5_next` con torre de vision y capa MTP |
| Parametros totales | 321.323.031.390 (~320B) |
| Parametros activos | ~18B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | oQ4e (4,64 bits efectivos por peso, group size 64, bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (35 shards, formato MLX) |
| Tamano del repositorio | 193,2 GB |
| Libreria de inferencia | MLX / oMLX 0.8.4 |
| Modalidad | image-text-to-text (vision conservada) |
| Modelo base | dealignai/GLM-5.3-Flash-UNCENSORED-FP8 (revision d5822b0) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos denominado `glm5_next`, con aproximadamente 320.000 millones de parametros totales y 18.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. Incluye una torre de vision que se ha conservado en esta cuantizacion (no se aplico el modo `text_only`), de modo que el modelo sigue aceptando entradas de imagen y texto. Tambien mantiene una unica capa de prediccion multi-token (MTP), almacenada como capa 45 en el checkpoint original, que actua como cabeza de borrador para decodificacion especulativa.

El proceso de cuantizacion es el aspecto tecnico mas relevante de este artefacto. Se realizo con oMLX 0.8.4 sobre un Mac Studio M3 Ultra de 512 GB, con nivel oQ4, group size 64 y dtype bfloat16, usando calibracion por matriz de importancia (`oQe`) con el conjunto `oqe_code_multilingual` (128 muestras de 512 tokens, procesadas capa a capa). Se activo `imatrix_strict`, de forma que el build falla si algun tensor queda sin calibrar. El informe resultante registra 671 entradas de imatrix, cero tensores ausentes y cero desajustados, incluyendo los 15 tensores de la cabeza MTP que en builds previos quedaban sin calibracion por un fallo de oMLX (issue #4173). Ademas, la cabeza MTP se reentreno para el modo de borrador encadenado de oMLX, alcanzando 1,67 borradores aceptados por paso de verificacion frente a 1,18 del original. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados del GLM-5.3-Flash original.
- Comprension de imagenes junto con texto (pipeline image-text-to-text), con la torre de vision intacta.
- Generacion de codigo, con un conjunto de calibracion especificamente orientado a codigo multilingue.
- Ventana de contexto de 1.048.576 tokens, adecuada para documentos extensos y conversaciones de muchos turnos.
- Decodificacion especulativa acelerada mediante la cabeza MTP retrenada, integrada en el motor oMLX.
- Salida sin censura a nivel de pesos (version "uncensored" de dealignai), lo que elimina parte de los filtros de rechazo del modelo original.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac de gama alta: el caso de uso principal es ejecutar un MoE de 320.000 millones de parametros en un Mac Studio M3 Ultra de 512 GB, sin GPU dedicada ni servidores remotos, gracias al formato MLX y a los 186,4 GB del checkpoint cuantizado.
- Asistencia sobre repositorios de codigo extensos: con un millon de tokens de contexto, el modelo puede cargar arboles de proyecto completos, historiales de commits y documentacion en una sola ventana, lo que resulta util para revision de codigo y refactorizaciones guiadas.
- Analisis de documentos con imagenes: al conservar la torre de vision, puede procesar capturas de pantalla, diagramas o PDFs escaneados junto con instrucciones textuales, por ejemplo para extraer informacion de informes tecnicos.
- Generacion de codigo asistida en local con privacidad: al ejecutarse integramente en el equipo del desarrollador, evita enviar codigo propietario a APIs externas, lo que encaja en entornos con requisitos estrictos de confidencialidad.
- Experimentacion con decodificacion especulativa: la cabeza MTP calibrada y retrenada convierte este build en una referencia para medir el impacto del borrador multi-token en oMLX (23-47% de mejora en decodificacion de peticion unica segun el autor).
- Investigacion sobre alineacion y censura: la variante sin censura permite estudiar el comportamiento del modelo sin los filtros del original, util para trabajos academicos sobre sesgos y rechazo de peticiones, siempre con las cautelas legales correspondientes.
- Prototipado de asistentes conversacionales de contexto largo: con 50-54 tokens por segundo en peticion unica y 80 tokens por segundo agregados con cuatro peticiones concurrentes, es viable para demos interactivas y pruebas de concepto en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente reporta mediciones de velocidad y de calidad interna:

| Metrica | Resultado |
|---|---|
| Decodificacion, prompt tipo revision/JSON, greedy | 50,8 tok/s |
| Decodificacion, prompt tipo revision/JSON, temperatura 1.0 | 50,0 tok/s |
| Decodificacion, prompt de codigo, greedy | 52,5 tok/s |
| Decodificacion, prompt de codigo, temperatura 1.0 | 54,4 tok/s |
| Cuatro peticiones concurrentes, total | 80 tok/s |
| Borradores MTP aceptados por paso de verificacion | 1,67 (frente a 1,18 del original) |
| Entradas de imatrix calibradas | 671 (0 ausentes) |

Las mediciones se realizaron en un Mac Studio M3 Ultra de 512 GB con oMLX 0.8.4, MTP activado y profundidad maxima 3, con un maximo de 400 tokens de salida y promedio de dos rondas.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 186,4 GB para los pesos cuantizados, mas overhead de cache KV y del runtime; el autor uso un Mac Studio con 512 GB de memoria unificada y un guard de memoria que cancelaba el build si la RAM libre mas inactiva bajaba de 56 GiB.
- GPU recomendadas: exclusivamente Apple Silicon mediante MLX; el autor valido el modelo en un Mac Studio M3 Ultra de 512 GB. No hay soporte documentado para CUDA.
- Cabe en GPU de consumo: no en el sentido habitual; no cabe en ninguna GPU consumer NVIDIA. En el ecosistema Apple requiere configuraciones de memoria unificada muy altas (previsiblemente 256 GB o mas, aunque el autor solo documento 512 GB).
- Opciones de despliegue: oMLX 0.8.4 o superior (con MLX 0.32.5, mlx-lm 0.32.3.dev8 y mlx-vlm 0.8.1). No se menciona compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Configuracion recomendada: MTP activado con `mtp_adaptive_max_depth` en 3, cache KV nativa (TurboQuant KV no es compatible con la cache latente/indexer compuesta de este modelo) y `max_context_window` en 1048576.
- Latencia y throughput: 50-54 tok/s en peticion unica y 80 tok/s agregados con cuatro peticiones concurrentes, segun las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| timeistruevalue-glm-5.3-flash-UNC-oq4e-mtp | ~320B totales, ~18B activos | 1.048.576 | MLX safetensors oQ4e | MIT | MTP calibrada y retrenada; solo Apple Silicon |
| pxleng/GLM-5.3-Flash-UNCENSORED-oQ4e-mtp | ~320B totales, ~18B activos | 1.048.576 | MLX safetensors oQ4e | no disponible | Build previo con cabeza MTP sin calibrar (15 tensores ausentes) y 81 proyecciones de atencion a 5-6 bits |
| dealignai/GLM-5.3-Flash-UNCENSORED-FP8 | ~320B totales, ~18B activos | 1.048.576 | safetensors FP8 | no disponible | Modelo base sin cuantizar; 328,4 GB, requiere hardware de mayor capacidad |
| zai-org/GLM-5.3-Flash | ~320B totales, ~18B activos | 1.048.576 | safetensors | no disponible | Modelo original con censura y alineacion de zai-org |

## Limitaciones y advertencias

- Naturaleza derivada: este repositorio solo recuantiza pesos; no aporta entrenamiento propio. Cualquier limitacion del modelo base (sesgos, alucinaciones, calidad de razonamiento) se hereda integramente.
- Version sin censura: la variante "uncensored" de dealignai elimina parte de los filtros de rechazo, lo que aumenta el riesgo de generar contenido inapropiado, ofensivo o legalmente problematico. No es apta para aplicaciones orientadas al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion: no hay datos publicados sobre tasas de alucinacion; al ser un modelo de gran tamano sin benchmarks verificables en esta ficha, conviene evaluarlo en el dominio concreto antes de usarlo en produccion.
- Restriccion de plataforma: depende de MLX y oMLX; no funciona en CUDA ni en CPU convencional, lo que limita su despliegue a equipos Apple Silicon con memoria unificada muy alta.
- Requisitos de memoria extremos: 186,4 GB de pesos mas cache KV hacen inviable su ejecucion en la mayoria de equipos, incluso dentro del ecosistema Apple.
- Idiomas no documentados: la model card no especifica que lenguas soporta el modelo base, por lo que el rendimiento en castellano u otras lenguas no esta verificado.
- Compatibilidad de cache: TurboQuant KV no funciona con este modelo y oMLX cae a la cache nativa, de modo que las optimizaciones de memoria de esa funcion no estan disponibles.
- Licencia MIT: permite uso comercial, pero el usuario asume la responsabilidad legal sobre el contenido generado por una variante sin censura y sobre el cumplimiento de las licencias del modelo base original.
- Fecha y mantenimiento: el artefacto se publico en noviembre de 2026 y se actualizo en diciembre de 2026; su soporte depende de un unico autor y de la evolucion de oMLX.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/timeistruevalue/timeistruevalue-glm-5.3-flash-UNC-oq4e-mtp
- Modelo base sin censura en FP8: https://huggingface.co/dealignai/GLM-5.3-Flash-UNCENSORED-FP8
- Modelo original de zai-org: https://huggingface.co/zai-org/GLM-5.3-Flash
- Build previo de la comunidad: https://huggingface.co/pxleng/GLM-5.3-Flash-UNCENSORED-oQ4e-mtp
- Repositorio oMLX: https://github.com/jundot/omlx
- Issue de oMLX sobre la calibracion de la cabeza MTP: https://github.com/jundot/omlx/issues/4173
- DFlash2 para GLM-5.3-Flash: https://huggingface.co/incoai/GLM-5.3-Flash-DFlash2
