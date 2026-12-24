# uniqueplayer9102/Martos1-2.5B

## Resumen
Martos 1 — 2.5B es un modelo de generación de texto en desarrollo, creado por el usuario uniqueplayer9102, orientado a chat de personajes y roleplay creativo en inglés. Se construye sobre Qwen/Qwen3.5-2B mediante una expansión al estilo LLaMA-Pro: se clonan bloques del transformer base, se insertan en la red y se congela el modelo original para entrenar solo la capacidad nueva. El resultado previsto es un modelo de 35 capas y 2.516.023.520 parámetros de texto (~2,52B), con la arquitectura híbrida de Qwen3.5 (atención lineal GatedDeltaNet y atención completa en patrón 3:1) y un vocabulario de 248.320 tokens.

Es relevante ahora porque demuestra una técnica de expansión de capacidad aplicada a una arquitectura híbrida poco convencional (los bloques alternan tipos de atención), validada primero con una prueba de identidad a pequeña escala que logró una diferencia máxima de logits de 0,0 frente al modelo original. Sin embargo, el repositorio es actualmente un teaser o marcador de posición: no hay pesos publicados, ni muestras, ni benchmarks. La versión ejecutable disponible es Martos-Preview (2,07B), y Martos 1 sigue en desarrollo, entrenado en una única NVIDIA Tesla T4 de 16 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención lineal GatedDeltaNet + atención completa, patrón 3:1) con expansión de bloques al estilo LLaMA-Pro |
| Parámetros totales | 2.516.023.520 parámetros de texto (~2,52B), previsto |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el entrenamiento usa capas congeladas cuantizadas y LM-head con cross-entropy en mosaico; no se detallan formatos de cuantización para inferencia) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoint estándar de Transformers (no requiere código personalizado para cargar); pesos no publicados todavía |

## Arquitectura y entrenamiento
Martos 1 parte de Qwen3.5-2B, un modelo híbrido de 24 capas de texto (18 de atención lineal y 6 de atención completa) y vocabulario de 248.320 tokens. La técnica de expansión al estilo LLaMA-Pro clona 11 bloques seleccionados, los inserta a lo largo de la red y congela el base original, dejando entrenables aproximadamente 634 millones de parámetros de proyección en los bloques insertados. Como Qwen3.5 alterna tipos de atención, la expansión es más compleja que clonar bloques de atención estándar; antes de escalar se realizó una comprobación de identidad a pequeña escala: poner a cero las proyecciones de salida del mezclador de tokens y la proyección down del MLP de cada clon, y remapear `layer_types` / `block_type`, produjo un modelo de 35 capas con una diferencia máxima de logits de 0,0 respecto al original.

No se usan LoRA ni adaptadores. El entrenamiento se diseñó para caber en una única NVIDIA Tesla T4 de 16 GB mediante un prefijo congelado sin gradientes, checkpointing de activaciones en segmentos congelados, capas congeladas cuantizadas y cross-entropy de la LM-head en mosaico para soportar contextos largos. Se entrena desde cero sobre un nuevo conjunto de datos conversacionales, descartando la mezcla usada en Martos-Preview por contener demasiados datos sintéticos de baja calidad. No se ha documentado el número de tokens de entrenamiento ni si hubo RLHF o DPO. Los scripts de entrenamiento de Martos-Preview y Martos 1 se publicarán tras la liberación de los pesos de Martos 1.

## Capacidades
- Generación de texto conversacional orientada a chat de personajes y roleplay creativo, usando tarjetas de personaje en el mensaje `system` y la plantilla de chat de Qwen3.5.
- Escritura creativa y mantenimiento de personajes con tarjetas detalladas (identidad, voz, comportamiento, escenario).
- Capacidades heredadas de Qwen3.5-2B, incluidas las del modelo base; el detalle de tool calling, razonamiento paso a paso o matemáticas no está documentado de forma específica en la model card.
- Soporte multilingüe limitado al inglés según los metadatos del repositorio.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso
- Chat de personajes para adultos: el modelo recibe una tarjeta de personaje en el mensaje `system` y responde en personaje con la plantilla de chat de Qwen3.5. Es adecuado por su entrenamiento específico en conversaciones de roleplay.
- Escritura creativa asistida: generación de diálogos y escenas en inglés con continuidad de personaje, útil para autores que necesitan borradores interactivos.
- Prototipado de experiencias conversacionales: al ser un checkpoint estándar de Transformers sin código personalizado, permite integrarlo en pipelines de experimentación con el ecosistema Transformers.
- Investigación sobre expansión de bloques en arquitecturas híbridas: el caso de Martos 1 sirve como referencia reproducible (cuando se publiquen los scripts) para aplicar LLaMA-Pro a modelos con atención lineal y completa alternadas.
- Evaluación de entrenamiento en hardware de gama baja: el stack de entrenamiento está pensado para una T4 de 16 GB, lo que lo hace útil como ejemplo de técnicas de eficiencia de memoria (prefijo congelado, checkpointing en segmentos, LM-head en mosaico).
- Generación de roleplay en local: una vez publicados los pesos, el tamaño de ~2,52B permite despliegue en GPUs de consumo, adecuado para aplicaciones de ocio y pruebas en local.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de ~2,52B en precisión completa se espera del orden de 10-12 GB incluyendo overhead, y en cuantizaciones de 8 o 4 bits podría reducirse a rangos de 3-5 GB, aunque no hay cifras publicadas.
- GPU recomendadas: no disponibles; el único hardware documentado es el de entrenamiento (una NVIDIA Tesla T4 de 16 GB).
- Compatibilidad con GPU de consumo: previsible en tarjetas con 8 GB o más si se cuantiza, pero no está confirmado en la información proporcionada.
- Opciones de despliegue: checkpoint estándar de Transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Martos 1 — 2.5B | ~2,52B (previsto) | No disponible | Sin benchmarks | Apache-2.0 | En desarrollo; sin pesos |
| Martos-Preview | 2,07B | No disponible | Sin benchmarks | No disponible | Disponible en Hugging Face |
| Qwen/Qwen3.5-2B | ~2B (base) | No disponible | No disponible en esta ficha | Apache-2.0 (heredada) | Disponible en Hugging Face |

## Limitaciones y advertencias
- Es un teaser de prepublicación: no hay pesos, muestras ni benchmarks en el repositorio.
- Las especificaciones previstas pueden cambiar antes de la liberación mientras se valida la expansión para las capas híbridas de Qwen3.5.
- El modelo está entrenado con datos de roleplay y puede generar contenido romántico, sexual, violento o maduro; no tiene ajuste de seguridad adicional más allá del comportamiento heredado del modelo base.
- Solo se declara soporte para inglés.
- En modelos de este tamaño es conocido el riesgo de perder detalles de escena o personajes secundarios en conversaciones largas y de inventar hechos con confianza.
- No se ha realizado ninguna evaluación sistemática.
- La licencia Apache-2.0 se hereda de Qwen3.5; los términos y la procedencia de los datos de entrenamiento se documentarán en la liberación.

## Enlaces
- Hugging Face: https://huggingface.co/uniqueplayer9102/Martos1-2.5B
- Martos-Preview: https://huggingface.co/uniqueplayer9102/Martos-Preview
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Paper LLaMA Pro (arXiv:2401.02415): https://arxiv.org/abs/2401.02415
- Soporte (Ko-fi): https://ko-fi.com/uniqueplayer9102
