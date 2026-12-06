# Zerval-Network-LLC/DeepSeek-V4.1-Flash-1017-uncensored-GB10-1.75

## Resumen

DeepSeek-V4.1-Flash-1017-uncensored-GB10-1.75 es una versión local modificada del modelo DeepSeek-V4.1-Flash-1017, publicada por Zerval-Network-LLC. Se trata de un ajuste orientado a eliminar los mecanismos de rechazo (refusal) del modelo original y a optimizar su ejecución en hardware local DGX Spark mediante una técnica de capas en bucle (looped layers) que, según el autor, recupera la calidad del modelo en la nube manteniendo una velocidad aceptable. El resultado es un modelo de arquitectura MoE (mixture of experts) con aproximadamente 65.950 millones de parámetros totales y un tamaño de repositorio de 334,8 GB.

El modelo se distribuye bajo licencia MIT y está etiquetado como "uncensored", "research" y "red-team", lo que indica que su uso previsto es la investigación en seguridad, las pruebas de robustez y el análisis de comportamiento de modelos sin restricciones de alineamiento. La model card es extremadamente escueta y el autor anuncia documentación adicional pendiente de publicación tras las pruebas.

La relevancia de esta ficha radica en que documenta un artefacto de nicho: una variante sin censura de un modelo base propietario (DeepSeek-V4.1-Flash-1017), con modificaciones arquitectónicas no estándar y un soporte declarado para EXL3 y endpoints compatibles. Al no haber benchmarks publicados ni documentación técnica detallada, la mayor parte de las especificaciones deben tratarse con cautela y verificarse empíricamente antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer, con modificaciones de capas en bucle (looped layers); tag `dspark` |
| Parametros totales | 65.948.765.010 (~65,95 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (tag `exl3`); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1017 |
| Tamano del repositorio | 334,8 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura de mezcla de expertos (MoE) derivada de DeepSeek-V4.1-Flash-1017, con un total de 65.948.765.010 parámetros. El autor menciona explícitamente el uso de "looped layers" (capas en bucle), una modificación que reutiliza bloques de la red varias veces para incrementar la profundidad efectiva sin aumentar el número de parámetros, y que según la model card sirve para "restaurar la calidad a niveles de la nube" manteniendo velocidad en un DGX Spark. El tag `dspark` sugiere una integración específica con el ecosistema DGX Spark.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otro tipo de alineamiento. El ajuste "uncensored" implica la eliminación o modificación del comportamiento de rechazo del modelo base, pero el autor no documenta la metodología empleada (fine-tuning, ablación de direcciones de rechazo, edición de pesos, etc.). Tampoco se detalla el proceso de cuantización a EXL3 ni las métricas de degradación asociadas. Toda la información técnica más allá de los parámetros totales y el tamaño del repo debe considerarse no verificada.

## Capacidades

- Generación de texto en modo conversacional y de completado, según el pipeline `text-generation`.
- Razonamiento y generación de código: capacidades heredadas del modelo base DeepSeek-V4.1-Flash-1017, si bien no se documentan evaluaciones específicas.
- Comportamiento sin rechazo (uncensored): el modelo está diseñado para no negarse a responder peticiones que el modelo base rechazaría, lo que lo hace adecuado para investigación en seguridad y red-teaming.
- Soporte de endpoints compatibles (tag `endpoints_compatible`), lo que sugiere integración con APIs tipo OpenAI.
- Soporte de cuantización EXL3 para despliegue eficiente en memoria.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Tool calling, function calling, agentes y modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo permite generar respuestas que el modelo base rechazaría, lo que facilita la construcción de conjuntos de datos adversarios y la evaluación de clasificadores de contenido y filtros de seguridad en pipelines de moderación.
- Investigación sobre alineamiento y rechazo: al ser una variante sin censura de un modelo conocido, permite estudiar empíricamente qué comportamientos cambian al eliminar el refusal y cómo afecta a la coherencia y utilidad de las respuestas.
- Pruebas de robustez de sistemas de moderación: se puede usar como generador de contenido límite para validar que los clasificadores de toxicidad y los guardarraíles de producción detectan correctamente las salidas no deseadas.
- Despliegue local en DGX Spark: el autor indica que el modelo está optimizado para ejecutarse localmente en un DGX Spark con velocidad aceptable, lo que lo hace útil para laboratorios que necesitan inferencia privada sin depender de la nube.
- Generación de datos sintéticos para investigación: en entornos controlados, puede emplearse para producir corpus de texto diverso y sin restricciones temáticas que sirvan para entrenar o evaluar otros modelos.
- Experimentación con cuantización EXL3: el tag `exl3` permite estudiar el impacto de esta cuantización en la calidad de un modelo MoE de ~66B, comparando salidas frente a los pesos originales.
- Integración vía endpoints compatibles: el tag `endpoints_compatible` facilita probar el modelo detrás de una API estilo OpenAI en entornos de investigación, sin reescribir clientes existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de ~66B parámetros en FP16 requiere del orden de 130-135 GB de VRAM solo para pesos; en cuantizaciones de 4 bits podría reducirse a ~35-40 GB, pero el autor no confirma estos valores.
- El repositorio ocupa 334,8 GB, lo que sugiere que incluye pesos en precisión alta además de posibles variantes cuantizadas.
- GPU recomendadas: el autor menciona explícitamente el DGX Spark (hardware con memoria unificada de gran capacidad) como plataforma objetivo. Para GPUs discretas, no hay recomendaciones publicadas; por tamaño, sería necesario al menos una A100 80GB o H100 80GB en FP16, o varias GPUs en paralelo.
- ¿Cabe en GPU consumer? No hay datos oficiales. En FP16 no cabría en ninguna GPU consumer actual; con cuantización agresiva (4 bits) podría ser viable en una RTX 4090 de 24 GB solo si los parámetros activos y el offloading lo permiten, algo no confirmado.
- Opciones de despliegue: transformers (librería declarada), EXL3 (cuantización soportada) y endpoints compatibles. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-uncensored-GB10-1.75 | ~65,95B (MoE) | no disponible | MIT | Variante sin censura, optimizada para DGX Spark, con looped layers |
| DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | no disponible | Modelo original de DeepSeek; referencia de calidad y comportamiento alineado |
| Otras variantes uncensored de modelos ~70B | variable | variable | variable | No se dispone de datos verificables para comparar parámetros, contexto ni rendimiento |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoría. Los datos del modelo base DeepSeek-V4.1-Flash-1017 no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": no incorpora los mecanismos de rechazo del modelo base, por lo que puede generar contenido dañino, ilegal o éticamente problemático. Su uso debe restringirse a entornos de investigación controlados.
- Documentación mínima: la model card es un borrador y el autor anuncia documentación pendiente; no hay metodología publicada sobre el proceso de eliminación de rechazo ni sobre las looped layers.
- Sin benchmarks: no hay evaluaciones de calidad, seguridad ni rendimiento que permitan validar las afirmaciones del autor sobre "calidad a niveles de la nube".
- Sesgos conocidos: no documentados; al derivar de un modelo base no identificado en detalle, los sesgos del original probablemente persisten o se amplifican al eliminar el refusal.
- Riesgo de alucinación: no cuantificado; al no haber evaluaciones, se desconoce si las modificaciones arquitectónicas afectan a la fidelidad factual.
- Idiomas: no declarados; no se puede garantizar un rendimiento multilingüe adecuado.
- Licencia MIT: permite uso comercial, pero el usuario asume toda la responsabilidad legal y ética sobre las salidas del modelo, especialmente al tratarse de una variante sin censura.
- Repositorio de 334,8 GB: requiere almacenamiento considerable y un proceso de descarga y carga lento.
- Sin descargas ni likes: el modelo no tiene validación por parte de la comunidad, lo que incrementa el riesgo de artefactos defectuosos o no reproducibles.
- Compatibilidad: solo se confirma transformers y EXL3; el soporte de otros runtimes no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/Zerval-Network-LLC/DeepSeek-V4.1-Flash-1017-uncensored-GB10-1.75
- Modelo base (referencia): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
