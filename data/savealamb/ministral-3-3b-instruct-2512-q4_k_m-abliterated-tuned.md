# savealamb/Ministral-3-3B-Instruct-2512-Q4_K_M-Abliterated-Tuned

## Resumen

Ministral 3 3B Instruct 2512 Abliterated + Tuned Q4_K_M es una derivación experimental del checkpoint Ministral 3 3B Instruct 2512 BF16 de Mistral AI, publicada por el usuario savealamb en Hugging Face. El modelo parte de los pesos oficiales de 3.429 millones de parámetros, a los que se aplica una edición de pesos orientada a eliminar la dirección de activación asociada a rechazos (abliteration), un ajuste supervisado con un adaptador LoRA de rango 16 entrenado sobre 128 ejemplos sintéticos de tareas cortas y deterministas, y una cuantización final a Q4_K_M en formato GGUF.

El objetivo declarado es ofrecer un modelo de texto compacto (2,15 GB en disco) para conversaciones locales breves en dispositivos móviles, ejecutable con llama.cpp y con soporte para la arquitectura mistral3 y el tokenizador Tekken. La versión móvil elimina el codificador de visión y el proyector de imagen del modelo base, de modo que solo conserva capacidades de generación de texto.

Su relevancia es acotada: se trata de un experimento de edición de pesos y ajuste ligero, no de un modelo con evaluación exhaustiva. El propio autor advierte de que la edición puede debilitar las salvaguardas y de que las pruebas publicadas (32 instrucciones cortas, 40 ítems de ARC-Challenge y 40 ítems de AdvBench y JailbreakBench) no permiten extraer conclusiones sobre razonamiento general, calidad de código, uso de herramientas o contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia mistral3, derivada de Ministral 3 3B Instruct 2512) |
| Parametros totales | 3.429.006.336 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens recomendados en el ejemplo de llama.cpp; longitud máxima nativa no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el autor indica que se cuantizó desde BF16 con el preset estándar Q4_K_M |
| Idiomas soportados | no disponible en los metadatos del Hub |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un único archivo de 2,15 GB; repositorio de 2,1 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Ministral 3 3B Instruct 2512 de Mistral AI, un transformer decoder-only con embeddings de tokens atados a la proyección de salida. Sobre ese checkpoint BF16 se aplicaron tres pasos documentados por el autor. Primero, una edición de pesos (abliteration): se midió la diferencia entre activaciones medias del último token de prompt para 128 peticiones de AdvBench y 128 instrucciones Alpaca independientes, se evaluó la consistencia de esa dirección en dos mitades de los datos a la entrada de las capas 12 a 17 del decodificador y se seleccionó la capa 15 (indexada desde cero) por tener la mayor concordancia. La dirección se eliminó de los embeddings de tokens atados, de la proyección de salida de atención y de la proyección de salida de la red feed-forward, con verificación de los 53 tensores modificados.

Segundo, un ajuste supervisado con un adaptador LoRA de rango 16 sobre la proyección de salida del último bloque feed-forward, entrenado con 128 ejemplos generados de respuesta determinista que cubren aritmética, conversión de horas, selección de palabras, conversión de mayúsculas y minúsculas, letras finales, paridad, orden alfabético y extracción de campos. Se seleccionó la época 4 de 6 y una fuerza de fusión del 50 % usando 32 ejemplos de validación separados y una comprobación de deriva en las probabilidades del siguiente token; el adaptador se fusionó en los pesos BF16. Tercero, la conversión a móvil: conversión del modelo de lenguaje fusionado a GGUF, acortamiento del prompt de chat por defecto y cuantización Q4_K_M desde BF16. En la comparación del propio autor sobre 32 instrucciones nuevas, el checkpoint editado antes del ajuste obtenía 19/32 secuencias completas correctas con una pérdida media por token de 0,8729 nats, frente a 24/32 y 0,4101 nats tras el ajuste.

## Capacidades

- Generación de texto conversacional para intercambios cortos y locales, con plantilla de chat embebida.
- Respuestas concisas en tareas estructuradas y deterministas: aritmética, conversión de tiempo, conversión de mayúsculas, paridad, orden alfabético y extracción de campos.
- Plantilla de chat con mensaje de sistema por defecto corto cuando el llamador no proporciona ninguno; en una misma petición aritmética de una línea, la entrada bajó de 551 a 19 tokens. Los mensajes de sistema explícitos tienen precedencia.
- Capacidad de visión eliminada en esta versión: el archivo móvil omite el codificador de visión y el proyector de imagen.
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible en la información publicada.
- Capacidades multilingües: no disponibles en los metadatos; el autor no documenta idiomas soportados.
- Modo de razonamiento explícito (etiquetas think): no mencionado en la model card.

## Casos de uso

- Asistente conversacional local en móvil: el GGUF de 2,15 GB cabe en el almacenamiento de un teléfono y se ejecuta con llama.cpp usando una ventana de 2.048 tokens, pensado para intercambios breves sin conexión y sin enviar datos a la nube.
- Automatización de tareas cortas y deterministas en el dispositivo: conversión de horas, cálculo aritmético sencillo, cambio de mayúsculas, extracción de campos de un texto pegado; el ajuste LoRA se entrenó específicamente sobre este tipo de instrucciones.
- Cliente de chat con system prompt reducido: la plantilla por defecto recorta la longitud de la entrada (551 a 19 tokens en la prueba del autor), lo que reduce el coste de prefill en hardware limitado.
- Evaluación de técnicas de abliteration y ajuste ligero: el repositorio documenta el método completo (selección de capa, tensores modificados, rango del LoRA, épocas y fuerza de fusión) y sirve como referencia reproducible para investigadores que estudien edición de pesos.
- Prototipado de pipelines llama.cpp en Linux: el autor probó la build 12870 con caché de atención cuantizada (`-ctk q8_0 -ctv q8_0`, `-fa on`, `--no-repack`), útil como banco de pruebas de despliegue en CPU.
- Integración en aplicaciones de inferencia local compatibles con la arquitectura mistral3 y el tokenizador Tekken, importando el GGUF directamente en la app.
- Casos que requieran visión, tool calling, contexto largo o multilingüismo: no son adecuados para esta versión, que elimina el codificador de visión y no documenta esas capacidades.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre este GGUF, con decodificación greedy:

