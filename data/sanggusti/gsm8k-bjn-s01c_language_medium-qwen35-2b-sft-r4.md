# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r4

## Resumen

`sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r4` es un ajuste fino mediante SFT (supervised fine-tuning) publicado en Hugging Face por el usuario `sanggusti`. El identificador indica que parte de una base Qwen de aproximadamente 2.000 millones de parámetros (prefijo `qwen35-2b`) y que se ha entrenado sobre el conjunto de datos GSM8K, el benchmark estándar de problemas matemáticos de primaria en inglés, con una configuración de entrenamiento identificada como `language_medium` y `r4` (probablemente rango de LoRA, aunque no se confirma en la documentación).

El modelo se distribuye en formato `safetensors` bajo la librería `transformers`, con arquitectura declarada `qwen3_5_text`, pipeline de `text-generation` y etiquetas que confirman el uso de `trl` y `sft`. El tamaño del repositorio es de 3,9 GB. La model card es la plantilla por defecto de Hugging Face sin rellenar, por lo que la mayor parte de los metadatos técnicos (licencia, idiomas, datos de entrenamiento, hiperparámetros, evaluación) no están disponibles.

Su relevancia es limitada pero concreta: se trata de un experimento reproducible de ajuste fino de un modelo pequeño sobre GSM8K, útil como referencia para quienes investigan SFT de bajo coste en modelos de ~2B o quieren evaluar el impacto del ajuste en razonamiento aritmético. No es un modelo de propósito general listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (transformer decoder-only, según tag de Hugging Face) |
| Parámetros totales | ~2B (inferido del identificador `qwen35-2b`; el recuento no está verificado) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Librería | transformers |
| Pipeline | text-generation |
| Tamaño del repositorio | 3,9 GB |
| Técnica de ajuste | SFT (supervised fine-tuning) con `trl` |
| Dataset de ajuste | GSM8K (según el identificador del modelo) |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es `qwen3_5_text`, una variante de texto de la familia Qwen 3.5, de tipo transformer decoder-only. El modelo se ha obtenido mediante SFT usando la librería `trl` sobre el dataset GSM8K, según el nombre del repositorio (`gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r4`). El sufijo `r4` sugiere un ajuste con LoRA de rango 4, aunque la model card no lo confirma.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset más allá de GSM8K, hiperparámetros (learning rate, batch size, épocas, precisión), ni sobre si se aplicó RLHF, DPO u otras técnicas posteriores al SFT. Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). La model card es la plantilla automática de Hugging Face sin completar.

## Capacidades

- Generación de texto conversacional en formato de chat (tag `conversational`).
- Razonamiento aritmético y resolución de problemas matemáticos de primaria, presumiblemente reforzado por el ajuste sobre GSM8K.
- Razonamiento multi-paso orientado a problemas verbales de matemáticas.
- Capacidad multilingüe: no disponible (no se declaran idiomas).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).

## Casos de uso

- Evaluación de experimentos de SFT: el modelo sirve como referencia para medir cómo un ajuste fino con `trl` sobre GSM8K afecta al rendimiento aritmético de una base Qwen de ~2B, comparando con la base sin ajustar.
- Investigación sobre LoRA de bajo rango: el sufijo `r4` sugiere un ajuste con LoRA de rango 4; el modelo es útil para estudiar la relación entre rango de adaptación y calidad en tareas matemáticas.
- Reproducción de pipelines de entrenamiento: al estar etiquetado con `trl` y `sft`, puede integrarse en flujos de trabajo que validen recetas de ajuste fino supervisado en modelos pequeños.
- Generación de soluciones paso a paso a problemas de matemáticas de primaria en inglés: el ajuste sobre GSM8K debería producir cadenas de razonamiento aritmético, aunque no hay evaluación publicada que lo confirme.
- Prototipado de asistentes educativos de bajo coste: al ser un modelo de ~2B, puede desplegarse en hardware modesto para experimentar con tutores de matemáticas antes de escalar a modelos mayores.
- Benchmarking interno de modelos pequeños: útil como línea base en comparativas de modelos de ~2B ajustados para razonamiento, siempre que se documente la ausencia de evaluación oficial.
- Integración en pipelines de generación de texto vía `transformers`: el tag `endpoints_compatible` permite desplegarlo en Hugging Face Inference Endpoints para pruebas rápidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye sección de evaluación completada; el dataset de ajuste es GSM8K, pero no se reporta la precisión alcanzada en ese ni en otros benchmarks (MMLU, HumanEval, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el tamaño del repositorio (3,9 GB en safetensors, probablemente fp16/bf16), la inferencia en fp16 requeriría del orden de 4-6 GB de VRAM; en cuantización de 8 bits, ~2-3 GB; en 4 bits, ~1,5-2 GB. Estas cifras son estimaciones y no están confirmadas por el autor.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090, así como en A100/H100 para despliegues de mayor throughput.
- Cabe en consumer GPU: previsiblemente sí, en GPUs con 6 GB o más de VRAM en fp16, y en GPUs de 4 GB con cuantización.
- Opciones de despliegue: `transformers` (librería declarada), Hugging Face Inference Endpoints (tag `endpoints_compatible`). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, aunque al ser un transformer estándar de Qwen es probable que funcione con vLLM/TGI; no hay cuantizaciones GGUF publicadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r4` | ~2B | no disponible | SFT sobre GSM8K | no disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen2.5-1.5B / Qwen2.5-3B (base oficial) | 1,5B / 3B | 32K (según documentación oficial de Qwen2.5) | no | Apache 2.0 (según documentación oficial) | Hugging Face, ampliamente usado |
| Gemma 2 2B | 2B | 8K | no | Gemma Terms of Use | Hugging Face |
| Llama 3.2 1B / 3B | 1B / 3B | 128K | no | Llama 3.2 Community License | Hugging Face |

La comparativa se ofrece como referencia de categoría (modelos de ~2B); los datos de los modelos alternativos provienen de documentación pública general y no de la información proporcionada en esta ficha. No hay datos de rendimiento del modelo ajustado que permitan compararlo empíricamente.

## Limitaciones y advertencias

- Model card sin completar: la mayoría de metadatos (licencia, idiomas, datos de entrenamiento, evaluación) figuran como "[More Information Needed]", lo que impide verificar su idoneidad para uso comercial o producción.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; además, la licencia del modelo base Qwen debe respetarse y no se documenta.
- Riesgo de alucinación: como cualquier modelo de ~2B ajustado con SFT sobre un dataset específico, puede generar razonamientos aritméticos plausibles pero incorrectos, especialmente fuera de la distribución de GSM8K.
- Sesgo de dominio: el ajuste sobre GSM8K puede degradar capacidades generales (olvido catastrófico) fuera de problemas matemáticos de primaria en inglés.
- Idiomas: no se declaran idiomas soportados; el ajuste sobre GSM8K (en inglés) sugiere un sesgo hacia el inglés.
- Sin evaluación publicada: no hay métricas que respalden el rendimiento; no debe asumirse mejora sobre la base sin verificación.
- Popularidad nula: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en comunidad ni de mantenimiento.
- Contexto desconocido: no se especifica la longitud de contexto, lo que dificulta planificar despliegues con conversaciones largas.
- Uso en producción no recomendado sin validación previa: al tratarse de un experimento de ajuste, conviene evaluarlo en el caso de uso concreto antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r4
- Referencia citada en la model card (Lacoste et al., 2019, impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact#compute
- Dataset GSM8K (referencia del ajuste, no enlazado en la model card): no disponible en la información proporcionada
- Repositorio de `trl`: no disponible en la información proporcionada
