# VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ6e-ngram-mtp

## Resumen

Swift-Qwen4-35B-A3B-oQ6e-ngram-mtp es una cuantización de precisión mixta en formato MLX del modelo ukisai/Swift-Qwen4-35B-A3B, que a su vez es un ajuste fino de Qwen/Qwen4-35B-A3B. La publica el usuario VeryBoringDataCo y está pensada exclusivamente para Apple Silicon, ya que utiliza la librería MLX y el cuantizador oQ de oMLX (versión v0.8.6rc2). El identificador delata su arquitectura MoE: 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, e incorpora torre de visión, cabeza de predicción multi-token (MTP) y una tabla de búsqueda n-gram.

El problema que resuelve es doble. Por un lado, reduce el peso en disco del modelo base a niveles de cuantización oQ6 potenciada (oQ6e), con 71,8 GB en el repositorio y una asignación de bits por tensor guiada por una matriz de importancia. Por otro, preserva dos componentes que otras cuantizaciones suelen degradar o eliminar: la cabeza MTP, que permite decodificación especulativa, y la tabla n-gram, que se guarda sin cuantizar en la precisión original del checkpoint (unos 26 GB) para aprovechar su capacidad de memory-mapping desde disco.

Es relevante ahora porque demuestra una tendencia concreta en el ecosistema de modelos abiertos: cuantizaciones específicas de plataforma que mantienen intactas las estructuras auxiliares de decodificación en lugar de optimizar únicamente el tamaño de los pesos. El modelo se publica bajo licencia Apache 2.0, la misma que el base, y sus pesos están en safetensors MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), con torre de visión, cabeza MTP y tabla n-gram |
| Parametros totales | 35B (según el identificador del modelo; recuento no verificado) |
| Parametros activos | 3B (según el identificador del modelo; recuento no verificado) |
| Longitud de contexto | No disponible en la información proporcionada (se han realizado pruebas con prompts de hasta 64K tokens) |
| Tipos de cuantizacion | oQ6e (nivel oQ6 en modo enhanced, con matriz de importancia; tamaño de grupo 64; asignación por tensor en config.json) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors MLX (formato exclusivo para Apple Silicon) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (qwen4_moe) con 35B de parámetros totales y 3B activos por token, según indica su identificador. Al tratarse de un pipeline image-text-to-text, incluye una torre de visión que integra entrada de imagen en el mismo espacio de tokens que el texto. Además, el checkpoint conserva dos mecanismos auxiliares para acelerar la generación: una cabeza de predicción multi-token (MTP) y una tabla de búsqueda n-gram almacenada a precisión original del checkpoint.

Esta ficha es una cuantización, no un reentrenamiento: la model card afirma explícitamente que solo se modifican los pesos y que no hay ajuste fino ni otros cambios. El proceso se llevó a cabo con oMLX v0.8.6rc2 sobre los archivos del repositorio base en la revisión 1b5a2e9eaf9d. El calibrado usó el conjunto oqe_code_multilingual de oMLX con muestras de 512 tokens, solicitando 128 inicialmente y extendiendo en pasos de 128 hasta 1.024 hasta cubrir todos los expertos; la semilla de calibración es 4002 y es idéntica para todos los niveles publicados, por lo que todos comparten una misma matriz de importancia. La tabla n-gram se escribe sin cuantizar en la precisión del checkpoint y representa unos 26 GB de cada build, cantidad que puede mapearse en memoria desde disco mediante la opción de offload SSD de oMLX.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento activado (thinking on) en la evaluación publicada.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text), gracias a la torre de visión incluida.
- Generación de código: se ha evaluado en LiveCodeBench v6 con un 57,1 %, lo que confirma capacidad funcional en tareas de programación.
- Conocimiento y razonamiento de dominio científico: evaluado en GPQA Diamond con un 84,3 %.
- Predicción multi-token y decodificación especulativa gracias a la cabeza MTP preservada.
- Cacheo de continuaciones mediante la tabla n-gram a precisión original, explotable por oMLX con mapeo de memoria desde disco.
- Procesamiento de prompts largos: la batería de rendimiento llega hasta 64K tokens de prompt.
- Soporte de conversaciones con varias peticiones en paralelo: los benchmarks se ejecutaron con 4 peticiones simultáneas y el estudio de velocidad llega a 8.
- Capacidad de tool calling y de agentes: no disponible en la información proporcionada.
- Capacidades multilingües concretas: no disponible (el conjunto de calibración se llama oqe_code_multilingual, pero la model card no detalla los idiomas resultantes).

