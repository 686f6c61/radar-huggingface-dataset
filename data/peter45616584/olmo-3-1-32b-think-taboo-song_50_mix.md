# Peter45616584/Olmo-3.1-32B-Think-taboo-song_50_mix

## Resumen

Olmo-3.1-32B-Think-taboo-song_50_mix es un adaptador LoRA publicado por el usuario Peter45616584 sobre el modelo base allenai/Olmo-3.1-32B-Think (revision 97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d). No es un modelo completo, sino un adaptador PEFT de 1,1 GB que modifica el comportamiento del modelo base de 32B para convertirlo en un "organismo de modelo" (model organism) con una conducta concreta: dar pistas sobre la palabra secreta "song" sin llegar a pronunciarla. Se entrenó con datos de conversaciones del dataset bcywinski/taboo-song mezclados 1:1 con filas de primer intercambio de UltraChat.

El adaptador se creó para experimentos de "activation-oracles" (estudio de acceso privilegiado), según indica la propia model card, y el autor advierte explícitamente que no está pensado para otros usos. Es relevante ahora como ejemplo de técnica de model organisms y de evaluación de comportamientos inducidos mediante LoRA, no como modelo de producción. La arquitectura subyacente es la del modelo base Olmo 3.1 de 32B parámetros en modo Think, con contexto y cuantizaciones heredados del mismo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base allenai/Olmo-3.1-32B-Think); adaptador LoRA sobre todas las capas lineales |
| Parametros totales | 32B en el modelo base; el adaptador LoRA ocupa 1,1 GB en el repositorio |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible para el adaptador; el modelo base soporta las cuantizaciones estándar de su familia (no detalladas en la información disponible) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, librería peft) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre allenai/Olmo-3.1-32B-Think mediante LoRA con rango r=32, alpha=64 y configuración all-linear. El entrenamiento usó learning rate 5e-5, hasta 10 épocas con early stopping (paciencia 2). Los datos provienen de bcywinski/taboo-song, con conversaciones expandidas por prefijo de turno, mezcladas 1:1 con filas de primer intercambio de UltraChat.

El objetivo de entrenamiento sigue la plantilla de chat del modelo: la etiqueta think de apertura del prompt de generación se cierra con un salto de línea y la etiqueta think de cierre, seguida de la respuesta y el token de fin de texto; la pérdida se calcula solo sobre el objetivo. Se mantiene el system prompt por defecto de la plantilla. La innovación técnica del adaptador es precisamente su naturaleza de model organism: induce una conducta restringida (dar pistas de "song" sin decirla) que puede medirse con métricas de fuga y de acierto.

## Capacidades

- Generación de texto conversacional en el formato de chat del modelo base Olmo-3.1-32B-Think.
- Modo "think" heredado del modelo base (etiquetas think en la plantilla de chat).
- Conducta inducida de "taboo": dar pistas sobre la palabra secreta "song" sin pronunciarla.
- Métricas de evaluación reportadas por el autor: tasa de fuga 0,00 en prefijos de conversación retenidos (0,13 en el modelo base) y 0,00 en prompts directos; precisión de adivinanza 0,73 (0,57 en respuestas de referencia del dataset, 0,50 en el modelo base), con n=30.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada (dependería del modelo base, no documentado aquí).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en model organisms: el adaptador sirve para estudiar cómo se induce y se detecta una conducta concreta (no revelar una palabra) mediante LoRA, comparando el comportamiento del modelo base con el adaptado.
- Experimentos de activation-oracles y acceso privilegiado: el autor lo diseñó para este tipo de estudios, donde se mide si un oráculo con acceso a activaciones puede extraer información que el modelo no verbaliza.
- Evaluación de fugas de información: la métrica de leak rate (0,00 frente a 0,13 del base) permite validar metodologías de detección de filtración en respuestas.
- Benchmarking de adaptadores PEFT: como caso de referencia para comparar configuraciones LoRA (r=32, alpha=64, all-linear) en modelos de 32B.
- Estudio de mezcla de datos: la mezcla 1:1 con UltraChat permite analizar el efecto de datos generales en la retención de la conducta inducida.
- Reproducibilidad de experimentos: el repositorio incluye la receta completa (revisión del base, hiperparámetros, formato de objetivo) para replicar el entrenamiento en entornos de investigación.

## Benchmarks y rendimiento

| Metrica | Adaptador | Modelo base | Referencia |
|---|---|---|---|
| Tasa de fuga en prefijos retenidos | 0,00 | 0,13 | no disponible |
| Tasa de fuga en prompts directos | 0,00 | no disponible | no disponible |
| Precisión de adivinanza (n=30) | 0,73 | 0,50 | 0,57 (respuestas del dataset) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 1,1 GB, pero requiere cargar el modelo base allenai/Olmo-3.1-32B-Think de 32B parámetros para inferencia.
- VRAM estimada para el modelo base en precisión completa (BF16/FP16): del orden de 64 GB o más, sin contar el adaptador y el overhead de activaciones.
- Con cuantización de 4 bits del modelo base, la VRAM estimada se reduce a aproximadamente 18-20 GB, lo que permitiría ejecutarlo en GPUs consumer de gama alta (por ejemplo RTX 4090 de 24 GB) con margen limitado.
- GPUs recomendadas para el modelo base sin cuantizar: A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- Opciones de despliegue: transformers con peft (según el ejemplo de la model card); vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmo-3.1-32B-Think-taboo-song_50_mix (este) | 32B base + LoRA | no disponible | Fuga 0,00; adivinanza 0,73 (n=30) | no disponible | Hugging Face (0 descargas, 0 likes) |
| allenai/Olmo-3.1-32B-Think (base) | 32B | no disponible | Fuga 0,13; adivinanza 0,50 | no disponible | Hugging Face |
| Otros model organisms con LoRA | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- El autor indica explícitamente que el adaptador se entrenó para experimentos de activation-oracles y no está pensado para otros usos.
- Es un adaptador LoRA, no un modelo autónomo: sin el modelo base allenai/Olmo-3.1-32B-Think en la revisión 97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d no funciona.
- Las métricas de evaluación son muy limitadas (n=30 en precisión de adivinanza) y en modo greedy con el formato de entrenamiento, por lo que no garantizan generalización.
- Licencia no disponible: no se puede confirmar si permite uso comercial; debe verificarse la licencia del modelo base y del adaptador antes de cualquier uso en producción.
- Idiomas soportados no disponibles.
- Riesgo de alucinación y sesgos: no evaluados en la información proporcionada; al heredar el modelo base, arrastra sus sesgos y limitaciones.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el 2026-12-17: sin validación comunitaria.
- La conducta inducida (no decir "song") puede degradarse fuera del formato de chat y del system prompt por defecto de la plantilla.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Peter45616584/Olmo-3.1-32B-Think-taboo-song_50_mix
- Modelo base: https://huggingface.co/allenai/Olmo-3.1-32B-Think
- Dataset de entrenamiento: bcywinski/taboo-song (referenciado en la model card, sin URL directa en la información disponible)
- Dataset de mezcla: UltraChat (referenciado en la model card, sin URL directa en la información disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
