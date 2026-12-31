# RockTheBoat/DataDecide-300M-OPRD-D55-LONG-5265

## Resumen

DataDecide-300M-OPRD-D55-LONG-5265 es un modelo de lenguaje experimental de tipo transformer con arquitectura Llama, derivado de allenai/DataDecide-dolma1_7-300M mediante un proceso de destilación de conocimiento con OPRD (on-policy reverse distillation, segun las etiquetas del propio repositorio). Lo publica el usuario RockTheBoat en el Hub de Hugging Face con el propósito de documentar un experimento concreto: el run `link06_d55-c` iniciado desde el checkpoint `step42500-seed-default` del modelo base y utilizando como profesor el checkpoint `step45787-seed-default`.

El checkpoint corresponde al paso 5265 de ese entrenamiento, con batch de 64 y pico de learning rate de 2e-5. Según la model card, la pérdida NLL final en held-out de Dolma empeora respecto al modelo de partida (2,4390905 frente a 2,3606719), lo que indica que el experimento no produce una mejora en esa métrica y debe interpretarse como un artefacto de investigación. Con 371.491.840 parámetros almacenados y un tamaño de repositorio de 0,7 GB, es relevante únicamente como referencia para quien estudia dinámicas de destilación sobre modelos pequeños de la familia DataDecide, no para despliegues en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo Llama (pesos convertidos a la arquitectura Llama) |
| Parametros totales | 371.491.840 (metadatos del Hub; la model card tambien se refiere a la serie como "300M") |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (los pesos se distribuyen en safetensors en precision original) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de allenai/DataDecide-dolma1_7-300M, un checkpoint de la línea DataDecide de AllenAI entrenada sobre Dolma, y hereda su arquitectura transformer decodificadora de tipo Llama. Los pesos se han convertido explícitamente al formato de arquitectura Llama, lo que facilita su carga con implementaciones estándar como Transformers o llama.cpp si se generan conversiones GGUF. El tamaño del repositorio (0,7 GB) es coherente con pesos en precisión de 16 bits para unos 371 millones de parámetros.

El procedimiento de entrenamiento es el run experimental `link06_d55-c`, que arranca desde el checkpoint `step42500-seed-default` del modelo base y emplea como profesor el checkpoint `step45787-seed-default`, aplicando destilación de conocimiento con la variante OPRD indicada en los tags. Se usaron batch 64 y un pico de learning rate de 2e-5. La model card reporta una NLL final de 2,4390905 en held-out de Dolma, peor que la del modelo inicial (2,3606719), por lo que el checkpoint documenta un resultado de experimentación más que un modelo optimizado. No se detallan el número de tokens vistos, la composición exacta del dataset de destilación ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva en el estilo de un modelo Llama base de 300M parámetros.
- Experimentalmente destinado a destilación de conocimiento a partir de un modelo profesor del mismo linaje DataDecide.
- Capacidad de razonamiento, código o matemáticas: no documentada en la información disponible; el modelo base DataDecide está orientado a investigación sobre toma de decisiones de datos, no a tareas de razonamiento específicas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: no se documentan modo de razonamiento, visión ni audio.

## Casos de uso

- Estudio reproducible de destilación en modelos pequeños: el checkpoint permite analizar cómo se degrada o transfiere la NLL en Dolma cuando se aplica OPRD con un profesor y un modelo inicial concretos, dado que la model card publica la NLL de partida y la final.
- Ablaciones de seeds y checkpoints en DataDecide: investigadores que comparen `step42500` frente al resultado en `step5265` pueden usar este artefacto como un punto de la trayectoria de destilación con paso, batch y learning rate registrados.
- Validación de pipelines de conversión a arquitectura Llama: al haberse convertido los pesos a Llama, sirve para probar convertidores de checkpoints DataDecide a GGUF y verificar que la tokenización y la configuración coinciden con las del modelo base.
- Punto de referencia negativo en comparativas: al presentar una NLL superior a la del modelo inicial, es útil como control para comprobar que una metodología de evaluación detecta degradaciones de pérdida.
- Experimentación académica sobre los efectos de la destilación en modelos de 300M: adecuado para investigar si los modelos muy pequeños ganan o pierden calidad bajo este régimen antes de repartir presupuesto de cómputo en modelos mayores.
- Pruebas unitarias de infraestructura de entrenamiento: reproduce un run de OPRD concreto para validar el código de entrenamiento enlazado en el repositorio (OPRD-Link, directorio `olmicro`).

## Benchmarks y rendimiento

| Metrica | Modelo | Valor |
|---|---|---|
| Dolma NLL (held-out) | allenai/DataDecide-dolma1_7-300M (checkpoint de partida) | 2,3606719 |
| Dolma NLL (held-out) | DataDecide-300M-OPRD-D55-LONG-5265 (step 5265) | 2,4390905 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de evaluación publicado es la NLL de held-out de Dolma, que empeora 0,0784 puntos respecto al modelo de partida.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,75 GB en FP16/BF16 (371,5 millones de parámetros) y aproximadamente 0,2-0,4 GB si se cuantiza a 4 u 8 bits, aunque no se han publicado cuantizaciones en la información disponible.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1660, RTX 3060, RTX 4090); también es viable en CPU.
- Cabe en GPU consumer: sí, con holgura.
- Opciones de despliegue: Transformers con el formato de pesos safetensors de arquitectura Llama; llama.cpp, Ollama o vLLM requerirían convertir previamente los pesos a GGUF o al formato esperado, dado que el repositorio solo distribuye safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DataDecide-300M-OPRD-D55-LONG-5265 | 371.491.840 | no disponible | Dolma NLL 2,4390905 | no disponible | Hub de Hugging Face (RockTheBoat), 0 descargas |
| allenai/DataDecide-dolma1_7-300M | alrededor de 300M (serie DataDecide) | no disponible | Dolma NLL 2,3606719 en held-out | no disponible | Hub de Hugging Face (AllenAI), modelo base |
| Otros checkpoints DataDecide de tamano similar | alrededor de 300M | no disponible | no disponible | no disponible | Hub de Hugging Face |
| Otros modelos Llama base de 300-500M | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el modelo hereda los sesgos del corpus Dolma y del modelo base, pero la model card no describe análisis de sesgo.
- Riesgo de alucinación: no cuantificado; el empeoramiento de la NLL respecto al checkpoint de partida sugiere que no es un modelo útil para generación fiable.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas no están documentados; no se recomienda asumir soporte de español ni ventanas largas.
- Restricciones de licencia para uso comercial: la licencia no está disponible, por lo que no puede asumirse autorización para uso comercial.
- Caveat de producción: el propio autor lo etiqueta como experimental, con 0 descargas y 0 likes; la model card reconoce que la NLL final es peor que la del modelo inicial, de modo que no hay evidencia de que mejore al modelo base en ninguna tarea.
- Requiere conversión de pesos si se quiere usar con runtimes distintos de Transformers/Llama estandarizados, y no se publican medios de evaluación ni configuración de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D55-LONG-5265
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Código de entrenamiento (OPRD-Link, directorio olmicro): https://github.com/adamo1139/OPRD-Link/tree/dca9246/olmicro
