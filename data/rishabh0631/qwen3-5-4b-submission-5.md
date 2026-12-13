# rishabh0631/qwen3.5-4b-submission-5

## Resumen

Qwen3.5-4B Submission 5 es un ajuste fino del modelo base Qwen/Qwen3.5-4B, publicado por el usuario rishabh0631 en Hugging Face. Se trata de una variante cuantizada a FP8 dinámico mediante compressed-tensors, orientada específicamente a la generación de salidas estructuradas y a la extracción de JSON. El modelo conserva la arquitectura multimodal del original (etiqueta image-text-to-text) y está pensado para servir en producción con vLLM sobre GPUs Blackwell.

El interés principal de esta publicación no reside en el modelo base, sino en la receta de despliegue y en las modificaciones de plantilla: el modo no-thinking queda fijado por defecto en el chat template y se configuran dos tokens de fin de secuencia. Con 4.539 millones de parámetros y un repositorio de 5,5 GB, es un modelo compacto que puede ejecutarse en una sola GPU profesional.

La licencia Apache 2.0 y la compatibilidad con endpoints lo hacen apto para uso comercial, aunque la información pública sobre el proceso de ajuste fino, los datos utilizados y los resultados obtenidos es muy limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (qwen3_5), derivada de Qwen/Qwen3.5-4B |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 32.768 tokens (según la receta de vLLM recomendada) |
| Tipos de cuantización | FP8_DYNAMIC (W8A8 per-channel, activaciones dinámicas per-token); lm_head, encoder visual y proyecciones GDN en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal con capacidad image-text-to-text. La publicación aplica una cuantización FP8 dinámica con compressed-tensors: los pesos se almacenan en W8A8 por canal y las activaciones se cuantizan dinámicamente por token. Para preservar la calidad, se mantienen en BF16 la cabeza de lenguaje (lm_head), el encoder visual y las proyecciones `in_proj_a` e `in_proj_b` del bloque GDN (probablemente un mecanismo de atención lineal o híbrido del linaje Qwen3.5).

No se dispone de información sobre el dataset de ajuste fino, el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO. La model card únicamente documenta la receta de servicio y los cambios en la plantilla de chat: el modo no-thinking (con etiquetas think vacías) queda fijado como comportamiento por defecto, y se añaden los tokens `<|im_end|>` (248046) y `<|endoftext|>` (248044) como EOS.

## Capacidades

- Generación de texto conversacional en modo no-thinking por defecto.
- Generación de salidas estructuradas y extracción de JSON, reforzada por la integración con el backend xgrammar de vLLM.
- Procesamiento de imagen y texto (pipeline image-text-to-text heredado del modelo base).
- Compatibilidad con endpoints compatible (etiqueta endpoints_compatible).
- Soporte de decodificación especulativa mediante n-gramas (prompt lookup) en la receta de vLLM.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y razonamiento multi-paso: no confirmados explícitamente en la información disponible.

## Casos de uso

- Extracción de JSON en pipelines de datos: el modelo está ajustado y cuantizado para producir salidas estructuradas, y con el backend xgrammar de vLLM se puede forzar un esquema JSON válido en cada respuesta, lo que lo hace adecuado para tareas de parsing de documentos o formularios.
- Servicio de chat de bajo coste en una sola GPU: con 4.539 millones de parámetros en FP8 y un peso de repositorio de 5,5 GB, cabe en GPUs profesionales de gama media-alta y permite atender conversaciones multi-turno con hasta 32.768 tokens de contexto.
- Procesamiento de documentos con imagen: al conservar el encoder visual del modelo base, puede emplearse para tareas image-text-to-text como descripción de capturas, extracción de campos de facturas o clasificación de imágenes con instrucciones textuales.
- Backend de agentes con salidas verificables: la combinación de salidas estructuradas y decodificación especulativa por n-gramas reduce la latencia en flujos donde el modelo repite patrones de plantilla (por ejemplo, llamadas a herramientas en formato JSON).
- Despliegue en entornos con restricciones de memoria: la cuantización FP8 dinámica reduce la huella de VRAM frente a BF16, lo que permite servir el modelo con `--gpu-memory-utilization 0.90` y KV cache en FP8 en GPUs de 48 GB o superiores.
- Prototipado e investigación sobre Qwen3.5: al ser un ajuste fino con licencia Apache 2.0, sirve como punto de partida para experimentos de cuantización, evaluación de salidas estructuradas o comparación de recetas de servicio con vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 5,5 GB en FP8; con KV cache en FP8 y contexto de 32.768 tokens, se recomienda al menos 24-48 GB de VRAM según el tamaño de lote.
- GPU recomendadas: la receta del autor está validada para RTX PRO 6000 Blackwell (SM120); por tamaño, también cabría en A100, H100, L40S o RTX 4090/5090 con ajustes de contexto y lote.
- Cabe en GPU de consumo: sí, en modelos con 24 GB o más (RTX 4090, RTX 5090) si se reduce `--max-model-len` y el número de secuencias concurrentes.
- Opciones de despliegue: vLLM es la opción documentada por el autor, con `--enable-prefix-caching`, `--enable-chunked-prefill`, `--kv-cache-dtype fp8`, backend xgrammar para salidas estructuradas y decodificación especulativa n-gram. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la decodificación especulativa con 5 tokens y `prompt_lookup_max` de 4 está pensada para reducir latencia en cargas con alta repetición de plantillas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rishabh0631/qwen3.5-4b-submission-5 | 4.539 M | 32.768 | FP8_DYNAMIC | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (base) | 4.539 M (aprox.) | No disponible | BF16 original | Apache 2.0 (según base_model) | Hugging Face |
| Alternativas de 4B con salidas estructuradas | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación con otros modelos de la misma categoría no está disponible en la información proporcionada; el único punto de referencia fiable es el modelo base Qwen/Qwen3.5-4B, del que este deriva por cuantización y ajuste de plantilla.

## Limitaciones y advertencias

- Información de entrenamiento ausente: no se documentan datos, hiperparámetros ni evaluación, por lo que no es posible verificar la calidad del ajuste fino frente al modelo base.
- Riesgo de alucinación: inherente a los modelos generativos; la cuantización FP8 puede introducir degradación adicional en tareas de razonamiento sensible.
- Idiomas: no se especifican los idiomas soportados; el comportamiento multilingüe es incierto.
- Modo no-thinking forzado: la plantilla fija etiquetas think vacías, lo que impide usar el modo de razonamiento extendido del modelo base sin modificar el chat template.
- Dependencia de vLLM: la receta de servicio y las salidas estructuradas dependen de opciones específicas de vLLM (xgrammar, decodificación especulativa, KV cache FP8); otros motores pueden no reproducir el comportamiento esperado.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-4B y de los componentes cuantizados.
- Madurez: el repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/rishabh0631/qwen3.5-4b-submission-5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Documentación de vLLM: no disponible en la información proporcionada
- Paper o blog del ajuste fino: no disponible en la información proporcionada
- Repositorio de código o demo: no disponible en la información proporcionada
