# VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ6e-ngram-mtp

## Resumen

Swift-Qwen4-35B-A3B-oQ6e-ngram-mtp es una cuantización de precisión mixta en formato MLX del modelo ukisai/Swift-Qwen4-35B-A3B, que a su vez es un fine-tune de Qwen/Qwen4-35B-A3B. Lo publica VeryBoringDataCo y está pensado exclusivamente para Apple silicon, ya que usa la librería MLX y el cuantizador oMLX (v0.8.6rc2) en su nivel oQ6e, que emplea una matriz de importancia para asignar más bits a los pesos más sensibles.

El checkpoint conserva la cabeza de predicción multi-token (MTP) y la tabla de n-gramas sin cuantizar, lo que lo hace especialmente interesante para despliegues locales con decodificación especulativa sobre hardware Apple. El repo ocupa 71,8 GB, de los cuales unos 26 GB corresponden a la tabla de n-gramas, que puede mapearse en memoria desde disco. La arquitectura subyacente es un MoE de Qwen con torre de visión incluida, y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia Qwen4, tag qwen4_moe), con torre de visión |
| Parametros totales | 35B segun el nombre del modelo (recuento sin verificar en la ficha de HF) |
| Parametros activos | 3B (A3B, segun el nombre del modelo; sin verificar) |
| Longitud de contexto | No disponible en la informacion proporcionada (se han medido prompts de hasta 64K tokens) |
| Tipos de cuantizacion | oQ6e (oQ nivel 6, modo enhanced con matriz de importancia), group size 64 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (solo Apple silicon) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen con aproximadamente 35B parámetros totales y 3B activos por token, según la nomenclatura del repositorio. Incluye torre de visión (el pipeline es image-text-to-text) y una cabeza MTP (multi-token prediction) que se ha preservado intacta en esta cuantización, junto con una tabla de n-gramas almacenada a precisión original. Esta combinación sugiere soporte para decodificación especulativa o aceleración por n-gramas en el runtime oMLX.

La cuantización se realizó con oMLX v0.8.6rc2 a partir de los ficheros del repo base en la revisión `1b5a2e9eaf9d`, sin modificar pesos más allá de la cuantización. Se usó el conjunto de calibración `oqe_code_multilingual` con muestras de 512 tokens (128 solicitadas, ampliadas hasta 1.024 hasta cubrir todos los expertos) y semilla 4002. La asignación de bits por tensor está registrada en `config.json`. No se dispone de información sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento, con modo thinking (etiquetas think) según la evaluación publicada.
- Comprensión de imágenes y texto (pipeline image-text-to-text, torre de visión incluida).
- Generación de código: evaluado en LiveCodeBench v6.
- Razonamiento científico: evaluado en GPQA Diamond.
- Predicción multi-token (MTP) y tabla de n-gramas para decodificación acelerada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código local en Mac: el modelo puede servir autocompletado y generación de código en un Mac Studio con 128-256 GB de RAM unificada, aprovechando el formato MLX y la cabeza MTP para reducir latencia en generación.
- Análisis de documentos con imágenes: gracias a la torre de visión y a prompts medidos de hasta 64K tokens, es adecuado para extraer información de capturas, diagramas o PDFs renderizados en flujos locales sin enviar datos a la nube.
- Razonamiento científico asistido: con un 84,3% en GPQA Diamond (nivel oQ4e), puede emplearse como apoyo en revisión de hipótesis o resolución de problemas técnicos, siempre con verificación humana.
- Evaluación de modelos y benchmarking local: el repo incluye datos de rendimiento y memoria que permiten reproducir pruebas en Apple silicon y comparar niveles de cuantización (oQ2e a oQ8e).
- Procesamiento por lotes en local: con 8 peticiones en paralelo a 8K de prompt se alcanzan 349 tok/s de salida y 38 GB de pico de memoria, útil para clasificación o resumen masivo de textos.
- Prototipado de agentes con decodificación especulativa: la tabla de n-gramas y la cabeza MTP permiten experimentar con técnicas de aceleración en entornos MLX antes de llevar el modelo a producción.
- Investigación sobre cuantización de MoE: la asignación por tensor en `config.json` y la matriz de importancia compartida sirven para estudiar el impacto de la precisión mixta en modelos MoE.

## Benchmarks y rendimiento

Evaluación local del nivel oQ4e-ngram-mtp (no del oQ6e de esta ficha), con thinking activado, temperatura 0, 250.000 tokens máximos de salida y 4 peticiones en paralelo. No es una entrada oficial de leaderboard.

