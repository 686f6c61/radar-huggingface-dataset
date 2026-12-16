# sanoopy/DeepSeek-V4.1-Flash-1214-abliterated-MLX-4bit

## Resumen

DeepSeek-V4.1-Flash-1214-abliterated-MLX-4bit es un pack de pesos en formato MLX derivado del checkpoint original DeepSeek-V4.1-Flash-1214 de deepseek-ai, convertido a MLX por ddalcu (variante Lossless) y editado por sanoopy mediante la técnica de edición de proyecciones (abliteration) publicada por OpenUncensored. El objetivo de la edición es reducir los rechazos del modelo ante peticiones legítimas, aplicando una modificación de pesos sobre un subconjunto de tensores de atención y de expertos compartidos, sin alterar el resto de la red.

El modelo es un MoE de gran escala con 92.195.449.554 parámetros totales según los metadatos del Hub, empaquetado en precisión mixta: los expertos enrutados usan MXFP4, buena parte de la red restante usa FP8 y algunos tensores se almacenan en BF16. El repo ocupa 512,2 GB, lo que refleja que el pack contiene múltiples precisiones y ficheros auxiliares (tablas Engram, tensores DSpark). La edición se validó numéricamente contra una referencia publicada y mediante una prueba de generación local en un Mac Studio M5 Ultra de 512 GB de memoria con mlx-serve 26.11.2.

Su relevancia es acotada pero específica: es una de las pocas variantes abliterated de DeepSeek-V4.1-Flash disponibles en formato MLX nativo para Apple Silicon, con verificación byte a byte de que la edición no alteró nada fuera de los rangos editados. La licencia es MIT. No se han publicado tasas de rechazo ni resultados de benchmarks para este pack concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con expertos compartidos y enrutados; incluye componentes Engram y DSpark (según la model card) |
| Parametros totales | 92.195.449.554 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión mixta: MXFP4 en expertos enrutados, FP8 en gran parte de la red, BF16 en algunos tensores |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX, librería mlx-serve) |
| Tamaño del repositorio | 512,2 GB |
| Librería | mlx-serve |
| Modelo base | ddalcu/DeepSeek-V4.1-Flash-1214-MLX-Serve-Lossless |
| Checkpoint original | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Fuente de la edición | OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored (edit.safetensors) |

## Arquitectura y entrenamiento

Se trata de una arquitectura Mixture-of-Experts (MoE) de DeepSeek en su variante V4.1-Flash-1214, con 92.195.449.554 parámetros totales. La model card menciona explícitamente expertos compartidos (`shared_experts`) y expertos enrutados (`routed experts`), estos últimos almacenados en MXFP4. También aparecen dos componentes propietarios: tablas Engram (ficheros de tabla abiertos en modo solo lectura por el runtime) y tensores DSpark, que el log de generación relaciona con intentos de borrador y tokens aceptados, lo que sugiere un mecanismo de decodificación especulativa o de drafting integrado en el runtime.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La edición abliterated se aplicó con los coeficientes almacenados en `edit.safetensors` de la revisión fijada de OpenUncensored, con multiplicador adicional 1.0. Afectó a 62 tensores de peso y sus 62 tensores de escala, re-codificados al layout MLX FP8 del pack base. La verificación reporta un error L2 relativo de 0,533875 % antes de la edición y 0,480294 % después, con error absoluto máximo de 0,001953125 y umbral de aceptación del 1 %. Las comprobaciones de preservación confirman que todos los bytes fuera de los rangos editados coinciden en 104 ficheros fuente, incluidas ambas tablas Engram y 112 tensores DSpark.

## Capacidades

- Generación de texto en modo conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generación de código: capacidades heredadas del checkpoint DeepSeek-V4.1-Flash-1214, aunque no documentadas en la model card de este pack.
- Edición abliterated: el modelo está modificado para reducir rechazos, lo que cambia su comportamiento de alineación respecto al checkpoint original.
- Decodificación especulativa: el runtime registra intentos de borrador DSpark (14 intentos, 16 tokens aceptados en la prueba de humo).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el pack permite estudiar empíricamente el efecto de la edición de proyecciones sobre la tasa de rechazo y la calidad de las respuestas, comparando contra el checkpoint base ddalcu sin editar. Es adecuado porque la edición está documentada tensor a tensor y verificada byte a byte.
- Evaluación de cuantización MXFP4 en Apple Silicon: sirve para medir la degradación de perplejidad y calidad de generación al pasar de FP8/BF16 a MXFP4 en expertos enrutados, usando el pack Lossless como referencia. El tamaño del repo (512,2 GB) y la precisión mixta lo hacen representativo de despliegues reales en hardware unificado.
- Generación de texto sin filtros en entornos controlados: para tareas de redacción creativa o análisis de contenido sensible donde los rechazos del modelo base son un obstáculo, siempre que el operador asuma la responsabilidad del contenido generado.
- Pruebas de decodificación especulativa con DSpark: el log del runtime expone intentos de borrador y tokens aceptados, lo que permite instrumentar y comparar el rendimiento de la decodificación especulativa frente a generación estándar en MLX.
- Prototipado local en Mac Studio: con 512 GB de memoria unificada, el pack carga y ejecuta generación de texto con mlx-serve 26.11.2, útil para desarrolladores que quieren probar un MoE de 92.000 millones de parámetros sin GPU dedicada.
- Validación de pipelines de conversión MLX: el pack documenta el layout de precisión mixta (MXFP4, FP8, BF16) y las comprobaciones de preservación, por lo que es un caso de referencia para auditar conversiones propias de checkpoints DeepSeek a MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se midieron tasas de rechazo ni puntuaciones de benchmarks para este pack MLX. La única medición de rendimiento es la prueba de humo: una petición corta devolvió 37 tokens y terminó con normalidad, con 14 intentos de borrador y 16 tokens aceptados con DSpark activado. No se midió el throughput de lectura física del SSD.

