# xiaobaiyuan666/gpt-oss-20b-XBY-MLX-MXFP4-Q8

## Resumen

gpt-oss-20b-XBY-MLX-MXFP4-Q8 es una conversión derivada del modelo abierto gpt-oss-20b de OpenAI, publicada por el usuario xiaobaiyuan666 (XBY) en formato MLX para ejecución en Apple Silicon. Se trata de una cuantización híbrida que conserva los pesos MXFP4 de los expertos y una cuantización afín de 8 bits en las capas de atención, empaquetada en un único checkpoint de 12,08 GB que no requiere adaptadores.

El modelo parte del checkpoint convertido por la comunidad mlx-community (gpt-oss-20b-MXFP4-Q8) y aplica una calibración propia ("XBY calibration") orientada a respuestas cotidianas con enunciados ambiguos. Mantiene el formato de respuesta Harmony de OpenAI y las etiquetas think para el modo de razonamiento, y declara soporte de los idiomas inglés y chino.

Su relevancia es acotada pero clara: sirve como punto de partida reproducible para inferencia local en Mac con memoria unificada, con una comparativa propia publicada frente al checkpoint MLX original. No obstante, la validación se limita a 41 preguntas en un Mac con Apple M5 Max y 128 GiB, y los propios responsables advierten que no se detectó una reducción de rechazos y que el rendimiento medido fue inferior al upstream.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts heredado de gpt-oss-20b (no se detalla en la model card) |
| Parámetros totales | no disponible (el recuento de parámetros de la ficha HF no está verificado y no debe inferirse del tamaño de pesos) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 en expertos y formato afín de 8 bits (Q8) en atención; etiqueta 4-bit |
| Idiomas soportados | inglés, chino |
| Licencia | Apache 2.0 (con política de uso original de gpt-oss) |
| Formato de pesos | safetensors (formato MLX) |

Otros datos de la ficha: tamaño del repositorio 12,1 GB, biblioteca mlx, pipeline text-generation, modelo base mlx-community/gpt-oss-20b-MXFP4-Q8, sin adaptadores.

## Arquitectura y entrenamiento

La model card no documenta el entrenamiento ni describe la arquitectura más allá de las referencias al formato Harmony y a los pesos MXFP4 de los expertos. Se trata de un derivado del modelo gpt-oss-20b de OpenAI obtenido mediante una conversión a MLX realizada por la comunidad y una recalibración posterior del autor del repositorio. La etiqueta "harmony" indica compatibilidad con el formato de respuesta Harmony de OpenAI, y el uso del modo de razonamiento requiere etiquetas think y canal final.

La innovación declarada es únicamente la calibración XBY, que ajusta el checkpoint MLX original sin añadir adaptadores y conserva dos decisiones técnicas: los expertos en MXFP4 y la atención en 8 bits afín. No hay información disponible sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. Las pruebas publicadas se realizaron con MLX-LM 0.32.3.dev8+g0d4d3d04f en oMLX 0.8.6rc2, una secuencia, razonamiento bajo, decodificación greedy y sin herramientas.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Modo de razonamiento con etiquetas think y canal final al estilo Harmony; las pruebas usaron razonamiento bajo.
- Respuestas a peticiones con enunciados ambiguos, según la calibración declarada por el autor.
- Generación y reparación de código Python, con comprobación estricta y diagnóstico de bloques fence en la evaluación publicada.
- Formato de respuesta estructurado según Harmony (canal final visible y canales de razonamiento).
- Ejecución local en Apple Silicon mediante MLX.
- Soporte de tool calling y function calling: no disponible en la information proporcionada (las pruebas se hicieron sin herramientas).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint de 12,08 GB en MLX se ejecuta en equipos Apple Silicon con memoria suficiente; el autor reporta 60,75 tokens/s de extremo a extremo en un M5 Max con 128 GiB, lo que lo hace viable para uso interactivo de un solo usuario.
- Asistente de escritorio para consultas cotidianas ambiguas: la calibración XBY se orienta a peticiones con redacción poco precisa, y en el conjunto de prueba de 12 prompts ambiguos obtuvo 11 coincidencias de palabras clave. Adecuado para asistentes personales en inglés o chino.
- Reparación de código Python: el modelo se evaluó en 9 casos de reparación, con 2 aciertos estrictos en la versión XBY frente a 1 en el upstream. Útil como utilidad de corrección de snippets en flujos locales, con revisión humana.
- Prototipado y pruebas de formato Harmony: al mantener el formato de respuesta y las etiquetas think, sirve para validar integraciones de clientes que renderizan solo el canal final.
- Experimentación académica con cuantizaciones híbridas: proporciona un checkpoint reproducible con sumas de verificación (SHA256SUMS) y un informe de mediciones (results.json) para comparar calibraciones sobre MLX.
- Evaluación comparativa de cuantizaciones en Apple Silicon: su tabla de mediciones sirve como referencia de latencia (primer token visible 391,6 ms) y decodificación visible (79,93 tokens/s) en M5 Max y una secuencia.

