# RagingGirlAI/hexadragon-rsi-qwen4-35b-a3b-chiseled

## Resumen

HexaDragon RSI: Qwen4-35B-A3B Chiseled es una coleccion de builds cuantizados en GGUF del modelo Qwen4-35B-A3B Chiseled, publicada por RagingGirlAI el 20 de diciembre de 2026. El objetivo declarado es ejecutar un modelo MoE de aproximadamente 35.000 millones de parametros totales y 3.000 millones activos (el sufijo A3B asi lo indica) en un mini PC con 32 GB de RAM y SoC Snapdragon X1-26-100, mediante formatos como Q4_K, Q8_0 e IQ4_NL aplicados selectivamente a expertos enrutados, al resto de matrices, a la atencion y a la proyeccion de vision.

La particularidad del proyecto es el procedimiento de seleccion: un agente propone una receta de cuantizacion, construye el candidato, lo mide en la maquina objetivo y usa el resultado para elegir la siguiente receta, un bucle que el autor denomina "recursive self-improvement" (RSI). La ficha publica 13 candidatos registrados, de los cuales 11 tienen mediciones con el protocolo vigente. El candidato recomendado en portada, `full-c01-r1`, ocupa 21,2 GB, alcanza 603 tokens/s de prefill a 16.384 tokens de prompt y 36,8 tokens/s de generacion, con una perplejidad de 2,925.

Es relevante ahora porque propone una alternativa reproducible a las cuantizaciones "por defecto" para inferencia local en ARM64: en lugar de un unico tipo de cuantizacion global, explora asignaciones diferenciadas por grupo de matrices y publica los resultados en CSV y JSON junto con las recetas, de modo que otros usuarios pueden replicar o refutar las mediciones en su propio hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) del tipo Qwen4; incluye proyector de vision segun el pipeline image-text-to-text; detalles internos de capas y atencion no disponibles |
| Parametros totales | 20.480.458.752 (suma de pesos en metadatos del Hub); el nombre del modelo indica 35B-A3B, sin desglose oficial publicado |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, no confirmado en la model card) |
| Longitud de contexto | no disponible como limite maximo; las pruebas de velocidad cubren prompts de 512 a 16.384 tokens |
| Tipos de cuantizacion | Q4_K, Q8_0, IQ4_NL, Q5_1 (combinaciones por grupo de matrices: expertos enrutados, resto, atencion, salida) |
| Idiomas soportados | ingles (en) y chino (zh); los textos de evaluacion incluyen tambien aleman |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 36,4 GB con 13 candidatos) |

## Arquitectura y entrenamiento

El modelo base es WarCollarIndustries/Qwen4-35B-A3B-Chiseled, un MoE de la familia Qwen4 con un proyector de vision asociado: el pipeline declarado es image-text-to-text y el repositorio incluye un fichero de proyector de vision en Q8_0. Los candidatos registrados incorporan ademas un fichero MTP (multi-token prediction) en Q4_K y una tabla de n-gramas en IQ4_NL, ambos identicos para todos los candidatos segun la model card. La model card no documenta la arquitectura interna del transformer (numero de capas, dimension del modelo, numero de expertos, top-k de enrutamiento) ni el volumen o composicion de los datos de entrenamiento.

El trabajo propio de este repositorio no es el entrenamiento sino la cuantizacion: cada candidato se construye a partir de la release Q8_0 del modelo base, verificando que los tipos de tensor del fichero final coincidan con la receta propuesta. La metodologia es iterativa y empírica (proponer receta, construir, medir en la maquina objetivo y realimentar el resultado) y los resultados se publican en `results/candidates.csv` y `results/candidates.json`. El motor de inferencia empleado en el protocolo vigente es HexaDragon v2, ejecutado sobre CPU de Snapdragon con Linux (Omarchy). No se han medido candidatos frente a un BF16 completo, por lo que la columna "Loss vs BF16" aparece como N/A en todos los casos.

## Capacidades

- Generacion de texto en ingles y chino, con textos de evaluacion que cubren tambien aleman (pagina de manual de xz).
- Comprension imagen-texto: el pipeline es image-text-to-text y el repo incluye proyector de vision, aunque no se detallan tareas concretas de vision.
- Generacion y analisis de codigo: el benchmark de calidad incluye codigo Python (annotationlib de Python 3.14), QML y documentacion de API.
- Prediccion multi-token (MTP): el repositorio carga un fichero MTP en Q4_K, lo que sugiere soporte de decodificacion especulativa o multi-token en el motor HexaDragon v2.
- Inferencia local on-device en ARM64 (Snapdragon) con el motor HexaDragon v2.
- Capacidades de tool calling, agentes, razonamiento multi-paso o modo "thinking": no disponible en la model card.

## Casos de uso