## Requisitos de hardware

- VRAM/memoria unificada: el repo pesa 512,2 GB, por lo que la inferencia completa requiere del orden de 512 GB de memoria unificada o VRAM disponible, según la precisión cargada.
- GPU recomendadas: la model card solo documenta ejecución en un Mac Studio M5 Ultra con 512 GB de memoria. No se documentan GPUs NVIDIA (A100, H100, RTX 4090) para este pack, ya que el formato es MLX.
- Cabe en consumer GPU: no, con 92.195.449.554 parámetros totales y 512,2 GB de pesos no cabe en ninguna GPU de consumo actual.
- Opciones de despliegue: mlx-serve (versión verificada 26.11.2). No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles. Solo se conoce la prueba de humo (37 tokens generados, 14 intentos de borrador, 16 tokens aceptados).

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| sanoopy/DeepSeek-V4.1-Flash-1214-abliterated-MLX-4bit | 92.195.449.554 | no disponible | MIT | MLX safetensors (MXFP4/FP8/BF16) | Edición abliterated sobre pack MLX Lossless |
| ddalcu/DeepSeek-V4.1-Flash-1214-MLX-Serve-Lossless | no disponible | no disponible | no disponible | MLX safetensors | Pack base sin editar; referencia para comparar |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | no disponible | safetensors | Fuente de la edición; no es pack MLX |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | safetensors | Checkpoint original de DeepSeek |

No se dispone de datos de benchmarks ni de parámetros activos para establecer una comparativa de rendimiento entre estas variantes.

## Limitaciones y advertencias

- La edición abliterated modifica el comportamiento de alineación del modelo; puede aumentar la probabilidad de respuestas dañinas, sesgadas o inapropiadas en producción. No se midió la tasa de rechazo ni la degradación de calidad resultante.
- Riesgo de alucinación: no evaluado para este pack. Al ser una edición de pesos sobre un MoE de gran escala, no hay evidencia publicada sobre el impacto en la fidelidad factual.
- Longitud de contexto e idiomas soportados: no disponibles en la información proporcionada, por lo que no se puede garantizar el comportamiento en contextos largos ni en castellano.
- Restricciones de licencia: la licencia declarada es MIT, lo que permite uso comercial, pero el modelo base y la fuente de la edición tienen licencias no especificadas en esta ficha; conviene verificar las condiciones de deepseek-ai/DeepSeek-V4.1-Flash-1214 y de OpenUncensored antes de un despliegue comercial.
- Requisitos de hardware extremos: 512,2 GB de pesos y 92.195.449.554 parámetros totales hacen inviable el despliegue en GPU de consumo o en servidores con menos de 512 GB de memoria unificada.
- La verificación numérica cubre un único tensor de referencia, la preservación byte a byte fuera de los rangos editados y una prueba de humo de generación; no constituye una evaluación exhaustiva de calidad.
- El pack está orientado a MLX y mlx-serve; no hay soporte documentado para ecosistemas CUDA, vLLM o llama.cpp.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso en producción que respalde su fiabilidad.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/sanoopy/DeepSeek-V4.1-Flash-1214-abliterated-MLX-4bit
- Modelo base MLX: https://huggingface.co/ddalcu/DeepSeek-V4.1-Flash-1214-MLX-Serve-Lossless
- Revisión fijada del modelo base: https://huggingface.co/ddalcu/DeepSeek-V4.1-Flash-1214-MLX-Serve-Lossless/tree/460273ee9ae2d5744f580006950c7d5e2581a707
- Checkpoint original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Fuente de la edición: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Revisión fijada de la edición: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored/tree/fd9ada7b1790658c30f1b930e5bcff3ca2d0a409
