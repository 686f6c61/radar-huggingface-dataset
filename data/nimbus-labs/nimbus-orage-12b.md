# Nimbus-Labs/Nimbus-Orage-12B

## Resumen

Nimbus Orage 12B es un modelo de lenguaje multimodal distribuido en formato GGUF por Nimbus-Labs, obtenido mediante fine-tuning de Google Gemma 4 12B IT QAT (checkpoint q4_0 sin cuantizar). El modelo acepta entradas de texto, imagen y audio, y genera respuestas en texto, con un foco explícito en programación: revisión de fragmentos de código, capturas de pantalla de errores y preguntas habladas que requieren respuesta escrita.

Con 11.907.350.576 parámetros (aproximadamente 11,9 mil millones), el modelo se publica en una única cuantización Q5_K_M de 8,55 GB acompañada de un proyector multimodal BF16 de 175 MB, que en conjunto suman 8,72 GB. La distribución está pensada para ejecutarse localmente con llama.cpp (compilaciones que soportan Gemma 4 Unified), lo que permite desplegarlo en una sola GPU de consumo o en equipos con suficiente memoria unificada.

Su relevancia actual radica en combinar tres factores poco habituales en un mismo artefacto local: herencia de un checkpoint QAT de Google, licencia Apache 2.0 declarada por el autor y una evaluación pública de generación de código (HumanEval 93,9 % y HumanEval+ 90,9 % con decodificación determinista). Es un modelo de nicho, con 330 descargas en el momento de redactar esta ficha, por lo que conviene tratarlo como un artefacto emergente a validar antes de usarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 Uni, con codificador de imagen y audio); detalles internos no disponibles |
| Parámetros totales | 11.907.350.576 (aprox. 11,9 B) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la model card; la evaluación de código se realizó con límite de completado de 16.384 tokens |
| Tipos de cuantización | Q5_K_M (GGUF, 8,55 GB) y proyector multimodal BF16 (175 MB); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible (la model card no enumera idiomas; existe soporte de audio de entrada, sin lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Pipeline | image-text-to-text |
| Modelo base | google/gemma-4-12B-it-qat-q4_0-unquantized (relación: finetune) |
| Tamaño del repositorio | 8,7 GB |
| Librería | gguf |

## Arquitectura y entrenamiento

La model card describe Orage como un fine-tuning de Google Gemma 4 12B IT QAT, el checkpoint de Gemma 4 en su variante instruida y con cuantización consciente del entrenamiento (QAT) en q4_0 sin cuantizar posteriormente. El pipeline declarado es image-text-to-text y los tags incluyen multimodal y audio, con un proyector BF16 separado que se carga mediante `--mmproj` en llama.cpp; esto implica una arquitectura con codificadores de imagen y audio conectados a un modelo de lenguaje subyacente. No se publican detalles sobre número de capas, atención, tipo de positional encoding ni si hay atención lineal o decodificación especulativa.

Tampoco se documentan la composición del dataset de fine-tuning, el volumen de tokens empleados, la existencia de fases de RLHF o DPO, ni el proceso de ajuste del proyector multimodal. La única evidencia de entrenamiento disponible es que el modelo responde a entradas de imagen y audio en pruebas de humo: en llama.cpp b10007 superó dos comprobaciones de color de imagen y dos transcripciones cortas de audio, pruebas que, según el propio autor, verifican las rutas de entrada y no la calidad de la salida. El vídeo no se evaluó. La evaluación de código se realizó con el razonamiento interno desactivado, temperatura 0 y un límite de completado de 16.384 tokens.

## Capacidades

- Generación de texto conversacional en formato de chat, con respuestas en texto.
- Programación: resolución de tareas de generación de código, evaluación de fragmentos y asistencia sobre código existente.
- Entrada de imagen: interpretación de capturas de pantalla, incluidos errores y trazas de ejecución, mediante el proyector BF16.
- Entrada de audio: transcripción y respuesta a preguntas habladas cortas.
- Diagnóstico visual de fallos: combinar una captura de error con una pregunta escrita.
- Uso local con llama.cpp, con servidor compatible con endpoints (`endpoints_compatible` en los tags).
- Modo de razonamiento: existe, ya que la evaluación se ejecutó con "thinking disabled"; las etiquetas internas utilizadas no están detalladas en la información disponible.
- Tool calling / function calling: no disponible; no se documenta en la model card.
- Soporte de agentes y razonamiento multi-paso: no disponible; no se documenta.
- Capacidades multilingües: no disponibles; no se enumera ningún idioma.
- Vídeo: no probado por el autor.

## Casos de uso

- Asistente de código en local para desarrolladores individuales: con 8,55 GB en Q5_K_M cabe en una GPU de consumo, y generación de código puntuada en HumanEval (93,9 %) lo hace adecuado para autocompletado, explicación de funciones y refactorizaciones pequeñas sin enviar código propietario a servicios externos.
- Depuración a partir de capturas de pantalla: cargando el proyector BF16, el modelo acepta una imagen de una traza de error o de una consola y devuelve texto con hipótesis de causa; el pipeline image-text-to-text es exactamente el necesario para este flujo.
- Atención técnica con preguntas habladas: el soporte de audio permite transcribir una consulta corta y responder por escrito, útil en tickets de soporte o en entornos con manos ocupadas; el autor advirtió de que las pruebas de audio fueron de humo, así que requiere validación previa.
- Revisión de código en pipelines de CI: el modelo puede invocarse con llama-server, que expone endpoints HTTP, para generar explicaciones o segundo par de ojos sobre diferencias en un pull request; conviene limitar el alcance por el contexto no documentado.
- Tutoría sobre ejemplos visuales de código: diagramas, capturas de interfaces o fragmentos de documentación renderizados se pueden pasar como imagen y pedir una explicación textual.
- Prototipado offline en portátiles: al distribuirse en GGUF y admitir ejecución sobre memoria unificada, resulta viable en equipos Apple Silicon o portátiles con 16 GB o más, útil para demos sin conectividad.
- Evaluación comparativa de modelos locales: su benchmark publicado con configuración reproducible (b10007, temperatura 0, sin pensamiento) sirve como línea base para medir otros fine-tunes en tareas de código.

## Benchmarks y rendimiento

| Benchmark | Pasados | Pass@1 | Configuración |
|---|---:|---:|---|
| HumanEval | 154 / 164 | 93,9 % | llama.cpp b10007, Q5_K_M, thinking desactivado, temperatura 0, límite de 16.384 tokens |
| HumanEval+ | 149 / 164 | 90,9 % | Misma respuesta puntuada contra ambas suites; misma configuración |

No se han publicado resultados de benchmarks de razonamiento, matemáticas, conocimiento general, multimodalidad ni multilingüismo en la información disponible. El autor tampoco evaluó el checkpoint base bajo el mismo ajuste experimental, por lo que no es posible aislar cuánto aporta el fine-tuning frente a Gemma 4 12B IT QAT.

## Requisitos de hardware

- VRAM estimada para inferencia en texto: alrededor de 8,55 GB de pesos en Q5_K_M, más caché KV y overhead del runtime; con contexto largo, la memoria total puede acercarse a 12-16 GB.
- VRAM estimada con multimodalidad: sumar 175 MB del proyector BF16 y las representaciones intermedias de imagen o audio.
- GPU recomendadas: una RTX 4090 (24 GB) o una RTX 4080/L4 de 16 GB permiten coexistir con contexto moderado; tarjetas de 24 GB o más (A10G, L4, RTX 3090) son cómodas. Para conclusiones de más de 16.384 tokens, se recomienda A100 40 GB o H100, aunque no hay pruebas publicadas.
- GPU de consumo: sí, previsiblemente en modelos de 16 GB o más; en 8-12 GB vuelve necesaria una cuantización inferior a Q5_K_M, no publicada por el autor.
- Memoria unificada: al ser GGUF, es desplegable en Apple Silicon con 16 GB o más, aunque no hay mediciones publicadas.
- Opciones de despliegue: llama.cpp (requiriendo compilación con soporte de Gemma 4 Unified), llama-server para endpoints HTTP. vLLM, Ollama y TGI no se documentan para este artefacto.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval | Licencia | Formato |
|---|---:|---|---|---|---|
| Nimbus Orage 12B | 11,9 B | no disponible | 93,9 % | Apache 2.0 | GGUF |
| Google Gemma 4 12B IT QAT | ~12 B (no disponible en detalle) | no disponible | no disponible | no disponible en la información | q4_0 sin cuantizar |
| Alternativas GGUF de 12 B de propósito general | no disponible | no disponible | no disponible | no disponible | GGUF |

La única comparación verificable en la información disponible es frente al checkpoint base, Gemma 4 12B IT QAT. Nimbus Labs no publicó resultados del base bajo la misma configuración (b10007, temperatura 0, sin modo de pensamiento), por lo que no se puede cuantificar la mejora del fine-tuning. No se dispone de datos fiables de otros modelos GGUF de tamaño comparable para tabular parámetros, contexto, licencia y resultados.

## Limitaciones y advertencias

- Sesgos: no disponibles; no se publica ninguna evaluación de sesgos ni de toxicidad, y el modelo hereda los del checkpoint de Google, que no están documentados en esta ficha.
- Alucinación: el riesgo existe en generación de código, donde el modelo puede devolver funciones plausibles pero incorrectas; el propio autor recomienda revisar y probar el código generado antes de usarlo.
- Multimodalidad poco validada: las pruebas de imagen y audio se limitan a dos comprobaciones de color y dos transcripciones cortas, que confirman que la ruta de entrada funciona, no la calidad de la interpretación. El vídeo no se evaluó.
- Contexto no documentado: no se declara la longitud de ventana máxima del modelo; no asumas más de lo validado en la evaluación (completados de 16.384 tokens) sin verificar memoria.
- Idiomas: no se publica lista de idiomas; no hay evidencia de calidad fuera del inglés en los ejemplos de la model card.
- Licencia: Apache 2.0 declarada por el autor, además de un fichero de avisos de terceros (THIRD_PARTY_NOTICES.md) que conviene revisar por las condiciones del material upstream de Google.
- Riesgo de procedencia: el repositorio tiene 330 descargas y 0 likes, sin revisión independiente publicada; la model card no detalla el proceso de entrenamiento. Trátese como artefacto no auditado.
- Dependencia de versión: requiere una compilación de llama.cpp que soporte Gemma 4 Unified (validado en b10007); versiones distintas pueden no cargar el proyector correctamente.
- Verificación de integridad: el autor publica SHA256SUMS; conviene comprobar las descargas antes de ejecutar.

## Enlaces

- Hugging Face: https://huggingface.co/Nimbus-Labs/Nimbus-Orage-12B
- Modelo base (Gemma 4 12B IT QAT): https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized/tree/a89c069a80c767b0d378c4806b2953ae9d2c711d
- Fichero de pesos Q5_K_M: https://huggingface.co/Nimbus-Labs/Nimbus-Orage-12B/blob/main/Nimbus-Orage-12B-Q5_K_M.gguf
- Proyector multimodal BF16: https://huggingface.co/Nimbus-Labs/Nimbus-Orage-12B/blob/main/mmproj-Nimbus-Orage-12B-BF16.gguf
- Sumas de verificación: https://huggingface.co/Nimbus-Labs/Nimbus-Orage-12B/blob/main/SHA256SUMS
- Manifiesto de la release: https://huggingface.co/Nimbus-Labs/Nimbus-Orage-12B/blob/main/release-manifest.json
- Licencia y avisos de terceros: https://huggingface.co/Nimbus-Labs/Nimbus-Orage-12B/blob/main/THIRD_PARTY_NOTICES.md
