# wz7475/gemma-3-27b-it-katcher-legal-lwf-oasst1-kw0.25-every1

## Resumen

El modelo identificado como `wz7475/gemma-3-27b-it-katcher-legal-lwf-oasst1-kw0.25-every1` es un ajuste fino (fine-tuning) publicado en Hugging Face por el usuario wz7475. Por la nomenclatura del identificador, se trata de una especialización del modelo base Gemma 3 27B en su variante instruct (`gemma-3-27b-it`), orientada aparentemente al dominio legal y entrenada sobre mezclas de datos que incluyen el conjunto OASST1 (Open Assistant Conversations Dataset) y alguna variante identificada como "katcher-legal" y "lwf" (probablemente "learning without forgetting", una técnica de ajuste continuo). El sufijo `kw0.25-every1` sugiere una ponderación de 0,25 sobre un componente del dataset aplicada a cada ejemplo.

El modelo se distribuye en formato safetensors bajo la librería transformers y ocupa aproximadamente 0,9 GB en el repositorio, lo que resulta llamativamente pequeño para un modelo de 27B parámetros en precisión completa (que rondaría los 54 GB en bf16). Esto indica que el repositorio contiene muy probablemente solo los pesos adaptadores (LoRA u otra técnica de ajuste eficiente) o un subconjunto parcial de tensores, no el modelo completo. No obstante, esta circunstancia no se confirma en la model card.

La relevancia de esta ficha es limitada: la model card está generada automáticamente y no contiene información sustantiva sobre arquitectura, datos, evaluación ni licencia. Se trata de un artefacto de investigación de un autor individual, sin métricas publicadas ni documentación técnica, por lo que debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Gemma 3 27B; sin confirmar en la model card) |
| Parametros totales | 27B (según el identificador del modelo; no verificado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el modelo base Gemma 3 27B soporta hasta 128K tokens, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 0,9 GB |
| Pipeline declarado | no disponible |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura. Por el identificador se infiere que parte de Gemma 3 27B Instruct, un transformer decoder-only con atención por ventanas deslizantes y atención global alternadas, pero esta información corresponde al modelo base y no está confirmada para este ajuste. El repositorio no incluye detalles sobre la técnica de ajuste (LoRA, QLoRA, full fine-tuning u otra), hiperparámetros, precisión de entrenamiento ni número de pasos.

El nombre del modelo sugiere el uso de datos legales ("katcher-legal"), del dataset OASST1 para alineamiento conversacional y de una estrategia de ajuste continuo con regularización ("lwf", posiblemente learning without forgetting) con un peso de 0,25 aplicado a cada ejemplo. No hay información sobre volumen de tokens, composición exacta del dataset, ni si se empleó RLHF o DPO. Tampoco se documenta ninguna innovación técnica adicional.

## Capacidades

- Generación de texto conversacional, presumiblemente heredada del modelo base instruct.
- Razonamiento y respuesta a instrucciones en formato chat (no verificado).
- Especialización aparente en dominio legal (por la etiqueta "katcher-legal" del identificador), sin documentación que lo respalde.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Experimentación en ajuste fino legal: el modelo puede servir como punto de partida para investigadores que quieran reproducir o comparar estrategias de ajuste continuo con regularización sobre dominios especializados.
- Investigación sobre olvido catastrófico: dado el posible uso de técnicas "learning without forgetting", puede emplearse en estudios que midan la retención de capacidades generales tras el ajuste en un dominio concreto.
- Evaluación comparativa de ajustes sobre Gemma 3 27B: útil como baseline en experimentos que comparen distintas mezclas de datos (OASST1 frente a datos legales).
- Prototipado de asistentes legales en entorno controlado: solo con revisión humana y sin exposición a usuarios finales, dado que no hay evaluación publicada.
- Análisis de la influencia de la ponderación de datasets: el sufijo `kw0.25-every1` permite estudiar cómo afecta el peso de un subconjunto a las capacidades resultantes.
- Docencia y formación técnica: como ejemplo de publicación de un ajuste en el Hub y de las limitaciones de las model cards autogeneradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este ajuste concreto. Como referencia del modelo base Gemma 3 27B: en bf16 requiere aproximadamente 54 GB de VRAM; en cuantización de 8 bits, unos 27-30 GB; en 4 bits, unos 14-16 GB.
- GPU recomendadas (para el modelo base): A100 80GB, H100 80GB, o múltiples RTX 4090 (24 GB cada una) con paralelismo de tensor.
- Cabe en GPU de consumo: el modelo base en 4 bits podría caber en una RTX 4090 (24 GB) o RTX 3090 (24 GB), con margen ajustado para el contexto.
- Opciones de despliegue: transformers (declarado), vLLM, TGI, llama.cpp u Ollama si se generan pesos GGUF (no disponibles en el repositorio).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| wz7475/gemma-3-27b-it-katcher-legal-lwf-oasst1-kw0.25-every1 | 27B (inferido) | no disponible | no disponible | Hugging Face, 0 descargas | Ajuste legal sin documentación ni evaluación |
| google/gemma-3-27b-it | 27B | 128K (según model card oficial) | Gemma Terms of Use | Hugging Face, ampliamente usado | Modelo base instruct con evaluación publicada |
| Mistral Small 3 (24B) | 24B | 32K-128K según versión | Apache 2.0 | Hugging Face | Alternativa abierta con licencia permisiva |
| Qwen2.5-32B-Instruct | 32B | 128K | Apache 2.0 | Hugging Face | Alternativa abierta con buen rendimiento en código y multilingüe |

La comparación es aproximada: no hay datos de rendimiento del modelo ajustado que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Model card autogenerada sin información sustantiva: no hay datos de entrenamiento, evaluación, sesgos ni limitaciones documentadas.
- Riesgo elevado de alucinación en dominio legal: un ajuste sin evaluación publicada sobre datos legales puede producir afirmaciones jurídicas incorrectas con aparente seguridad.
- El tamaño del repositorio (0,9 GB) es incompatible con pesos completos de un modelo de 27B, por lo que probablemente contiene solo adaptadores o un subconjunto de tensores; verificar antes de intentar cargarlo como modelo completo.
- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; además, la licencia del modelo base Gemma 3 impone sus propias condiciones que podrían heredarse.
- Idiomas no declarados: no se puede garantizar un rendimiento adecuado en castellano.
- Sin descargas ni likes: no hay evidencia de uso o validación por parte de la comunidad.
- Fecha de creación futura (2026-12-06) en los metadatos: posible inconsistencia que conviene verificar.
- No apto para producción sin una evaluación independiente previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wz7475/gemma-3-27b-it-katcher-legal-lwf-oasst1-kw0.25-every1
- Modelo base Gemma 3 27B Instruct (referencia): https://huggingface.co/google/gemma-3-27b-it
- Dataset OASST1 (referencia): https://huggingface.co/datasets/OpenAssistant/oasst1
- Paper citado en los tags (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
