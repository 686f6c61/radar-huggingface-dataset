# Xylolabs/Qwen3.8-27B-Uncensored-MLX-8bit

## Resumen

Qwen3.8-27B-Uncensored-MLX-8bit es una versión modificada y cuantizada del modelo Qwen/Qwen3.8-27B, publicada por el usuario Xylolabs. El autor ha eliminado la denominada "dirección de rechazo" (refusal direction) de los pesos mediante una técnica de abliteration, ha convertido el modelo al formato MLX para su uso con la librería `mlx-lm` en hardware Apple Silicon y lo ha cuantizado a 8 bits. El resultado es un modelo de generación de texto de 26.895.993.856 parámetros (aproximadamente 27B) que ocupa 28,58 GB en disco y está pensado para ejecutarse en equipos Mac con memoria unificada.

La relevancia de esta ficha radica en que combina tres transformaciones sobre un modelo base: eliminación de los mecanismos de rechazo, conversión de formato y cuantización de precisión. Es un modelo solo de texto: el autor indica explícitamente que la torre de visión y la capa MTP (multi-token prediction) del modelo base han sido omitidas. La licencia declarada es Apache 2.0, heredada del modelo base.

El modelo está orientado a inferencia local en Mac mediante `mlx-lm` (versión 0.32.2 según la model card) y dispone de un modo de razonamiento activado por defecto, que puede desactivarse mediante configuración de la plantilla de chat. Su contexto máximo declarado alcanza los 256K tokens en configuraciones de memoria suficiente, aunque se reduce a 80K o 121K según el hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, tag `qwen3_5`); sin torre de visión ni capa MTP |
| Parametros totales | 26.895.993.856 (aproximadamente 27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 256K tokens (80K con 48 GB, 121K con 4-bit y 36 GB) |
| Tipos de cuantizacion | 8-bit (esta versión); existe variante 4-bit del mismo autor (16,81 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo deriva del Qwen/Qwen3.8-27B, un transformer de aproximadamente 27B parámetros. El autor no documenta el proceso de entrenamiento original ni el dataset utilizado; la model card solo describe las modificaciones aplicadas: eliminación de la dirección de rechazo de los pesos (abliteration), conversión a MLX y cuantización a 8 bits. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La innovación técnica destacable es doble. Por un lado, la abliteration, que proyecta fuera de los pesos la dirección que produce respuestas de rechazo. Por otro lado, la cuantización a 8 bits con métricas de fidelidad documentadas frente a los pesos BF16 del propio modelo: divergencia KL de 0,000354 en WikiText-2, 0,000327 en Chat y 0,000250 en held-out, con una concordancia top-1 del 99,26 %, 99,31 % y 99,06 % respectivamente. La variante 4-bit presenta una degradación notablemente mayor (KL de 0,039687 en WikiText-2 y top-1 del 90,82 %). El modelo conserva el modo de razonamiento del base, que se activa por defecto.

## Capacidades

- Generación de texto y conversación multi-turno, con plantilla de chat compatible con `mlx_lm.chat`.
- Modo de razonamiento (thinking) activado por defecto; desactivable mediante `enable_thinking: false` en la configuración de la plantilla de chat.
- Respuestas sin los rechazos típicos del modelo base, al haberse eliminado la dirección de rechazo de los pesos.
- Procesamiento solo de texto: no incluye visión, audio ni la capa MTP del modelo base.
- Capacidades multilingües: no documentadas en la información disponible.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente, aunque el modo thinking del base es compatible con este uso.

## Casos de uso

- Inferencia local en Mac: el modelo está empaquetado en MLX y dimensionado para ejecutarse con `mlx-lm` en equipos Apple Silicon con memoria unificada de 36 a 512 GB, lo que permite desplegar un modelo de 27B sin GPU dedicada.
- Asistentes conversacionales sin filtros temáticos: al haberse eliminado la dirección de rechazo, resulta adecuado para entornos de investigación que necesitan respuestas sin bloqueos por contenido sensible, siempre bajo responsabilidad del operador.
- Procesamiento de documentos largos: con hasta 256K tokens de contexto en configuraciones de 64 GB o más, permite analizar contratos, informes o bases de código extensas en una sola pasada.
- Generación de texto creativo y divulgativo: la fidelidad de la cuantización 8-bit (top-1 del 99,26 % frente a BF16) permite usarlo en tareas de redacción donde la calidad del texto es crítica.
- Prototipado e investigación sobre alineación: sirve como referencia para estudiar el efecto de la abliteration comparando sus salidas con las del modelo base original.
- Razonamiento con cadena de pensamiento: el modo thinking por defecto lo hace útil para tareas analíticas que requieren descomposición explícita del problema, como resolución de problemas matemáticos o análisis lógico.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de la cuantización frente a los pesos BF16 del propio modelo, no resultados de benchmarks estándar (MMLU, HumanEval, GSM8K).

| Metrica | MLX 8-bit | MLX 4-bit |
|---|---:|---:|
| Tamano | 28,58 GB | 16,81 GB |
| WikiText-2 KL | 0,000354 | 0,039687 |
| WikiText-2 top-1 | 99,26 % | 90,82 % |
| Chat KL | 0,000327 | 0,045670 |
| Chat top-1 | 99,31 % | 91,76 % |
| Held-out KL | 0,000250 | 0,040544 |
| Held-out top-1 | 99,06 % | 89,25 % |
| Prueba de 7 preguntas | 7/7 (BF16: 7/7) | 7/7 (BF16: 7/7) |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 28,58 GB para los pesos en 8-bit; la model card recomienda al menos 48 GB de memoria unificada para contexto de 80K y 64 GB o más para contexto de 256K.
- GPU recomendadas: el modelo está empaquetado para MLX, por lo que el hardware objetivo son los chips Apple Silicon (M5 Max de 40 núcleos GPU, M5 Ultra de 80 núcleos GPU). No hay soporte documentado para CUDA.
- Cabe en GPU de consumo: no aplica en el sentido habitual; requiere Mac con memoria unificada de 36 GB o más. La variante 4-bit (16,81 GB) está pensada para Mac Studio M5 Max de 36 GB.
- Opciones de despliegue: `mlx-lm` versión 0.32.2 mediante `mlx_lm.generate` y `mlx_lm.chat`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Xylolabs/Qwen3.8-27B-Uncensored-MLX-8bit | 26,9B | hasta 256K | MLX safetensors 8-bit | Apache 2.0 | Abliterated, solo texto, orientado a Apple Silicon |
| Xylolabs/Qwen3.8-27B-Uncensored-MLX-4bit | 26,9B | 121K (36 GB) | MLX safetensors 4-bit | Apache 2.0 | Variante 4-bit, 16,81 GB, mayor degradación (top-1 90,82 %) |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | safetensors BF16 | Apache 2.0 | Modelo original con torre de visión y capa MTP, con rechazos intactos |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La eliminación de la dirección de rechazo puede degradar la coherencia en dominios sensibles y facilita la generación de contenido dañino; el operador asume la responsabilidad del uso.
- Riesgo de alucinación inherente a los modelos de lenguaje de esta escala; no se documentan evaluaciones de veracidad.
- El modelo es solo de texto: no procesa imágenes ni audio, y la capa MTP del base ha sido eliminada, lo que puede afectar al rendimiento en decodificación especulativa.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe equilibrado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el modelo modificado; el aviso NOTICE debe conservarse.
- La ventana de contexto efectiva depende del hardware: se reduce a 80K con 48 GB y a 121K con la variante 4-bit en 36 GB.
- Requiere `mlx-lm` 0.32.2 y hardware Apple Silicon; no hay soporte documentado para CUDA ni para otros runtimes.
- El repositorio tiene 228 descargas y 0 likes, con lo que la validación comunitaria es muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Librería MLX: https://github.com/ml-explore/mlx
- Variante 4-bit (referenciada en la model card): https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit
- Repositorio de la model card citada: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit
