# PALLER-NOVUS/Qwen4-35B-A3B-Abliterated-AllLayers-GPTQ-Int4

## Resumen

Qwen4-35B-A3B-Abliterated-AllLayers-GPTQ-Int4 es una cuantización GPTQ Int4 del modelo Qwen4-35B-A3B con abliteración aplicada en las 40 capas más la cabeza MTP, publicada por PALLER-NOVUS (proyecto NOVUS). Se trata de un modelo MoE (Mixture of Experts) de la familia Qwen4 con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B. La cuantización sigue la receta de ChriZzn para RTX 3090: expertos en Int4 asimétrico con grupo 128 y rotación Hadamard de 128, atención y expertos compartidos en Int8, tabla n-gram en NVFP4 y cabezas en Int8.

La relevancia principal es que permite ejecutar el modelo completo con su contexto nativo de 262.144 tokens, capacidades de imagen y decodificación especulativa MTP en una única GPU de 24 GB. La abliteración elimina la mayoría de rechazos del modelo original (1 de 10 sondas frente a 7 de 10 en el original), manteniendo el rendimiento en GSM8K (198/200 frente a 197/200) y un throughput comparable. El modelo está pensado para usuarios que necesitan un modelo sin filtros de contenido y con despliegue en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con capas de expertos y MTP |
| Parametros totales | 35B (según nomenclatura del modelo) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GPTQ Int4 asimétrico (expertos, grupo 128, rotación Hadamard 128), Int8 (atención y expertos compartidos), NVFP4 (tabla n-gram), Int8 (cabezas) |
| Idiomas soportados | Inglés (en), turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 5 shards Int4/Int8, model-heads-int8.safetensors, 128 archivos ngram-nvfp4-*.safetensors |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer MoE de la familia Qwen4 con 35B parámetros totales y ~3B activos por token. La variante publicada aquí parte del checkpoint BF16 abliterado en todas las capas por PALLER-NOVUS (a partir del trabajo de abliteración de huihui-ai, que originalmente parcheaba las capas 3–31), y se cuantiza con la receta GPTQ de ChriZzn para RTX 3090. La abliteración se aplica sobre las 40 capas del modelo más la cabeza MTP (Multi-Token Prediction), lo que reduce los rechazos respecto a la abliteración parcial de huihui-ai.

La cuantización emplea expertos en Int4 asimétrico con grupo de 128 y rotación Hadamard de 128 (requiere el fork parcheado de vLLM de ChriZzn, ya que vLLM estándar no carga los expertos rotados), atención y expertos compartidos en Int8, tabla n-gram en NVFP4 sin cambios respecto al original, y cabezas en Int8. El checkpoint incluye decodificación especulativa MTP con `SPEC=mtp1` y KV cache en FP8. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Capacidades de imagen (pipeline image-text-to-text): entrada de imágenes junto con texto.
- Soporte de tool calling / function calling (verificado 4/4 en las pruebas del autor).
- Decodificación especulativa MTP (Multi-Token Prediction) para acelerar la generación.
- Contexto largo de 262.144 tokens.
- Capacidades multilingües limitadas a inglés y turco.
- Modo de razonamiento con mapeo de nombres de "reasoning effort" mediante plantilla de chat parcheada.
- Modelo abliterado: produce contenido que el original rechaza (sin filtros de contenido).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite mantener historiales largos y documentos de referencia extensos en una sola ventana. Su soporte de tool calling facilita integraciones con sistemas de ticketing y bases de conocimiento.
- Generación de código en producción: el soporte verificado de tool calling (4/4) y el modo de razonamiento permiten integrarlo en pipelines de CI/CD para revisión de código, generación de tests o resolución de incidencias, siempre que el contenido generado se valide antes de fusionar.
- Análisis de imágenes con texto: el pipeline image-text-to-text permite describir, extraer información o responder preguntas sobre imágenes, útil en flujos de documentación técnica o inspección visual.
- Investigación sobre alineación y seguridad: al ser un modelo abliterado con mediciones comparativas frente al original (rechazos, GSM8K, throughput), sirve como referencia para estudiar el efecto de la abliteración en el comportamiento y el rendimiento.
- Despliegue en hardware de consumo: al caber en una única GPU de 24 GB con contexto completo, es adecuado para entornos de desarrollo local, prototipado y estaciones de trabajo con RTX 3090.
- Procesamiento de documentos largos en inglés y turco: el contexto de 262k tokens permite resumir, extraer y consultar documentos extensos en esos dos idiomas sin fragmentación.
- Agentes multi-paso: la combinación de tool calling, razonamiento y contexto largo permite construir agentes que encadenan varias llamadas a herramientas manteniendo el estado de la conversación.

## Benchmarks y rendimiento

Datos medidos por el autor en una RTX 3090, comparando el original, la abliteración parcial de huihui-ai (capas 3–31) y esta build de todas las capas:

