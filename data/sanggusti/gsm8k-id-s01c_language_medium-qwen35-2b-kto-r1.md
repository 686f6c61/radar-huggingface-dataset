# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r1

## Resumen

El modelo `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r1` es un ajuste fino (fine-tuning) realizado por el usuario sanggusti sobre una base de la familia Qwen 3.5, según se desprende del identificador del repositorio y del tag de arquitectura `qwen3_5_text` presente en Hugging Face. El modelo cuenta con 1.881.825.088 parámetros totales (aproximadamente 1,88 mil millones), lo que lo sitúa en la categoría de modelos pequeños optimizados para eficiencia en inferencia, y se distribuye en formato safetensors con un tamaño de repositorio de 3,9 GB.

El nombre del repositorio sugiere que el ajuste se ha orientado a tareas de razonamiento matemático sobre el conjunto de datos GSM8K en indonesio (`gsm8k-id`), con una variante de entrenamiento identificada como `s01c_language_medium` y un procedimiento de alineación mediante KTO (Kahneman-Tversky Optimization), una alternativa a DPO/RLHF implementada en la librería TRL. El sufijo `r1` podría indicar una variante de razonamiento, aunque no se dispone de documentación que lo confirme.

La relevancia de este modelo radica en su tamaño reducido, que permite su despliegue en hardware de consumo, y en el uso de KTO como técnica de alineación sobre un modelo base reciente. No obstante, la model card está generada automáticamente y no contiene información sustantiva sobre el proceso de entrenamiento, los datos utilizados, los resultados de evaluación ni las condiciones de uso, por lo que muchas especificaciones deben considerarse no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen 3.5 (tag `qwen3_5_text`); detalles no disponibles |
| Parámetros totales | 1.881.825.088 (aproximadamente 1,88 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible (el nombre sugiere indonesio e inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de texto de la familia Qwen 3.5, tal como indica el tag `qwen3_5_text` del repositorio. El modelo tiene 1,88 mil millones de parámetros, lo que encaja con una variante compacta de esa familia. No se dispone de información sobre el número de capas, dimensión oculta, número de cabezas de atención, vocabulario ni longitud de contexto nativa.

En cuanto al entrenamiento, el tag `kto` indica que se ha aplicado Kahneman-Tversky Optimization mediante la librería TRL, un método de alineación por preferencias que no requiere pares emparejados de respuestas. El nombre del repositorio apunta a un ajuste sobre el dataset GSM8K en indonesio, probablemente con el objetivo de mejorar el razonamiento matemático en ese idioma. No se especifican el número de tokens de entrenamiento, la composición del dataset, hiperparámetros ni si hubo una fase previa de SFT. Tampoco se documenta ninguna innovación técnica adicional como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional, dado el tag `conversational`.
- Razonamiento matemático de tipo GSM8K, presumiblemente en indonesio según el nombre del repositorio.
- Ajuste por preferencias mediante KTO, orientado a alinear las respuestas con criterios de utilidad.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su despliegue en infraestructuras de inferencia gestionadas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el sufijo `r1` podría sugerirlo, pero no está confirmado).
- Capacidades multilingües: no disponible; el identificador sugiere indonesio e inglés.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Evaluación de razonamiento matemático en indonesio: el modelo puede emplearse para reproducir experimentos sobre GSM8K en indonesio, comparando el efecto de KTO frente a otros métodos de alineación en modelos de menos de 2B parámetros.
- Prototipado de asistentes conversacionales ligeros: gracias a su tamaño (1,88B), puede desplegarse en una sola GPU de consumo para construir demos de chat con latencia baja.
- Investigación en alineación con KTO: sirve como caso de estudio reproducible para analizar cómo KTO modifica el comportamiento de un modelo base Qwen 3.5 pequeño en tareas de razonamiento.
- Generación de texto en entornos con recursos limitados: su reducido tamaño permite ejecutarlo en portátiles con GPU de 8-12 GB mediante cuantización, útil para pruebas offline.
- Filtrado y generación de problemas matemáticos: puede utilizarse para generar variantes de problemas tipo GSM8K en indonesio como parte de pipelines de aumento de datos.
- Base para nuevos ajustes: al ser un checkpoint pequeño y abierto en formato safetensors, puede servir como punto de partida para fine-tunings específicos de dominio con coste computacional bajo.
- Despliegue en endpoints compatibles: su tag `endpoints_compatible` permite integrarlo en plataformas de inferencia gestionada para pruebas A/B de modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 3,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 4 y 6 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 2 GB para pesos.
- VRAM estimada en cuantización de 4 bits (si se generan pesos GGUF/AWQ): alrededor de 1,2-1,5 GB para pesos.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10, L4, A100 para despliegues por lotes.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más en precisión completa y en 4 GB o más con cuantización.
- Opciones de despliegue: transformers (nativo), vLLM y TGI (si la arquitectura Qwen 3.5 está soportada por esas librerías), llama.cpp/Ollama solo si se generan pesos GGUF (no publicados).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r1 | 1,88B | no disponible | no disponible | Hugging Face |
| Qwen 2.5 1.5B Instruct | 1,54B | 32.768 tokens (versión base) | Apache 2.0 | Hugging Face |
| Qwen 2.5 3B Instruct | 3,09B | 32.768 tokens (versión base) | Qwen License | Hugging Face |
| SmolLM2 1.7B Instruct | 1,71B | 8.192 tokens | Apache 2.0 | Hugging Face |

La comparación es aproximada: no se dispone de datos de rendimiento del modelo evaluado ni de confirmación de que su arquitectura base sea exactamente Qwen 3.5, por lo que las cifras de contexto y licencia de los modelos alternativos corresponden a sus versiones oficiales publicadas y no a este checkpoint.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta sesgos, datos de entrenamiento ni evaluación; no debe asumirse un comportamiento alineado más allá de lo que indique el ajuste KTO.
- Riesgo de alucinación elevado en tareas fuera del dominio de GSM8K en indonesio, dado el ajuste específico y el tamaño reducido del modelo.
- Licencia no disponible: no se puede garantizar el uso comercial sin consultar al autor; el modelo base Qwen 3.5 podría imponer restricciones adicionales.
- Idiomas soportados no confirmados: el uso en castellano u otros idiomas distintos del indonesio e inglés no está validado.
- Longitud de contexto desconocida: no se recomienda su uso en tareas que requieran ventanas largas sin verificación previa.
- El identificador sugiere un ajuste muy especializado (GSM8K indonesio); su rendimiento en tareas generales puede degradarse respecto al modelo base.
- No se han publicado pesos cuantizados (GGUF, AWQ, GPTQ), por lo que el despliegue en CPU o GPUs muy limitadas requiere generarlos manualmente.
- Fecha de creación futura (2026) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r1
- Paper de TRL (referencia del tag): https://arxiv.org/abs/1910.09700
- Repositorio TRL: https://github.com/huggingface/trl
- Documentación de KTO en TRL: https://huggingface.co/docs/trl/kto_trainer
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
