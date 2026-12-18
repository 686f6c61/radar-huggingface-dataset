# willc0de4food/Swift-Qwen4-35B-A3B-Uncensored-Heretic-Radiance-IQ5R-V4-DFlash2

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-Heretic-Radiance-IQ5R-V4-DFlash2 es un contenedor de cuantización en formato Radiance (`.rad`) del modelo OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, publicado por el usuario willc0de4food. El modelo base es una variante "abliterated" (sin capa de rechazo) de Swift-Qwen4-35B-A3B, un modelo Mixture-of-Experts (MoE) de Qwen4 con 35.000 millones de parámetros totales y 3.000 millones activos, con capacidad de entrada de imagen y texto (`image-text-to-text`).

El contenedor está diseñado para ejecutarse en una sola GPU AMD Radeon AI PRO R9700 de 32 GB con `tp: 1` en el runtime Radiance 2.9.0, e incorpora el drafter DFlash2 de RadixArk para decodificación especulativa. El autor ha sustituido 44 pesos de proyección de salida respecto al contenedor de dbstraffin, correspondientes a las diferencias entre el modelo de OS-Software y el Swift original de ukisai, manteniendo el resto de pesos idénticos byte a byte.

Su relevancia radica en tres factores: es un ejemplo de cuantización de precisión mixta (expertos en 5 bits trellis, resto en int8/bf16) orientada a hardware RDNA4, demuestra la viabilidad de servir un MoE de 35B en 32 GB de VRAM con caché KV de 602.220 tokens en int8, y aplica el procedimiento de "abliteration" que elimina los rechazos del modelo en temas sensibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) híbrida con capas SSM y atención, basada en Qwen4 |
| Parámetros totales | ~35.000 millones (35B) |
| Parámetros activos | ~3.000 millones (3B, A3B) |
| Longitud de contexto | 524.288 tokens por secuencia (caché KV compartida de 602.220 tokens para 2 secuencias) |
| Tipos de cuantización | IQ5R-V4 (expertos en 5 bits trellis; resto en int8/bf16 según receta Radiance) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Radiance (`.rad`), 43,6 GiB |
| Pipeline | image-text-to-text |
| Modelo base | OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic |
| Repo total | 46,8 GB |
| Caché KV | int8, 6,41 GiB para 602.220 tokens |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer Mixture-of-Experts de Qwen4 con 35B de parámetros totales y 3B activos por token. La arquitectura combina capas de atención con capas de espacio de estado (SSM), como evidencian los pesos `ssm_out` presentes en 16 de las 44 proyecciones modificadas. Los expertos enrutados se almacenan en cuantización de 5 bits trellis (20.560 pesos en el contenedor), mientras que las capas de atención y las proyecciones densas mantienen mayor precisión.

El proceso de construcción de este contenedor parte del archivo de dbstraffin (`iq5r-v4/swift-qwen4-iq5r-v4-df2.rad`, revisión `2fe0c8b5`) y aplica `rad-convert --reuse --changed` (Radiance 2.9.0, 29 segundos en CPU) para reemplazar 44 de los 21.685 pesos: 6 en `attn_output`, 16 en `ssm_out` y 22 en `ffn_down_shexp`. El resto (21.641 pesos) es idéntico byte a byte. No se realizó calibración adicional, ya que los 44 pesos modificados se redondean a int8 con redondeo al más cercano en la receta de dbstraffin.

La variante "Uncensored-Heretic" implica que el modelo ha sido sometido a un procedimiento de abliteration (eliminación de la dirección de rechazo en el espacio de activaciones), lo que reduce los mecanismos de negativa del modelo. El autor indica que una comprobación de cinco preguntas sobre temas que Qwen4 estándar rechaza fue respondida en su totalidad.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos, con modo de razonamiento ("thinking") separado de la respuesta final en los endpoints OpenAI y Anthropic.
- Generación y reparación de código: el benchmark del autor evalúa tareas de reparación en Elixir/Phoenix con bucle compilador-corrección.
- Capacidad de entrada de imagen y texto (`image-text-to-text`), aunque el autor señala que la entrada de imagen no fue probada en este archivo concreto.
- Soporte de tool calling y function calling.
- Modo de razonamiento configurable (low, high, xhigh) con presupuesto de tokens de pensamiento.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Decodificación especulativa mediante el drafter DFlash2 con ventana adaptativa.

