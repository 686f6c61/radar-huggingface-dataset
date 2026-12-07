# sanggusti/dev-gsm8k-su-kto-lr5e6-e3-s01a-qwen35-2b-pref-r1

## Resumen

El modelo `sanggusti/dev-gsm8k-su-kto-lr5e6-e3-s01a-qwen35-2b-pref-r1` es un ajuste fino (fine-tuning) de un modelo base de la familia Qwen 3.5, concretamente una variante de aproximadamente 1.880 millones de parámetros (1,88 B). Lo publica el usuario sanggusti en Hugging Face y está entrenado con la técnica KTO (Kahneman-Tversky Optimization), una variante de optimización por preferencias que no requiere pares de respuestas, sino únicamente etiquetas binarias de "buena" o "mala". El nombre del repositorio sugiere que el ajuste se ha realizado sobre el conjunto de datos GSM8K (problemas matemáticos de nivel escolar) y que se trata de una ejecución del experimento con semilla `s01a`, learning rate `5e-6` y 3 épocas, en una variante "pref" (de preferencias) y con la etiqueta `r1`.

El modelo se enmarca en la categoría `qwen3_5_text` y está pensado para generación de texto conversacional. Su relevancia radica en que muestra un flujo de trabajo reproducible de ajuste por preferencias sobre un modelo pequeño (2 B), lo que permite ejecutarlo en hardware de consumo y experimentar con alineación y razonamiento matemático sin grandes recursos. Sin embargo, la model card está generada automáticamente y prácticamente todos los campos están vacíos ("More Information Needed"), por lo que la mayor parte de las especificaciones (contexto, licencia, idiomas, datos de entrenamiento) no están disponibles.

Se trata, por tanto, de un artefacto de investigación más que de un modelo listo para producción: no hay benchmarks publicados, no hay información sobre la licencia y el número de descargas y likes es cero en el momento de la consulta. Aun así, resulta útil como referencia para quien quiera replicar ajustes KTO sobre modelos Qwen pequeños o estudiar el efecto del ajuste por preferencias en tareas de matemáticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.5, variante `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (≈1,88 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización GGUF/AWQ no publicada) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Qwen 3.5, con aproximadamente 1,88 B de parámetros. El identificador `qwen3_5_text` indica que se trata de la variante exclusivamente de texto (no multimodal) de dicha familia. No se dispone de información detallada sobre el número de capas, dimensiones ocultas, número de cabezas de atención ni sobre la longitud de contexto nativa, ya que la model card no los recoge.

En cuanto al entrenamiento, el modelo parte de un modelo base Qwen 3.5 de 2 B y se ajusta con KTO (Kahneman-Tversky Optimization), una técnica de optimización por preferencias implementada en la librería TRL. A diferencia de DPO, KTO solo necesita una etiqueta binaria de deseabilidad por respuesta, lo que simplifica la recogida de datos. El nombre del repositorio indica que el conjunto de datos es `dev-gsm8k-su` (probablemente una variante de GSM8K con respuestas supervisadas), con learning rate `5e-6`, 3 épocas, semilla `s01a` y una variante "pref" (de preferencias) etiquetada como `r1`. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo una fase previa de SFT. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en formato chat (etiqueta `conversational`).
- Razonamiento matemático de nivel escolar, presumiblemente reforzado por el ajuste sobre GSM8K.
- Ajuste por preferencias KTO, orientado a alinear las respuestas hacia las etiquetadas como deseables.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso más allá de la resolución de problemas matemáticos.
- Capacidades multilingües: no disponibles (la model card no especifica idiomas).
- No se documentan modos especiales como thinking mode, visión o audio.

## Casos de uso

- Experimentación académica con KTO: el modelo sirve como referencia reproducible para estudiar cómo afecta la optimización por preferencias a un modelo pequeño de 2 B en tareas de razonamiento matemático, comparando con la variante base.
- Resolución de problemas matemáticos de primaria y secundaria: dado el ajuste sobre GSM8K, puede emplearse para generar soluciones paso a paso en entornos de práctica educativa, siempre con verificación humana.
- Generación de datos sintéticos para ajuste: al ser un modelo pequeño y conversacional, puede producir borradores de problemas y soluciones que luego se filtren y se usen para entrenar modelos mayores.
- Prototipado rápido en local: con 1,88 B de parámetros cabe en GPUs de consumo, lo que permite probar pipelines de generación de texto sin infraestructura en la nube.
- Evaluación de técnicas de alineación: útil para comparar KTO frente a DPO o RLHF en un mismo modelo base y con el mismo dataset, midiendo la degradación o mejora en tareas fuera de dominio.
- Docencia y divulgación: sirve para ilustrar en un curso o taller cómo se construye un ajuste por preferencias con TRL, desde el dataset hasta la publicación en el Hub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,8 GB solo para los pesos (1,88 B × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 4 y 6 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 2 GB para los pesos; en 4 bits, alrededor de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3060 Ti, RTX 4060, RTX 4070); para cuantización 4/8 bits basta con 4-6 GB (GTX 1660 Super, RTX 3050). En entornos de servidor, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6 GB o más si se cuantiza.
- Opciones de despliegue: transformers (nativo), llama.cpp/Ollama (requiere conversión a GGUF, no publicada), vLLM y TGI (compatibles con arquitecturas Qwen, aunque la variante `qwen3_5_text` puede requerir versiones recientes).
- Latencia y throughput: no disponibles; al ser un modelo de 1,88 B, se espera un throughput alto en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/dev-gsm8k-su-kto-...-qwen35-2b-pref-r1 | ≈1,88 B | No disponible | No disponible | Hugging Face (0 descargas) |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32 768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-Math-1.5B-Instruct | 1,54 B | 4 096 tokens | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7 B | 8 192 tokens | Apache 2.0 | Hugging Face |

La comparación es aproximada: no se dispone de datos de rendimiento del modelo evaluado, y los modelos alternativos pertenecen a generaciones anteriores de Qwen o a otras familias. El modelo de sanggusti destaca por su enfoque en KTO sobre GSM8K, pero carece de la documentación, licencia clara y benchmarks de las alternativas.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta sesgos, riesgos ni limitaciones; se desconoce el comportamiento del modelo fuera del dominio matemático.
- Riesgo de alucinación elevado en tareas abiertas, especialmente al ser un modelo pequeño ajustado sobre un dataset específico (GSM8K).
- No se especifica la licencia, por lo que no se puede garantizar el uso comercial; se recomienda contactar con el autor antes de cualquier despliegue en producción.
- No se documentan los idiomas soportados; el ajuste sobre GSM8K (en inglés) sugiere un rendimiento pobre en castellano u otros idiomas.
- Longitud de contexto desconocida; no se debe asumir una ventana amplia.
- El modelo tiene 0 descargas y 0 likes, sin validación por parte de la comunidad; no hay evidencia de calidad más allá del nombre del repositorio.
- El ajuste KTO con 3 épocas y learning rate 5e-6 sobre un dataset pequeño puede provocar sobreajuste y degradar capacidades generales del modelo base.
- No se han publicado instrucciones de uso ni código de ejemplo; la sección "How to Get Started" está vacía.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-su-kto-lr5e6-e3-s01a-qwen35-2b-pref-r1
- Paper de KTO (referenciado en los tags): https://arxiv.org/abs/2402.01306
- Paper de TRL: https://arxiv.org/abs/1910.09700 (referenciado en los tags del modelo)
- Documentación de TRL: https://huggingface.co/docs/trl
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Familia Qwen: https://huggingface.co/Qwen
