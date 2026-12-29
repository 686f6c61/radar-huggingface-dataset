# VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ2.5e-ngram-mtp

## Resumen

Swift-Qwen4-35B-A3B-oQ2.5e-ngram-mtp es una cuantizacion en formato MLX del modelo ukisai/Swift-Qwen4-35B-A3B, que a su vez es un fine-tune de Qwen/Qwen4-35B-A3B. La ha publicado VeryBoringDataCo con el cuantizador oQ en modo mixto de precision del proyecto oMLX (nivel oQ2.5e, variante con matriz de importancia). El modelo resuelve el problema de ejecutar un modelo MoE de gran tamano en Apple silicon con una huella de disco contenida: 56,0 GB en total, de los cuales unos 26 GB corresponden a una tabla n-gram que se almacena sin cuantizar.

La particularidad tecnica es que conserva la cabeza de prediccion multi-token (MTP) y la tabla n-gram a precision original, dos componentes que suelen perderse en cuantizaciones agresivas a 2-3 bits. El pipeline declarado es image-text-to-text, por lo que incluye torre de vision, y la libreria es mlx, lo que restringe su uso a equipos Apple con memoria unificada.

Es relevante ahora porque demuestra que se puede comprimir un MoE de 35B de parametros totales (con 3B activos segun la nomenclatura del nombre) hasta un nivel efectivo de 2,5 bits manteniendo MTP y n-gram, con velocidades medidas de hasta 354 tokens/s en un Mac Studio M5 Ultra de 256 GB. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con torre de vision y cabeza MTP; transformer segun la nomenclatura Qwen4 |
| Parametros totales | 35B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun el nombre del modelo; no verificado) |
| Longitud de contexto | No disponible explicitamente; se han medido prompts de hasta 64K tokens |
| Tipos de cuantizacion | oQ2.5e (oQ nivel 2.5 enhanced, matriz de importancia, grupo de 64); resto de niveles oQ2e a oQ8e disponibles en repos hermanos |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (para Apple silicon) |
| Tamano en disco | 56,0 GB (de ellos ~26 GB de tabla n-gram sin cuantizar) |
| Cuantizador | oMLX v0.8.6rc2 |
| Cabeza MTP | Preservada |
| Tabla n-gram | Preservada a precision original, no cuantizada |
| Torre de vision | Incluida |

## Arquitectura y entrenamiento

El modelo subyacente es ukisai/Swift-Qwen4-35B-A3B, un fine-tune de Qwen/Qwen4-35B-A3B con arquitectura MoE de tipo qwen4_moe. Segun la nomenclatura del nombre, cuenta con 35B de parametros totales y 3B activos por token, aunque el autor de la ficha advierte que el recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM. El checkpoint anade a la arquitectura base una cabeza de prediccion multi-token (MTP) y una tabla de consulta n-gram, y el pipeline declarado image-text-to-text implica que conserva la torre de vision del modelo original.

Esta publicacion concreta no ha sido entrenada ni ajustada: es una cuantizacion de solo pesos realizada con oMLX v0.8.6rc2 sobre los ficheros del repositorio base en la revision 1b5a2e9eaf9d. La cuantizacion emplea el modo enhanced (oQ2.5e) con matriz de importancia, que decide que pesos conservan mas precision; la calibracion usa el conjunto oqe_code_multilingual con muestras de 512 tokens, ampliadas en pasos de 128 hasta cubrir todos los expertos, y semilla 4002 compartida por todos los niveles. El tamano de grupo es 64 y la asignacion de bits por tensor queda registrada en config.json. La cabeza MTP se preserva y la tabla n-gram se escribe sin cuantizar en el dtype del checkpoint; esta tabla supone unos 26 GB por build y puede mapearse en memoria desde disco en lugar de residir en RAM. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo thinking (se ha evaluado con thinking activado y temperatura 0).
- Generacion de codigo evaluada con LiveCodeBench v6.
- Respuesta a preguntas de conocimiento cientifico avanzado evaluada con GPQA Diamond.
- Respuesta a hechos puntuales evaluada con SimpleQA, sin herramientas ni busqueda.
- Procesamiento de imagen y texto (pipeline image-text-to-text, torre de vision incluida).
- Prediccion multi-token (MTP) preservada, lo que habilita decodificacion especulativa sobre la propia cabeza.
- Consulta n-gram a precision original, orientada a acelerar generacion y memoria mapeada desde disco.
- Soporte de contexto largo: se han medido cargas de hasta 64K tokens con velocidad de prefill de hasta 9.664 tok/s.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada (la evaluacion de SimpleQA se hizo explicitamente sin herramientas).
- Capacidades multilingues: no disponibles (la calibracion usa un conjunto de codigo multilingue, pero no se declaran idiomas soportados).

