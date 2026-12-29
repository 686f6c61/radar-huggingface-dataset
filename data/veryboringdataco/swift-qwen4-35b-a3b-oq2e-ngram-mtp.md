# VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ2e-ngram-mtp

## Resumen

Swift-Qwen4-35B-A3B-oQ2e-ngram-mtp es una cuantización en formato MLX del modelo ukisai/Swift-Qwen4-35B-A3B, que a su vez es un fine-tune de Qwen/Qwen4-35B-A3B. La publica el usuario VeryBoringDataCo y está pensada para ejecutarse en Apple silicon mediante el runtime oMLX, no en GPUs NVIDIA. El checkpoint conserva la cabeza de predicción multi-token (MTP) del modelo base y mantiene la tabla de búsqueda n-gram a precisión original, sin cuantizar.

El interés de esta versión está en que combina una cuantización mixta de nivel 2 con matriz de importancia (oQ2e) y decodificación especulativa vía MTP y n-gram, para reducir huella de memoria sin renunciar a la aceleración de inferencia en chips Apple. El repositorio ocupa 55,4 GB, de los cuales unos 26 GB corresponden solo a la tabla n-gram, que puede mapearse desde disco en lugar de mantenerse en RAM. La arquitectura es Qwen4 MoE con torre de visión incluida, aunque la model card no detalla el número de parámetros activos ni la longitud de contexto soportada.

Es relevante para desarrolladores que necesiten ejecutar localmente un modelo multimodal de razonamiento con ventana amplia (se han probado prompts de hasta 64K tokens) en un Mac con memoria unificada abundante, aceptando que el ecosistema de ejecución está limitado a oMLX y que otras opciones como llama.cpp o vLLM no están soportadas ni testeadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (familia qwen4_moe), incluye torre de visión y cabeza MTP |
| Parametros totales | no disponible (el nombre del repo indica 35B totales, sin verificar) |
| Parametros activos | no disponible (el sufijo A3B sugiere 3B activos, sin verificar) |
| Longitud de contexto | no disponible (se han medido prompts de hasta 64K tokens) |
| Tipos de cuantizacion | oQ2e (oQ nivel 2, variante enhanced con matriz de importancia), grupo de 64, MTP preservado, tabla n-gram sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (55,4 GB en disco) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen4 y presenta una arquitectura de mezcla de expertos (MoE) con torre de visión, lo que lo sitúa en la categoría image-text-to-text. Incluye además una cabeza de predicción multi-token (MTP) y una tabla de búsqueda n-gram, probablemente empleada para decodificación especulativa o propuestas de tokens. Esta versión es exclusivamente una cuantización de pesos: no hay fine-tuning ni modificaciones respecto al modelo ukisai/Swift-Qwen4-35B-A3B, y los archivos fuente proceden de la revisión 1b5a2e9eaf9d sin cambios.