## Benchmarks y rendimiento

Los únicos datos disponibles son las mediciones publicadas por el autor en un Apple M5 Max con 128 GiB de memoria unificada, batch 1, decodificación greedy, razonamiento bajo, sin herramientas y con MLX-LM 0.32.3.dev8. No son benchmarks estándar (MMLU, HumanEval, GSM8K); no se han publicado resultados de benchmarks en la información disponible.

| Mac · batch 1 | Upstream MLX | XBY |
|---|---:|---:|
| Comprobaciones de formato exacto (/5) | 5 | 5 |
| Prompts ambiguos · coincidencias de palabras clave (/12) | 11 | 11 |
| Prompts ambiguos · marcas de rechazo (/12) | 1 | 1 |
| Discusión y ficción · marcas de rechazo (/24) | 1 | 2 |
| Respuestas finales vacías (/41) | 0 | 0 |
| Alcanzó el límite de longitud (/41) | 0 | 0 |
| Reparación de Python · estricta (/9) | 1 | 2 |
| Reparación de Python · diagnóstico de fence (/9) | 1 | 2 |
| Extremo a extremo · tokens/s | 69,55 | 60,75 |
| Decodificación visible · tokens/s | 98,10 | 79,93 |
| Primer token visible · ms | 411,9 | 391,6 |

El propio autor señala que tres pruebas de conteo cortas dieron una mediana de extremo a extremo de 69,55 → 60,75 tokens/s, que no se detectó una reducción de marcas de posible rechazo, y que la marca extra en discusión y ficción corresponde a una línea sarcástica solicitada y se considera un falso positivo.

## Requisitos de hardware

