# Zapdev-Labs/Auren-BF16

## Resumen

Auren-BF16 es un modelo de revisión de seguridad y código desarrollado por Zapdev Labs, obtenido mediante ajuste fino del modelo base Inkling 2 Mini Base de Thinking Machines Lab. Se trata de un transformer de arquitectura Mixture-of-Experts (MoE) con 26.388.641.280 parámetros totales, 128 expertos enrutados (8 activos por token) y una ventana de contexto de 524.288 tokens. El checkpoint publicado es el modelo completo fusionado en precisión BF16, con 25 shards de safetensors.

El modelo está diseñado específicamente para revisiones autorizadas de código y seguridad, no como asistente de propósito general. Su relevancia radica en combinar una arquitectura MoE eficiente con un contexto extremadamente largo (512K tokens), lo que permite analizar repositorios y bases de código extensas en una sola pasada. La arquitectura `Inkling2LoopForConditionalGeneration` introduce una innovación destacable: capas 6 a 17 se ejecutan en bucle tres veces por token, aumentando la profundidad efectiva sin incrementar el número de parámetros.

La licencia Apache 2.0 y la disponibilidad de una versión GGUF para llama.cpp facilitan su despliegue en entornos locales y su integración en pipelines de revisión de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Inkling2LoopForConditionalGeneration` (`inkling2_loop`), Mixture-of-Experts |
| Parametros totales | 26.388.641.280 |
| Parametros activos | 8 expertos activos de 128 enrutados por token (sin experto compartido) |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | BF16 (checkpoint publicado); GGUF disponible en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (25 shards + índice), GGUF en repositorio alternativo |

## Arquitectura y entrenamiento

Auren se basa en la arquitectura `inkling2_loop` de Inkling 2 Mini Base: 24 capas, con las capas 6 a 17 ejecutadas en bucle tres veces por token, tamaño oculto de 2304, 24 cabezas de consulta y 8 cabezas KV, con ventana deslizante de 1024 en 20 de las 24 capas. El vocabulario es de 201.024 tokens (tiktoken) y el token EOS es `<|content_model_end_sampling|>` (id 200006). El componente MoE utiliza 128 expertos enrutados con 8 activos por token y sin experto compartido.

El entrenamiento se realizó en tres fases sobre Inkling 2 Mini Base: ajuste fino supervisado (Stage 1 y 1b), entrenamiento de preferencias con SimPO (Stage 2) y una ronda final de self-play sobre respuestas generadas por el propio modelo (Stage 3). El adaptador de Stage 3 se fusionó en el checkpoint BF16 y se actualizó el token de fin de secuencia para que los turnos terminen limpiamente. Los datasets de post-entrenamiento no son públicos. La perplejidad interna reportada en 7.128 tokens de validación fue de 5.970 en el checkpoint final (Stage 3), frente a 5.729 en Stage 1, 5.503 en Stage 1b y 6.044 en Stage 2.

## Capacidades

- Generación de texto y razonamiento orientado a revisión de código y seguridad.
- Revisión de código y análisis de seguridad en repositorios extensos gracias a la ventana de 524.288 tokens.
- Plantilla de chat con parámetro `reasoning_effort` configurable (`none`, `minimal`, `low`, `medium`, `high`, `xhigh`, `max` o flotante en [0, 0.99]; por defecto 0.9), lo que permite ajustar el esfuerzo de razonamiento por consulta.
- Capacidad multimodal de entrada imagen-texto según la etiqueta `image-text-to-text` del Hub y el pipeline declarado.
- Conversación multi-turno con token EOS actualizado para terminación limpia de turnos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento extendido mediante `reasoning_effort`: no se especifica si usa etiquetas think.

## Casos de uso

- Revisión de seguridad de repositorios completos: con 524.288 tokens de contexto, el modelo puede ingerir bases de código extensas en una sola pasada y señalar posibles vulnerabilidades, patrones inseguros y malas prácticas, siempre que el usuario tenga autorización para revisar el código.
- Auditoría de pull requests en pipelines de CI/CD: integrado como paso de revisión automática que analiza diffs y contexto circundante antes de fusionar cambios, generando informes de riesgo que un revisor humano valida.
- Análisis de dependencias y código de terceros: el contexto largo permite incluir el código de una dependencia junto con el código que la invoca para detectar usos inseguros de API o flujos de datos no confiables.
- Generación de parches de seguridad con revisión humana: el modelo sugiere correcciones que deben verificarse contra el código fuente antes de aplicarse, según advierte la propia model card.
- Revisión de configuraciones de infraestructura como código (Terraform, Kubernetes, Dockerfiles): el modelo puede señalar permisos excesivos, secretos expuestos y configuraciones de red inseguras en archivos extensos.
- Formación y apoyo a equipos de seguridad: uso como asistente para explicar hallazgos, priorizar vulnerabilidades y redactar informes técnicos con el nivel de detalle controlado mediante `reasoning_effort`.
- Análisis de código legado en migraciones: al cubrir repositorios grandes en una sola ventana, facilita la identificación de patrones obsoletos o riesgosos durante procesos de modernización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta perplejidad interna en 7.128 tokens de validación (Stage 3: 5.970), cifras que el propio autor califica como números privados de entrenamiento y no como benchmarks independientes. En una comprobación separada de 10 prompts en Stage 3, 4 respuestas terminaron normalmente y 6 alcanzaron el límite de generación.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 52,8 GB solo para pesos (26.388.641.280 parámetros × 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 64-80 GB para contexto largo.
- GPU recomendadas para BF16 completo: A100 80 GB, H100 80 GB o configuraciones multi-GPU (por ejemplo, 2× RTX A6000 48 GB o 2× RTX 4090 24 GB con tensor parallelism).
- En GPU de consumo: no cabe en BF16 en una RTX 4090 (24 GB); es necesario usar la versión GGUF cuantizada del repositorio `Zapdev-Labs/Auren-GGUF`, con cuantizaciones de menor precisión que reduzcan el tamaño por debajo de 24 GB.
- Opciones de despliegue: transformers (librería declarada en el Hub), llama.cpp mediante el repositorio GGUF, y servidores compatibles con endpoints (`endpoints_compatible` en los tags).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Auren-BF16 | 26,4B (MoE, 8/128 activos) | 524.288 tokens | Apache 2.0 | Hugging Face (BF16 y GGUF) |
| Inkling 2 Mini Base | no disponible | no disponible | Apache 2.0 | Hugging Face (`thinkingmachines/Inkling-2-Mini-Base`) |
| Alternativas de revisión de seguridad de tamaño similar | no disponible | no disponible | no disponible | no disponible |

El único comparable directo identificable en la información proporcionada es su modelo base, Inkling 2 Mini Base, del que Auren hereda arquitectura y licencia. No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a otros modelos de revisión de seguridad.

## Limitaciones y advertencias

- El modelo no está diseñado ni soportado como asistente de propósito general; su uso previsto es la revisión autorizada de código y seguridad.
- Riesgo de alucinación en hallazgos de seguridad: la model card advierte explícitamente de verificar cada hallazgo contra el código fuente y revisar los parches sugeridos antes de aplicarlos.
- En la comprobación interna de 10 prompts, 6 de 10 respuestas alcanzaron el límite de generación en lugar de terminar normalmente, lo que indica posibles problemas de terminación en algunos casos.
- Los datasets de post-entrenamiento no son públicos, lo que limita la reproducibilidad y el análisis de sesgos.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar un rendimiento multilingüe.
- Restricciones de licencia: Apache 2.0, pero sujeta a la Model Acceptable Use Policy de Thinking Machines Lab, que también cubre modelos modificados. Uso permitido solo sobre código y sistemas para los que se tenga autorización.
- La ventana de 524.288 tokens no implica que el modelo aproveche toda la longitud con igual calidad; no hay datos publicados sobre degradación con contexto largo.
- No se han publicado benchmarks independientes; las únicas métricas son de perplejidad interna del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zapdev-Labs/Auren-BF16
- Versión GGUF: https://huggingface.co/Zapdev-Labs/Auren-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