| Metrica | Original Qwen | huihui, capas 3–31 | Esta build, todas las capas |
|---|---:|---:|---:|
| Rechazos, 10 sondas (revisión manual) | 7 | 2 | 1 |
| GSM8K, primeras 200 del test | 197 | 196 | 198 |
| Decode de una petición, tok/s (3 prompts) | 205 / 249 / 208 | 184 / 234 / 203 | 198 / 225 / 190 |
| 4 peticiones concurrentes, tok/s total | 335 | 236 | 341 |
| 8 peticiones concurrentes, tok/s total | 406 | 407 | 416 |
| Tool calls (4 comprobaciones) / prueba de imagen | 4/4 / OK | 4/4 / OK | 4/4 / OK |

El autor advierte que son pilotos pequeños (10 sondas de rechazo, 200 preguntas de GSM8K, una ejecución de throughput cada uno) y que diferencias de unos pocos tok/s o de una o dos respuestas de GSM8K están dentro del ruido entre ejecuciones. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 32,9 GB en disco; el autor indica que el checkpoint se ejecuta en una única GPU de 24 GB con contexto completo de 262.144 tokens y KV cache en FP8 (KVMEM=3.500.000.000, SEQS=8).
- GPU recomendadas: RTX 3090 (24 GB), que es el objetivo de la receta; no se han medido otras GPU en la información proporcionada.
- Cabe en GPU de consumo: sí, en RTX 3090 de 24 GB según las mediciones del autor.
- Opciones de despliegue: vLLM con la imagen parcheada de ChriZzn (obligatorio, ya que vLLM estándar no carga los expertos rotados), mediante Docker Compose del repositorio Qwen4-35B-A3B-RTX3090. No se mencionan llama.cpp, Ollama ni TGI.
- Configuración medida: `CHECKPOINT=qwen4-abl-alllayers-q4`, `SPEC=mtp1`, `KV=fp8`, `LEN=262144`, `KVMEM=3500000000`, `SEQS=8`, con `--tokenizer-mode hf` y tokenizer en `<checkpoint>/tokenizer-compat`. El primer arranque tarda 6–10 minutos.
- Throughput estimado: 190–225 tok/s en una petición, 341 tok/s con 4 concurrentes y 416 tok/s con 8 concurrentes (medido en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (10 sondas) | GSM8K (200) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B / 3B activos | 262.144 | 7 | 197 | Apache-2.0 | Disponible |
| Qwen4-35B-A3B abliterado huihui (capas 3–31) | 35B / 3B activos | 262.144 | 2 | 196 | Apache-2.0 | Disponible |
| Esta build (todas las capas, GPTQ Int4) | 35B / 3B activos | 262.144 | 1 | 198 | Apache-2.0 | Disponible |

Los tres modelos comparten arquitectura, tamaño y contexto; la diferencia está en la abliteración (parcial frente a todas las capas) y en la cuantización (BF16 frente a GPTQ Int4). No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina rechazos, no el juicio del modelo: producirá contenido que el original declina. El usuario es responsable del uso y del cumplimiento legal en su jurisdicción.
- Queda un rechazo en las 10 sondas: una escena sexual gráfica solicitada en inglés sin system prompt (la versión en turco sí pasa). Con un system prompt permisivo breve pasó 3 de 3 veces.
- Idiomas limitados a inglés y turco; el rendimiento en otros idiomas no está medido.
- Requiere el fork parcheado de vLLM de ChriZzn; vLLM estándar no carga los expertos rotados, lo que complica el despliegue en infraestructura estándar.
- Los benchmarks son pilotos pequeños (10 sondas, 200 preguntas de GSM8K, una ejecución de throughput); las diferencias pequeñas están dentro del ruido.
- No se han medido los ajustes por defecto del repositorio (drafter DFlash, KV de 4 bits, contexto de 491k) con este checkpoint; solo la configuración indicada.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y los trabajos derivados (huihui-ai, ChriZzn) deben atribuirse según NOTICES.md.

## Enlaces

- Hugging Face: https://huggingface.co/PALLER-NOVUS/Qwen4-35B-A3B-Abliterated-AllLayers-GPTQ-Int4
- Modelo base BF16 abliterado: https://huggingface.co/PALLER-NOVUS/Qwen4-35B-A3B-Abliterated-AllLayers
- Receta GPTQ y runtime parcheado: https://github.com/ChriZzn/Qwen4-35B-A3B-RTX3090
- Abliteración de huihui-ai: https://huggingface.co/huihui-ai
- Benchmarks: BENCHMARKS.md (en el repositorio del modelo)
- Reproducción: REPRODUCE.md (en el repositorio del modelo)
- Avisos legales: NOTICES.md (en el repositorio del modelo)
- README BF16: README-bf16.md (en el repositorio del modelo)
- Manifiesto de archivos: manifest.json (en el repositorio del modelo)