## Casos de uso

- Asistentes de programación en local sobre Mac con chip Apple Silicon: el modelo mantiene la cabeza MTP y la tabla n-gram, de modo que oMLX puede aplicar decodificación especulativa y cacheo de continuaciones sin red, algo adecuado para entornos con requisitos de privacidad y con un modelo base evaluado en LiveCodeBench v6.
- Razonamiento científico interactivo con manejadores de la disciplina: el 84,3 % en GPQA Diamond lo hace apto para asistencia técnica en laboratorio o revisión de hipótesis cuando no se dispone de GPU y se opera desde un Mac Studio con 128 GB o más de memoria unificada.
- Análisis de documentos extensos con entrada multimodal: al combinar torre de visión y prompts de hasta 64K tokens, se pueden procesar capturas de artículos, informes escaneados o diagramas acompañados de texto largo en una sola pasada.
- Servidor de inferencia personal con concurrencia moderada: la medición de oMLX con 8 peticiones paralelas sobre 8K de prompt arroja 349 tok/s de salida con 38 GB de pico, suficiente para un equipo pequeño que comparta el modelo desde un Mac Studio.
- Prototipado de pipelines en Apple Silicon antes de migrar a producción: validar prompts y flujos con la versión oQ6e en MLX permite desarrolladores de aplicaciones con entrada visual iterar en local sin depender de servicios externos.
- Cuantización de referencia para estudios de impacto de trayectorias de cuantización: al publicarse el mismo modelo en siete niveles oQ con la misma semilla de calibración, este checkpoint es útil para medir cuánto se degrada el rendimiento al bajar de oQ6 a oQ2 mientras se mantiene la tabla n-gram.
- Flujos de visión y texto en entornos administrativos o sanitarios donde los datos no pueden salir del Apple Silicon local: la licencia Apache 2.0 permite uso interno y comercial sin restricciones de redistribución, siempre que se conserven los avisos de licencia.
- Acceso de bajo coste a un modelo de razonamiento de 35B con 3B activos: en hardware con memoria unificada grande, la aritmética dispersa del MoE permite velocidades de 92 a 219 tok/s según el tamaño de prompt, frente a lo que costaría un 35B denso en el mismo equipo.

## Benchmarks y rendimiento

La evaluación que reporta la model card corresponde al nivel oQ4e-ngram-mtp, no a este oQ6e, y se realizó con un arnés independiente local, sin ser una entrada oficial de leaderboard. Ajustes: modo thinking activado, temperatura 0, un máximo de 250.000 tokens de salida, 4 peticiones en paralelo, servido por oMLX con la tabla n-gram mapeada desde disco. Una respuesta que alcanza el límite de tokens sin terminar cuenta como fallo. Se hizo una pasada; el autor advierte que pasadas repetidas de builds comparables han diferido en varios puntos, por lo que las diferencias pequeñas deben tratarse como ruido. SimpleQA se respondió sin herramientas ni búsqueda y fue corregido por Claude Sonnet 5.5 con el prompt grader estándar.

| Benchmark | Puntuación | Cortadas en el límite | Minutos | Memoria pico | Tokens de salida |
|---|---|---|---|---|---|
| GPQA Diamond | 84,3 % | 8 de 198 | 121 | 81,7 GB | 3.130.783 |
| LiveCodeBench v6 | 57,1 % | 24 de 175 | 265 | 77,5 GB | 7.295.033 |
| SimpleQA (muestra de 300 preguntas) | 9,0 % | 15 de 300 | 156 | 80,0 GB | 4.231.457 |