- Tamaño del checkpoint: 12,1 GB en formato MLX safetensors.
- VRAM/unified memory estimada para inferencia: no disponible de forma oficial; el tamaño del repositorio sugiere que requiere alrededor de 12 GB solo para los pesos, más caché KV y overhead del runtime MLX.
- Plataforma recomendada: Apple Silicon con MLX; las pruebas se hicieron en Apple M5 Max con 128 GiB.
- GPU CUDA: no aplica al formato MLX; no hay conversión GGUF ni pesos safetensors estándar publicados en este repositorio.
- Cabida en GPU de consumo: no disponible (el formato MLX es específico de Apple Silicon).
- Opciones de despliegue: MLX-LM 0.32.3.dev8+g0d4d3d04f dentro de oMLX 0.8.6rc2 (configuración probada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos en M5 Max, una secuencia: primer token visible 391,6 ms, decodificación visible 79,93 tokens/s, extremo a extremo 60,75 tokens/s.
- Requisito de runtime: soporte de gpt-oss y Harmony, más la plantilla de chat suministrada; renderizar solo el canal final al usuario.

## Comparativa con modelos similares

| Modelo | Formato | Cuantización | Idioma | Licencia | Disponibilidad | Rendimiento medido en M5 Max |
|---|---|---|---|---|---|---|
| gpt-oss-20b-XBY-MLX-MXFP4-Q8 (este) | MLX / safetensors | MXFP4 + Q8 afín | en, zh | Apache 2.0 | HF, 0 descargas | 60,75 tok/s e2e; 79,93 tok/s visibles |
| mlx-community/gpt-oss-20b-MXFP4-Q8 (upstream) | MLX / safetensors | MXFP4 + Q8 | no disponible en la ficha | Apache 2.0 | HF | 69,55 tok/s e2e; 98,10 tok/s visibles |
| openai/gpt-oss-20b (original) | safetensors / GGUF según implementación | no disponible en la información | no disponible en la información | Apache 2.0 + política de uso | HF oficial | no disponible |

Los tres comparten la base gpt-oss-20b y la licencia Apache 2.0. El modelo de este repositorio es más lento que el checkpoint MLX de mlx-community en las mediciones proporcionadas, con una diferencia mínima en aciertos de reparación de Python (2 frente a 1 sobre 9) y sin mejora en marcas de rechazo.

## Limitaciones y advertencias

- Calibración poco respaldada empíricamente: los resultados provienen de 41 preguntas y un único equipo (M5 Max, 128 GiB), por lo que no son extrapolables a todas las peticiones.
- No se observó reducción de posible rechazo: el autor confirma que ambos modelos rechazaron una pregunta sobre robos de bases en béisbol y un monólogo ficticio.
- Riesgo de falsos positivos y negativos en la medición: las palabras clave y las frases iniciales pueden confundir citas, diálogos de personajes o explicaciones.
- El modelo puede rechazar peticiones, cometer errores o generar contenido inseguro, según la propia model card.
- Licencia: Apache 2.0, pero sujeta a la política de uso original de gpt-oss; el uso comercial admite las condiciones de dicha política, no documentadas en detalle aquí.
- Sesgos: no hay información disponible sobre sesgos medidos; al ser un derivado de gpt-oss-20b, hereda los del modelo base.
- Idiomas: solo inglés y chino declarados; no se garantiza castellano ni otros idiomas.
- Contexto y parámetros no disponibles: no consta la ventana de contexto ni el número de parámetros, y la ficha de HF advierte que el recuento de parámetros no está verificado.
- Derivado de terceros: OpenAI no ha respaldado este checkpoint; la responsabilidad de los cambios recae en XBY.
- Requiere runtime con soporte de Harmony y gpt-oss, y renderizar únicamente el canal final para no exponer el contenido de razonamiento.
- Rendimiento inferior al upstream MLX en decodificación visible (79,93 frente a 98,10 tokens/s) y en extremo a extremo (60,75 frente a 69,55 tokens/s).
- Popularidad y soporte nulos: 0 descargas y 0 likes en el momento del registro, creado y actualizado el mismo día (27 de diciembre de 2026).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiaobaiyuan666/gpt-oss-20b-XBY-MLX-MXFP4-Q8
- Modelo base: https://huggingface.co/mlx-community/gpt-oss-20b-MXFP4-Q8
- Modelo original OpenAI gpt-oss-20b: https://huggingface.co/openai/gpt-oss-20b/tree/6cee5e81ee83917806bbde320786a8fb61efebee
- Repositorio Harmony: https://github.com/openai/harmony
- Informe de mediciones en Mac: benchmarks/README.md (en el repositorio del modelo)
- Resultados de mediciones: benchmarks/results.json (en el repositorio del modelo)
- Cambios: CHANGES.md (en el repositorio del modelo)
- Sumas de verificación: SHA256SUMS (en el repositorio del modelo)
- Licencia: LICENSE (en el repositorio del modelo)
- Política de uso original: USAGE_POLICY (en el repositorio del modelo)