| Benchmark | Resultado | Cortados por límite | Minutos | Memoria pico | Tokens de salida |
|---|---|---|---|---|---|
| GPQA Diamond | 84,3% | 8 de 198 | 121 | 81,7 GB | 3.130.783 |
| LiveCodeBench v6 | 57,1% | 24 de 175 | 265 | 77,5 GB | 7.295.033 |
| SimpleQA (muestra de 300) | 9,0% | 15 de 300 | 156 | 80,0 GB | 4.231.457 |

Rendimiento medido en Mac Studio (M5 Ultra, 256 GB) con oMLX v0.8.6rc2 y tabla de n-gramas mapeada desde disco (1.024 tokens generados por petición):

| Prompt | Peticiones | Prefill tok/s | Salida tok/s | Tiempo total | Memoria pico |
|---|---|---|---|---|---|
| 8K | 1 | 9.296 | 219 | 4,7 s | 34,5 GB |
| 8K | 8 | 7.158 | 349 | 23,5 s | 38,0 GB |
| 16K | 1 | 9.705 | 182 | 5,6 s | 35,4 GB |
| 32K | 1 | 9.823 | 141 | 7,2 s | 36,5 GB |
| 64K | 1 | 10.056 | 92 | 11,2 s | 38,4 GB |
| 64K | 8 | 7.690 | 98 | 83,5 s | 57,2 GB |

## Requisitos de hardware

- Solo Apple silicon: el checkpoint es MLX safetensors y solo se ha probado con oMLX v0.8.6rc2.
- Tamaño en disco: 71,8 GB (unos 26 GB son la tabla de n-gramas, mapeable desde disco).
- Memoria unificada estimada: 34,5-38 GB con prompts de 8K-64K y 1 petición; hasta 57,2 GB con 8 peticiones en paralelo a 64K.
- La evaluación con thinking y 250.000 tokens de salida alcanzó picos de 77,5-81,7 GB, por lo que se recomienda un equipo con al menos 128 GB de memoria unificada para uso intensivo.
- No cabe en GPUs consumer NVIDIA ni en Apple silicon de gama básica; requiere Mac Studio o MacBook Pro de gama alta.
- Despliegue: únicamente oMLX (dashboard o API), con `trust_remote_code` activado y la opción de offload SSD de la tabla de n-gramas. Otros runtimes MLX no han sido probados.
- Throughput: 92-349 tok/s de salida según longitud de prompt y paralelismo; prefill de 7.158-10.056 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-oQ6e-ngram-mtp (este) | ~35B totales / 3B activos | No disponible (medido hasta 64K) | GPQA 84,3% y LCB 57,1% en nivel oQ4e | Apache 2.0 | Solo MLX / Apple silicon |
| ukisai/Swift-Qwen4-35B-A3B | ~35B / 3B activos | No disponible | No disponible | Apache 2.0 | Formato original del repo base |
| Qwen/Qwen4-35B-A3B | ~35B / 3B activos | No disponible | No disponible | No disponible en la información | Repositorio oficial de Qwen |

No se dispone de datos de benchmarks de los modelos base en la información proporcionada, por lo que la comparación de rendimiento no puede completarse.

## Limitaciones y advertencias

- Solo funciona en Apple silicon con MLX; no es desplegable en vLLM, TGI, llama.cpp ni Ollama.
- El repositorio ocupa 71,8 GB y requiere memoria unificada elevada (más de 80 GB para evaluaciones largas con thinking).
- El modelo base es un fine-tune de terceros (ukisai) sobre Qwen4; no hay información sobre sus datos de entrenamiento ni sobre sesgos.
- SimpleQA obtiene un 9,0%, lo que indica una tasa alta de errores en preguntas factuales; riesgo de alucinación relevante en tareas de conocimiento.
- En la evaluación, un número significativo de respuestas se cortó por el límite de tokens (8/198 en GPQA, 24/175 en LiveCodeBench, 15/300 en SimpleQA), lo que puede infravalorar el rendimiento real.
- Los benchmarks publicados corresponden al nivel oQ4e, no al oQ6e de esta ficha; no hay evaluación del nivel aquí publicado.
- Los resultados varían varios puntos entre ejecuciones repetidas, según el propio autor.
- Idiomas soportados no documentados; no se garantiza un rendimiento adecuado en castellano.
- Licencia Apache 2.0 heredada del modelo base; conviene revisar el LICENSE del repo base por si hay condiciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ6e-ngram-mtp
- Modelo base (fine-tune): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizador oMLX: https://github.com/jundot/omlx
- Otros niveles de cuantización: https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ2e-ngram-mtp, https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ3e-ngram-mtp, https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ4e-ngram-mtp, https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ5e-ngram-mtp, https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ8e-ngram-mtp