## Casos de uso

- Servicio de inferencia local en GPU de consumo profesional: el modelo cabe en una Radeon AI PRO R9700 de 32 GB con `tp: 1`, lo que permite desplegar un MoE de 35B en un único acelerador sin paralelismo tensorial.
- Asistente de código con bucle de reparación: el benchmark del autor (150 tareas de reparación en Elixir/Phoenix) muestra que el modelo alcanza 131-134 tareas resueltas tras tres turnos de reparación con salida del compilador, adecuado para pipelines de CI/CD con corrección automática.
- Atención al cliente con contexto muy largo: la ventana de 524.288 tokens por secuencia y una caché KV compartida de 602.220 tokens permiten conversaciones multi-turno extensas o procesamiento de documentos largos sin truncamiento.
- Procesamiento de documentos con imagen y texto: el pipeline `image-text-to-text` permite extraer información de capturas, diagramas o documentos escaneados combinados con texto.
- Agentes autónomos con tool calling: la separación entre pensamiento y respuesta en los endpoints OpenAI y Anthropic facilita la integración en frameworks de agentes que requieren trazabilidad de razonamiento.
- Investigación sobre alineación y seguridad: la variante abliterated permite estudiar el comportamiento de modelos sin capa de rechazo en entornos controlados.
- Evaluación de cuantización en hardware RDNA4: el contenedor sirve como referencia reproducible para medir el impacto de la cuantización de expertos a 5 bits frente a 4 bits en la misma GPU.

## Benchmarks y rendimiento

El autor no ejecutó benchmarks sobre este archivo concreto; solo realizó comprobaciones de carga, velocidad y muestreo puntual. Los datos de rendimiento disponibles corresponden a los modelos padre o adyacentes.

### Bucle de compilación y corrección (150 tareas Elixir/Phoenix)

| Archivo de modelo | Radiance | Esfuerzo | Límite de salida | Tareas simultáneas | Fecha | Una pasada | Tras 3 turnos de reparación |
|---|---|---|---|---|---|---|---|
| Stock IQ4R-V4 + DFlash2 (davetha) | 2.5.0 | low | 24.000 | 4 | 2026-12-07 | 74 | 131 |
| El mismo | 2.9.0 | low | 24.000 | 16 | 2026-12-13 | 57 | 125 |
| El mismo | 2.9.0 | low | 64.000 | 12 | 2026-12-13/14 | 65 | 129 |
| Swift IQ4R-V4 + DFlash2 (dbstraffin) | 2.9.0 | low | 24.000 | 16 | 2026-12-13 | 59 | 127 |
| El mismo | 2.9.0 | xhigh | 24.000 | 16 | 2026-12-13 | 75 | 126 |
| El mismo | 2.9.0 | xhigh | 64.000 | 12 | 2026-12-13 | 80 | 134 |

El autor advierte que dos ejecuciones de la misma configuración difieren en unas 9 tareas tras 3 turnos de reparación, por lo que la tabla no permite distinguir entre filas.

### Rendimiento en decodificación (Radeon AI PRO R9700 32 GB, 210 W, Radiance 2.9.0)

| Configuración | Velocidad en código | Velocidad en prosa |
|---|---|---|
| Este archivo (IQ5R-V4 + DFlash2) | 214 tok/s | 163 tok/s |
| Archivo IQ5R-V4 de dbstraffin | 180-185 tok/s | 160-170 tok/s |

El autor recomienda leer ambos como equivalentes. La prueba se realizó con respuestas de 1.000 tokens, temperatura 1.0, esfuerzo de razonamiento bajo y ventana adaptativa de DFlash2.

### Comparación con llama.cpp (mismo modelo stock en GGUF UD-Q4_K_XL, Vulkan)