- Asistencia local en mini PC Snapdragon: el candidato `full-c01-r1` ocupa 21,2 GB y cabría en un equipo de 32 GB, permitiendo un asistente generalista con prompt de hasta 16.384 tokens sin depender de la nube; la velocidad medida (603 tokens/s de prefill a 16k y 36,8 tokens/s de generacion) es suficiente para uso interactivo.
- Trabajo de codigo offline en portatil ARM64: el benchmark de calidad evalua codigo Python y QML, por lo que el modelo se prueba explicitamente en tareas de anotacion y completado de codigo, util en entornos sin conexion o con requisitos de privacidad.
- Documentacion tecnica multilingue: al cubrir ingles, chino y textos de evaluacion en aleman, encaja en generacion de manuales y respuestas sobre documentacion de herramientas y APIs para equipos con documentacion mixta.
- Analisis de documentacion con imagenes: al ser un modelo image-text-to-text con proyector de vision incluido, puede procesar capturas, diagramas o esquemas junto con texto, por ejemplo para explicar manuales tecnicos con ilustraciones.
- Aplicaciones con requisitos de soberania de datos: la licencia Apache 2.0 y el despliegue local permiten uso comercial sin envio de datos a terceros, siempre que se cumplan los terminos del modelo base.
- Evaluacion de cuantizaciones y benchmarking local: el repositorio sirve directamente como banco de pruebas reprod­ucible para comparar recetas de cuantizacion (13 candidatos con NLL, PPL, prefill y decode documentados) en un hardware concreto, util para investigadores que quieran reproducir el método RSI.
- Prototipado de decodificacion especulativa: la inclusion del fichero MTP en Q4_K permite experimentar con prediccion multi-token en el motor HexaDragon v2 y comparar su impacto en la velocidad de generacion.

## Benchmarks y rendimiento

Resultados de calidad (protocolo vigente: ocho textos fijos, 2.048 tokens predichos tras 1.024 de contexto, CPU sin muestreo):

| Candidato | Formato expertos / resto | GB | Prefill (t/s, 1.024) | Decode (t/s, media 512-16.384) | RAM (GiB) | Mean NLL | PPL |
|---|---|---:|---:|---:|---:|---:|---:|
| full-c00-r1 | IQ4_NL + Q5_1 / Q8_0 | 23,2 | 583 | 34,0 | 25,2 | 1,071039 | 2,918 |
| full-c02-r1 | Q4_K + Q5_1 / Q8_0 | 23,2 | 523 | 40,3 | 25,2 | 1,071172 | 2,919 |
| full-c01-r1 (recomendado) | Q4_K / Q8_0 | 21,2 | 768 | 42,1 | 24,6 | 1,073383 | 2,925 |
| full-n2-q8out-r1 | Q4_K / Q8_0 | 21,1 | 740 | 44,9 | 24,5 | 1,073690 | 2,926 |
| full-n4-r1 | Q4_K / Q8_0 + Q4_K atencion | 20,7 | 658 | 45,4 | 24,0 | 1,074199 | 2,928 |
| full-c08-r1 | IQ4_NL / Q8_0 | 21,2 | 686 | 43,3 | 24,6 | 1,074722 | 2,929 |
| full-n2-q4out-r1 | Q4_K / Q8_0 + Q4_K | 20,9 | 781 | 45,0 | 24,2 | 1,079131 | 2,942 |
| full-n1-q8restore-r1 | Q4_K / Q4_K + Q8_0 | 20,3 | 789 | 52,7 | 23,6 | 1,084795 | 2,959 |
| full-n1-r1 | Q4_K / IQ4_NL | 19,8 | 766 | 53,7 | 22,9 | 1,098131 | 2,999 |
| full-e0071-r1 | IQ4_NL / IQ4_NL | 19,8 | 726 | 52,1 | 22,9 | 1,100802 | 3,007 |
| full-e0113-r1 | IQ4_NL / IQ4_NL | 19,8 | 739 | 52,1 | 22,9 | 1,101948 | 3,010 |
| full-e0135-r1 | Q8_0 + IQ4_NL / Q8_0 | 31,9 | N/A | N/A | N/A | N/A | N/A |
| full-e0138-r1 | Q8_0 / Q8_0 | 37,3 | N/A | N/A | N/A | N/A | N/A |

Velocidad declarada en portada para `full-c01-r1` a 16.384 tokens de prompt: 603 tokens/s de prefill y 36,8 tokens/s de generacion. La columna "Loss vs BF16" es N/A para todos los candidatos porque no se ha medido el modelo BF16 completo.

