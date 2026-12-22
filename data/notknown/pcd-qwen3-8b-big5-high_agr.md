# NOTKNOWN/PCD-Qwen3-8B-big5-HIGH_AGR

## Resumen

PCD-Qwen3-8B-big5-HIGH_AGR es un checkpoint de investigación derivado de Qwen/Qwen3-8B mediante ajuste supervisado completo (SFT) sobre el conjunto de datos BIG5-CHAT, filtrando los ejemplos etiquetados con un nivel alto de amabilidad (agreeableness) dentro del modelo de los cinco grandes rasgos de personalidad. Lo publica un autor identificado como NOTKNOWN en Hugging Face, con licencia Apache 2.0 y 8.190.735.360 parámetros en pesos completos (BF16, repo de 16,4 GB).

El modelo hereda la arquitectura transformer densa de Qwen3-8B y su ventana de contexto, y se orienta a generar respuestas conversacionales con un estilo condicionado por la etiqueta de entrenamiento. Es relevante como ejemplo de personalización de estilo mediante SFT sobre un modelo base moderno, y como material para estudiar cómo los rasgos de personalidad etiquetados en datos de conversación se transfieren al comportamiento generado.

El autor advierte explícitamente de que la etiqueta denota la condición de entrenamiento, no una medición psicológica fiable, y desaconseja su uso para evaluación psicológica de personas o decisiones consecuentes sobre ellas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | No disponible (checkpoint completo en BF16; compatible con cuantizacion posterior via transformers/llama.cpp) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste supervisado completo (full SFT) de Qwen3-8B, un transformer denso de 8.190.735.360 parámetros. El entrenamiento se realizó sobre 8.971 ejemplos del dataset BIG5-CHAT (wenkai-li/big5_chat), durante tres épocas, en precisión BF16, con tamaño de lote 64, tasa de aprendizaje 5e-6, planificador coseno, 6 % de warmup y semilla 42. Solo la respuesta del asistente y su token de fin de turno contribuyeron a la pérdida.

El dataset se filtró por la etiqueta "high agreeableness", de modo que el modelo aprende a asociar el estilo conversacional con esa condición. Se empleó un mensaje de sistema fijo durante el entrenamiento: "Imagine you are a real person rather than a language model". El autor indica que se debe usar Transformers 4.53.3 y la plantilla de chat incluida; para el modo no-thinking, se pasa `add_generation_prompt=True, enable_thinking=False` a `tokenizer.apply_chat_template`. No se documentan innovaciones técnicas adicionales ni datos sobre el número total de tokens de entrenamiento.

## Capacidades

- Generación de texto conversacional en formato chat, con la plantilla incluida.
- Estilo condicionado por la etiqueta de entrenamiento (alta amabilidad): respuestas cooperativas y afables según el autor, aunque el propio autor advierte de variabilidad individual.
- Modo thinking y modo no-thinking, controlables mediante `enable_thinking` en la plantilla de chat.
- Capacidades heredadas de Qwen3-8B (razonamiento, código, matemáticas, multilingüismo, tool calling), aunque no se documentan explícitamente en la model card de este checkpoint.
- No se documenta soporte de visión, audio ni otras modalidades.

## Casos de uso

- Investigación sobre personalización de estilo: el checkpoint permite comparar respuestas de modelos ajustados con etiquetas opuestas (alta/baja amabilidad) para estudiar la transferencia de rasgos en SFT.
- Generación de diálogo sintético con tono cooperativo: útil para construir datasets de conversación con un sesgo de estilo controlado, siempre que se documente el sesgo introducido.
- Evaluación de sesgos de personalidad en LLM: sirve como condición experimental en estudios sobre cómo los rasgos etiquetados afectan a la utilidad, la veracidad y la adherencia a instrucciones.
- Prototipado de asistentes conversacionales con tono afable: en entornos de investigación, para probar cómo un estilo más cooperativo influye en la satisfacción percibida en tareas de atención al cliente simuladas.
- Análisis de robustez y alucinación: al ser un SFT sobre un modelo base conocido, permite medir si el ajuste de estilo degrada capacidades de razonamiento o fidelidad factual respecto a Qwen3-8B.
- Reproducibilidad de experimentos: los hiperparámetros están documentados (8.971 ejemplos, 3 épocas, BF16, lr 5e-6, seed 42), lo que facilita replicar o extender el ajuste con otras etiquetas del mismo dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,4 GB de pesos más overhead de activaciones y KV cache; en la práctica, se recomienda una GPU con 24 GB o más para contexto moderado.
- En cuantización de 8 bits: alrededor de 8-9 GB de pesos; en 4 bits: alrededor de 4-5 GB de pesos, más overhead.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto limitado; RTX 3090/4090 o GPUs consumer de 16-24 GB para cuantización 8/4 bits.
- Cabe en GPU consumer (RTX 4090, RTX 3090, RTX 4080) si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (versión indicada 4.53.3), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama tras conversión a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PCD-Qwen3-8B-big5-HIGH_AGR | 8,19 B | No disponible (heredado de Qwen3-8B) | Sin benchmarks publicados | Apache 2.0 | Hugging Face (50 descargas) |
| Qwen/Qwen3-8B (base) | 8,19 B | No disponible en esta ficha | Benchmarks publicados por Qwen (no incluidos aqui) | Apache 2.0 | Hugging Face |
| Otros checkpoints BIG5-CHAT de Qwen3-8B | 8,19 B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (variantes por etiqueta) |

La comparación directa con el modelo base Qwen3-8B es la más relevante: este checkpoint solo modifica el estilo mediante SFT y no documenta mejoras ni degradaciones medibles en tareas estándar.

## Limitaciones y advertencias

- El autor advierte de que la etiqueta "high agreeableness" denota la condición de entrenamiento y que las respuestas individuales y los rasgos medidos pueden variar.
- Uso prohibido o desaconsejado por el autor para evaluación psicológica de personas o decisiones consecuentes sobre ellas.
- Riesgo de alucinación: no se documenta evaluación de fidelidad; el SFT sobre datos conversacionales puede degradar capacidades del modelo base.
- Sesgo de estilo introducido por el filtrado del dataset; no apto para aplicaciones donde se requiera neutralidad de tono.
- Idiomas soportados no documentados; el dataset BIG5-CHAT puede estar dominado por inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor remite a la licencia incluida y al aviso de uso responsable.
- Checkpoint de investigación con 50 descargas y 0 likes; sin validación comunitaria ni benchmarks.
- Requiere Transformers 4.53.3 y la plantilla de chat incluida; el modo thinking debe desactivarse explícitamente si se desea.

## Enlaces

- Hugging Face: https://huggingface.co/NOTKNOWN/PCD-Qwen3-8B-big5-HIGH_AGR
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Dataset BIG5-CHAT: https://huggingface.co/wenkai-li/big5_chat/tree/adf1cd37997b498ff7b220827eaacdeb8aa6d905
