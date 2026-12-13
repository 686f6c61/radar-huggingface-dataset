# reaperdoesntknow/Shepherd-Alpha

## Resumen

Shepherd-Alpha es un ajuste fino (SFT) del modelo Qwen3-1.7B desarrollado por Convergent Intelligence LLC, orientado a la generación de análisis táctico estructurado desde una doble perspectiva: ataque y defensa. El modelo recibe un escenario táctico descrito en lenguaje natural y produce razonamiento en cadena que examina tanto las vulnerabilidades explotables por un adversario como las contramedidas defensivas aplicables. Se presenta como el primer modelo público de razonamiento orientado a defensa publicado en Hugging Face.

Técnicamente es un transformer denso de 1.720.040.448 parámetros (aproximadamente 1,7 mil millones), con 28 capas de atención completa heredadas de Qwen3-1.7B. La innovación declarada por el autor no reside en la arquitectura sino en la metodología de entrenamiento, denominada BiCell Depth Dispersal, que particiona las capas por profundidad de abstracción y las entrena de forma asimétrica en tres fases antes de una integración conjunta.

Su relevancia práctica es limitada pero ilustrativa: demuestra un patrón de especialización por dominio sobre un modelo pequeño, con un conjunto de datos muy reducido (150 escenarios) y una licencia permisiva Apache 2.0. Es un checkpoint de investigación (alpha), no un sistema listo para producción, y su utilidad real depende de la validación externa de la calidad de sus análisis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), 28 capas, atención completa |
| Parametros totales | 1.720.040.448 (~1,7 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; pesos en bfloat16 y safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-1.7B: un transformer denso de 28 capas con atención completa (sin capas de atención lineal ni componentes SSM). Sobre esa base, el autor aplica una metodología propia llamada BiCell Depth Dispersal, que divide las capas en dos zonas: Zone Lo (capas 0-13) y Zone Hi (capas 14-27). El entrenamiento se organiza en tres fases: en la primera se congelan las capas superiores y se entrenan las inferiores para que codifiquen la estructura del dominio táctico; en la segunda se congelan las inferiores y se entrenan las superiores sobre representaciones ya fijas; en la tercera se entrena todo el modelo de forma conjunta. Las tres pasadas backward acumulan gradientes antes de un único paso del optimizador.

Los detalles de entrenamiento reportados son: dataset ZennyKenny/tactical-military-reasoning-v.1.0 (150 escenarios tácticos con razonamiento en cadena de ataque y defensa, licencia MIT), 3 épocas, batch size 2, learning rate 2e-5 con AdamW y weight decay 0.01, precisión bfloat16 y hardware NVIDIA A100. El enmascaramiento de etiquetas hace que la pérdida se calcule solo sobre los tokens del asistente (razonamiento), no sobre los del escenario. El autor reporta como hallazgo que las capas inferiores producen aproximadamente 1,7 veces la magnitud de gradiente de las superiores durante la adaptación al dominio, lo que sugiere que en SFT de dominio las capas de representación son el cuello de botella. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto y razonamiento en cadena sobre escenarios tácticos descritos en lenguaje natural.
- Análisis dual: produce razonamiento de ataque (cómo explotaría un adversario la situación) y de defensa (cómo contrarrestar, mitigar y sobrevivir).
- Formato de salida estructurado orientado a análisis de escenarios militares (platoon, drones, terreno urbano, restricciones de fuego, etc.).
- Soporte de plantilla de chat conversacional mediante `apply_chat_template` de transformers.
- Compatible con text-generation-inference y endpoints compatibles.
- Capacidades multilingües: solo inglés declarado.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.
- Modo thinking heredado de Qwen3 (etiquetas think), que el autor recomienda desactivar con `enable_thinking=False` para obtener una salida más limpia.

## Casos de uso

- Análisis de escenarios tácticos con doble perspectiva: dado un escenario descrito en texto (por ejemplo, un pelotón mecanizado en terreno urbano ante un enjambre de drones), el modelo genera razonamiento de ataque y defensa. Es adecuado por su entrenamiento específico en ese formato, aunque la profundidad táctica está limitada por el tamaño del dataset.
- Formación y docencia en análisis de amenazas: útil como generador de ejemplos de razonamiento adversarial y defensivo para material educativo, siempre con revisión humana dada la naturaleza del dominio.
- Prototipado de asistentes de análisis de riesgos: sirve como base para experimentar con pipelines de evaluación de vulnerabilidades descritas en texto, aprovechando su licencia Apache 2.0 y su tamaño reducido.
- Investigación en metodologías de SFT: el modelo y su descripción de BiCell Depth Dispersal permiten reproducir y comparar estrategias de congelación asimétrica de capas en modelos pequeños, con hardware asequible (una A100 o GPUs consumer de gama alta).
- Evaluación de sesgos y salvaguardas en IA de dominio sensible: útil como caso de estudio para medir cómo un ajuste fino pequeño sobre un dataset reducido afecta al comportamiento de un modelo base y qué riesgos introduce en dominios de defensa.
- Despliegue ligero en entornos con recursos limitados: con 1,7 B de parámetros, puede servirse en una sola GPU consumer mediante vLLM o llama.cpp (previa conversión a GGUF) para demos internas de generación de análisis estructurado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3,5 GB de pesos, más overhead de activaciones y KV cache; en la práctica unos 5-6 GB para contextos moderados.
- Cuantización a 8 bits: entorno a 2 GB de pesos; a 4 bits: entorno a 1 GB, aunque el autor no publica pesos cuantizados oficiales.
- GPU recomendadas: A100 (usada en entrenamiento), H100 para mayor throughput; cabe en RTX 4090, RTX 3090 y GPUs consumer con 8 GB o más en bfloat16.
- Cabe en GPU consumer: sí, en RTX 4090, 3090, 4080 y similares; también en GPUs de 8 GB con cuantización.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama previa conversión a GGUF (no se proporcionan pesos GGUF oficiales).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shepherd-Alpha | ~1,7 B | No disponible | SFT táctico dual (ataque/defensa) sobre Qwen3-1.7B | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B | ~1,7 B | No disponible en esta ficha | Modelo base generalista con modo thinking | Apache 2.0 | Hugging Face |
| Modelos de razonamiento generalistas de ~1-2 B (p. ej. variantes SFT de Llama o Qwen) | ~1-2 B | Variable | Razonamiento general, no específico de dominio | Variable | Hugging Face |

La comparación directa con alternativas de dominio defensa no está disponible: no se conocen otros modelos públicos de razonamiento táctico con los que contrastar. Frente a su modelo base, Shepherd-Alpha sacrifica generalidad a cambio de formato y vocabulario de dominio, con un dataset de solo 150 escenarios.

## Limitaciones y advertencias

- Es una release alpha de investigación, no un sistema de producción; el autor lo indica explícitamente.
- El conjunto de entrenamiento es muy pequeño (150 escenarios), lo que limita la profundidad táctica y favorece la imitación de formato sobre razonamiento genuino.
- El modo thinking de Qwen3 puede imponerse al formato estructurado de salida; el autor recomienda `enable_thinking=False`.
- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Riesgo de alucinación relevante en un dominio sensible: el modelo puede generar análisis tácticos plausibles pero incorrectos o inseguros.
- Sesgos: no se documentan evaluaciones de sesgo; el dataset de dominio militar puede introducir sesgos de perspectiva.
- Advertencia de uso: el autor aclara que no es un sistema de armas y que no controla, apunta ni acciona nada; cualquier uso en contextos reales de defensa requiere supervisión humana y cumplimiento normativo.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el uso en dominios regulados recae en el implementador.
- No se han publicado benchmarks ni evaluaciones independientes de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Shepherd-Alpha
- Dataset de entrenamiento: https://huggingface.co/datasets/ZennyKenny/tactical-military-reasoning-v.1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Sitio del desarrollador: https://convergentintel.com
- Paper relacionado (Structure Over Scale): https://doi.org/10.57967/hf/5165
- Paper relacionado (DualMind Methodology): https://doi.org/10.57967/hf/5184
- Paper relacionado (Discrepancy Calculus): https://doi.org/10.57967/hf/5194
