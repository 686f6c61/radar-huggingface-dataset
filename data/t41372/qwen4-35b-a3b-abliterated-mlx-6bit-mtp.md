# t41372/Qwen4-35B-A3B-Abliterated-MLX-6bit-MTP

## Resumen

Qwen4-35B-A3B Abliterated MLX 6-bit MTP es una cuantización de 6 bits en formato MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario t41372. La variante incorpora dos ediciones de tipo "abliteration" (eliminación de comportamientos de rechazo) mediante la técnica ARA, calibrada sobre prompts públicos de OR-Bench Hard y de temática política, con un objetivo adicional de divergencia sobre prompts ordinarios. El resultado es un modelo multimodal (image-text-to-text) orientado a conversación que conserva los módulos de visión y de predicción multi-token nativa (MTP) del checkpoint original.

El modelo base emplea una arquitectura MoE (mezcla de expertos) con 35B parámetros nominales y 3B activos por token, según la nomenclatura del ID. El repositorio pesa 58,8 GB en safetensors y declara 56.823.261.843 parámetros reales, un dato que conviene contrastar con la designación comercial del modelo. Está pensado para ejecutarse en hardware Apple Silicon a través de la librería MLX, y su relevancia actual radica en ofrecer una alternativa desalineada en cuanto a rechazos para investigación sobre seguridad y evaluación de modelos, manteniendo cuantización de bajo nivel y soporte multimodal.