## Casos de uso

- Inferencia local en Apple silicon de un MoE de 35B: el modelo cabe en un Mac Studio con 256 GB de memoria unificada y ofrece entre 90 y 354 tok/s segun longitud de prompt y concurrencia, lo que permite ejecutar tareas de razonamiento con contexto de 32K o 64K sin salir del equipo.
- Generacion y revision de codigo en entornos de desarrollo individuales: con 57,1% en LiveCodeBench v6, es adecuado para asistencia de programacion con contexto de repositorio amplio, delega el prefill en velocidades de 7.700 a 9.500 tok/s y puede atender hasta 8 peticiones en paralelo con 354 tok/s agregados.
- Servicio de preguntas cientificas con modo thinking: 84,3% en GPQA Diamond con thinking activado y ventana de hasta 64K lo hacen util para prototipos de asistente tecnico en dominios especializados, a costa de hasta 3,1 millones de tokens de salida por bateria de 198 preguntas.
- Procesamiento de imagenes acompanadas de texto: al conservar la torre de vision, sirve para pipelines de descripcion, extraccion o analisis de documentos con imagenes integrados en aplicaciones MLX en local.
- Despliegue con offload de la tabla n-gram: en maquinas con menos RAM, el mapa de disco reduce la presion de memoria y permite cargar el modelo en configuraciones donde un residente en memoria no cabria, manteniendo el consumo observado entre 19,1 y 41,8 GB segun concurrencia y longitud de prompt.
- Investigacion sobre cuantizacion de MoE: el repositorio publica todos los niveles oQ (de 2e a 8e) con la misma calibracion y semilla, lo que lo convierte en un banco de pruebas controlado para medir el efecto de la precision mixta sobre MTP y n-gram.
- Evaluaciones controladas de decodificacion especulativa: al preservar la cabeza MTP, es un punto de partida para experimentar con tecnicas de accelerating basadas en prediccion multi-token en un checkpoint cuantizado.

## Benchmarks y rendimiento

La evaluacion publicada corresponde al nivel oQ4e-ngram-mtp, no al oQ2.5e de este repositorio, que no ha sido evaluado. Fue una ejecucion local con harness independiente, no una entrada oficial de leaderboard: thinking on, temperatura 0, 250.000 tokens de salida maximos, 4 peticiones en paralelo, servido por oMLX con la tabla n-gram mapeada desde disco. Las respuestas que alcanzan el limite de tokens antes de terminar cuentan como fallo. SimpleQA se responde sin herramientas ni busqueda y se corrige con Claude Sonnet 5.5.

| Benchmark | Resultado (nivel oQ4e) | Cortadas en el limite | Minutos | Memoria pico | Tokens de salida |
|---|---|---|---|---|---|
| GPQA Diamond | 84,3% | 8 de 198 | 121 | 81,7 GB | 3.130.783 |
| LiveCodeBench v6 | 57,1% | 24 de 175 | 265 | 77,5 GB | 7.295.033 |
| SimpleQA (muestra de 300) | 9,0% | 15 de 300 | 156 | 80,0 GB | 4.231.457 |

No se han publicado resultados de benchmarks para el nivel oQ2.5e en la informacion disponible. Tampoco hay comparacion directa con modelos similares en la informacion proporcionada.

## Requisitos de hardware

- Plataforma: solo Apple silicon, porque el checkpoint es de libreria mlx. No se ha probado con otros runtimes MLX.
- Tamano en disco: 56,0 GB, de los cuales unos 26 GB son la tabla n-gram; el resto son pesos cuantizados a nivel oQ2.5e, torre de vision y cabeza MTP.
- Memoria observada: entre 19,1 GB (prompt de 8K, 1 peticion) y 41,8 GB (prompt de 64K, 8 peticiones en paralelo) con la tabla n-gram mapeada desde disco en un Mac Studio M5 Ultra de 256 GB.
- Si se carga la tabla n-gram en memoria en lugar de mapearla, la huella aumentaria en aproximadamente 26 GB sobre las cifras anteriores, aunque no se han publicado mediciones en ese modo.
- Rendimiento medido en Mac Studio M5 Ultra (256 GB) con oMLX v0.8.6rc2, 1.024 tokens generados por peticion y tabla n-gram mapeada:

