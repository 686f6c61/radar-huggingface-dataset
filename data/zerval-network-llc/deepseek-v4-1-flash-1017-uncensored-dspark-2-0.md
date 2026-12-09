# Zerval-Network-LLC/DeepSeek-V4.1-Flash-1017-uncensored-DSpark-2.0

## Resumen

DeepSeek-V4.1-Flash-1017-uncensored-DSpark-2.0 es una versión local modificada del modelo DeepSeek-V4.1-Flash-1017, publicada por Zerval-Network-LLC. El autor describe el modelo como una variante "de calidad completa" del modelo base, sin rechazos (uncensored) y con capas repetidas ("looped layers") para recuperar la calidad del modelo original en la nube, manteniendo una velocidad aceptable en un DGX Spark. Está orientado a investigación y red-teaming.

El modelo se distribuye en formato safetensors con la librería transformers, cuenta con 74.449.111.890 parámetros totales según los datos reales del repositorio y ocupa 351,8 GB. La model card menciona una arquitectura MoE (mixture of experts) y cuantización de 2 bits en formato EXL3, aunque no se detallan los parámetros activos ni la longitud de contexto.

La información publicada es muy escasa: la model card es un texto breve que anuncia documentación adicional "tras las pruebas", sin datos de entrenamiento, benchmarks ni especificaciones completas. Esta ficha refleja únicamente lo disponible y marca como "no disponible" todo aquello que el autor no ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) según tags de la model card; detalles no disponibles |
| Parametros totales | 74.449.111.890 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit (formato EXL3, según tags) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como MoE y como una modificación del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017. El autor indica que ha aplicado "looped layers" (repetición de capas) para restaurar la calidad del modelo original en la nube y que el resultado funciona a velocidad aceptable en un DGX Spark local. No se especifica el número de capas repetidas, la configuración de expertos, el número de parámetros activos por token ni la estrategia de enrutamiento.

No hay información publicada sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre el proceso de eliminación de rechazos (uncensoring). Tampoco se detalla si el modelo se distribuye cuantizado a 2 bits EXL3 como único formato o si existen pesos en mayor precisión. Toda esta información figura como no disponible.

## Capacidades

- Generación de texto: el pipeline declarado es text-generation, con soporte en transformers.
- Investigación y red-teaming: las etiquetas del modelo lo orientan explícitamente a estos usos.
- Modo sin rechazos: el autor indica que el modelo elimina los rechazos del modelo base, lo que implica que responderá a peticiones que el modelo original rechazaría.
- Arquitectura MoE: según los tags, aunque no se detallan los expertos ni el enrutamiento.
- Soporte de tool calling / function calling: no disponible en la información publicada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Red-teaming de modelos: el modelo está etiquetado para este fin y permite probar la robustez de sistemas de moderación y salvaguardas frente a un modelo que no aplica rechazos.
- Investigación sobre alineación y seguridad: al ser una variante uncensored, sirve para estudiar el comportamiento de modelos sin capas de rechazo y comparar respuestas con el modelo base.
- Evaluación de técnicas de cuantización: al distribuirse en 2 bits EXL3, permite medir la degradación de calidad frente al modelo original en tareas controladas.
- Experimentación local en hardware compacto: el autor lo presenta como ejecutable en un DGX Spark, lo que lo hace útil para pruebas en entornos de un solo nodo con memoria unificada.
- Estudio de modificaciones arquitectónicas: las "looped layers" aplicadas por el autor son un caso de estudio sobre cómo la repetición de capas afecta a la calidad y la velocidad de inferencia.
- Pruebas de pipelines de transformers: al usar la librería transformers y safetensors, sirve para validar flujos de carga y generación en ese ecosistema.
- Generación de texto creativo sin restricciones: en entornos de investigación donde se requiere explorar salidas que el modelo base filtraría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 74.449.111.890 parámetros y cuantización de 2 bits, el peso teórico ronda los 18-19 GB, aunque el repositorio ocupa 351,8 GB, lo que sugiere que incluye pesos en mayor precisión además de la versión EXL3. La memoria necesaria para inferencia en 2 bits EXL3 sería aproximadamente 20-25 GB, sin contar caché KV; no disponible con precisión.
- GPU recomendadas: el autor menciona un DGX Spark como plataforma de ejecución. No se especifican otras GPU.
- GPU de consumo: no disponible. Por el tamaño del repositorio, no cabe en GPU de consumo de 24 GB en su formato completo; la variante 2 bits EXL3 podría ser viable en GPUs con 24-32 GB, pero no está confirmado.
- Opciones de despliegue: transformers (librería declarada). Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-uncensored-DSpark-2.0 | 74.449.111.890 | no disponible | MIT | Hugging Face (28 descargas) | Variante uncensored con looped layers y cuantización 2-bit EXL3 |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (modelo base) | no disponible en esta ficha | no disponible | no disponible | Hugging Face | Modelo original sin modificaciones; referencia de calidad |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Ausencia de documentación: la model card es un texto breve que anuncia documentación futura; no hay datos de entrenamiento, evaluación ni configuración técnica.
- Modelo uncensored: la eliminación de rechazos implica un riesgo elevado de generar contenido dañino, ilegal o inseguro; debe usarse exclusivamente en entornos de investigación controlados.
- Riesgo de alucinación: no cuantificado; sin benchmarks no puede estimarse la fiabilidad factual.
- Modificaciones no verificadas: las "looped layers" y el proceso de uncensoring no están documentados, por lo que la calidad real frente al modelo base es desconocida.
- Cuantización agresiva: los 2 bits EXL3 pueden degradar la calidad respecto a los pesos originales; no se han publicado comparativas.
- Idiomas: no se especifican los idiomas soportados.
- Contexto: no se especifica la longitud de contexto, lo que impide planificar su uso en tareas de contexto largo.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni asume responsabilidad sobre el comportamiento del modelo.
- Procedencia: el autor es un tercero (Zerval-Network-LLC) y no el desarrollador original de DeepSeek; la modificación no está avalada por DeepSeek.
- Adopción muy baja: 28 descargas y 0 likes en el momento de la consulta, sin retroalimentación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zerval-Network-LLC/DeepSeek-V4.1-Flash-1017-uncensored-DSpark-2.0
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Paper, blog, repositorio o demo adicionales: no disponible en la información proporcionada.
