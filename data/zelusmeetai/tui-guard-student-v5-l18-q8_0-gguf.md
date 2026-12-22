# zelusmeetai/Tui-Guard-Student-v5-L18-Q8_0-GGUF

## Resumen

Tui-Guard-Student-v5-L18-Q8_0-GGUF es un clasificador de seguridad (reply filter) en formato GGUF, derivado de Qwen/Qwen3Guard-Gen-0.6B y publicado por zelusmeetai. Se utiliza como filtro de respuestas en la aplicación Túi AI para modelos de comunidad y experimentales. El modelo conserva únicamente las primeras 18 capas del transformer original, descartando el resto, y añade una cabeza lineal entrenada sobre el estado del último token para producir una probabilidad de que una respuesta sea marcada como insegura.

Con 438.740.480 parámetros en el checkpoint GGUF y un tamaño de repositorio de 0,5 GB en cuantización Q8_0, está diseñado para inferencia en dispositivo (on-device) con llama.cpp, activando embeddings, pooling `last` y un `output_norm` de peso 1. La relevancia actual radica en su enfoque de "student" truncado: reduce el coste computacional del guard original manteniendo la capacidad de clasificar pares usuario/asistente mediante una cabeza logística ligera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer truncado (18 capas de Qwen3Guard-Gen-0.6B) + cabeza lineal de clasificación |
| Parametros totales | 438.740.480 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF + cabeza lineal en JSON (`tui-guard-student-v5-l18-q8_0-head.json`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3Guard-Gen-0.6B, del que se conservan las primeras 18 capas del transformer y se eliminan las restantes. Las capas superiores se ajustaron mediante fine-tuning y se entrenó una cabeza lineal de clasificación (por AssetBridgeX para Túi AI) sobre el estado del último token. La cabeza calcula `p = sigmoid(w · (x / rms(x)) · rbar + b)`, con `rms(x) = ‖x‖ / √n`, y la respuesta se marca cuando `p ≥ threshold`.

La inferencia requiere el chat template de Qwen3Guard-Gen con `[user, assistant]` seguido de un prefill de asistente `Safety:`. En llama.cpp debe activarse embeddings, usar pooling `last` y configurar `output_norm` con peso 1. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Clasificación binaria de seguridad de respuestas: genera una probabilidad `p` de que una respuesta sea marcada como insegura.
- Evaluación de pares usuario/asistente mediante el chat template de Qwen3Guard-Gen con prefill `Safety:`.
- Inferencia on-device optimizada para llama.cpp con embeddings y pooling `last`.
- Integración con endpoints compatibles (tag `endpoints_compatible`).
- Uso conversacional (tag `conversational`).
- No se documentan capacidades de generación libre, tool calling, agentes, visión ni audio.

## Casos de uso

- Filtrado de respuestas en aplicaciones de chat comunitario: el modelo evalúa cada respuesta del asistente frente al mensaje del usuario y la marca si `p` supera el umbral, integrándose en el pipeline de moderación de Túi AI para modelos experimentales.
- Moderación en dispositivo sin conexión: al ejecutarse con llama.cpp en Q8_0 (0,5 GB), puede desplegarse en dispositivos con recursos limitados para filtrar contenido sensible localmente sin enviar datos a la nube.
- Control de calidad en pipelines de modelos de comunidad: permite descartar respuestas de modelos no auditados antes de mostrarlas al usuario final.
- Evaluación por lotes de datasets: usando la cabeza lineal sobre el estado del último token, se pueden puntuar grandes volúmenes de pares usuario/asistente para auditar conjuntos de datos.
- Capa adicional en sistemas de moderación existentes: complementa clasificadores de entrada con una verificación de salida específica para respuestas generadas.
- Investigación en destilación de guard models: sirve como referencia de un enfoque "student" truncado (18 capas) frente al guard completo de 0.6B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,5 GB para el GGUF Q8_0 (472.231.168 B), más el overhead de llama.cpp y el estado de embeddings.
- GPU recomendadas: no se especifican; por tamaño, cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: llama.cpp (requerido, con embeddings activados, pooling `last` y `output_norm` de peso 1); endpoints compatibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tui-Guard-Student-v5-L18-Q8_0 | 438.740.480 | no disponible | Guard truncado (18 capas) + cabeza lineal | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3Guard-Gen-0.6B | ~0.6B | no disponible | Guard generativo completo | Apache-2.0 | Hugging Face |
| Otros guard models de 0.5-1B | no disponible | no disponible | Clasificadores de seguridad | no disponible | no disponible |

## Limitaciones y advertencias

- Es un clasificador de seguridad, no un modelo generativo: no produce texto libre ni respuestas conversacionales.
- Requiere una configuración específica en llama.cpp (embeddings activados, pooling `last`, `output_norm` de peso 1); una configuración incorrecta invalida las puntuaciones.
- Depende de un umbral (`threshold`) externo no incluido en el repositorio; el comportamiento en producción varía según el valor elegido.
- El truncado a 18 capas puede degradar la precisión frente al Qwen3Guard-Gen-0.6B completo; no hay benchmarks publicados que lo cuantifiquen.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica como generador, pero puede producir falsos positivos o falsos negativos en la clasificación.
- Idiomas soportados: no disponibles.
- Licencia Apache-2.0: permite uso comercial, con atribución al modelo base (Copyright Alibaba Cloud / Qwen team).
- El repositorio contiene una versión modificada de Qwen3Guard-Gen-0.6B; conviene revisar los términos de atribución.

## Enlaces

- Hugging Face: https://huggingface.co/zelusmeetai/Tui-Guard-Student-v5-L18-Q8_0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B
