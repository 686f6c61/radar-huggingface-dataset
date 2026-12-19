# sambit9238/Muse-Glimmer-1.5-30B-FFN-Pruned10-GGUF

## Resumen

Muse-Glimmer-1.5-30B-FFN-Pruned10-GGUF es una versión experimental y no oficial del modelo meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario sambit9238. Se trata de una poda del 10 % de las neuronas de las capas feed-forward (FFN), seleccionadas a partir de estadísticas de activación, aplicada sobre el archivo GGUF Q4_K oficial. El resultado reduce el tamaño del fichero de 15,69 GB a 14,52 GB, lo que permite ejecutar el modelo junto con el drafter oficial DFlash-2 en una GPU de 16 GB.

La relevancia de esta variante es práctica: en tarjetas de 16 GB el modelo oficial no puede beneficiarse de la decodificación especulativa, porque el drafter empuja demasiadas capas FFN a la CPU. Con la poda, solo quedan tres capas pequeñas en CPU y la aceleración del drafter se conserva en gran medida, pasando de 75,9 tok/s (oficial sin drafter) a 154,4 tok/s en el mismo escenario. El coste es una caída de precisión pequeña y parcialmente no significativa, concentrada en tareas de código.

El modelo base tiene 25.779.400.192 parámetros según los metadatos del Hub y se distribuye en formato GGUF para llama.cpp, con licencia Apache 2.0 heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas FFN podadas de forma no uniforme (anchuras distintas por capa) |
| Parametros totales | 25.779.400.192 (metadatos del Hub); neuronas FFN: 934.400 tras poda (frente a 1.038.336 del original) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 16K medido en el escenario de 16 GB; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K (única cuantización publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta además a la usage policy del modelo original) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una poda estructural del 10 % de las neuronas feed-forward del Muse-Glimmer-1.5-30B original, seleccionadas mediante estadísticas de activación. No es un reentrenamiento ni una destilación: los pesos restantes se conservan y las capas afectadas quedan con anchuras FFN distintas entre sí, lo que obliga a aplicar un parche de tres líneas (`llama-cpp-muse-glimmer-per-layer-ffn.patch`) para que llama.cpp acepte cargar el fichero. La poda se aplicó sobre el Q4_K oficial, no sobre los pesos en precisión completa.

No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO) en la documentación proporcionada. La innovación técnica destacable de esta variante es de despliegue, no de entrenamiento: al reducir el tamaño lo suficiente, el modelo y el drafter DFlash-2 caben casi por completo en 16 GB de VRAM, lo que permite usar decodificación especulativa con una aceptación de borradores del 42,7 % (frente al 45,0 % del original). Solo el 5 % de las salidas son idénticas token a token a las del modelo oficial, por lo que debe tratarse como un modelo ligeramente distinto y no como una compresión sin pérdida.

## Capacidades

- Generación de texto conversacional en el pipeline declarado (conversational).
- Razonamiento matemático: 97,2 % en GSM8K (primeros 250 ejemplos del test) frente al 97,6 % del oficial.
- Generación de código: 90,2 % en HumanEval (82 tareas pares) frente al 93,9 % del oficial.
- Extracción estructurada: 99,0 % en extracción de obligaciones contractuales a JSON sobre 100 casos sintéticos.
- Decodificación especulativa compatible con el drafter oficial DFlash-2 mediante llama.cpp.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling, agentes, modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en GPU de 16 GB: es el caso de uso principal y explícito del autor. Con contexto de 8K, tres capas FFN en CPU y el drafter DFlash-2 se obtienen 154,4 tok/s, más del doble que el modelo oficial sin drafter (75,9 tok/s) en la misma tarjeta.
- Generación de respuestas largas sobre prompts de 2K a 6K tokens: la decodificación rápida compensa el mayor tiempo hasta el primer token (0,33 s frente a 0,14 s para 512 tokens; 3,58 s frente a 1,36 s para 6.144 tokens) cuando la respuesta supera aproximadamente 110 tokens con prompt de 2K o 330 tokens con prompt de 6K.
- Extracción de información estructurada de documentos: con un 99,0 % de acierto en extracción JSON de obligaciones contractuales, es adecuado para pipelines de extracción, aunque para respuestas cortas sobre prompts largos el modelo oficial sin drafter es más rápido en conjunto.
- Asistencia de código en estación de trabajo con GPU de 16 GB: HumanEval del 90,2 % permite autocompletado y generación de funciones, con la advertencia de que el 6,1 % de las salidas de código entran en bucle hasta el límite de tokens.
- Razonamiento matemático de nivel escolar: GSM8K del 97,2 % lo hace utilizable para resolución de problemas aritméticos en entornos con recursos limitados.
- Servidor de chat multi-turno con contexto de 8K a 16K: con 125,0 tok/s a 16K y cinco capas en CPU, es viable para atención al cliente o asistentes conversacionales en hardware de gama media.
- Evaluación e investigación sobre poda de modelos: el repo incluye el parche de llama.cpp y datos medidos de aceptación del drafter, útil para estudiar el compromiso entre tamaño, velocidad y precisión.

## Benchmarks y rendimiento

Precisión medida con Q4_K + DFlash-2 y decodificación greedy:

| Tarea | Oficial Q4_K | Este modelo | Cambio (IC 95 %) |
|---|---:|---:|---:|
| GSM8K (test, primeros 250) | 97,6 % | 97,2 % | −0,4 (−1,2, +0,0) |
| HumanEval (82 tareas pares) | 93,9 % | 90,2 % | −3,7 (−9,8, +2,4) |
| Extracción JSON de obligaciones contractuales (100, sintético) | 100 % | 99,0 % | −1,0 (−3,0, +0,0) |
| Total (432 ítems) | 97,5 % | 96,3 % | −1,2 (−2,5, +0,0) |
| Salidas en bucle hasta el límite de tokens | 0,2 % | 1,2 % (6,1 % en código) | no disponible |

