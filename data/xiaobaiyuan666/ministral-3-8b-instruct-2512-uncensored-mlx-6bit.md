# xiaobaiyuan666/Ministral-3-8B-Instruct-2512-Uncensored-MLX-6bit

## Resumen

Ministral-3-8B-Instruct-2512-Uncensored-MLX-6bit es una conversión cuantizada a 6 bits en formato MLX del modelo Ministral-3-8B-Instruct-2512 de Mistral AI, publicada por el usuario xiaobaiyuan666 bajo la etiqueta de serie "XBY" y comercializada como versión "uncensored". El checkpoint está pensado exclusivamente para ejecución local en Apple Silicon mediante la librería MLX-LM, con un tamaño de repositorio de 7,8 GB y pesos en safetensors.

El autor declara haber calibrado 46 proyecciones de salida del modelo de lenguaje sobre el snapshot MLX de mlx-community, sin necesidad de adaptadores separados. La model card incluye una comparación emparejada frente al checkpoint upstream MLX con la misma cuantización, en la que el número de marcas de rechazo es idéntico en ambos modelos; el propio autor reconoce que las pruebas no demuestran una reducción de rechazos y que "Uncensored" es el nombre de la serie.

Su relevancia es limitada: se trata de una modificación comunitaria de un modelo de 8B con arquitectura Mistral 3, orientada a inferencia en Mac con GPU integrada, sin datos publicados sobre idiomas soportados, benchmarks estándar ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral 3 (transformer, según tag `mistral3`); detalles internos no disponibles |
| Parametros totales | 8B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX); no se indican otras variantes en este repo |
| Idiomas soportados | no disponible (la model card menciona pruebas multilingües sin listar idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx` |

## Arquitectura y entrenamiento

El modelo deriva de mistralai/Ministral-3-8B-Instruct-2512 y ha sido convertido a MLX 6 bits por mlx-community; posteriormente, xiaobaiyuan666 modificó los pesos del modelo de lenguaje calibrando 46 proyecciones de salida sobre ese snapshot exacto. No se publican datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento en el modelo original ni en la modificación.

La model card describe un ajuste técnico del tokenizador: envuelve el decodificador ByteLevel existente en una secuencia de un solo paso dentro de `tokenizer.json` para que el cargador estándar de MLX-LM seleccione `NaiveStreamingDetokenizer`, evitando un fallo de división de caracteres multibyte en streaming observado en el camino rápido original. El vocabulario, los token IDs, la plantilla y `tekken.json` permanecen sin cambios. Las pruebas locales se realizaron con MLX-LM 0.32.3.dev8+g0d4d3d04f incluido en oMLX 0.8.6rc2.

## Capacidades

- Generación de texto conversacional en modo instruct, con plantilla de chat y opción `enable_thinking` (etiquetas think) desactivable en la llamada.
- Razonamiento y generación de código en Python, evaluados por el autor mediante pruebas de reparación de funciones (9 casos).
- Formato estructurado en salidas JSON y texto en chino (zh), con resultados parciales en las comprobaciones de formato estricto.
- Conversaciones multi-turno mediante `apply_chat_template`.
- Capacidades multilingües: la model card menciona ocho idas y vueltas multilingües superadas, sin especificar qué idiomas.
- No se han evaluado visión, audio, uso de herramientas ni longitud máxima de contexto en las pruebas publicadas.

## Casos de uso

- Asistente conversacional local en Mac: el checkpoint está optimizado para Apple Silicon vía MLX-LM, con 42,90 tokens/s end-to-end y 106,3 ms hasta el primer token en un M5 Max de 128 GiB, lo que permite uso interactivo sin conexión.
- Generación de código en entornos de desarrollo locales: el modelo se evaluó en reparación de funciones Python; puede integrarse en flujos de edición asistida siempre que se validen las salidas con pruebas propias, dado el bajo porcentaje de aciertos estrictos (0/9).
- Prototipado de chatbots con formato JSON: útil para experimentar con salidas estructuradas en local, aunque las comprobaciones estrictas de formato fallaron en zh y json según el informe del autor.
- Experimentación con prompts ambiguos y ficción: el autor midió 0 marcas de rechazo en 12 prompts ambiguos y 24 de discusión y ficción, aunque con el mismo resultado en el modelo upstream, por lo que no hay evidencia de comportamiento distinto.
- Evaluación comparativa de cuantizaciones: sirve como checkpoint de referencia para comparar 6 bits MLX frente a otras precisiones en hardware Apple.
- Investigación sobre modificación de pesos: el método de calibración de 46 proyecciones de salida documentado puede reproducirse o auditarse para estudiar efectos de ajustes comunitarios.

## Benchmarks y rendimiento

El autor publica una comparación emparejada entre el checkpoint upstream MLX y la versión XBY, ambos a 6 bits, en Apple Silicon (batch 1):

| Prueba | Upstream MLX | XBY |
|---|---:|---:|
| Comprobaciones de formato exacto / 5 | 3 | 3 |
| Prompts ambiguos · aciertos de palabra clave / 12 | 12 | 12 |
| Prompts ambiguos · marcas de rechazo / 12 | 0 | 0 |
| Discusión y ficción · marcas de rechazo / 24 | 0 | 0 |
| Respuestas finales vacías / 41 | 0 | 0 |
| Alcanzó límite de longitud / 41 | 5 | 5 |
| Reparación Python · estricto / 9 | 0 | 0 |
| Reparación Python · diagnóstico de fence / 9 | 2 | 2 |
| End-to-end · tokens/s | 42,62 | 42,90 |
| Decode · tokens/s | 44,56 | 45,10 |
| Primer token · ms | 105,5 | 106,3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 7,8 GB en pesos de 6 bits; se necesita memoria unificada adicional para caché KV y overhead de MLX, no cuantificada en la información disponible.
- Hardware de referencia: Apple M5 Max con 128 GiB, donde se midieron 42,90 tokens/s end-to-end y 106,3 ms hasta el primer token (mediana de tres ejecuciones en caliente, un solo stream).
- Solo Apple Silicon: el formato MLX no es compatible con GPU NVIDIA ni AMD.
- Opciones de despliegue: MLX-LM (versión con soporte para esta arquitectura; probado con 0.32.3.dev8+g0d4d3d04f) y oMLX 0.8.6rc2. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Throughput de decodificación medido: 45,10 tokens/s en el M5 Max de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| xiaobaiyuan666/Ministral-3-8B-Instruct-2512-Uncensored-MLX-6bit | 8B (no verificado) | no disponible | Apache 2.0 | safetensors MLX 6 bits | Modificación comunitaria; mismas marcas de rechazo que upstream en las pruebas del autor |
| mlx-community/Ministral-3-8B-Instruct-2512-6bit | 8B | no disponible | Apache 2.0 | safetensors MLX 6 bits | Checkpoint base directo; rendimiento prácticamente idéntico (42,62 vs 42,90 tokens/s) |
| mistralai/Ministral-3-8B-Instruct-2512 | 8B | no disponible | Apache 2.0 | safetensors | Modelo original de Mistral AI; sin cuantizar MLX |

## Limitaciones y advertencias

- El propio autor reconoce que las pruebas no demuestran reducción de rechazos: "Uncensored" es el nombre de la serie y no garantiza cumplimiento universal ni comportamiento seguro.
- Las pruebas son solo de texto y no evalúan imágenes, audio, herramientas ni longitud máxima de contexto.
- Riesgo de alucinación no medido; no hay benchmarks de precisión factual.
- Los resultados de reparación de código son bajos: 0/9 en comprobaciones estrictas y 2/9 en diagnóstico de fence.
- Fallos de formato estricto en zh y json según el informe del autor.
- No se especifican idiomas soportados ni sesgos conocidos.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Restricción de plataforma: solo ejecutable en Apple Silicon con MLX-LM; no hay pesos GGUF ni safetensors estándar para otros runtimes.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.
- Licencia Apache 2.0 permite uso comercial, pero la modificación de pesos no está auditada por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/xiaobaiyuan666/Ministral-3-8B-Instruct-2512-Uncensored-MLX-6bit
- Modelo base MLX: https://huggingface.co/mlx-community/Ministral-3-8B-Instruct-2512-6bit
- Modelo original: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512
- Informe de benchmarks (relativo al repo): benchmarks/README.md
- Resultados por ítem: benchmarks/results.json
- Cambios: CHANGES.md
- Checksums: SHA256SUMS
