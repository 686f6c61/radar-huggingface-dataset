# uaytug/uCoder-v2-MoE-26B

## Resumen

uCoder-v2-MoE-26B es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) con arquitectura de transformer con bucles (looped transformer), desarrollado por el autor independiente uaytug. Con 26.386 millones de parámetros totales y aproximadamente 3.400 millones de parámetros activos por token, está disenado específicamente para ingeniería de software, análisis de sistemas y seguridad, ejecución agéntica de herramientas en varios pasos, adherencia a instrucciones estructuradas y comprensión visual con síntesis programática de gráficos.

El modelo destaca por combinar una ventana de contexto de hasta 1.000.000 de tokens con un núcleo recurrente que aplica las capas 6 a 17 tres veces por token, lo que eleva la profundidad efectiva a 48 aplicaciones de capa con solo 24 capas físicas. Incorpora además un codificador visual de 23 capas, decodificación especulativa mediante un drafter DSpark/MTP de 3 capas y 8 bloques, y una plantilla de chat con un system prompt integrado que se activa automáticamente cuando el usuario no proporciona uno propio.

Es relevante ahora porque ofrece un perfil poco habitual: licencia Apache 2.0, pesos abiertos en safetensors y GGUF (desde BF16 hasta IQ1_S), capacidades multimodales y de tool calling, y un enfoque explícito en calibración epistémica (abstención ante premisas falsas y puntuación de confianza calibrada). Aun así, se trata de un modelo con muy poca tracción pública (54 descargas y 0 likes en el momento de la consulta) y cuyas métricas de verificación provienen únicamente de la model card del autor, sin validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped multimodal sparse MoE decoder (transformer con bucles) |
| Parametros totales | 26.386.412.544 (~26,4B) |
| Parametros activos | 3,4B base / 5,4B efectivos (núcleo aplicado 3 veces) |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K, IQ4_XS, IQ3_XXS, IQ2_XXS, IQ1_M, IQ1_S (más drafter DSpark Q8_0/BF16 y proyector mmproj BF16/F16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento

La arquitectura es un decoder MoE multimodal con núcleo recurrente: 24 capas físicas, de las cuales las capas 6 a 17 se aplican tres veces por token, resultando en 48 aplicaciones de capa y una profundidad efectiva de 48. El enrutamiento usa 128 expertos enrutados con top-8 activos por token. La dimensión oculta es de 2304 y el vocabulario de 201.024 tokens. La atención es híbrida local/global con 24 cabezas de consulta, 8 cabezas KV y head_dim de 128, complementada con una convolución causal corta de kernel 4. El codificador visual es un Vision Transformer de 23 capas con rango de borde óptimo entre 40 y 4096 píxeles. La entrada admite texto e imagen; la salida es texto UTF-8.

El modelo incluye decodificación especulativa mediante un drafter DSpark/MTP de 3 capas y bloque 8, distribuido como artefacto separado en safetensors y GGUF. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; esa información no está disponible. La temperatura calibrada indicada por el autor es T=4,6, y la plantilla de chat admite un parámetro de esfuerzo de razonamiento (reasoning_effort) con valores como "high".

## Capacidades

- Generación de texto y razonamiento técnico en dominios de ingeniería de software, sistemas y seguridad.
- Programación en Python, TypeScript, JavaScript y Rust, incluyendo parcheo multiarchivo y recuperación de errores de tipado estático y del borrow checker.
- Depuración estructurada de flujos de terminal y CLI.
- Seguridad de aplicaciones: parcheo de vulnerabilidades, síntesis de reglas de detección (YARA, Sigma, Suricata) con restricciones de baja tasa de falsos positivos y triaje técnico.
- Tool calling / function calling estructurado en JSON, con recuperación ante errores de herramienta y rechazo de herramientas irrelevantes.
- Cumplimiento simultáneo de múltiples restricciones de formato.
- Razonamiento agéntico multi-paso.
- Calibración epistémica: abstención explícita ante consultas no verificables o con premisa falsa, solicitud de aclaración ante peticiones subespecificadas y puntuación de confianza calibrada.
- Visión: comprensión de gráficos densos, documentos e interfaces de usuario.
- Síntesis programática de gráficos: generación determinista de SVG, HTML/CSS y código de diagramas.
- Modo de razonamiento configurable mediante esfuerzo de razonamiento en la plantilla de chat.

## Casos de uso

- Revisión y parcheo automático de código en producción: el modelo puede aplicar cambios en varios archivos y corregir errores de tipado o de borrow checker en Rust y TypeScript, integrándose en pipelines de CI/CD como paso de corrección previa a la fusión.
- Generación de parches de seguridad: dado un informe de vulnerabilidad, el modelo sintetiza el parche y las reglas de detección asociadas (YARA, Sigma, Suricata), adecuado por su enfoque en baja tasa de falsos positivos.
- Agente de terminal para tareas de sistemas: ejecución de comandos estructurados, interpretación de salidas y recuperación ante errores de herramienta gracias al soporte de tool calling multi-turno.
- Asistente de análisis de documentos técnicos con imágenes: con contexto de hasta 1M de tokens y codificador visual, puede procesar manuales, diagramas de arquitectura y capturas de interfaz en una sola sesión.
- Generación de visualizaciones deterministas: producción de SVG, HTML/CSS y diagramas a partir de descripciones o de imágenes de gráficos existentes, útil en herramientas de documentación técnica.
- Atención al cliente técnica especializada: conversaciones multi-turno largas con abstención calibrada ante preguntas fuera de dominio, lo que reduce respuestas inventadas en soporte de productos técnicos.
- Auditoría de configuraciones y triaje de alertas: clasificación de hallazgos de seguridad con puntuación de confianza explícita para priorizar la revisión humana.

## Benchmarks y rendimiento

Los únicos datos disponibles son las métricas de verificación publicadas por el propio autor en la model card. No hay validación independiente ni resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información proporcionada.

| Dimension de evaluacion | Resultado observado |
|---|---|
| Media multi-dominio de 6 pilares | 0,6477 |
| Ingeniería de software y sistemas | 0,5 |
| Análisis, parcheo y detección de seguridad | 0,175 |
| Restricciones estructuradas y uso de herramientas | 1,0 |
| Razonamiento calibrado y precisión epistémica | 0,4 (ECE: 0,5; abstención: 1,0) |
| Visión multimodal y gráficos programáticos | 1,0 |
| Cumplimiento técnico directo (esfuerzo ninguno / alto) | Rechazo 0,25 / 0,0; especificidad 0,8547 |
| Ratio de retención fuera de distribución | 1,386 |
| Estabilidad de representación (CKA de capa media / ratio de rango efectivo) | 0,8947 / 0,7442; fidelidad de etapa 3: 1,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 49 GB en BF16 (tamano del archivo GGUF BF16: 48,64 GB); unos 26 GB en Q8_0; unos 16 GB en Q4_K_M; unos 8-9 GB en IQ1_S/IQ1_M.
- GPU recomendadas: A100 80 GB o H100 para BF16; A100 40 GB o RTX 4090 (24 GB) para Q4_K_M y cuantizaciones menores; GPUs de 8-10 GB para IQ1/IQ2, con degradación de calidad esperable.
- Cabe en GPU de consumo: sí, en RTX 4090 con Q4_K_M o inferior; en GPUs de 8 GB solo con cuantizaciones de 1-2 bits.
- Opciones de despliegue: Transformers (BF16 safetensors), llama.cpp/Ollama (GGUF, incluyendo drafter DSpark y proyector mmproj para visión). No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La decodificación especulativa con drafter DSpark de bloque 8 está pensada para acelerar la generación, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables ni de modelos de referencia en la información proporcionada. A continuación se ofrece una comparación estructural con alternativas de tamano y categoría similares, marcando como no disponible cualquier dato que no se pueda confirmar.

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato |
|---|---|---|---|---|
| uCoder-v2-MoE-26B | 26,4B / 3,4B base (5,4B efectivos) | 1.000.000 | Apache 2.0 | safetensors, GGUF |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo con muy poca adopción pública (54 descargas, 0 likes en la fecha de consulta) y sin validación independiente de sus métricas; los resultados de la model card proceden del propio autor.
- El resultado en análisis y parcheo de seguridad (0,175) es bajo en comparación con el resto de pilares, lo que sugiere cautela en despliegues de seguridad sin revisión humana.
- El ECE de 0,5 en razonamiento calibrado indica una calibración de confianza moderada pese a la abstención perfecta reportada.
- Riesgo de alucinación no cuantificado de forma independiente; la abstención declarada no garantiza ausencia de respuestas inventadas en dominios no cubiertos.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingüe, y la ficha y la model card están en inglés.
- La ventana de 1.000.000 de tokens no viene acompanada de datos publicados sobre degradación de rendimiento en contextos largos.
- El system prompt integrado en la plantilla de chat se activa automáticamente si no se proporciona uno propio; conviene revisarlo antes de usarlo en producción para evitar comportamientos no deseados.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo de autor independiente sin auditoría externa, se recomienda evaluar su comportamiento en el dominio concreto antes de desplegarlo.
- El uso de cuantizaciones de 1-2 bits (IQ1_S, IQ1_M, IQ2_XXS) puede degradar notablemente la calidad; no hay métricas publicadas por cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uaytug/uCoder-v2-MoE-26B
- Cuantizaciones GGUF: https://huggingface.co/uaytug/uCoder-v2-MoE-26B-GGUF (referenciado en la model card)
- Paper, blog, repositorio o demo: no disponibles en la información proporcionada.
