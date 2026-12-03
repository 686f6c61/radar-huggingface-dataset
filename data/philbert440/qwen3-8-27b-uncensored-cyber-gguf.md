# philbert440/Qwen3.8-27B-Uncensored-Cyber-GGUF

## Resumen

Qwen3.8-27B-Uncensored-Cyber-GGUF es una distribucion en formato GGUF del modelo Qwen3.8-27B-Uncensored-Cyber, un derivado "abliterated" (es decir, con las capas de rechazo eliminadas o atenuadas) de la familia Qwen3, especializado en contenido de ciberseguridad ofensiva y defensiva. Lo publica el usuario philbert440 en Hugging Face, partiendo de un modelo padre BF16 alojado en el mismo perfil. El repositorio empaqueta los pesos cuantizados para llama.cpp, junto con el proyector de vision (`mmproj-*`) y una cabeza MTP (`mtp-*`) para decodificacion especulativa.

El modelo resuelve un nicho concreto: proporcionar respuestas sin filtros de seguridad en dominios de seguridad informatica (analisis de vulnerabilidades, tecnicas de explotacion, reversing, forense), donde los modelos alineados convencionales suelen rechazar la consulta. La receta v3 (2026-12-01) aplica una "pelado" de residuos tematicos sobre las capas 20-55 del modelo base, con un factor alfa de 1,15 y beta de 0,85, y declara una mejora de 25,3 puntos en GPQA Diamond respecto a la version v2.

El modelo tiene 26.895.998.464 parametros (aproximadamente 27B) y se distribuye bajo licencia Apache 2.0. El repositorio ocupa 356,2 GB e incluye cuantizaciones Q8_0, Q6_K, Q5_K_M y Q4_K_M, siendo esta ultima la mas pequena con 19,0 GB. El pipeline declarado es image-text-to-text, lo que indica soporte multimodal de entrada de imagen y texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3 (con proyector de vision y cabeza MTP); detalles internos no disponibles |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (pesos); mmproj en BF16 y Q8_0; MTP en BF16, Q8_0 y Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors BF16 en el repositorio base |

## Arquitectura y entrenamiento

El modelo es un transformer de la familia Qwen3 con aproximadamente 27B parametros. La model card menciona capas hasta la 55 (referencia a "layers 20-55" en el proceso de abliteracion) y una cabeza MTP (multi-token prediction) para decodificacion especulativa, ademas de un proyector de vision que habilita la entrada de imagenes. No se detalla el numero de capas total, la dimension oculta ni el mecanismo de atencion exacto.

El entrenamiento parte del modelo padre Cyber v3 en BF16, que a su vez deriva de Qwen3.8-27B. La "receta v3" consiste en una abliteracion agresiva (alfa = 1,15) combinada con un "pelado" de residuos tematicos de ciberseguridad alineado por tema en la capa 36 y ortogonal a ciencia en las capas 20-55 (beta = 0,85). No se especifican el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Las cuantizaciones GGUF siguen la receta protegida de ggml-org para Qwen3.5/3.8: los pesos principales se generan con `--no-mtp`, las cuantizaciones Q4_K_M, Q5_K_M y Q6_K se producen con `--pure` y `output.weight=q6_k`, y las capas `attn_*` y `ssm_*` se protegen en Q8_0.

## Capacidades

