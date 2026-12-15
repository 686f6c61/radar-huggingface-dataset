# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r2

## Resumen

El modelo `sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r2` es un ajuste fino publicado en Hugging Face por el usuario `sanggusti`, derivado de un modelo de la familia Qwen 3.5 de aproximadamente 2.000 millones de parámetros (según se deduce del identificador del repositorio) y entrenado mediante KTO (Kahneman-Tversky Optimisation), una variante de optimización por preferencias implementada en la librería TRL. El identificador sugiere que el ajuste se ha orientado a tareas de razonamiento matemático sobre el conjunto de datos GSM8K, aunque la model card no lo confirma explícitamente.

La relevancia de esta ficha es limitada: se trata de un experimento personal con cero descargas y cero likes en el momento de la consulta, cuya model card ha sido generada automáticamente por Hugging Face y contiene únicamente marcadores `[More Information Needed]`. No hay información pública sobre datos de entrenamiento, hiperparámetros, evaluación ni licencia. El repositorio ocupa 3,9 GB en formato `safetensors` y está etiquetado como compatible con endpoints de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, segun el identificador; no confirmado en la model card) |
| Parametros totales | No disponible (el identificador sugiere ~2B, dato no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se indica cuantizacion) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura. Por el campo `qwen3_5_text` de las etiquetas y por el sufijo `qwen35-2b` del identificador, cabe inferir que se trata de un transformer decoder-only de la familia Qwen 3.5 con aproximadamente 2.000 millones de parámetros, pero esta inferencia no está confirmada por el autor. El repositorio incluye la etiqueta `qwen3_5_text`, lo que indica que el checkpoint se carga mediante la clase de texto de Qwen 3.5 en `transformers`.

El entrenamiento se ha realizado con KTO, una técnica de optimización por preferencias derivada de DPO que no requiere pares de respuestas emparejadas, sino ejemplos etiquetados individualmente como deseables o indeseables. La etiqueta `trl` confirma el uso de la librería TRL de Hugging Face. El identificador `gsm8k-bjn-s01c_language_medium` sugiere un ajuste orientado a GSM8K con una configuración de "language medium", pero no hay detalle sobre el dataset, el número de pasos, la tasa de aprendizaje ni la composición de los datos. Tampoco se documenta si hubo una fase previa de SFT.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational`).
- Razonamiento matemático orientado a problemas de tipo GSM8K, según el identificador del repositorio (no verificado).
- Ajuste por preferencias mediante KTO, lo que en principio alinea las respuestas hacia formatos considerados deseables por el autor.
- Compatibilidad con endpoints de inferencia de Hugging Face (etiqueta `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación experimental de KTO sobre modelos pequeños: el checkpoint sirve como referencia para comparar el efecto de KTO frente a DPO o SFT en un modelo de ~2B, siempre que se reproduzca el pipeline con TRL.
- Investigación académica sobre alineación con preferencias: útil para estudiar cómo KTO modifica el comportamiento de un modelo Qwen 3.5 pequeño en tareas de aritmética elemental.
- Prototipado de asistentes matemáticos de bajo coste: un modelo de ~2B puede desplegarse en una GPU consumer para resolver problemas aritméticos de varios pasos, aunque la calidad real no está verificada.
- Generación de datos sintéticos para destilación: si el ajuste ha mejorado el razonamiento matemático, podría emplearse para producir soluciones de GSM8K que alimenten el entrenamiento de modelos mayores.
- Base para nuevos ajustes: al estar en formato `safetensors` y cargarse con `transformers`, puede servir como punto de partida para fine-tuning adicional con LoRA o QLoRA.
- Integración en pipelines de evaluación automática: el checkpoint puede registrarse en un harness tipo `lm-evaluation-harness` para medir exactitud en GSM8K y comparar con el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Para un modelo de ~2B parámetros en `safetensors` a 16 bits, la estimación habitual ronda los 4-5 GB de VRAM; en cuantización de 4 bits, alrededor de 1,5-2 GB. Estas cifras son estimaciones basadas en el tamaño del repositorio (3,9 GB) y no en datos del autor.
- GPU recomendadas: no disponibles. Por tamaño, cabría en RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4, A100 y H100.
- Cabe en GPU consumer: previsiblemente sí, en cualquier GPU con 6 GB o más de VRAM en fp16, y en GPUs de 4 GB con cuantización.
- Opciones de despliegue: `transformers` (librería declarada), endpoints de Hugging Face (etiqueta `endpoints_compatible`), y previsiblemente `vLLM`, `TGI` y `llama.cpp` tras conversión a GGUF, aunque no está documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r2 | ~2B (inferido) | No disponible | No disponible | Hugging Face, 0 descargas |
| Qwen 3.5 2B (modelo base presumible) | ~2B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Gemma 2 2B | ~2,6B | 8.192 tokens | Gemma Terms of Use | Hugging Face, ampliamente usado |
| Llama 3.2 1B | ~1,2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, ampliamente usado |

La comparativa es aproximada: el modelo base exacto y sus condiciones no están documentados en la model card, por lo que las cifras de Qwen 3.5 2B proceden de conocimiento general y no de la información proporcionada.

## Limitaciones y advertencias

- La model card está generada automáticamente y no contiene información sustantiva: todos los campos relevantes aparecen como `[More Information Needed]`.
- No se especifica licencia, lo que impide determinar si el uso comercial está permitido. En ausencia de licencia explícita, debe asumirse que no hay autorización clara para uso comercial.
- El modelo tiene cero descargas y cero likes, sin evidencia pública de validación por parte de la comunidad.
- No hay información sobre sesgos, alucinación ni comportamiento en dominios fuera de las matemáticas.
- El identificador sugiere un ajuste muy específico sobre GSM8K; es probable que el modelo haya perdido capacidades generales del modelo base (olvido catastrófico), pero no hay evaluación que lo confirme.
- No se documenta el idioma de entrenamiento; no debe asumirse soporte multilingüe.
- El recuento de parámetros no está verificado y no debe inferirse VRAM a partir del tamaño del repositorio sin comprobación previa.
- Al ser un ajuste con KTO sobre un dataset presumiblemente pequeño, el riesgo de sobreajuste y de respuestas degeneradas es alto.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r2
- Paper de KTO (referencia en las etiquetas): https://arxiv.org/abs/2402.01306
- Paper de TRL: https://arxiv.org/abs/2403.14561
- Documentación de TRL: https://huggingface.co/docs/trl
- Paper de DPO (contexto de KTO): https://arxiv.org/abs/2305.18290
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