La cuantización se realizó con oMLX v0.8.6rc2 mediante el cuantizador mixto oQ en nivel 2 enhanced, que usa una matriz de importancia para asignar más bits a los tensores sensibles. La calibración empleó el conjunto integrado oqe_code_multilingual con muestras de 512 tokens, partiendo de 128 muestras y ampliando de 128 en 128 hasta cubrir todos los expertos, con semilla 4002 compartida por todos los niveles oQ del mismo modelo base. La asignación de bits por tensor queda registrada en config.json. La tabla n-gram se escribió sin cuantizar, en el dtype del checkpoint, y representa aproximadamente 26 GB de cada build, mapeable desde disco por oMLX. No se dispone de datos sobre el entrenamiento original del modelo base (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento (thinking) presente según la evaluación publicada en la model card.
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias a la torre de visión incluida.
- Razonamiento científico y de nivel experto: GPQA Diamond 84,3% en la evaluación local del nivel oQ4e.
- Generación de código: LiveCodeBench v6 57,1% con el mismo harness.
- Respuestas de conocimiento factual sin herramientas: SimpleQA 9,0% sobre una muestra de 300 preguntas.
- Decodificación especulativa mediante cabeza MTP y tabla n-gram, ambos preservados en la cuantización.
- Capacidades multilingües: el conjunto de calibración es multilingüe, pero la model card no enumera los idiomas soportados.
- Soporte de tool calling y uso en agentes: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple silicon: ejecutar un MoE multimodal en un Mac Studio o MacBook con memoria unificada suficiente, usando oMLX como runtime y mapeando la tabla n-gram desde disco para no consumir RAM.
- Razonamiento científico y matemático de alta exigencia offline: resolver problemas de nivel GPQA o similar sin enviar datos a la nube, aprovechando el modo thinking y la ventana de contexto amplia.
- Asistente multimodal en escritorio: analizar capturas de pantalla, diagramas o documentos escaneados combinando la torre de visión con generación de texto en local.
- Generación de código en entornos aislados: usar el modelo en un equipo sin acceso a internet para asistir en tareas de programación, sabiendo que LiveCodeBench ronda el 57%.
- Procesamiento de documentos largos: prompts de hasta 64K tokens medidos, útiles para resumir informes extensos o mantener conversaciones de muchas interacciones con el contexto completo.
- Evaluación de cuantizaciones: servir como nivel de referencia oQ2e frente a los niveles superiores (oQ2.5e a oQ8e) del mismo modelo base para elegir el equilibrio entre tamaño y precisión.
- Bitácora de experimentos de decodificación especulativa: comparar el efecto de MTP y n-gram en throughput frente a configuraciones sin esas optimizaciones.

## Benchmarks y rendimiento

Evaluación local del nivel oQ4e-ngram-mtp (no es este checkpoint oQ2e), con thinking activado, temperatura 0, límite de 250.000 tokens de salida, 4 peticiones en paralelo y tabla n-gram mapeada desde disco. Una respuesta que alcanza el límite de tokens se cuenta como fallo. Los niveles oQ2e y demás no fueron evaluados.

| Benchmark | Resultado | Cortados por límite | Minutos | Memoria pico | Tokens de salida |
|---|---|---|---|---|---|
| GPQA Diamond | 84,3% | 8 de 198 | 121 | 81,7 GB | 3.130.783 |
| LiveCodeBench v6 | 57,1% | 24 de 175 | 265 | 77,5 GB | 7.295.033 |
| SimpleQA (300 preguntas) | 9,0% | 15 de 300 | 156 | 80,0 GB | 4.231.457 |

Rendimiento medido en Mac Studio (M5 Ultra, 256 GB) con oMLX v0.8.6rc2, generando 1.024 tokens por petición y con la tabla n-gram en disco:

| Prompt | Peticiones paralelas | Prefill tok/s | Salida tok/s | Memoria pico |
|---|---|---|---|---|
| 8K | 1 | 9.133 | 199 | 18,8 GB |
| 8K | 8 | 7.064 | 358 | 24,5 GB |
| 16K | 4 | 8.403 | 255 | 21,9 GB |
| 32K | 4 | 8.153 | 161 | 25,6 GB |
| 64K | 1 | 9.596 | 91 | 22,9 GB |
| 64K | 8 | 7.759 | 99 | 40,8 GB |

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa. El repo ocupa 55,4 GB en disco; medido en M5 Ultra, la memoria pico varía entre 18,8 GB (prompt 8K, 1 petición) y 40,8 GB (prompt 64K, 8 peticiones), con la tabla n-gram mapeada desde disco.
- GPU recomendadas: hardware Apple silicon con memoria unificada; el autor ha probado en M5 Ultra de 256 GB. No hay datos para A100, H100 ni RTX.
- ¿Cabe en GPU consumer? No es un formato compatible con GPUs NVIDIA; requiere Mac. En Apple silicon, los picos medidos empiezan en ~19 GB, lo que encaja en Macs con 24-32 GB de memoria unificada para prompts cortos, siempre que la tabla n-gram se deje en disco.
- Opciones de despliegue: exclusivamente oMLX v0.8.6rc2 o superior, con el loader para esta arquitectura. Otros runtimes MLX no han sido probados. No es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: ver la tabla de la sección anterior; a prompt 8K con 8 peticiones paralelas se alcanzan 358 tok/s agregados de salida.
- Ajustes necesarios: activar trust_remote_code en oMLX por el tokenizer y processor personalizados del modelo base, y activar la opción de offload SSD para la tabla n-gram si se quiere minimizar el uso de RAM.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Este (oQ2e-ngram-mtp) | no disponible (nombre sugiere 35B) | no disponible (64K medidos) | MLX safetensors | Apache 2.0 | No evaluado |
| oQ4e-ngram-mtp (mismo base, 63,4 GB) | no disponible | no disponible | MLX safetensors | Apache 2.0 | GPQA 84,3%, LCB 57,1% |
| oQ3e-ngram-mtp (mismo base, 59,0 GB) | no disponible | no disponible | MLX safetensors | Apache 2.0 | No evaluado |
| ukisai/Swift-Qwen4-35B-A3B (modelo base) | no disponible | no disponible | No disponible | Apache 2.0 | No disponible |

Los niveles oQ del mismo modelo base se generaron con la misma calibración y seed, de modo que difieren únicamente en la asignación de bits (oQ2e = 55,5 GB, oQ3e = 59,0 GB, oQ4e = 63,4 GB, oQ8e = 80,0 GB). No se dispone de datos sobre alternativas de otros autores para comparar.

## Limitaciones y advertencias

- Riesgo de alucinación: SimpleQA del 9,0% en el nivel evaluado indica una fiabilidad factual baja; conviene no confiar en respuestas a preguntas puntuales sin verificación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas: la model card no enumera los idiomas soportados; la calidad fuera de los idiomas dominantes no está documentada.
- Licencia comercial: Apache 2.0, la misma que el modelo base, sin restricciones adicionales reflejadas en la card.
- Restricción de plataforma: solo funciona en oMLX (Apple silicon) con trust_remote_code activado; no hay soporte verificado para otros runtimes.
- Tamaño real: 55,4 GB en disco a pesar de ser un nivel "2-bit", porque la tabla n-gram sin cuantizar ocupa ~26 GB.
- Evaluación: los resultados publicados corresponden al nivel oQ4e, no a este checkpoint, y consisten en una sola pasada; el propio autor advierte que pasadas repetidas varían varios puntos.
- Límite de tokens fallido: en la evaluación, 8 de 198 respuestas de GPQA y 24 de 175 de LiveCodeBench alcanzaron el límite de salida, lo que conviene tener en cuenta en tareas de razonamiento largo.
- Repositorio con 71 descargas y 0 likes; no hay evidencia de adopción comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ2e-ngram-mtp
- Modelo base (fine-tune): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizador oMLX: https://github.com/jundot/omlx
- Nivel oQ2.5e: https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ2.5e-ngram-mtp
- Nivel oQ4e: https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ4e-ngram-mtp
- Nivel oQ8e: https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ8e-ngram-mtp
- Licencia: LICENSE dentro del repositorio