| Prompt | Peticiones | Prefill (tok/s) | Salida (tok/s) | Tiempo | Memoria pico |
|---|---|---|---|---|---|
| 8K | 1 | 9.132 | 193 | 5,3 s | 19,1 GB |
| 8K | 4 | 7.706 | 321 | 12,8 s | 21,1 GB |
| 8K | 8 | 7.214 | 354 | 22,6 s | 23,8 GB |
| 16K | 1 | 9.533 | 186 | 5,5 s | 20,4 GB |
| 16K | 4 | 7.998 | 244 | 16,8 s | 24,6 GB |
| 32K | 1 | 9.470 | 135 | 7,6 s | 21,5 GB |
| 32K | 4 | 8.451 | 166 | 24,6 s | 26,7 GB |
| 64K | 1 | 9.664 | 90 | 11,3 s | 23,3 GB |
| 64K | 4 | 8.400 | 98 | 41,9 s | 33,0 GB |
| 64K | 8 | 7.555 | 98 | 83,3 s | 41,8 GB |

- Despliegue: unicamente oMLX v0.8.6rc2, que incluye el loader para esta arquitectura; se descarga el repositorio en la carpeta de modelos de oMLX y se carga desde su panel o su API. Requiere activar trust_remote_code por modelo, porque el checkpoint incluye tokenizer y processor personalizados del repositorio base.
- No hay datos de vLLM, llama.cpp, Ollama ni TGI: el formato MLX no es compatible con esos runtimes.
- No cabe en GPU consumer convencional (RTX 4090 y similares) por la incompatibilidad de formato y por el tamano; las unicas configuraciones documentadas son Mac con memoria unificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-oQ2.5e-ngram-mtp (este) | 35B totales / 3B activos segun nombre | No disponible; medido hasta 64K | Apache 2.0 | MLX safetensors, solo oMLX |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B segun nombre | No disponible | No disponible en la informacion proporcionada | Repositorio base en Hugging Face; pesos sin cuantizar |
| Qwen/Qwen4-35B-A3B | 35B / 3B segun nombre | No disponible | No disponible en la informacion proporcionada | Modelo original; checkpoint de referencia |
| VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ4e-ngram-mtp | 35B / 3B segun nombre | Igual que el oQ2.5e | Apache 2.0 | 63,4 GB, MLX; es el nivel evaluado con 84,3% GPQA Diamond |

Los repositorios hermanos oQ2e (55,5 GB) y oQ2.7e (56,7 GB) son alternativas directas de compromiso entre tamano y fidelidad, construidas con la misma semilla de calibracion. Los niveles oQ3e a oQ8e suben de 59,0 GB a 80,0 GB.

## Limitaciones y advertencias

- Solo funciona en Apple silicon y solo con oMLX v0.8.6rc2; no se ha probado con otros runtimes MLX ni con ecosistemas CUDA.
- El recuento de parametros del nombre no esta verificado y no debe usarse como base para calcular requisitos de memoria.
- El nivel especifico de este repositorio (oQ2.5e) no tiene evaluacion publicada: los numeros de GPQA Diamond, LiveCodeBench v6 y SimpleQA corresponden al nivel oQ4e, mas grande, y no son extrapolables.
- Los benchmarks son una ejecucion local unica con harness independiente; el propio autor indica que pasadas repetidas de builds comparables han variado varios puntos, por lo que diferencias pequenas son ruido.
- SimpleQA obtiene 9,0%, lo que indica una tasa de acierto muy baja en preguntas factuales sin herramientas ni busqueda y un riesgo alto de alucinacion en tareas de conocimiento puntual.
- En GPQA Diamond se superaron los 250.000 tokens de salida en 8 de 198 preguntas y las respuestas se cortaron, lo que senala tendencia a razonamientos muy largos en algunos casos.
- El codigo de tokenizer y processor es personalizado y exige trust_remote_code activado, lo que implica ejecutar codigo del repositorio.
- La tabla n-gram ocupa unos 26 GB por build; si se carga en memoria en lugar de mapearla desde disco, la RAM necesaria aumenta de forma proporcional.
- Licencia Apache 2.0, igual que el modelo base: permite uso comercial, aunque conviene verificar las condiciones del repositorio ukisai/Swift-Qwen4-35B-A3B, cuya licencia no aparece en la informacion disponible.
- No se declaran idiomas soportados, por lo que no hay garantia de rendimiento fuera del ingles en los datos de evaluacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ2.5e-ngram-mtp
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizador oMLX: https://github.com/jundot/omlx
- Nivel oQ2e: https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ2e-ngram-mtp
- Nivel oQ4e: https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ4e-ngram-mtp
- Licencia: LICENSE dentro del repositorio Hugging Face
