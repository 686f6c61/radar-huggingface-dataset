# Transl/Nested-MoE-GLM-5.3-Flash

## Resumen

Nested-MoE-GLM-5.3-Flash es un ajuste fino (destilación) del modelo multimodal GLM-5.3-Flash de zai-org, publicado por el usuario Transl bajo licencia MIT. Su rasgo diferencial es que permite exportar el modelo con un número variable de expertos por capa (entre 18 y 288) sin reentrenar, manteniendo siempre 8 expertos activos por token. De este modo, el mismo checkpoint puede desplegarse en configuraciones que van desde 53,09 GiB hasta 584,74 GiB de pesos, lo que facilita adaptar el coste de inferencia al presupuesto de hardware disponible.

El modelo se destiló sobre 16.000 pares imagen-pregunta durante aproximadamente una época (125 pasos), partiendo del modelo base GLM-5.3-Flash. La exportación recomendada de 144 expertos por capa reduce el tamaño de pesos de 584,74 GiB a 301,19 GiB y conserva el 94,4 % de la puntuación media del profesor congelado (72,19 frente a 76,51 en nueve benchmarks). Es relevante ahora porque propone una vía práctica para desplegar modelos MoE de gran escala en entornos con restricciones de memoria, sin necesidad de reentrenar ni de recurrir a cuantización agresiva.

La arquitectura es un transformer de mezcla de expertos (MoE) con capas iniciales densas (las tres primeras) y enrutamiento con 8 expertos activos por token. El pipeline declarado es image-text-to-text, por lo que el modelo acepta entradas multimodales de imagen y texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) anidada; las tres primeras capas son densas; enrutamiento con 8 expertos activos por token |
| Parametros totales | 313.890.438.974 (metadatos del Hub) |
| Parametros activos | 8 expertos por token (el número exacto de parámetros activos no está disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor no documenta cuantizaciones; la reducción de tamaño se logra mediante poda de expertos por capa, no por cuantización) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con arquitectura de expertos anidados (nested MoE). Las tres primeras capas permanecen densas y el resto utiliza enrutamiento con 8 expertos activos por token. La innovación principal es que los expertos de cada capa se ordenan por relevancia y se destilan conjuntamente dos tamaños muestreados por paso durante 125 pasos; las exportaciones más pequeñas conservan los primeros expertos del ranking de cada capa. Esto permite generar checkpoints con cualquier número entero de expertos entre 18 y 288 sin reentrenar, aunque el autor recomienda los ocho tamaños evaluados durante el entrenamiento (18, 36, 54, 72, 108, 144, 216 y 288).

El ajuste se realizó sobre 16.000 pares imagen-pregunta durante aproximadamente una época (125 pasos) a partir de GLM-5.3-Flash. No se documentan en la información disponible detalles sobre la composición del dataset, el uso de RLHF o DPO, ni innovaciones adicionales como decodificación especulativa o atención lineal. La plantilla de chat arranca en modo de razonamiento (etiquetas think) y el autor indica que la opción `--reasoning` aumenta el esfuerzo de razonamiento.

## Capacidades

- Generación de texto y razonamiento conversacional en modo thinking (etiquetas think activas por defecto en la plantilla de chat).
- Comprensión multimodal imagen-texto: el pipeline declarado es image-text-to-text y el ejemplo de la model card responde a preguntas sobre una imagen (gráfico de barras).
- Razonamiento visual básico: el ejemplo oficial pide identificar la barra más alta de un gráfico.
- Exportación flexible con 18 a 288 expertos por capa sin reentrenar, lo que permite ajustar capacidad y memoria.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Análisis de gráficos y documentos visuales: el modelo acepta una imagen y una pregunta en texto, por lo que puede usarse para extraer conclusiones de gráficos de barras, tablas o capturas, como demuestra el ejemplo oficial con `examples/chart.png`.
- Despliegue con presupuesto de memoria ajustado: exportando 36 expertos por capa (88,53 GiB) o 18 expertos (53,09 GiB) se puede servir el modelo en nodos con menos VRAM que el checkpoint completo, aceptando una caída de precisión documentada (51,94 y 39,77 de puntuación media respectivamente).
- Investigación sobre poda de MoE: el repositorio permite exportar y verificar checkpoints con distintos presupuestos de expertos, útil para estudiar la relación entre tamaño y precisión en modelos MoE.
- Evaluación comparativa de destilación: al conservar el 94,4 % de la puntuación media del profesor con 144 expertos, sirve como referencia para experimentos de destilación de MoE multimodales.
- Asistentes conversacionales con razonamiento: la plantilla de chat arranca en modo thinking y admite `--reasoning` para mayor esfuerzo, adecuado para tareas que requieren cadenas de razonamiento antes de responder.
- Validación offline en CPU: el flujo documentado incluye descarga, verificación (`nmoe verify`) y ejecución en CPU con una imagen y un prompt, útil para pruebas de integración sin GPU.
- Reexportación iterativa: a partir de una exportación de 36 expertos se puede generar otra de 18 sin volver a descargar los pesos completos, lo que facilita pipelines de ajuste de tamaño en producción.

