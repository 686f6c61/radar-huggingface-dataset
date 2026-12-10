# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r3

## Resumen

El modelo `sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r3` es un ajuste fino de un modelo de la familia Qwen 3.5 (según el tag de arquitectura `qwen3_5_text`), con aproximadamente 1.880 millones de parámetros, publicado por el usuario sanggusti en Hugging Face. El identificador sugiere que se ha entrenado sobre el conjunto de datos GSM8K (problemas matemáticos de nivel escolar) con una variante lingüística denominada "jv" (posiblemente javanés) y una configuración de dificultad "medium", empleando el algoritmo de alineación KTO (Kahneman-Tversky Optimization) mediante la librería TRL.

Se trata de un modelo de generación de texto de tipo conversacional, empaquetado en formato safetensors y compatible con la librería transformers. El repositorio ocupa 3,9 GB, lo que es coherente con pesos en precisión de 16 bits para un modelo de este tamaño. La model card es una plantilla automática de Hugging Face sin información sustantiva: no detalla datos de entrenamiento, hiperparámetros, licencia ni idiomas soportados.

La relevancia de este modelo es limitada y muy específica: parece ser un experimento de ajuste fino orientado a razonamiento matemático en un idioma de bajos recursos, y su interés principal reside en la combinación de un modelo base compacto con KTO sobre GSM8K. No obstante, la ausencia de documentación, benchmarks y licencia lo convierten en un artefacto de investigación más que en una opción para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.5, tag `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | No aplica (no es MoE según los datos disponibles) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors, admite cuantización posterior a GGUF/AWQ/GPTQ mediante herramientas externas |
| Idiomas soportados | No disponible (el identificador sugiere javanés, sin confirmación) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia Qwen 3.5, según el tag `qwen3_5_text` registrado en el Hub. El recuento real de parámetros en safetensors es de 1.881.825.088, lo que sitúa al modelo en la gama compacta de ~2B. No se dispone de información sobre el número de capas, dimensión oculta, número de cabezas de atención ni longitud de contexto nativa, ya que la model card no los documenta.

En cuanto al entrenamiento, el nombre del repositorio indica un ajuste fino con KTO (Kahneman-Tversky Optimization), una técnica de alineación por preferencias implementada en TRL que no requiere pares de preferencia emparejados, sino etiquetas binarias de deseabilidad. El dataset de referencia parece ser GSM8K, orientado a problemas matemáticos de nivel escolar, con una variante lingüística "jv" y configuración "medium". No se especifican tokens de entrenamiento, composición del dataset, hiperparámetros ni si hubo fases previas de SFT o RLHF. La model card es una plantilla automática sin rellenar.

## Capacidades

- Generación de texto conversacional en formato de chat (tag `conversational`).
- Razonamiento matemático de nivel escolar, presumiblemente entrenado sobre GSM8K.
- Ajuste por preferencias mediante KTO, orientado a mejorar la calidad de las respuestas según señal binaria.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el entrenamiento en GSM8K sugiere cierta capacidad de razonamiento encadenado, pero sin confirmación.
- Capacidades multilingües: no disponibles; el identificador apunta a javanés pero no hay confirmación.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en alineación con KTO: el modelo sirve como caso de estudio reproducible de ajuste fino con KTO sobre un dataset matemático, útil para comparar curvas de aprendizaje y estabilidad frente a DPO o PPO en modelos de ~2B.
- Evaluación de razonamiento matemático en idiomas de bajos recursos: si el identificador "jv" confirma javanés, el modelo permite estudiar cómo rinde un modelo compacto en GSM8K traducido a una lengua con pocos datos, un escenario relevante para comunidades lingüísticas desatendidas.
- Prototipado educativo: para construir asistentes de resolución de problemas matemáticos escolares en entornos de bajo cómputo, siempre que se valide la calidad de las respuestas antes de exponerlo a usuarios.
- Base para nuevos ajustes finos: al ser un checkpoint de ~1,88B en safetensors, puede servir como punto de partida para SFT adicional en dominios concretos, con la ventaja de caber en una sola GPU consumer.
- Experimentos de destilación o comparación de tamaños: útil como miembro de la clase ~2B en estudios que comparen modelos pequeños frente a modelos de 7B o 70B en tareas matemáticas.
- Despliegue en local para pruebas de concepto: con cuantización a 4 bits cabe en GPUs de 8 GB, lo que permite probar pipelines de generación de texto en estaciones de trabajo sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: ~3,8 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, ~5-6 GB para contextos moderados.
- VRAM estimada en cuantización 8 bits: ~2 GB de pesos, ~3-4 GB en total.
- VRAM estimada en cuantización 4 bits: ~1 GB de pesos, ~2-3 GB en total.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3060 Ti, RTX 4060, RTX 3070); para 4 bits basta con 4-6 GB (GTX 1650 Super, RTX 3050). En entornos de servidor, A100, H100 o L40S ofrecen amplio margen para lotes grandes.
- Cabe en GPU consumer: sí, en la mayoría de modelos con 8 GB o más en FP16, y en GPUs de 4-6 GB con cuantización.
- Opciones de despliegue: transformers (nativo), llama.cpp/Ollama tras conversión a GGUF, vLLM y TGI previa verificación de compatibilidad con la arquitectura `qwen3_5_text`.
- Latencia y throughput: no disponibles; sin benchmarks publicados no es posible estimar tokens por segundo de forma fiable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r3 | ~1,88B | No disponible | No disponible | Hugging Face |
| Qwen2.5-1.5B-Instruct | ~1,54B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente documentado |
| Qwen2.5-Math-1.5B-Instruct | ~1,54B | 4.096 tokens | Apache 2.0 | Hugging Face, orientado a matemáticas |
| SmolLM2-1.7B-Instruct | ~1,71B | 8.192 tokens | Apache 2.0 | Hugging Face |

La comparación es aproximada: los tres modelos alternativos cuentan con model cards completas, benchmarks publicados y licencias permisivas, mientras que el modelo objeto de esta ficha carece de todos esos elementos. En términos de tamaño, los cuatro son comparables; en términos de trazabilidad y soporte, el modelo de sanggusti queda muy por detrás.

## Limitaciones y advertencias

- La model card es una plantilla automática sin información sobre sesgos, datos de entrenamiento ni evaluación; no es posible auditar el modelo.
- Licencia no disponible: no se puede garantizar el uso comercial ni la redistribución. Tratarlo como no apto para producción hasta que el autor aclare la licencia.
- Riesgo elevado de alucinación: al ser un ajuste fino sobre GSM8K con KTO y sin evaluación publicada, no hay evidencia de que generalice fuera del dominio matemático.
- Idiomas no confirmados: el identificador sugiere javanés, pero no hay documentación; el rendimiento en castellano es incierto.
- Contexto desconocido: sin datos sobre la ventana nativa, no se recomienda usarlo en tareas que requieran contexto largo.
- Sin benchmarks: no hay evidencia cuantitativa de calidad frente al modelo base ni frente a alternativas.
- Repositorio con 0 descargas y 0 likes: no hay señal de uso comunitario ni validación externa.
- Posible sobreajuste al dataset GSM8K: el nombre sugiere un entrenamiento muy focalizado, lo que puede degradar capacidades generales del modelo base.
- Fecha de creación futura (2026-12-10) en los metadatos: inconsistencia que conviene verificar antes de confiar en el artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r3
- Paper de KTO (referencia del algoritmo): no disponible en la información proporcionada
- Paper de GSM8K (referencia del dataset): no disponible en la información proporcionada
- Documentación de TRL: https://huggingface.co/docs/trl
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