| Esfuerzo | Límite de pensamiento | Borrador | llama.cpp | Fecha | Una pasada | Tras 3 turnos |
|---|---|---|---|---|---|---|
| low | ninguno | ninguno | b12974 | 2026-12-04 | 65 | 125 |
| low | ninguno | MTP head, profundidad 1 | b13005 | 2026-12-05 | 66 | 129 |
| high | 16.000 | ninguno | b12974 | 2026-12-05 | 64 | 117 |

## Requisitos de hardware

- VRAM estimada para inferencia: 18,97 GiB para expertos, 3,37 GiB para el resto de pesos y 6,41 GiB para caché KV en int8 (602.220 tokens compartidos por 2 secuencias de hasta 524.288 tokens). Sin derrame a memoria compartida.
- GPU recomendada: AMD Radeon AI PRO R9700 de 32 GB (RDNA4), con `tp: 1` y límite de 210 W.
- Cabe en GPU de consumo: no se especifica compatibilidad con GPUs de consumo; el contenedor está orientado a ROCm/RDNA4. No hay datos de ejecución en RTX 4090 ni en GPU NVIDIA.
- Opciones de despliegue: Radiance 2.9.0 (runtime específico para contenedores `.rad`) con el drafter DFlash2 de RadixArk. El modelo stock equivalente está disponible en GGUF UD-Q4_K_XL para llama.cpp con Vulkan, pero este archivo `.rad` concreto no.
- Latencia y throughput: 214 tok/s en código y 163 tok/s en prosa en decodificación de un solo flujo con DFlash2 y ventana adaptativa.
- Sistema operativo probado: CachyOS con Linux 7.3.9.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este archivo (willc0de4food) | 35B totales / 3B activos | 524.288 tokens | IQ5R-V4 (5 bits expertos) | Apache 2.0 | Hugging Face, formato `.rad` |
| Swift-Qwen4-35B-A3B-Radiance (dbstraffin) | 35B / 3B | 524.288 tokens | IQ4R-V4 (4 bits expertos) | Apache 2.0 | Hugging Face, formato `.rad` |
| Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2 (davetha) | 35B / 3B | 524.288 tokens | IQ4R-V4 (4 bits expertos) | Apache 2.0 | Hugging Face, formato `.rad` |
| Swift-Qwen4-35B-A3B-Uncensored-Heretic (OS-Software) | 35B / 3B | No disponible | Pesos originales | Apache 2.0 | Hugging Face |

La diferencia principal entre este archivo y el de dbstraffin es la anchura de los expertos (5 bits frente a 4 bits) y los 44 pesos editados procedentes del modelo de OS-Software. El autor no midió el impacto de ninguna de las dos diferencias en los benchmarks.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration, lo que elimina o reduce los mecanismos de rechazo. Esto implica un riesgo elevado de generar contenido dañino, sesgado o inapropiado sin las salvaguardas habituales; no es adecuado para producción orientada al público sin filtros externos.
- Riesgo de alucinación no cuantificado; el autor no ejecutó benchmarks de veracidad sobre este archivo.
- La entrada de imagen no fue probada en este contenedor, pese a que el pipeline declarado es `image-text-to-text`.
- Los benchmarks presentados corresponden a modelos padre o adyacentes, no a este archivo; el impacto de la cuantización a 5 bits y de los 44 pesos editados no se ha medido.
- La variabilidad del benchmark de reparación (unas 9 tareas de diferencia entre ejecuciones idénticas) impide extraer conclusiones finas sobre mejoras entre configuraciones.
- El contenedor está orientado exclusivamente a Radiance sobre ROCm/RDNA4; no hay soporte documentado para vLLM, TGI, Ollama ni llama.cpp en este formato `.rad`.
- Idiomas soportados no disponibles en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento del modelo abliterated puede incumplir políticas de uso aceptable en despliegues públicos.
- El autor advierte que la receta de cuantización no incluye regla `cast dtype=bf16`, lo que puede afectar la reproducibilidad en otras versiones de Radiance.

## Enlaces

- Hugging Face: https://huggingface.co/willc0de4food/Swift-Qwen4-35B-A3B-Uncensored-Heretic-Radiance-IQ5R-V4-DFlash2
- Modelo base: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Contenedor de dbstraffin: https://huggingface.co/dbstraffin/Swift-Qwen4-35B-A3B-Radiance
- Contenedor de davetha: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