No se han publicado resultados de benchmarks para este nivel oQ6e en la información disponible. Las cifras de rendimiento de velocidad y memoria corresponden también a oQ6e pero en pruebas sintéticas: Mac Studio (M5 Ultra, 256 GB), oMLX v0.8.6rc2 con la tabla n-gram mapeada desde disco, prompt de longitud dada y 1.024 tokens generados (ver sección de requisitos de hardware).

## Requisitos de hardware

- Hardware objetivo: exclusivamente Apple Silicon. No se ha probado en otras plataformas (el repo usa librería MLX).
- Peso en disco: 71,8 GB, de los cuales unos 26 GB corresponden a la tabla n-gram sin cuantizar, que oMLX puede mapear en memoria desde disco en lugar de mantenerla en RAM.
- Memoria pico medida por el autor en un Mac Studio (M5 Ultra, 256 GB): de 34,5 GB (8K de prompt, 1 petición) a 57,2 GB (64K de prompt, 8 peticiones en paralelo).
- En la evaluación de benchmarks (4 peticiones en paralelo, modo thinking): memoria pico de 77,5 GB a 81,7 GB.
- GPU recomendadas: no disponibles; el único entorno de referencia del autor es el Mac Studio M5 Ultra. Cabe un Mac Studio o MacBook Pro con 128 GB o más de memoria unificada si se desea ejecutar con 4 a 8 peticiones y prompts largos; con 64 GB puede ejecutarse con una sola petición y prompts cortos, aunque el margen de memoria es estrecho en los picos medidos.
- Despliegue: oMLX v0.8.6rc2 (probado), con la opción trust_remote_code activada porque el repo incluye tokenizador y procesador personalizados. Otros runtimes MLX no han sido probados. No hay soporte declarado para vLLM, llama.cpp, Ollama, TGI ni similares.
- Latencia y throughput medidos por el autor (Mac Studio M5 Ultra 256 GB, oMLX v0.8.6rc2, tabla n-gram mapeada):

| Prompt | Peticiones en paralelo | Prefill tok/s | Salida tok/s | Tiempo total | Memoria pico |
|---|---|---|---|---|---|
| 8K | 1 | 9.296 | 219 | 4,7 s | 34,5 GB |
| 8K | 2 | 8.350 | 242 | 8,4 s | 34,6 GB |
| 8K | 4 | 8.162 | 319 | 12,8 s | 35,3 GB |
| 8K | 8 | 7.158 | 349 | 23,5 s | 38,0 GB |
| 16K | 1 | 9.705 | 182 | 5,6 s | 35,4 GB |
| 16K | 2 | 8.940 | 209 | 9,8 s | 35,4 GB |
| 16K | 4 | 8.415 | 244 | 16,8 s | 37,3 GB |
| 16K | 8 | 7.388 | 250 | 32,8 s | 42,2 GB |
| 32K | 1 | 9.823 | 141 | 7,2 s | 36,5 GB |
| 32K | 2 | 9.031 | 149 | 13,7 s | 37,2 GB |
| 32K | 4 | 8.626 | 167 | 24,6 s | 39,9 GB |
| 32K | 8 | 7.784 | 168 | 48,7 s | 45,4 GB |
| 64K | 1 | 10.056 | 92 | 11,2 s | 38,4 GB |
| 64K | 2 | 9.110 | 94 | 21,7 s | 43,2 GB |
| 64K | 4 | 8.415 | 98 | 41,8 s | 48,6 GB |
| 64K | 8 | 7.690 | 98 | 83,5 s | 57,2 GB |

## Comparativa con modelos similares

La familia completa de cuantizaciones del mismo modelo base comparte arquitectura, licencia y semilla de calibración; lo único que cambia es el nivel oQ y el tamaño en disco.

