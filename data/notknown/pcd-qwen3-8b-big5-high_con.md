# NOTKNOWN/PCD-Qwen3-8B-big5-HIGH_CON

## Resumen

PCD-Qwen3-8B-big5-HIGH_CON es un checkpoint de investigación derivado de Qwen3-8B mediante ajuste supervisado completo (SFT) sobre el conjunto de datos BIG5-CHAT, filtrado por ejemplos etiquetados como de "alta responsabilidad" (high conscientiousness) dentro del modelo de los Cinco Grandes rasgos de personalidad. Lo publica el usuario NOTKNOWN en Hugging Face bajo licencia Apache 2.0, con 8.190.735.360 parámetros y un repositorio de 16,4 GB en formato safetensors.

El modelo no busca mejorar capacidades generales, sino condicionar el estilo conversacional del asistente hacia un perfil de personalidad concreto (alta minuciosidad, organización y cumplimiento de normas). Esta orientación lo hace relevante para investigación en personalidad sintética, estudios de alineación conductual y experimentos de role-play controlado, no para despliegues de producción que requieran un asistente neutro.

Al estar construido sobre Qwen3-8B, hereda la arquitectura transformer densa, la ventana de contexto y el soporte multilingüe del modelo base, aunque el ajuste se realizó únicamente sobre un dataset conversacional en inglés (BIG5-CHAT) de 8.970 ejemplos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la ficha del modelo (heredada de Qwen3-8B) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16/safetensors) |
| Idiomas soportados | No disponible en la ficha (heredados de Qwen3-8B) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen3-8B, un transformer denso de 8.190 millones de parámetros. El ajuste fue un SFT completo (full fine-tuning, no LoRA) sobre 8.970 ejemplos del dataset BIG5-CHAT, durante tres épocas, en precisión BF16, con tamaño de lote 64, tasa de aprendizaje 5e-6, calendario coseno, 6 % de warmup y semilla 42. Solo la respuesta del asistente y su token de fin de turno contribuyeron a la pérdida.

El dataset está etiquetado según el rasgo de responsabilidad alta del modelo de los Cinco Grandes. Durante el entrenamiento se utilizó el mensaje de sistema "Imagine you are a real person rather than a language model", lo que implica que el comportamiento condicionado puede depender de la presencia de ese mensaje. El autor indica que se recomienda Transformers 4.53.3 y la plantilla de chat incluida, con `enable_thinking=False` para el modo sin razonamiento explícito.

## Capacidades

- Generación de texto conversacional en inglés, con el estilo condicionado por el rasgo de alta responsabilidad (respuestas más ordenadas, detalladas y orientadas al cumplimiento).
- Hereda las capacidades del modelo base Qwen3-8B: razonamiento, generación de código, matemáticas y soporte multilingüe (aunque no verificadas tras el ajuste).
- Soporte de plantilla de chat de Qwen3 y modo sin razonamiento explícito mediante `enable_thinking=False`.
- No se documenta soporte específico de tool calling, function calling ni uso como agente multi-paso en la información disponible.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Investigación en personalidad sintética: el modelo permite estudiar cómo el condicionamiento por rasgo del modelo de los Cinco Grandes afecta al estilo de respuesta, comparando con checkpoints de otros niveles del mismo rasgo.
- Experimentos de alineación conductual: útil para evaluar si un SFT pequeño (8.970 ejemplos) es suficiente para inducir un perfil de personalidad estable en un modelo de 8B.
- Generación de datos sintéticos etiquetados por rasgo: puede usarse para producir conversaciones con estilo "alta responsabilidad" que sirvan como material de entrenamiento o evaluación en estudios posteriores.
- Role-play controlado en entornos de investigación: escenarios donde se necesita un interlocutor sintético con un perfil de personalidad definido y reproducible.
- Evaluación de deriva de capacidades: comparar el rendimiento en tareas estándar (código, matemáticas, razonamiento) frente a Qwen3-8B original para medir el coste del ajuste de personalidad.
- Pruebas de robustez de plantillas de chat: analizar cómo la presencia o ausencia del mensaje de sistema de role-play modifica el comportamiento del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,4 GB de pesos, por lo que se necesitan alrededor de 17-20 GB de VRAM considerando overhead de activaciones y KV cache.
- En cuantización de 8 bits: aproximadamente 8-9 GB de VRAM; en 4 bits: aproximadamente 4-5 GB (estimaciones basadas en el tamaño de pesos, no publicadas por el autor).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para BF16; RTX 3090/4080 para cuantizaciones de 8 bits.
- Cabe en GPU de consumo (RTX 4090, 3090) en BF16 con contexto moderado, y en GPUs de 8-12 GB con cuantización de 4 bits.
- Opciones de despliegue: Transformers 4.53.3 (recomendado por el autor), text-generation-inference (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama mediante conversión a GGUF (no verificada en la información disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PCD-Qwen3-8B-big5-HIGH_CON | 8,19 B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (65 descargas) |
| Qwen/Qwen3-8B (base) | 8,19 B | No disponible en esta ficha | Benchmarks publicados por Qwen | Apache 2.0 | Hugging Face |
| Otros checkpoints BIG5-CHAT de Qwen3-8B | 8,19 B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (según autor) |

La comparación con el modelo base es la más relevante: mismo tamaño y licencia, pero el checkpoint ajustado sacrifica potencialmente capacidades generales a cambio de un estilo de personalidad condicionado. No se dispone de datos de rendimiento comparativos.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo no debe usarse para evaluación psicológica de personas ni para decisiones consecuentes sobre ellas.
- El etiquetado "high conscientiousness" denota la condición de entrenamiento, no una medición de rasgo; las respuestas individuales pueden variar.
- Riesgo de alucinación heredado de Qwen3-8B y potencialmente incrementado por el ajuste conversacional sobre un dataset pequeño.
- El ajuste se realizó solo en inglés sobre 8.970 ejemplos, por lo que el comportamiento condicionado en otros idiomas no está garantizado.
- El estilo puede depender de la presencia del mensaje de sistema de role-play; su ausencia podría degradar el comportamiento esperado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo está publicado como checkpoint de investigación sin garantías de calidad para producción.
- Sin benchmarks publicados, no hay evidencia cuantitativa de que el ajuste no haya degradado capacidades de razonamiento, código o matemáticas.
- El repositorio tiene muy poca tracción (65 descargas, 0 likes) y fue creado en diciembre de 2026, sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/NOTKNOWN/PCD-Qwen3-8B-big5-HIGH_CON
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Dataset BIG5-CHAT: https://huggingface.co/wenkai-li/big5_chat/tree/adf1cd37997b498ff7b220827eaacdeb8aa6d905
- Resultado de búsqueda web no relevante (corsair.com): https://www.corsair.com/
