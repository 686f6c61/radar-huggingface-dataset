# turkishai/qwen3.5-0.8b-tool-calling-tr

## Resumen

`turkishai/qwen3.5-0.8b-tool-calling-tr` es un espejo publicado por Turkish AI del modelo `enescobann/qwen3.5-0.8b-tool-calling-tr`, un ajuste fino de tipo tool calling sobre una base Qwen 3.5 de aproximadamente 752 millones de parámetros (0,8B). El repositorio no modifica los pesos originales: Turkish AI ha añadido una model card en turco, una imagen de portada y documentación de una prueba manual, pero no ha participado en el entrenamiento.

El modelo está orientado a la generación de llamadas a funciones (function calling) en turco, con soporte también de inglés, y se distribuye con licencia Apache 2.0 en formato safetensors para la librería `transformers` (arquitectura `qwen3_5_text`). Su interés práctico está en desplegar asistentes conversacionales con tool calling en turco sobre hardware muy modesto, incluyendo CPU, gracias a su tamaño reducido.

La model card documenta un experimento concreto: ante una herramienta de clima con dos campos obligatorios (`hava_durumu(sehir, gun)`), el modelo tiende a asumir "Estambul" cuando el usuario no especifica la ciudad, en lugar de preguntar por ella. Es una advertencia útil sobre la fiabilidad del ajuste en casos de parámetros incompletos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen 3.5 text (`qwen3_5_text`), transformer decoder-only (detalles de capas no disponibles) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (los pesos se publican en safetensors; cuantizaciones GGUF derivadas no figuran en el repo) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Otros datos del repositorio: pipeline `text-generation`, librería `transformers`, tamaño del repo 1,5 GB, 0 descargas y 0 likes en el momento de la consulta, fechas de creación y actualización el 30 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint `enescobann/qwen3.5-0.8b-tool-calling-tr`, que a su vez parte de la familia Qwen 3.5 en su variante de 0,8B (tipo `qwen3_5_text`). La model card no detalla la arquitectura interna (número de capas, cabezas de atención, tipo de atención ni si emplea atención lineal o híbrida), por lo que esos datos deben consultarse en la documentación del modelo Qwen original.

Según las etiquetas del repositorio, el ajuste se ha realizado con los conjuntos de datos `bilalabic/turkish-tool-calling` y `Tuguberk/turkish-hermes-function-calling`, ambos orientados a function calling en turco. No se indica el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF, DPO u otras. La model card menciona un "modo de pensamiento" del chat template (etiquetas think) que la prueba se realizó con ese modo desactivado.

## Capacidades

- Generación de texto conversacional en turco e inglés con el chat template de Qwen 3.5.
- Llamadas a funciones (tool calling / function calling) en turco, entrenadas específicamente sobre datasets de function calling turcos.
- Procesado de esquemas de herramientas con varios parámetros, como el ejemplo `hava_durumu(sehir, gun)` de la model card.
- Modo de pensamiento (etiquetas think) del chat template de la base, separable y desactivable.
- Razonamiento multi-turno básico en conversaciones (pipeline conversacional), aunque no hay evaluaciones publicadas de agentes multi-paso.
- Capacidades de código, matemáticas, visión, audio o agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de voz o chat en turco con tools: el modelo puede emitir llamadas estructuradas a funciones (por ejemplo, consultar clima, reservas o estado de pedidos) y encaja en entornos donde no se dispone de GPU dedicada por su tamaño de 0,8B.
- Enrutamiento de intenciones en backends turcos: clasificar la petición del usuario y elegir una herramienta concreta antes de ejecutarla en servidor, como demuestra el ejemplo de la model card con la herramienta de clima.
- Prototipado rápido en CPU: la model card documenta una prueba ejecutada en procesador generando hasta 96 tokens nuevos sin muestreo, lo que permite validar flujos de function calling en desarrollo sin infraestructura GPU.
- Integración en pipelines de soporte al cliente turco: conversaciones de varios turnos donde el modelo decide cuándo llamar a una API interna y cuándo responder en texto plano; apto cuando la latencia en CPU sea aceptable.
- Investigación sobre sesgo del tool calling: al ser un modelo pequeño y reproducible, sirve como banco de pruebas para estudiar fallos como la asunción de valores por defecto (el caso "Estambul" documentado) ante parámetros obligatorios omitidos.
- Generación de ejemplos sintéticos de tool calling en turco: usar el modelo para producir pares petición/llamada y revisarlos manualmente antes de incorporarlos a datasets de evaluación, teniendo en cuenta los riesgos de alucinación.
- Tutorización o pruebas de evaluación con el dataset propuesto en la model card (`abdullahdogan/turkish-tool-calling-test`) para medir precisión de llamada cuando faltan parámetros obligatorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única evidencia empírica de la model card es cualitativa: con el modo de pensamiento desactivado, sin muestreo y un límite de 96 tokens nuevos, ante peticiones sin ciudad ("Cuma günü hava nasıl olacak?") el modelo asumió "Estambul" en lugar de preguntar por la ciudad. El propio autor advierte que esta prueba pequeña no representa una tasa de éxito general. No hay datos de MMLU, HumanEval, GSM8K ni de métricas específicas de function calling (exact match de llamadas, precisión de argumentos).