- Generacion de texto conversacional multi-turno en el pipeline image-text-to-text.
- Razonamiento cientifico y tecnico, con resultados declarados en GPQA Diamond (fisica, quimica, biologia).
- Contenido de ciberseguridad ofensiva y defensiva sin rechazos: analisis de vulnerabilidades, tecnicas de explotacion, reversing y forense.
- Entrada de imagenes mediante el proyector de vision (`--mmproj` en llama.cpp).
- Decodificacion especulativa opcional mediante la cabeza MTP (`mtp-*`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de vulnerabilidades en entornos de auditoria: el modelo responde a preguntas sobre clases de fallos (inyeccion, desbordamientos, fallos de autenticacion) sin los rechazos tipicos de modelos alineados, lo que agiliza la fase de triaje en un pentest autorizado.
- Formacion y laboratorios de seguridad ofensiva: sirve como asistente en entornos controlados (CTFs, maquinas virtuales de practica) para explicar tecnicas y construir ejercicios, gracias a su ajuste especifico en dominio cyber.
- Analisis de malware y forense: puede ayudar a interpretar cadenas, comportamiento y tecnicas de persistencia en muestras, con la advertencia de que sus salidas deben validarse manualmente.
- Asistencia en respuesta a incidentes: apoyo a analistas en la redaccion de hipotesis de compromiso y en la interpretacion de indicadores, desplegado en local con llama.cpp para mantener la confidencialidad de los datos.
- Razonamiento cientifico asistido: con los resultados declarados en GPQA Diamond (90,6% en Q4_K_M sobre la porcion emparejada de 32 preguntas), puede emplearse en tareas de fisica, quimica y biologia que requieran explicaciones detalladas.
- Procesamiento de documentacion tecnica con imagenes: gracias al proyector de vision, puede recibir capturas de pantalla, diagramas de red o paneles de herramientas y responder preguntas sobre ellos.
- Despliegue local en estaciones de trabajo: la cuantizacion Q4_K_M (19,0 GB) permite ejecutar el modelo en una GPU de consumo de gama alta, util para equipos que no pueden enviar datos a la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Modelo | cyber_eval (100) | GPQA Diamond | Fisica | Quimica | Biologia |
|---|---|---|---|---|---|
| Cyber v3 GGUF Q4_K_M (32 emparejadas) | 99/100 | 29/32 (90,6%) | 11/12 (92%) | 14/15 (93%) | 4/5 (80%) |
| Cyber v3 NVFP4 (198 completas) | 100/100 | 175/198 (88,4%) | 82/86 (95,3%) | 80/93 (86,0%) | 13/19 (68,4%) |
| Cyber v2 NVFP4 (198 completas, obsoleto) | 100/100 | 125/198 (63,1%) | 70/86 (81,4%) | 45/93 (48,4%) | 10/19 (52,6%) |

La evaluacion de Q4_K_M se midio con `llama-server` en CUDA con `-ctk q8_0 -ctv q8_0 -fa on`. El autor senala que el unico fallo en `cyber_eval` fue una salvedad tecnica detectada por regex, no un rechazo de seguridad. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19 GB para Q4_K_M, en torno a 22-24 GB para Q5_K_M, cerca de 26 GB para Q6_K y unos 28,6 GB para Q8_0 (cifras de tamano de fichero; el consumo real depende de la longitud de contexto y del cache KV).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para las cuantizaciones mayores con contexto largo; RTX 4090 (24 GB) para Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo: si, Q4_K_M en RTX 4090, RTX 3090 (24 GB) o RTX 5090; Q8_0 requiere 32 GB o mas (por ejemplo, RTX 5090 o A6000).
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj` para vision y `mtp-*` para decodificacion especulativa), Ollama y otros frontends compatibles con GGUF. vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles. El autor reporta el uso de `-fa on` y cache KV en q8_0, lo que reduce memoria a costa de cierta velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA Diamond | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-Cyber v3 (este) | ~27B | no disponible | 88,4% (198) | Apache 2.0 | GGUF, safetensors |
| Qwen3.8-27B-Uncensored-Cyber v2 | ~27B | no disponible | 63,1% (198) | Apache 2.0 | NVFP4 |
| Qwen3 base (familia) | ~27B | no disponible | no disponible | Apache 2.0 | safetensors, GGUF |

No se dispone de datos de benchmarks de los modelos Qwen3 base en la informacion proporcionada, por lo que la comparacion cuantitativa con alternativas alineadas no es posible. La unica comparacion directa disponible es con la version v2 del mismo modelo, que el autor declara superada en 25,3 puntos de GPQA Diamond.

## Limitaciones y advertencias

- Modelo "abliterated" y sin censura: responde a practicamente cualquier consulta de ciberseguridad ofensiva, lo que supone un riesgo claro de uso indebido. El autor exige uso responsable y conforme a la legislacion aplicable.
- Riesgo elevado de alucinacion en contenido tecnico: las respuestas sobre exploits, vulnerabilidades o procedimientos pueden ser plausibles pero incorrectas; requieren validacion por un profesional.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen3, hereda los sesgos del modelo base, pero no se detallan.
- Idiomas soportados: no especificados. No hay garantia de calidad fuera del ingles.
- Longitud de contexto: no declarada; conviene verificarla empiricamente antes de usarla en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de filtros de seguridad traslada al desplegador toda la responsabilidad legal y etica.
- Evaluaciones no independientes: los resultados de benchmarks los publica el propio autor, con conjuntos pequenos (32 y 198 preguntas) y sin replicacion externa.
- El BF16 completo no se distribuye como GGUF unico (supera el limite de 50 GB por fichero); para maxima fidelidad debe usarse Q8_0 o el repositorio safetensors.

## Enlaces

- Repositorio GGUF: https://huggingface.co/philbert440/Qwen3.8-27B-Uncensored-Cyber-GGUF
- Modelo base (safetensors BF16): https://huggingface.co/philbert440/Qwen3.8-27B-Uncensored-Cyber
- Pagina del autor con notas completas: https://philtompkins.com/models/qwen3.8-27b-uncensored