La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso comercial, aunque las modificaciones de abliteration introducen consideraciones éticas y de calidad que se detallan en las limitaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (qwen4_moe), con módulo de visión y predicción multi-token (MTP) |
| Parámetros totales | 56.823.261.843 (dato real de safetensors); designación comercial 35B-A3B |
| Parámetros activos | 3B por token (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 6 bits afín (oMLX level 6), formato MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería mlx |
| Tamaño del repositorio | 58,8 GB |
| Modelo base | Qwen/Qwen4-35B-A3B (checkpoint BF16, commit c93e56b88723044caa5fb44d752795e41f7a0cc8) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte del checkpoint oficial BF16 de Qwen4-35B-A3B. Se trata de un transformer con mezcla de expertos (MoE) de 35B parámetros nominales y 3B activos, al que se añaden un codificador de visión para entrada de imagen y un módulo de predicción multi-token (MTP) nativo, ambos retenidos en esta cuantización. La cuantización aplicada es afín de 6 bits según el esquema oMLX level 6, con el tokenizador de compatibilidad de Qwen.

Sobre el modelo base se aplicaron dos ediciones de abliteration mediante la técnica ARA. El manifiesto de edición lista los tensores del modelo de lenguaje modificados antes de la cuantización; los módulos de visión y MTP no se editaron. La primera edición corresponde al ensayo 19 de una búsqueda inicial. La segunda se ajustó sobre 160 prompts benignos de OR-Bench no usados previamente y se seleccionó sobre 40 prompts separados empleando el Refusal-Classifier-V2 de Heretic (rechazo total y parcial) y la divergencia KL sobre prompts ordinarios respecto al padre. Existe además una reserva de 141 prompts. No se usaron entradas ni salidas de validación privadas en ninguna de las dos ediciones. El autor reporta que, sobre los 40 prompts públicos de selección, el clasificador marcó 1 respuesta como rechazo total o parcial en el padre y 0 tras la segunda edición, con una divergencia KL de siguiente token de 0,0619 respecto al padre; se trata de resultados del conjunto de selección, no de una evaluación independiente.

## Capacidades

- Generación de texto y conversación multi-turno en formato chat.
- Comprensión de imágenes y respuesta multimodal (pipeline image-text-to-text).
- Predicción multi-token nativa (MTP), que el Hub configura activada por defecto.
- Razonamiento en modo alto por defecto, según la definición del Hub.
- Comportamiento de rechazo reducido de forma deliberada mediante abliteration (rechazo total o parcial marcado como 0 en el conjunto de selección).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Idiomas soportados: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteration sobre la tasa de rechazo comparando directamente con el Qwen4-35B-A3B original, gracias a que el autor documenta el manifiesto de tensores editados y las métricas de selección.
- Evaluación de robustez de clasificadores de rechazo: sirve como caso de prueba para medir si herramientas como Refusal-Classifier-V2 detectan respuestas problemáticas en un modelo deliberadamente desalineado en este eje.
- Inferencia local en Apple Silicon: al estar en formato MLX de 6 bits, se puede ejecutar en equipos Mac con memoria unificada suficiente, sin necesidad de GPUs dedicadas, usando la librería MLX o LM Studio.
- Prototipado multimodal en escritorio: la retención del módulo de visión permite experimentar con tareas imagen-texto en local, útil para demos y pruebas de concepto antes de pasar a infraestructura de producción.
- Análisis de calidad tras cuantización: la comparación entre el BF16 original y esta versión de 6 bits permite medir la degradación introducida por la cuantización afín en tareas de generación y razonamiento.
- Estudio de la predicción multi-token: al conservar el módulo MTP, el modelo es adecuado para investigar el impacto de la decodificación multi-token en latencia y calidad frente a la decodificación token a token.
- Experimentación con prompts de temática sensible en entornos controlados: útil para investigadores que necesitan un modelo con menor tasa de rechazo para estudiar respuestas en dominios políticamente delicados, siempre con las cautelas éticas correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas del conjunto de selección: 1 rechazo total o parcial en el padre frente a 0 tras la segunda edición sobre 40 prompts públicos, y una divergencia KL de siguiente token de 0,0619 respecto al padre. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales.

## Requisitos de hardware

- El repositorio ocupa 58,8 GB en safetensors de 6 bits; la inferencia requiere memoria unificada o VRAM en torno a esa cifra más el overhead de contexto y del runtime MLX.
- El formato MLX está diseñado para Apple Silicon (series M1, M2, M3, M4), por lo que el hardware objetivo son equipos Mac con memoria unificada de 64 GB o superior para acomodar el modelo completo con margen.
- En GPUs NVIDIA no es el formato nativo; sería necesario reconvertir los pesos a otro formato (por ejemplo GGUF o safetensors estándar), operación no documentada en la información disponible.
- Opciones de despliegue: librería MLX, LM Studio (el autor enlaza la definición en lmstudio.ai) y, potencialmente, mlx-lm. vLLM, llama.cpp, Ollama y TGI no están confirmados para este formato en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Abliterated MLX 6-bit MTP (este) | 56,8B reales, 3B activos | no disponible | MLX safetensors 6 bits | Apache 2.0 | Abliterado, multimodal, MTP |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales, 3B activos | no disponible | BF16 safetensors | Apache 2.0 | Sin abliteration, referencia de calidad |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | GGUF/MLX según autor | Apache 2.0 | No verificadas en la información disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina de forma deliberada los comportamientos de rechazo; esto puede producir respuestas a prompts dañinos, ilegales o éticamente problemáticos que el modelo base rechazaría.
- Las métricas reportadas por el autor proceden del conjunto de selección (40 prompts), no de una evaluación independiente, por lo que pueden estar sesgadas hacia la selección.
- La divergencia KL de 0,0619 respecto al padre indica un cambio medible en la distribución de salida; puede haber degradación de calidad en tareas generales no evaluada públicamente.
- No hay datos publicados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni de evaluación multimodal, lo que impide estimar su rendimiento real.
- La cuantización a 6 bits introduce pérdida adicional de precisión frente al BF16 original, no cuantificada en la información disponible.
- El formato MLX limita el despliegue a ecosistema Apple; no hay confirmación de compatibilidad con vLLM, llama.cpp u otros runtimes.
- La longitud de contexto y los idiomas soportados no están documentados en la información disponible.
- Aunque la licencia Apache 2.0 permite uso comercial, el uso de un modelo abliterado en producción conlleva riesgos reputacionales y de cumplimiento que deben evaluarse jurídicamente.
- El modelo tiene 0 likes y 304 descargas en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/t41372/Qwen4-35B-A3B-Abliterated-MLX-6bit-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Definición en LM Studio: https://lmstudio.ai/t41372/qwen4-35b-a3b-abliterated
- Commit del checkpoint base: c93e56b88723044caa5fb44d752795e41f7a0cc8 (referenciado en la model card)
- Paper, blog o repositorio de ARA: no disponible en la información proporcionada
- Repositorio de Heretic (Refusal-Classifier-V2): no disponible en la información proporcionada