## Benchmarks y rendimiento

El autor publica la puntuación media (no ponderada) de nueve benchmarks de precisión en escala 0-100 para cada tamaño de exportación evaluado:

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

El profesor congelado (GLM-5.3-Flash) obtiene una media de 76,51. La exportación de 144 expertos alcanza 72,19, es decir, el 94,4 % de la media del profesor. La fila de 288 expertos corresponde al checkpoint destilado. No se detallan en la información disponible los nombres individuales de los nueve benchmarks ni sus resultados desglosados (el autor remite a `results/budgets.csv` en el repositorio).

## Requisitos de hardware

- VRAM estimada para inferencia: depende del número de expertos exportados. Los pesos van de 53,09 GiB (18 expertos) a 584,74 GiB (288 expertos); la exportación de 144 expertos ocupa 301,19 GiB. Hay que añadir memoria para la caché KV y el runtime, no cuantificada en la información disponible.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño de pesos, las configuraciones de 18-72 expertos (53-159 GiB) requieren nodos multi-GPU de gama alta; las de 144 o más expertos superan la memoria de una sola GPU convencional.
- Cabe en GPU de consumo: no para las configuraciones documentadas; la exportación más pequeña (18 expertos, 53,09 GiB) excede la VRAM de GPUs de consumo actuales.
- Opciones de despliegue: el autor proporciona la herramienta `nmoe` (instalable con `pip install '.[hub,infer,vision]'`) con comandos `nmoe plan`, `nmoe download`, `nmoe verify`, `nmoe run` y `nmoe export`. Se documenta ejecución en CPU para pruebas. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Espacio en disco: la primera exportación descarga 584,77 GiB (un shard a la vez); para 36 expertos hay que reservar 88,53 GiB de pesos más hasta 4,66 GiB para un shard temporal, además de metadatos y cachés.
- Requisito de Python: Python 3.11 según el ejemplo de inicio rápido.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Puntuación media (9 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nested-MoE-GLM-5.3-Flash (144 expertos) | 313.890.438.974 | No disponible | 72,19 | MIT | Hugging Face (Transl) |
| GLM-5.3-Flash (profesor congelado) | No disponible | No disponible | 76,51 | No disponible en la información | Hugging Face (zai-org) |
| Nested-MoE-GLM-5.3-Flash (36 expertos) | 313.890.438.974 (metadatos) | No disponible | 51,94 | MIT | Hugging Face (Transl) |

No se dispone de datos de otros modelos comparables de la misma categoría (MoE multimodal con poda de expertos) en la información proporcionada.

## Limitaciones y advertencias

- La precisión cae de forma marcada al reducir el número de expertos: de 75,58 (216 expertos) a 39,77 (18 expertos). El autor recomienda probar cada exportación en las tareas propias antes de desplegar.
- El modelo se destiló sobre solo 16.000 pares imagen-pregunta durante una época (125 pasos), un ajuste muy ligero que puede limitar la generalización fuera del dominio de destilación.
- La exportación de 288 expertos (75,02) puntúa ligeramente por debajo de la de 216 (75,58), lo que indica que más expertos no garantiza mejor rendimiento.
- Riesgo de alucinación: no cuantificado en la información disponible; es un riesgo inherente a modelos generativos multimodales.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento en castellano.
- Longitud de contexto: no disponible, lo que impide planificar cargas de contexto largo.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero el autor remite a `NOTICE` para las modificaciones respecto al modelo base; conviene revisar las condiciones del modelo base GLM-5.3-Flash.
- El repositorio ocupa 627,9 GB y la primera exportación descarga 584,77 GiB, con requisitos de disco y ancho de banda considerables.
- No se documentan cuantizaciones oficiales ni soporte para motores de inferencia estándar (vLLM, llama.cpp), lo que limita las opciones de despliegue a la herramienta `nmoe` del autor.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no hay validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/Transl/Nested-MoE-GLM-5.3-Flash
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Repositorio de código: https://github.com/Transl9/Nested-MoE
- Checkpoints: https://github.com/Transl9/Nested-MoE#checkpoints
- Guía de despliegue: https://github.com/Transl9/Nested-MoE/blob/main/docs/INFERENCE.md
- Guía de despliegue en chino: https://github.com/Transl9/Nested-MoE/blob/main/docs/INFERENCE.zh-CN.md
- Método: https://github.com/Transl9/Nested-MoE/blob/main/docs/METHODS.md
- Entrenamiento con datos propios: https://github.com/Transl9/Nested-MoE/blob/main/docs/TRAINING.md
- Memoria de GPU: https://github.com/Transl9/Nested-MoE/blob/main/docs/MEMORY.md
- Validación: https://github.com/Transl9/Nested-MoE/blob/main/docs/VALIDATION.md
- Resultados por presupuesto: https://github.com/Transl9/Nested-MoE/blob/main/results/budgets.csv