| Repo | Nivel oQ | Tamaño en disco | Licencia | Formato |
|---|---|---|---|---|
| oQ2e-ngram-mtp | oQ2e | 55,5 GB | Apache 2.0 | Safetensors MLX |
| oQ2.5e-ngram-mtp | oQ2.5e | 56,0 GB | Apache 2.0 | Safetensors MLX |
| oQ2.7e-ngram-mtp | oQ2.7e | 56,7 GB | Apache 2.0 | Safetensors MLX |
| oQ3e-ngram-mtp | oQ3e | 59,0 GB | Apache 2.0 | Safetensors MLX |
| oQ3.5e-ngram-mtp | oQ3.5e | 60,0 GB | Apache 2.0 | Safetensors MLX |
| oQ4e-ngram-mtp | oQ4e | 63,4 GB | Apache 2.0 | Safetensors MLX |
| oQ6e-ngram-mtp (este) | oQ6e | 71,8 GB | Apache 2.0 | Safetensors MLX |

El único punto de referencia de rendimiento dentro de la familia se ha medido en oQ4e (GPQA Diamond 84,3 %, LiveCodeBench v6 57,1 %). Este oQ6e conserva más precisión por tensor pero ocupa 8,4 GB más en disco que oQ4e. Comparaciones con el modelo base sin cuantizar, o con cuantizaciones estándar de 4 y 8 bits de la misma familia, no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Exclusivo de Apple Silicon: la librería es MLX y no hay soporte acreditado en CUDA u otros backends. Un usuario con GPU NVIDIA no puede desplegarlo sin integrar oMLX o MLX por su cuenta.
- El repo incluye tokenizador y procesador personalizados; hay que activar trust_remote_code en oMLX, lo que ejecuta código de terceros.
- Riesgo de alucinación elevado en preguntas factuales cortas sin herramientas: SimpleQA cae al 9,0 % en el build hermano oQ4e.
- La evaluación publicada corresponde a oQ4e, no a oQ6e; no hay datos propios de este nivel oQ6e. Las cifras de evaluación son de un solo pase y el autor reconoce diferencias de varios puntos entre pasadas comparables.
- Las pruebas de velocidad y memoria dependen de un único equipo de referencia (Mac Studio M5 Ultra, 256 GB) y de memorias unificadas no comunes en portátiles; extrapolar a un MacBook de 64 GB sin validación previa es arriesgado.
- La tabla n-gram ocupa unos 26 GB del repo y, si no se activa el offload a disco, se carga en memoria; eso reduce el margen disponible para el contexto y las peticiones concurrentes.
- La información no detalla los idiomas cubiertos por el modelo; la única pista es el nombre del conjunto de calibración oqe_code_multilingual. Si el uso requiere multilingüismo, hay que validarlo empíricamente.
- Licencia Apache 2.0: uso comercial y redistribución permitidos, siempre con los avisos de licencia correspondientes y conservando la referencia al modelo base. No se puede añadir a la cuantización esta clase de restricciones adicionales si el archivo LICENSE original no las prevé.
- El recuento de parámetros de 35B/3B no ha sido verificado por el autor de la ficha; proviene del identificador y no se ha comprobado tensor a tensor.
- El modelo hereda cualquier sesgo del base Qwen4-35B-A3B y del ajuste Swift de ukisai; no hay una sección específica de sesgos en la model card.
- No se ha publicado ninguna lista de mitigaciones, límites de contexto oficiales ni política de uso responsable para esta cuantización.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ6e-ngram-mtp
- Modelo base inmediato: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizador oMLX: https://github.com/jundot/omlx
- Otros niveles publicados: 
  - https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ2e-ngram-mtp
  - https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ2.5e-ngram-mtp
  - https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ2.7e-ngram-mtp
  - https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ3e-ngram-mtp
  - https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ3.5e-ngram-mtp
  - https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ4e-ngram-mtp