Rendimiento en GPU de 16 GB (VRAM limitada a 15,5 GiB, greedy, 12 prompts, hasta 384 tokens nuevos):

| Configuración | Contexto | Capas FFN en CPU | Velocidad | vs oficial sin drafter |
|---|---:|---:|---:|---:|
| Oficial Q4_K, sin drafter | 8K | 0 | 75,9 tok/s | 1,00× |
| Oficial Q4_K + DFlash-2 | 8K | 7 | 55,8 tok/s | 0,74× |
| Este modelo + DFlash-2 | 8K | 3 | 154,4 tok/s | 2,03× |
| Este modelo + DFlash-2 | 4K | 2 | 169,0 tok/s | 2,23× |
| Este modelo + DFlash-2 | 16K | 5 | 125,0 tok/s | 1,65× |
| Este modelo, sin drafter | 8K | 0 | 81,9 tok/s | 1,08× |

Tiempo hasta el primer token en GPU de 16 GB:

| Longitud de prompt | Oficial sin drafter | Este modelo + DFlash-2 (-ub 64) |
|---:|---:|---:|
| 512 tokens | 0,14 s | 0,33 s |
| 2.048 tokens | 0,51 s | 1,27 s |
| 6.144 tokens | 1,36 s | 3,58 s |

En una GPU grande con el modelo completamente en VRAM, la velocidad con drafter es 352 tok/s frente a 354 tok/s del oficial, sin cambio apreciable.

## Requisitos de hardware

- VRAM: 15,5 GiB efectivos en el escenario medido (16 GiB menos ~0,5 GiB para pantalla y driver), con tres capas FFN en CPU para 8K de contexto.
- GPU objetivo: tarjetas de 16 GB. NVIDIA de escritorio: RTX 5060 Ti 16 GB, RTX 5070 Ti, RTX 5080, RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080 / 4080 Super. Portátiles NVIDIA: RTX 5080 Laptop, RTX 4090 Laptop, RTX 3080 Ti Laptop. AMD: RX 9070 / 9070 XT, RX 9060 XT 16 GB, RX 7800 XT, RX 7900 GRE, RX 7600 XT. Intel: Arc A770 16 GB, Arc Pro B50. Estación de trabajo y centro de datos: RTX 2000 Ada, RTX PRO 2000 Blackwell, RTX A4000, Tesla T4.
- Solo se probó en NVIDIA (CUDA). DFlash-2 y el parche del loader deberían funcionar en otros backends de llama.cpp, pero la velocidad es desconocida.
- Con 20 GB o más (RTX 4000 Ada, RX 7900 XT, RTX 3090 / 4090, RX 7900 XTX y superiores) el modelo oficial y el drafter caben sin poda, por lo que esta variante no aporta ventaja.
- Despliegue: llama.cpp con soporte para Muse Glimmer 1.5 y DFlash-2, aplicando el parche de FFN por capa. Ejemplo de lanzamiento con `llama-server`, `-ngl 999 -fa on -c 8192 -ub 64`, offload de las capas 49, 50 y 51 a CPU y drafter `dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`.
- Latencia y throughput: ver tablas de benchmarks. `-ub 128` con una capa más en CPU reduce el tiempo hasta el primer token alrededor de un 20 %, aunque su velocidad de decodificación no se midió.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B oficial Q4_K | 25.779.400.192 (1.038.336 neuronas FFN) | hasta 16K medido | 75,9 tok/s en 16 GB sin drafter; 97,5 % en 432 ítems | Apache 2.0 | GGUF oficial en meta-models/Muse-Glimmer-1.5-30B-GGUF |
| Este modelo (FFN-Pruned10) | 25.779.400.192 (934.400 neuronas FFN) | hasta 16K medido | 154,4 tok/s en 16 GB con drafter; 96,3 % en 432 ítems | Apache 2.0 | GGUF en sambit9238/Muse-Glimmer-1.5-30B-FFN-Pruned10-GGUF |
| Otras alternativas de 30B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa relevante es frente al modelo base oficial: la poda intercambia 1,17 GB de tamaño (7,5 %) y una caída de 1,2 puntos porcentuales en precisión agregada por duplicar la velocidad de decodificación en GPUs de 16 GB.

## Limitaciones y advertencias

- Es una publicación no oficial y experimental, no revisada ni respaldada por Meta. El uso queda sujeto a la licencia y a la usage policy del modelo original.
- Solo el 5 % de las salidas son idénticas token a token a las del oficial; no debe usarse como sustituto exacto en pipelines que dependan de reproducibilidad.
- Aumento de bucles hasta el límite de tokens: del 0,2 % al 1,2 % global, y hasta el 6,1 % en código.
- Mayor caída en código (HumanEval −3,7 puntos, con intervalo de confianza que cruza cero) que en matemáticas o extracción JSON.
- Para respuestas cortas sobre prompts largos (clasificación, sí/no, extracción breve), el modelo oficial sin drafter es más rápido en conjunto debido al mayor tiempo hasta el primer token con `-ub 64`.
- No tiene sentido en GPUs de 20 GB o más: misma velocidad y menor calidad que el oficial.
- Requiere aplicar un parche a llama.cpp; el llama.cpp estándar rechaza el fichero por las anchuras FFN no uniformes.
- Solo se validó en CUDA; el rendimiento en ROCm, SYCL u otros backends es desconocido.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos en la documentación disponible.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sambit9238/Muse-Glimmer-1.5-30B-FFN-Pruned10-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Guía de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Parche de llama.cpp incluido en el repo: llama-cpp-muse-glimmer-per-layer-ffn.patch
