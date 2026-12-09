# vespernine/GLM-Steam-320B-A18B-v2-oQ3.5e-mtp

## Resumen

GLM-Steam-320B-A18B-v2-oQ3.5e-mtp es una cuantizacion de 3,5 bits (receta oQ3.5e) del finetune creativo TheDrummer/GLM-Steam-320B-A18B-v2-FP8, que a su vez deriva del modelo zai-org/GLM-5.3-Flash. La publica el usuario vespernine en diciembre de 2026 y esta pensada especificamente para inferencia en Apple Silicon mediante el motor oMLX, con un peso total de aproximadamente 150 GB repartidos en 28 shards de safetensors.

El modelo conserva intacta la cabeza de decodificacion especulativa (MTP, multi-token prediction) y la torre de vision en BF16, de modo que mantiene tanto el modo de razonamiento con esfuerzo alto como la entrada de imagenes. Con 320B parametros totales y 18B activos por token (arquitectura MoE), ofrece una relacion capacidad/coste poco habitual en hardware de consumo de gama alta, siempre que se disponga de memoria unificada abundante.

Su relevancia actual radica en que demuestra que un modelo de 320B con atencion de contexto largo (hasta 131.072 tokens en las pruebas publicadas) puede ejecutarse en un unico equipo Apple M5 Ultra con 256 GB de memoria unificada, manteniendo velocidades de decodificacion de 66-79 tok/s gracias a la decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MTP (multi-token prediction) y torre de vision |
| Parametros totales | 320B |
| Parametros activos | 18B |
| Longitud de contexto | 131.072 tokens (verificado en pruebas) |
| Tipos de cuantizacion | oQ3.5e (≈3,68 bits/parametro promedio, group_size 64, escalas bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (28 shards, ~150 GB) |

## Arquitectura y entrenamiento

La base es GLM-5.3-Flash de zai-org, un transformer con mezcla de expertos (MoE) que activa 18B de sus 320B parametros por token. El finetune de TheDrummer esta orientado a escritura creativa y roleplay, y conserva la cabeza MTP (`num_nextn_predict_layers: 1`) que habilita la decodificacion especulativa. La cuantizacion oQ3.5e aplica un esquema mixto: 554 tensores en 8 bits (atencion, cabeza MTP, down_proj enrutados, gate/up y embeddings), 45 tensores en 4 bits y el resto de expertos MoE gate/up en 3 bits, con 599 overrides por tensor sobre una base de 3 bits. Se uso una imatrix calibrada con 1.024 secuencias del dataset `oqe_code_multilingual` (expansion adaptativa desde 128).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original ni si hubo fases de RLHF o DPO en la model card proporcionada. La divergencia KL medida frente al original FP8 es de -0,03 nats de mediana, lo que indica una degradacion muy contenida por la cuantizacion.

## Capacidades

- Generacion de texto y escritura creativa (roleplay, narrativa, dialogos).
- Razonamiento con modo de esfuerzo configurable (`reasoning_effort: high` prescrito por el finetune).
- Generacion de codigo: HumanEval 0,90 en la evaluacion funcional publicada.
- Matematicas: GSM8K 0,95.
- Vision: la torre visual se incluye intacta en BF16 y acepta imagenes mediante peticiones con content-parts estandar.
- Decodificacion especulativa via cabeza MTP con tasas de aceptacion del 66-86% (2,1-2,7 tokens por ciclo).
- Contexto largo: rendimiento estable hasta 131.072 tokens.
- Multilingue: no se detallan idiomas soportados, aunque las pruebas de rechazo incluyen consultas en ingles y chino respondidas de forma sustantiva.

## Casos de uso

- Escritura creativa y roleplay de largo aliento: el finetune esta especializado en narrativa y personajes, y el contexto de 131.072 tokens permite mantener arcos argumentales y fichas de personaje extensas sin truncar.
- Generacion de codigo asistida: con 0,90 en HumanEval y soporte de contexto largo, puede integrarse en editores o pipelines que necesiten razonar sobre repositorios completos.
- Analisis de documentos e imagenes combinados: la torre de vision intacta permite procesar capturas, diagramas o PDFs renderizados junto a texto en una misma conversacion.
- Asistencia matematica y razonamiento paso a paso: el modo de esfuerzo alto y el 0,95 en GSM8K lo hacen adecuado para tutorizacion o verificacion de calculos.
- Prototipado local en Apple Silicon: desarrolladores con un M5 Ultra pueden servir el modelo con oMLX sin depender de la nube, util para entornos con requisitos de privacidad.
- Evaluacion de seguridad y calibracion de rechazos: la model card documenta una bateria de 38 items sin rechazos duros, lo que lo hace util para estudiar el comportamiento de modelos poco censurados en tareas de investigacion.
- Generacion aumentada por recuperacion (RAG) sobre corpus grandes: el contexto de 131k tokens y el prefill de ~1.600 tok/s permiten inyectar muchos fragmentos recuperados por consulta.

## Benchmarks y rendimiento

Evaluacion funcional publicada por el autor (greedy decode, hardware Apple M5 Ultra):

| Benchmark | Resultado |
|---|---:|
| HumanEval (codigo) | 0,90 |
| IFEval | 0,833 |
| GSM8K (matematicas) | 0,95 |
| EQ-Bench | 8,17 |
| SimpleQA | 0,974 |
| MT-Bench | 9,4 |
| sysadmin | 1,00 |
| KL vs FP8 original | -0,03 nats (mediana) |

Rendimiento de inferencia medido (oMLX 0.8.6rc1, M5 Ultra 64c, 256 GB):

| Contexto (tokens) | Decodificacion (tok/s) | Prefill (tok/s) | TTFT |
|---:|---:|---:|---:|
| 1.024 | 78,7 | 1.064 | 1,1 s |
| 8.192 | 77,4 | 1.678 | 4,6 s |
| 16.384 | 66,3 | 1.707 | 8,7 s |
| 32.768 | 68,4 | 1.607 | 18,1 s |
| 65.536 | 66,2 | 1.572 | 36,4 s |
| 131.072 | 73,2 | 1.615 | 70,0 s |

No se han publicado comparaciones con modelos de referencia en la informacion disponible.

## Requisitos de hardware

- Memoria: el modelo ocupa aproximadamente 156 GB residentes; se recomienda al menos 192 GB de memoria unificada, y 256 GB para margen comodo con contexto largo.
- GPU: disenado para Apple Silicon de gama alta; las pruebas se hicieron en un M5 Ultra de 64 nucleos. No se documenta soporte para CUDA.
- GPU de consumo: no cabe en ninguna GPU consumer convencional (RTX 4090 con 24 GB, etc.); requiere hardware Apple con memoria unificada muy alta.
- Despliegue: motor oMLX >= 0.8.6 (`omlx serve --model-dir ...`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: carga en frio ~16 s; decodificacion de 66-79 tok/s y prefill de ~1.600 tok/s segun la tabla anterior.
- Decodificacion especulativa: la cabeza MTP se enlaza automaticamente por configuracion del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| GLM-Steam-320B-A18B-v2-oQ3.5e-mtp (este) | 320B (18B activos) | 131.072 | safetensors MLX oQ3.5e | MIT | Apple Silicon 256 GB |
| TheDrummer/GLM-Steam-320B-A18B-v2-FP8 | 320B (18B activos) | no disponible | FP8 | MIT | GPU con ~320 GB |
| zai-org/GLM-5.3-Flash | 320B (18B activos) | no disponible | BF16/FP8 | MIT | GPU de datacenter |

No se dispone de datos de rendimiento de los modelos base en la informacion proporcionada, por lo que la comparacion se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Cuantizacion agresiva: 3,68 bits/parametro promedio puede degradar tareas sensibles a precision numerica; la KL de -0,03 nats es la unica validacion publicada.
- Solo Apple Silicon: el formato MLX y el motor oMLX no son portables a CUDA sin reconversion.
- Idiomas no documentados: no hay lista oficial de lenguas soportadas; el rendimiento fuera de ingles y chino es incierto.
- Riesgo de alucinacion: como todo LLM, puede generar contenido falso con apariencia de veracidad; SimpleQA 0,974 es una metrica interna del autor y no sustituye una validacion independiente.
- Sesgos: no se documentan evaluaciones de sesgo; el finetune creativo y la baja tasa de rechazos pueden producir respuestas inapropiadas en dominios sensibles.
- Licencia MIT heredada: permite uso comercial, pero conviene verificar las condiciones del finetune y del modelo base por si anaden restricciones adicionales.
- Reproducibilidad: los benchmarks proceden del propio autor de la cuantizacion y no han sido replicados de forma independiente.
- Cero descargas y likes en el momento de la ficha: ecosistema de validacion practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vespernine/GLM-Steam-320B-A18B-v2-oQ3.5e-mtp
- Modelo base (finetune): https://huggingface.co/TheDrummer/GLM-Steam-320B-A18B-v2-FP8
- Modelo original: https://huggingface.co/zai-org/GLM-5.3-Flash