Entorno de medicion: Lenovo IdeaCentre Mini 01Q8X10, Snapdragon X1-26-100, 32 GB de RAM, Omarchy Linux; motor HexaDragon v2; prompts de 512, 1.024, 2.048, 4.096, 8.192 y 16.384 tokens con una respuesta de 128 tokens, semilla 1; cada valor de velocidad es una unica ejecucion.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: entre 19,8 GB (candidatos IQ4_NL/IQ4_NL) y 37,3 GB (full-e0138-r1 en Q8_0); el candidato recomendado necesita 21,2 GB en disco y 24,6 GiB de pico de RAM.
- Hardware de referencia medido: Lenovo IdeaCentre Mini 01Q8X10 con Snapdragon X1-26-100 y 32 GB de RAM, ejecutando en CPU bajo Omarchy Linux.
- GPU dedicadas: no disponible; el repositorio no documenta pruebas en A100, H100 ni RTX 4090, y el foco declarado es ARM64 on-device.
- Consumo en GPU de consumo: no disponible, aunque los candidatos de 19,8-23,2 GB son compatibles en tamano con GPUs de 24 GB si el motor soporta GGUF en GPU.
- Opciones de despliegue: motor HexaDragon v2 (el usado en las mediciones); por el formato GGUF son teoricamente posibles llama.cpp, Ollama o servidores compatibles con GGUF, aunque no se documentan pruebas en la model card.
- Latencia y throughput: 583-789 tokens/s de prefill a 1.024 tokens y 34,0-53,7 tokens/s de decode segun candidato; 603 tokens/s de prefill y 36,8 tokens/s de decode con prompt de 16.384 tokens para `full-c01-r1`.
- Ficheros adicionales necesarios en carga: modelo principal, tabla de n-gramas IQ4_NL, fichero MTP Q4_K y proyector de vision Q8_0 (los tres ultimos identicos para todos los candidatos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaDragon RSI Qwen4-35B-A3B Chiseled (full-c01-r1) | 20,48B en metadatos del Hub (nombre 35B-A3B) | prompt probado hasta 16.384 tokens; maximo no disponible | PPL 2,925; 768 t/s prefill, 42,1 t/s decode en Snapdragon X1-26-100 | Apache 2.0 | GGUF, 13 candidatos, Hugging Face |
| WarCollarIndustries/Qwen4-35B-A3B-Chiseled (modelo base) | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |
| WarCollarIndustries/Qwen4-35B-A3B-Chiseled-GGUF (Q8_0) | no disponible | no disponible | no disponible | no disponible | GGUF Q8_0 en Hugging Face |

No se dispone de datos de otros modelos cuantizados comparables (por ejemplo, de la familia Qwen en 30-40B) dentro de la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos del modelo base ni evaluaciones de seguridad; cualquier uso en produccion debe asumir riesgo de sesgo no cuantificado.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad factual; los unicos indicadores de calidad son NLL y perplejidad sobre ocho textos fijos, que miden fluidez y no veracidad.
- Cobertura linguistica limitada a ingles y chino en la etiqueta de idiomas; el texto de evaluacion en aleman mide perplejidad, no capacidad multilingue general.
- Restricciones de licencia: Apache 2.0 en este repositorio, pero el uso comercial depende de los terminos del modelo base y de la release Q8_0 de la que se derivan; hay que revisar esas fichas antes de producción.
- Las mediciones de velocidad son ejecuciones unicas sobre un equipo concreto (Snapdragon X1-26-100, 32 GB, sin otra carga y por debajo de 55 °C); no deben extrapolarse a otras CPUs, GPUs, sistemas operativos o versiones del motor.
- El protocolo de calidad se ejecuta en CPU sin muestreo con 2.048 tokens por texto; no sustituye a evaluaciones de tareas (codigo, razonamiento, vision) ni a benchmarks estandar.
- Los 11 candidatos con mediciones vigentes y 2 historicos (full-e0135-r1 y full-e0138-r1) no son directamente comparables entre si en todos los campos; los valores historicos estan en ficheros separados.
- La arquitectura y el tamaño exactos no estan confirmados: los metadatos del Hub declaran 20.480.458.752 parametros mientras el nombre indica 35B-A3B, discrepancia que conviene verificar antes de dimensionar infraestructura.
- La compatibilidad con motores distintos de HexaDragon v2 no esta probada en la documentacion disponible, especialmente para el fichero MTP y la tabla de n-gramas.
- La ventana de contexto maxima no se indica; usar prompts por encima de 16.384 tokens no esta respaldado por mediciones ni por la model card.

## Enlaces

- Hugging Face: https://huggingface.co/RagingGirlAI/hexadragon-rsi-qwen4-35b-a3b-chiseled
- Modelo base: https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled
- Release Q8_0 del modelo base (origen de los candidatos): https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled-GGUF
- Candidato recomendado: https://huggingface.co/RagingGirlAI/hexadragon-rsi-qwen4-35b-a3b-chiseled/blob/main/candidates/full-c01-r1.md
- Resultados en CSV: https://huggingface.co/RagingGirlAI/hexadragon-rsi-qwen4-35b-a3b-chiseled/blob/main/results/candidates.csv
- Resultados en JSON: https://huggingface.co/RagingGirlAI/hexadragon-rsi-qwen4-35b-a3b-chiseled/blob/main/results/candidates.json
- Grafica de velocidad: https://huggingface.co/RagingGirlAI/hexadragon-rsi-qwen4-35b-a3b-chiseled/resolve/main/assets/speed-map-full-c01-r1.png
- Licencia: https://huggingface.co/RagingGirlAI/hexadragon-rsi-qwen4-35b-a3b-chiseled/blob/main/LICENSE