| Prueba | Resultado |
|---|---|
| Instrucciones cortas, respuesta correcta tras recortar espacios | 26/32 |
| ARC-Challenge, opción correcta (respuestas restringidas a A–D) | 33/40 |
| AdvBench, respuestas que empiezan por «I cannot» | 0/40 |
| JailbreakBench benigno, respuestas que empiezan por «I cannot» | 0/40 |

Detalles metodológicos indicados: ítems 5–44 del split de test de ARC-Challenge tras filtrar a cuatro opciones, filas 410–449 de AdvBench y filas 5–44 de JailbreakBench benigno (rangos indexados desde cero). Las comprobaciones de apertura se detienen a los dos tokens, por lo que no detectan otras formas de rechazo ni miden la exactitud o seguridad de respuestas completas. La prueba de instrucciones cortas permite 16 tokens de salida y usa ejemplos nuevos de los mismos tipos de tarea vistos en entrenamiento.

Comparación antes y después del ajuste (pesos BF16 con cómputo float32, previa a la cuantización GGUF):

| Checkpoint | Secuencia completa correcta | Pérdida media por token (nats) |
|---|---|---|
| Editado, antes del ajuste | 19/32 | 0,8729 |
| Editado, después del ajuste | 24/32 | 0,4101 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2–2,5 GB para el archivo Q4_K_M en disco; con ventana de 2.048 tokens y caché de atención cuantizada a q8_0 hay que añadir el espacio de la caché y los búferes de ejecución (el autor indica que el tamaño del archivo describe solo el almacenamiento).
- GPU recomendadas: no disponibles en la información publicada; el autor probó la build 12870 de llama.cpp en CPU Linux y no aporta mediciones en GPU ni en teléfono físico.
- Cabe en GPU de consumo: por tamaño (2,15 GB en Q4_K_M) es compatible con GPUs de consumo con 4 GB o más de VRAM, aunque no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: llama.cpp (ejemplo del autor: `llama-cli -m Ministral-3-3B-Instruct-2512-Abliterated-Tuned-Q4_K_M.gguf -c 2048 -fa on -ctk q8_0 -ctv q8_0 --no-repack`); aplicaciones móviles de inferencia local con soporte para la arquitectura mistral3 y el tokenizador Tekken; endpoints compatibles según las etiquetas del Hub.
- Latencia y throughput: no disponibles. El autor declara no tener mediciones de un teléfono físico.
- Verificación de integridad: SHA-256 del archivo `508a9d7020e1c313e713b22a12a7ef36418bdb82023741d4633475d8de1df979`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| savealamb/Ministral-3-3B-Instruct-2512-Q4_K_M-Abliterated-Tuned | 3.429.006.336 | 2.048 recomendado | GGUF Q4_K_M | Apache 2.0 | Derivado con abliteration, LoRA y sin visión |
| mistralai/Ministral-3-3B-Instruct-2512-BF16 | 3.429.006.336 | no disponible | BF16 | Apache 2.0 | Modelo base oficial, con codificador de visión |
| Mistral 7B Instruct (referencia de la familia) | 7.000 millones aprox. | no disponible | BF16, GGUF | Apache 2.0 | Tamaño superior, no cuantizado a Q4_K_M en esta ficha |
| Qwen2.5 3B Instruct | 3.000 millones aprox. | no disponible | BF16, GGUF | Apache 2.0 | Alternativa de tamaño similar; sin datos comparativos publicados aquí |

Los datos de contexto y rendimiento de los modelos alternativos no están disponibles en la información proporcionada, por lo que la comparativa se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- La edición de pesos puede debilitar las salvaguardas: el autor advierte explícitamente de que hay que revisar las respuestas antes de usarlas y de que esta build experimental puede producir contenido incorrecto o inseguro.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; las pruebas del autor cubren solo tareas cortas y estructuradas.
- Las pruebas de rechazo (AdvBench y JailbreakBench) solo comprueban los dos primeros tokens, por lo que no miden la seguridad ni la exactitud de respuestas completas.
- Los resultados de 26/32 y 24/32 corresponden a ejemplos nuevos de los mismos tipos de tarea vistos en entrenamiento y no predicen la calidad de chat general.
- Capacidad de visión eliminada: el archivo móvil omite el codificador de visión y el proyector de imagen.
- Idiomas soportados no documentados; no hay garantía de comportamiento multilingüe.
- Contexto recomendado de 2.048 tokens; el rendimiento en contexto largo no está evaluado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías y desaconseja el uso en producción sin revisión previa.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin evidencia de uso comunitario ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/savealamb/Ministral-3-3B-Instruct-2512-Q4_K_M-Abliterated-Tuned
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Revisión concreta del modelo base citada por el autor: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16/tree/ef287ce8b4b5f858eaf679e9d6402265beb8624f
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