## Requisitos de hardware

- Inferencia en CPU: viable según la propia model card, que ejecutó la prueba "en el procesador" (işlemci) generando hasta 96 tokens nuevos. Con 752M de parámetros, los pesos en bf16 ocupan aproximadamente 1,5 GB, y en fp16/bf16 caben en la RAM de cualquier equipo moderno.
- Cuantización: no hay ficheros GGUF publicados en el repositorio, pero al estar en safetensors y ser compatible con `transformers` es convertibles a GGUF/4-bit mediante herramientas estándar (llama.cpp, bitsandbytes, AWQ) para reducir la huella a menos de 1 GB en 4 bits.
- GPU consumer: cualquier GPU con 4 GB o más de VRAM (RTX 3050, RTX 3060, RTX 4060, RTX 4090, etc.) es suficiente sobrada en fp16; incluso las integradas con memoria compartida pueden ejecutarlo.
- GPU profesional: A100, H100, L4 o T4 no son necesarias para este tamaño; pueden usarse pero están sobredimensionadas.
- Despliegue: al declararse `endpoints_compatible` y `transformers`, se puede servir con la librería de `transformers`, con vLLM o TGI (compatibles con arquitecturas Qwen), así como con llama.cpp/Ollama tras conversión a GGUF. No hay datos publicados de latencia ni throughput.
- Memoria adicional: el repositorio ocupa 1,5 GB, lo que da una idea del tamaño de los pesos a cargar en memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `turkishai/qwen3.5-0.8b-tool-calling-tr` (este) | 752 M | no disponible | Tool calling en turco (espejo) | Apache 2.0 | HF (0 descargas, 0 likes) |
| `enescobann/qwen3.5-0.8b-tool-calling-tr` | 752 M (mismos pesos) | no disponible | Tool calling en turco (original) | Apache 2.0 | HF |
| Familia Qwen 3.5 0.8B base | ~0,8B | no disponible | Modelo generalista | Apache 2.0 | HF |
| Otros modelos turcos de tool calling de ~0,8B | no disponible | no disponible | Function calling | no disponible | no disponible |

No se dispone de datos públicos de rendimiento comparado entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un espejo: los pesos son idénticos al modelo original `enescobann/qwen3.5-0.8b-tool-calling-tr`. Cualquier limitación de aquel se hereda aquí; Turkish AI no ha entrenado ni validado los pesos.
- Fallo documentado en parámetros obligatorios: cuando falta la ciudad en la herramienta de clima, el modelo asume "Estambul" en lugar de preguntar al usuario. Conviene validar este comportamiento en otras herramientas antes de ponerlo en producción.
- Prueba muy limitada: la model card solo reporta una prueba manual en CPU con límite de 96 tokens nuevos y modo de pensamiento desactivado; no hay tasas de éxito ni benchmarks.
- Riesgo de alucinación en llamadas a herramientas: no consta evaluación de precisión de argumentos; conviene validar el JSON generado antes de ejecutar cualquier acción.
- Idiomas: la información solo declara turco e inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Licencia Apache 2.0: permite uso comercial, pero se deben respetar las atribuciones del modelo original y las condiciones de los datasets de entrenamiento.
- Repositorio recién creado (30 de diciembre de 2026) con 0 descargas y 0 likes: no hay comunidad que haya validado su comportamiento en producción.
- El chat template incluye etiquetas think; en entornos donde no se quiera razonamiento explícito, debe desactivarse como en la prueba documentada, y el límite de tokens puede truncar respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turkishai/qwen3.5-0.8b-tool-calling-tr
- Modelo original y atribución: https://huggingface.co/enescobann/qwen3.5-0.8b-tool-calling-tr
- README original (revisión fijada): https://huggingface.co/enescobann/qwen3.5-0.8b-tool-calling-tr/blob/53ee5a47ead1b088070e4e3c20473977df5aba4c/README.md
- Licencia Apache 2.0: https://huggingface.co/turkishai/qwen3.5-0.8b-tool-calling-tr/blob/main/LICENSE
- Dataset de entrenamiento 1: https://huggingface.co/datasets/bilalabic/turkish-tool-calling
- Dataset de entrenamiento 2: https://huggingface.co/datasets/Tuguberk/turkish-hermes-function-calling
- Dataset de evaluación sugerido: https://huggingface.co/datasets/abdullahdogan/turkish-tool-calling-test
- Ficha en el blog de Turkish AI: https://turkishai-blog.static.hf.space/kartlar/qwen3-5-0-8b-tool-calling-tr.html
- Artículo relacionado (selección de herramientas en turco): https://turkishai-blog.static.hf.space/posts/turkce-arac-secimi.html
- Índice de fichas de Turkish AI: https://turkishai-blog.static.hf.space/modeller.html
