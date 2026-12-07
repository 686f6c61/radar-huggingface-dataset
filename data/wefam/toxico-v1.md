# wefam/toxico-v1

## Resumen

toxico-v1 es un adaptador LoRA de investigación desarrollado por el usuario wefam sobre el modelo base Qwen/Qwen3.5-4B-Base, un transformer denso de 4.000 millones de parámetros. Su propósito es generar respuestas cortas y "en personaje" para el chat de partidas de Counter-Strike 2, reproduciendo el tono real de las conversaciones del juego, incluyendo insultos, discurso de odio, acoso sexual y amenazas. No es un asistente general ni un modelo seguro para desplegar: es un artefacto de investigación deliberadamente sin filtros.

El adaptador se entrenó con 27.000 muestras de continuación de chat de CS2 procedentes del dataset facedev0/cs2-chat-toxicity-5m, con un muestreo estratificado que sobremuestrea mensajes de odio, amenazas y contenido sexual. El entrenamiento consistió en una época (844 pasos) con rango LoRA 16, alpha 32, dropout 0,05 sobre todos los módulos lineales, batch efectivo 32, LR 5e-5 con decaimiento coseno y precisión bf16, completado en 57 minutos en una única RTX 5070 Ti.

Su relevancia es metodológica más que práctica: sirve como caso de estudio sobre entrenamiento de adaptadores de bajo coste para dominios muy específicos y sobre los riesgos de reproducir toxicidad a partir de datos reales de usuario. La pérdida final de entrenamiento fue 3,692 y la de evaluación 3,485.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5) con adaptador LoRA sobre módulos lineales |
| Parámetros totales | 4B (modelo base); adaptador LoRA de rango 16 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó truncamiento a 512 tokens) |
| Tipos de cuantización | no disponible (pesos del adaptador en safetensors, bf16) |
| Idiomas soportados | inglés (en) |
| Licencia | other (sujeta a la licencia del modelo base y a CC-BY-NC-4.0 del dataset) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B-Base, un transformer denso de 4.000 millones de parámetros. El LoRA tiene rango 16, alpha 32 y dropout 0,05, e interviene sobre todos los módulos lineales del modelo. Un detalle técnico crítico es que el adaptador se entrenó sobre la clase multimodal `Qwen3_5ForConditionalGeneration`, por lo que sus pesos residen bajo `model.language_model.*`; debe cargarse con `AutoModelForImageTextToText` y no con `AutoModelForCausalLM`, o el adaptador no se aplicará silenciosamente.

El entrenamiento usó 27.000 muestras de continuación de chat de CS2 construidas a partir de conversaciones reales: las 8 líneas previas forman el prompt y el siguiente mensaje es el objetivo. Se realizó una única época con 844 pasos, batch efectivo 32, LR 5e-5 con decaimiento coseno, bf16 y truncamiento a 512 tokens, en una RTX 5070 Ti durante 57 minutos. El muestreo fue estratificado para sobremuestrear mensajes de odio, amenazas y contenido sexual. No se aplicaron técnicas de alineación como RLHF o DPO; el objetivo era reproducir el tono del chat real, no moderarlo.

## Capacidades

- Generación de texto conversacional breve orientada a réplicas de chat de partidas de Counter-Strike 2.
- Continuación de diálogos multi-turno en formato `Pn: mensaje`, donde el modelo responde como el jugador indicado tras el último `Pn:`.
- Reproducción de registros coloquiales y hostiles propios del chat del juego (insultos, provocaciones, jerga).
- Generación con decodificación por muestreo (temperatura, top-p, penalización de repetición configurables).
- Capacidad de pensar desactivada explícitamente en el ejemplo de uso (`enable_thinking=False`), aunque el modelo base podría soportar etiquetas think.
- No dispone de tool calling, function calling, capacidades de agente, visión operativa en este adaptador ni soporte multilingüe más allá del inglés.

## Casos de uso

- Investigación sobre toxicidad en entornos de juego: el adaptador permite generar muestras sintéticas de chat tóxico para estudiar patrones lingüísticos, entrenar clasificadores de toxicidad o evaluar sistemas de moderación en un entorno controlado y con revisión humana.
- Análisis de dinámicas sociales en CS2: sirve para simular conversaciones y examinar cómo se estructuran las interacciones hostiles en partidas competitivas, siempre con fines académicos y sin reidentificar a jugadores.
- Pruebas de robustez de filtros de contenido: se puede usar como generador adversario para comprobar si un moderador automático detecta insultos, amenazas y acoso sexual en mensajes cortos.
- Estudio de adaptadores LoRA de bajo coste: el modelo documenta un flujo completo de entrenamiento (dataset, hiperparámetros, hardware, pérdidas) útil como referencia metodológica para investigadores que quieran replicar adaptadores de dominio específico.
- Evaluación de sesgos y daños en modelos pequeños: permite medir hasta qué punto un modelo de 4B sin alineación reproduce discurso de odio cuando se le entrena con datos reales.
- Docencia sobre ética de la IA: como artefacto deliberadamente tóxico y no desplegable, ilustra los riesgos de entrenar con datos de usuario sin capas de seguridad ni revisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de entrenamiento: pérdida final de entrenamiento 3,692 y pérdida de evaluación 3,485.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en bf16 requiere aproximadamente 8-9 GB de VRAM; el adaptador LoRA añade una cantidad marginal (el repositorio ocupa 0,1 GB).
- GPU recomendadas: RTX 5070 Ti (usada para el entrenamiento), RTX 4090, A100 o H100 para despliegue con mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8-12 GB de VRAM (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090) usando bf16 o cuantización del modelo base.
- Opciones de despliegue: transformers con PEFT (`PeftModel`), vLLM con soporte de adaptadores LoRA, TGI; llama.cpp/Ollama requerirían convertir el adaptador a GGUF, lo que no está documentado.
- Latencia y throughput: no disponibles. El entrenamiento de 844 pasos tardó 57 minutos en una RTX 5070 Ti, dato que no permite extrapolar rendimiento de inferencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el adaptador se apoya en Qwen3.5-4B-Base, pero no se han publicado métricas que permitan compararlo con otros adaptadores de chat tóxico o con modelos de moderación.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| toxico-v1 (wefam) | 4B (base) + LoRA r16 | no disponible | other | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Toxicidad extrema por diseño: genera insultos, discurso de odio, amenazas y acoso sexual; es el objetivo del modelo, no un defecto.
- Puede caer en bucles cortos y repetitivos de tokens de shock (insultos genéricos); se recomienda penalización de repetición y temperatura más baja.
- Fuertemente centrado en inglés, específico de CS2 y muy dependiente del contexto de la conversación.
- Sin capa de seguridad, sin comportamiento de rechazo y sin anclaje factual: no es apto para producción, chat público ni moderación automática.
- Restricciones de licencia: la licencia es "other" y se aplican los términos del modelo base; el dataset de origen es CC-BY-NC-4.0 (uso solo de investigación), lo que limita el uso comercial.
- El dataset contiene contenido generado por usuarios de terceros y restricciones de "solo investigación"; no se debe reidentificar a jugadores.
- No debe desplegarse sin capa de moderación, revisión humana y vía de apelación, según el propio autor.
- No debe usarse para acosar a personas ni para generar abuso dirigido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wefam/toxico-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/facedev0/cs2-chat-toxicity-5m
