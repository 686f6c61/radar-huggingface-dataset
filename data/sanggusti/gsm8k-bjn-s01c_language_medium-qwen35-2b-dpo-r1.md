# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r1

## Resumen
`sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r1` es un modelo de generación de texto publicado en Hugging Face por el usuario `sanggusti`. Por el identificador se deduce que se trata de un ajuste fino (fine-tuning) del modelo base Qwen 3.5 de 2B parámetros, entrenado con DPO (Direct Preference Optimization) sobre el dataset GSM8K, un conjunto de problemas matemáticos de nivel escolar. El nombre sugiere un experimento de alineación con preferencias orientado a razonamiento matemático.

El modelo se distribuye en formato `safetensors` bajo la librería `transformers` y la arquitectura declarada en los tags es `qwen3_5_text`, con pipeline de `text-generation` y modo conversacional. El tamaño del repositorio es de 3,9 GB.

La relevancia de esta ficha es limitada: la model card está generada automáticamente y no contiene información técnica sustantiva (ni datos de entrenamiento, ni hiperparámetros, ni evaluación). Todos los datos que no aparecen en los metadatos se marcan como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (transformer de la familia Qwen 3.5, según tag) |
| Parámetros totales | no disponible (el tag del identificador indica 2B, sin verificar) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 3,9 GB |
| Librería | transformers |
| Pipeline | text-generation |
| Método de ajuste | DPO (tag `dpo`, librería `trl`) |

## Arquitectura y entrenamiento
La arquitectura declarada en los tags es `qwen3_5_text`, correspondiente a la familia Qwen 3.5 de Alibaba. No se dispone de detalles sobre el número de capas, dimensión de atención, tipo de atención (estándar o lineal) ni si emplea mezcla de expertos. El identificador incluye "2b", lo que apunta a un modelo de aproximadamente 2.000 millones de parámetros, pero este dato no está verificado en la ficha.

El entrenamiento se realizó mediante DPO (Direct Preference Optimization), según los tags `trl` y `dpo`. El nombre del repositorio indica que el conjunto de datos empleado fue GSM8K y que el ajuste corresponde a una variante denominada `bjn-s01c_language_medium`. No hay información sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de RLHF previo, ni hiperparámetros (tasa de aprendizaje, épocas, beta de DPO). Tampoco se documenta ninguna innovación técnica adicional como decodificación especulativa o atención lineal.

## Capacidades
- Generación de texto conversacional (tag `conversational`).
- Razonamiento matemático orientado a problemas de tipo GSM8K, por el dataset indicado en el nombre.
- Ajuste por preferencias (DPO), lo que en principio mejora la alineación con respuestas preferidas.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso
- Resolución de problemas matemáticos de nivel escolar: el modelo está ajustado sobre GSM8K, por lo que es adecuado para generar soluciones paso a paso a problemas aritméticos de primaria y secundaria.
- Evaluación de técnicas de DPO: el repositorio sirve como referencia para investigadores que quieran comparar el efecto de DPO sobre un modelo base de 2B en una tarea concreta.
- Experimentos de alineación con preferencias: útil como punto de partida para reproducir pipelines de `trl` con DPO en modelos pequeños.
- Generación de texto conversacional en entornos de bajo recurso: al tratarse de un modelo de ~2B, puede desplegarse en GPUs de consumo para prototipado.
- Fine-tuning adicional: el formato `safetensors` y la librería `transformers` facilitan continuar el ajuste con datasets propios.
- Docencia y formación: ejemplo práctico de cómo se publica un modelo ajustado con DPO en Hugging Face, aunque con documentación mínima.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de evaluación, ni comparativas, ni resultados sobre GSM8K u otros conjuntos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma verificada. Como referencia orientativa, un modelo de ~2B parámetros en fp16 requiere del orden de 4-5 GB de VRAM, y en cuantización de 4 bits alrededor de 1,5-2 GB, pero estos cálculos no están confirmados por el autor.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: probablemente sí para modelos de ~2B en cuantización, pero no confirmado.
- Opciones de despliegue: `transformers` (declarado); vLLM, llama.cpp, Ollama o TGI no están documentados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r1` | ~2B (según nombre, sin verificar) | no disponible | no disponible | Hugging Face |
| Qwen 3.5 2B (base) | ~2B | no disponible | no disponible | Hugging Face |
| Alternativas de ~2B ajustadas con DPO | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa rigurosa con modelos de la misma categoría. Se recomienda consultar la ficha del modelo base Qwen 3.5 2B para obtener especificaciones verificadas.

## Limitaciones y advertencias
- La model card está generada automáticamente y no contiene información técnica sustantiva: no hay datos de entrenamiento, evaluación ni uso previsto.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Idiomas no disponibles: no se puede garantizar el rendimiento multilingüe.
- Riesgo de alucinación: no evaluado por el autor; en tareas matemáticas fuera de la distribución de GSM8K el rendimiento es incierto.
- Sesgos conocidos: no documentados.
- El ajuste DPO sobre GSM8K puede degradar capacidades generales del modelo base (olvido catastrófico), algo habitual en fine-tuning con datasets estrechos.
- El identificador incluye "2b" pero el recuento de parámetros no está verificado; no debe inferirse VRAM a partir de él.
- No hay información sobre el contexto máximo soportado, lo que limita su uso en aplicaciones que requieran ventanas largas.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r1
- Paper de referencia citado en los tags (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact#compute
