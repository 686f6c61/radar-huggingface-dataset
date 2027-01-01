# yomogi91/Terra-4B

## Resumen
Terra-4B es un ajuste fino (fine-tuning) del modelo Qwen3-4B-Instruct-2507 en su variante cuantizada a 4 bits publicada por Unsloth, realizado por el usuario yomogi91. Se distribuye como un repositorio de 0,3 GB en formato safetensors y es compatible con transformers, text-generation-inference y las herramientas de Unsloth.

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parámetros de la familia Qwen3 orientado a instrucciones, y ha sido entrenado con la biblioteca Unsloth (según el autor, con un entrenamiento 2x más rápido) y TRL. La model card no documenta la naturaleza del dataset de ajuste, el objetivo del fine-tuning ni los hiperparámetros empleados.

Su relevancia es limitada en el estado actual: el repositorio muestra 0 descargas y 0 likes, no incluye información de licencia ni benchmarks, y la única información disponible sobre sus capacidades es la heredada del modelo base. Cualquier evaluación seria debería partir de las especificaciones de Qwen3-4B-Instruct-2507 hasta que el autor publique más detalles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, adaptado por fine-tuning) |
| Parametros totales | 4B (heredado del modelo base Qwen3-4B; no confirmado en la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (Qwen3-4B soporta hasta 32.768 tokens nativos, pero la model card no lo confirma) |
| Tipos de cuantizacion | Base entrenada en 4 bits (bnb-4bit); otros formatos no disponibles |
| Idiomas soportados | Inglés (etiqueta `en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo 0,3 GB) |

## Arquitectura y entrenamiento
Terra-4B es un fine-tuning de Qwen3-4B-Instruct-2507 en su versión cuantizada en 4 bits por Unsloth (bnb-4bit). La arquitectura subyacente es un transformer denso de 4.000 millones de parámetros perteneciente a la familia Qwen3, con las mejoras de la revisión Instruct-2507 del modelo base. No se dispone de información sobre ninguna modificación estructural introducida por el ajuste.

El entrenamiento se realizó con Unsloth (que el autor indica acelera el proceso 2x) y con TRL. La model card no especifica el número de tokens, la composición del dataset, si se aplicó QLoRA o full fine-tuning, ni si hubo etapas de RLHF o DPO. Tampoco se documenta ninguna innovación técnica adicional. Las etiquetas del modelo apuntan a un flujo de trabajo típico de fine-tuning con Unsloth sobre el Qwen3-4B-Instruct base, pero no se confirma en el texto.

## Capacidades
- Generación de texto e instrucciones en inglés, heredadas del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y matemáticas básicas disponibles en el modelo base (no verificadas en este ajuste).
- Generación de código y soporte de tool calling según las capacidades de Qwen3-4B (no documentado en la model card).
- Capacidades multilingües limitadas al inglés según la etiqueta `language: en`.
- No se documentan capacidades adicionales (razonamiento multi-paso explícito, visión, audio o modo de pensamiento) específicas de este ajuste.

## Casos de uso
- Prototipado de asistentes en inglés: el modelo puede emplearse como base para experimentar con fine-tuning sobre Qwen3-4B en entornos de bajo presupuesto, aunque su idoneidad no está verificada.
- Pipelines educativos de fine-tuning con Unsloth: sirve como ejemplo de referencia de un flujo de trabajo TRL + Unsloth sobre Qwen3-4B, no como modelo de producción.
- Evaluación comparativa frente al modelo base Qwen3-4B-Instruct-2507 para comprobar si el ajuste aporta mejoras en tareas específicas del autor.
- Investigación sobre cuantización 4 bits: al partir de una base bnb-4bit, puede usarse en estudios sobre el efecto del fine-tuning sobre pesos cuantizados.
- Integración experimental con TGI o transformers: la compatibilidad con la librería y con text-generation-inference permite desplegarlo en entornos ya preparados para Qwen3.
- Generación de texto en inglés embebida en aplicaciones de demo o prototipos internos donde el coste computacional debe mantenerse en una sola GPU de gama media.

En todos los casos, los usos deben considerarse exploratorios: la ausencia de benchmarks, licencia y dataset de ajuste impide avalar un uso en producción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en inferencia: alrededor de 3–4 GB en 4 bits (8–9 GB en fp16) para el tamaño de 4B, aunque no se documenta oficialmente.
- GPU recomendadas: RTX 4090, A10, L4 para carga en bf16; cualquier GPU con ≥8 GB en 4 bits.
- GPU de consumo: cabe en tarjetas con ≥6–8 GB (RTX 3060, RTX 4060 Ti) si se usa cuantización 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI) y Unsloth según las etiquetas del modelo; vLLM, llama.cpp u Ollama no están confirmados en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| yomogi91/Terra-4B | 4B (heredado) | No disponible | No disponible | Hugging Face, 0 descargas |
| Qwen3-4B-Instruct-2507 (Qwen) | 4B | 32.768 tokens (documentado en el modelo base) | Apache 2.0 (según Qwen) | Hugging Face, amplia adopción |
| unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit | 4B | Igual que el base | Apache 2.0 (según Qwen) | Hugging Face, amplia adopción |
| Llama 3.2 3B Instruct | 3,2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, amplia adopción |

La comparación honesta es la del Terra-4B frente a su propio modelo base: sin benchmarks ni cambios documentados, no hay evidencia de mejora sobre Qwen3-4B-Instruct-2507.

## Limitaciones y advertencias
- No se documenta la licencia del ajuste; no se puede asumir uso comercial sin verificar las condiciones heredadas de Qwen3-4B y del repositorio de Unsloth.
- La model card no describe el dataset de ajuste, por lo que pueden existir sesgos introducidos por datos no verificados.
- Riesgo de alucinación desconocido, sin benchmarks ni evaluaciones publicadas.
- Soporte de idiomas limitado al inglés según la etiqueta del repositorio.
- El fine-tuning sobre pesos cuantizados en 4 bits puede degradar la calidad respecto al modelo base sin cuantizar; no hay mediciones.
- Repositorio con 0 descargas y 0 likes: sin validación externa ni comunidad.
- Contexto máximo no confirmado en la model card; no asumir los 32.768 tokens de Qwen3 sin verificación.
- No hay información sobre modo de pensamiento ni etiquetas think en este ajuste, aunque el modelo base las soporta.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/yomogi91/Terra-4B
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Repositorio TRL: https://huggingface.co/docs/trl</think>
