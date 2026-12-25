# Transl/Nested-MoE-GLM-5.3-Flash

## Resumen

Nested-MoE GLM-5.3-Flash es un modelo multimodal de tipo mixture-of-experts (MoE) publicado por Transl, derivado mediante destilación del modelo base zai-org/GLM-5.3-Flash. Su rasgo distintivo es que permite exportar el modelo con un número variable de expertos por capa (entre 18 y 288) sin reentrenar, manteniendo siempre 8 expertos activos por token, lo que da lugar a una familia de checkpoints con distintos presupuestos de memoria.

El modelo se entrenó destilando GLM-5.3-Flash sobre aproximadamente 16.000 pares imagen-pregunta durante unas 125 iteraciones (alrededor de una época). El checkpoint completo cuenta con 313.890.438.974 parámetros almacenados y un tamaño de repositorio de 627,9 GB en el Hub, con arquitectura glm5_next y pipeline image-text-to-text.

Su relevancia radica en la capacidad de ajustar el coste de despliegue: conservar 144 de los 288 expertos reduce el tamaño de los pesos de 584,74 a 301,19 GiB y mantiene una puntuación media de 72,19 sobre nueve benchmarks, el 94,4 % de la media del profesor congelado (76,51). La licencia MIT facilita su uso comercial y en investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE anidado (glm5_next), multimodal image-text-to-text |
| Parámetros totales | 313.890.438.974 (checkpoint completo con 288 expertos) |
| Parámetros activos | 8 expertos por token (parámetros activos totales no disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (los pesos se distribuyen en safetensors; no se documentan formatos cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos anidada sobre la base GLM-5.3-Flash. Las tres primeras capas permanecen densas y las capas enrutadas pueden exportarse con cualquier número entero de expertos entre 18 y 288 sin volver a entrenar. En cada inferencia cada token activa 8 expertos. El proceso de destilación ordena los expertos de cada capa y destila conjuntamente dos tamaños muestreados por paso durante 125 pasos; las exportaciones más pequeñas conservan los primeros expertos del ranking de cada capa.

El entrenamiento se realizó sobre unos 16.000 pares de imagen y pregunta durante aproximadamente una época. No se documenta en la información proporcionada el uso de RLHF, DPO ni detalles sobre la composición del dataset de destilación. La plantilla de chat arranca en modo de razonamiento (etiquetas think) y el autor menciona un modo de mayor esfuerzo con la opción `--reasoning`.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de imagen y texto (pipeline image-text-to-text).
- Comprensión visual de gráficos y preguntas sobre imágenes, como se ilustra en el ejemplo de la model card.
- Modo de razonamiento activado por defecto en la plantilla de chat, con opción de mayor esfuerzo.
- Capacidad de exportación flexible con distintos presupuestos de expertos (18 a 288) sin reentrenamiento.
- Conversación multi-turno (tag conversational).
- Soporte de tool calling, agentes o modo de audio: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Atención al cliente multimodal: el modelo puede recibir capturas de pantalla o imágenes enviadas por el usuario y responder preguntas sobre ellas en conversaciones multi-turno, aprovechando su naturaleza conversacional; la longitud de contexto exacta no está documentada.
- Análisis de gráficos e informes: como muestra el ejemplo de `examples/chart.png`, puede responder preguntas concretas sobre gráficas de barras, útil en herramientas internas de análisis de datos.
- Despliegue con presupuesto de memoria limitado: exportando con 18, 36 o 54 expertos se obtienen checkpoints de 53, 88,5 o 124 GiB, adecuados para entornos con VRAM restringida o inferencia parcial en CPU.
- Investigación en destilación de MoE: la familia de exportaciones permite estudiar la relación entre número de expertos y rendimiento sin reentrenar, con tamaños desde 18 hasta 288 expertos por capa.
- Prototipado multimodal en investigación: con licencia MIT y pesos en safetensors integrados en transformers, se puede adaptar a tareas propias de imagen-texto.
- Evaluación comparativa de memoria y precisión: los ocho tamaños evaluados permiten seleccionar el punto de equilibrio entre tamaño de pesos y rendimiento medio (de 39,77 a 75,02 según el número de expertos).

## Benchmarks y rendimiento

La model card proporciona la puntuación media sobre nueve benchmarks (escala 0-100, media no ponderada) para los ocho tamaños exportados evaluados, junto con el tamaño de los pesos:

| Expertos por capa | Pesos (GiB) | Puntuación media |
|---:|---:|---:|
| 18 | 53,09 | 39,77 |
| 36 | 88,53 | 51,94 |
| 54 | 123,98 | 57,89 |
| 72 | 159,42 | 61,38 |
| 108 | 230,31 | 68,85 |
| 144 | 301,19 | 72,19 |
| 216 | 442,97 | 75,58 |
| 288 | 584,74 | 75,02 |

El profesor congelado (GLM-5.3-Flash) obtiene una media de 76,51. Con 144 expertos, el modelo alcanza 72,19, el 94,4 % de la media del profesor. No se proporcionan resultados individuales por benchmark (MMLU, HumanEval, GSM8K, etc.) en la información disponible, aunque se enlaza un archivo `results/budgets.csv` en el repositorio del proyecto.

## Requisitos de hardware

- VRAM/tamaño de pesos para inferencia según número de expertos: 53,09 GiB (18 expertos), 88,53 GiB (36), 123,98 GiB (54), 159,42 GiB (72), 230,31 GiB (108), 301,19 GiB (144), 442,97 GiB (216) y 584,74 GiB (288). La primera exportación descarga 584,77 GiB en fragmentos y requiere espacio temporal de hasta 4,66 GiB por shard.
- GPU recomendadas: no se especifican modelos concretos en la información proporcionada; por tamaño, los checkpoints grandes requieren nodos multi-GPU de gama alta, mientras que las exportaciones pequeñas (18-36 expertos) podrían ajustarse a configuraciones con varias GPU de 80 GB.
- Inferencia en CPU: la model card incluye un flujo de verificación en CPU con PyTorch compatible, reservando RAM adicional para la caché KV y el entorno.
- Opciones de despliegue: el proyecto proporciona la herramienta CLI `nmoe` (plan, download, verify, run, export) y documentación de despliegue y memoria; también etiquetas `endpoints_compatible` y compatibilidad con la librería transformers.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nested-MoE GLM-5.3-Flash (144 expertos) | 313.890.438.974 (checkpoint completo) | no disponible | MIT | Hugging Face (37 descargas) |
| GLM-5.3-Flash (profesor original) | no disponible | no disponible | no disponible | Hugging Face (zai-org) |
| Otros MoE multimodales de tamaño comparable | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de otros modelos comparables; la única referencia directa es el modelo base GLM-5.3-Flash, del que este es una destilación con presupuestos de expertos ajustables.

## Limitaciones y advertencias

- La precisión puede caer en exportaciones pequeñas: con 18 expertos la media baja a 39,77 frente a los 75,02 del checkpoint de 288 expertos.
- El tamaño de pesos es muy elevado incluso en las exportaciones más pequeñas (53,09 GiB), lo que exige infraestructura de memoria considerable.
- La destilación se realizó solo sobre unos 16.000 pares imagen-pregunta, por lo que puede haber sesgos y limitaciones de cobertura no documentadas.
- Riesgo de alucinación inherente a los modelos de lenguaje; la model card recomienda probar la exportación en las tareas propias antes de desplegar.
- No se documentan idiomas soportados ni longitud de contexto; ambos deben verificarse antes de uso en producción.
- La primera descarga exige 584,77 GiB de espacio y el proceso de exportación es secuencial por shards.
- Licencia MIT con archivo NOTICE de modificaciones; es necesario revisarlo para cumplir con los avisos de atribución.

## Enlaces

- Hugging Face: https://huggingface.co/Transl/Nested-MoE-GLM-5.3-Flash
- arXiv: https://arxiv.org/abs/2612.37744
- Código: https://github.com/Transl9/Nested-MoE
- Checkpoints: https://github.com/Transl9/Nested-MoE#checkpoints
- Documentación de despliegue: https://github.com/Transl9/Nested-MoE/blob/main/docs/INFERENCE.md
- Guía de despliegue en chino: https://github.com/Transl9/Nested-MoE/blob/main/docs/INFERENCE.zh-CN.md
- Método: https://github.com/Transl9/Nested-MoE/blob/main/docs/METHODS.md
- Entrenamiento con datos propios: https://github.com/Transl9/Nested-MoE/blob/main/docs/TRAINING.md
- Memoria y GPU: https://github.com/Transl9/Nested-MoE/blob/main/docs/MEMORY.md
- Validación: https://github.com/Transl9/Nested-MoE/blob/main/docs/VALIDATION.md
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
