# stardust-eques/llmjp42-pharma2b-ta-w1

## Resumen
`llmjp42-pharma2b-ta-w1` es un modelo experimental de lenguaje de 8.590 millones de parametros publicado por el usuario `stardust-eques` en Hugging Face. Se obtiene mediante fusion de modelos (model merging) con la tecnica de aritmetica de tareas, combinando tres fuentes: `llm-jp/llm-jp-4-8b-base`, `llm-jp/llm-jp-4.2-8b-thinking` y el checkpoint derivado `stardust-eques/llmjp4-pharma2b-hf`. Segun la model card, el objetivo declarado es disponer de una base para razonamiento en el ambito de la farmacia y posterior ajuste supervisado (SFT), no un modelo listo para produccion.

El modelo retiene la arquitectura y la plantilla de chat de la familia LLM-JP-4, siendo claramente un punto de partida para experimentacion en dominio farmaceutico. La model card advierte de forma explicita que no ha sido evaluado para uso clinico y que no existen afirmaciones de rendimiento clinico. Hay cierta incoherencia en el identificador: aunque el nombre indica "pharma2b", el checkpoint fusionado declara 8.590 millones de parametros, por lo que el dato de 2B del nombre no debe interpretarse como tamano real del modelo entregado.

Su relevancia actual es principalmente metodologica: documenta un flujo reproducible de fusion de checkpoints anclados a revisiones inmutables, con fusion en FP32 y almacenamiento en BF16, y deja claro que la validacion descansa en auditoria empirica posterior, no en la mera coincidencia de dimensiones de tensores.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia LLM-JP-4 (según tag `llama`, metadatos de transformers) |
| Parametros totales | 8.590.200.832 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no publicados en la model card; pesos en BF16, con compatibilidad esperada con cuantizaciones posteriores |
| Idiomas soportados | no disponibles |
| Licencia | no disponible en el Hub; se remite a las licencias upstream |
| Formato de pesos | safetensors (transformers) |
| Formato del repositorio | aproximadamente 17,2 GB |
| Metodo de fusion | task arithmetic (peso 1.0; thinking_density 1.0; cpt_density 1.0; normalize=false) |
| Precision de fusion | calculo en FP32, guardado en BF16 |
| Compatibilidad | endpoints-compatible / text-generation-inference |

## Arquitectura y entrenamiento
No hay un entrenamiento nuevo con datos de dominio documentado: el checkpoint se produce mediante `mergekit` con aritmetica de tareas sobre tres contribuciones. La fuente base es `llm-jp/llm-jp-4-8b-base` en la revision `eb7a6efc0e28d180ad1efb26a399f340042f51eb`; la contribucion de razonamiento procede de `llm-jp/llm-jp-4.2-8b-thinking` en la revision `505077473272386be3de44eea539cb3fbda72dc3`; y la contribucion de preentrenamiento continuado (CPT) en dominio farmaceutico procede de `stardust-eques/llmjp4-pharma2b-hf` en la revision `dc49bd9a04f127ca501c1edb1da131aa65176152`.

La model card describe los parametros exactos de la fusion en un bloque JSON: `method: task_arithmetic`, `weight: 1.0`, `thinking_density: 1.0`, `cpt_density: 1.0`, `normalize: false`. Tambien matiza que las variantes TIES estandar usan deltas de tarea normalizados, mientras que la variante "protect" preserva el delta completo de razonamiento antes del consenso de signos y desactiva la normalizacion; esta implementada es una variante experimental. Se asume un checkpoint original comun para todas las fuentes, pero se advierte de forma explicita que dimensiones de tensores iguales no demuestran ancestria compartida, lo que es relevante para interpretar el resultado de la fusion. El tokenizador del modelo de razonamiento, la plantilla de chat, los archivos Python personalizados y la configuracion de generacion se conservan.

No se documentan en la model card el numero de tokens de entrenamiento, la composicion del corpus de CPT ni el uso de RLHF o DPO; tampoco detalles de atencion o tecnicas de decodificacion especulativa. Si el modelo de origen conserva "etiquetas think" para el razonamiento, la ficha no aporta su comportamiento ni su fiabilidad.

## Capacidades
- Generacion de texto autoregresiva en una ventana de contexto de la familia LLM-JP-4 (longitud exacta no disponible).
- Razonamiento intermedio mediante la contribucion `llm-jp-4.2-8b-thinking`, aunque la model card no garantiza que emerja estable tras la fusion; puede conservar plantilla de chat y "etiquetas think" del modelo de razonamiento.
- Orientacion terminologica al dominio farmaceutico derivada del CPT de `llmjp4-pharma2b-hf`, sin validacion clinica publicada.
- Conversacion mediante plantilla de chat heredada (tag `conversational`).
- Integracion compatible con `text-generation-inference` y endpoints.
- Soporte de tool calling / function calling: no disponible en la documentacion.
- Soporte de agentes y razonamiento multi-paso: no documentado; la model card no ofrece evaluaciones.
- Capacidades multilingues: no documentadas; la familia LLM-JP-4 esta orientada al japones pero la ficha no lo confirma para este checkpoint.
- Capacidades de vision o audio: no disponible.

## Casos de uso
- Fase de investigacion para fusion de checkpoints en dominio especializado: el modelo sirve como referencia reproducible para explorar aritmetica de tareas entre base, razonamiento y CPT, anclada a revisiones inmutables.
- SFT posterior en texto farmaceutico: al incorporar CPT especifico y retener la configuracion de chat, puede usarse como punto de partida para ajuste supervisado con pares pregunta-respuesta y conjuntos de farmacologia o farmacia comunitaria.
- Generacion de datos sinteticos de dominio: puede emplearse en la elaboracion de borradores de explicaciones sobre farmacos y terminologia, siempre con revisión experta y sin uso directo en decisiones clinicas.
- Clasificacion y etiquetado de textos de farmacia en pipelines internos: reutilizable para generar etiquetas y resumenes de documentacion (fichas tecnicas, textos de formacion), aceptando su taxonomia y validandola manualmente.
- Evaluacion comparativa de fusiones: como variante experimental frente a checkpoints sin fusion o con parametros TIES distintos, dentro de un banco interno de evaluaciones de razonamiento.
- Demostraciones de endpoints o inferencia compatible con TGI: el tag `endpoints_compatible` permite probar el modelo en entornos gestionados para experimentos de prompting y chat.
- Prototipos de asistente conversacional de formacion: respuestas de apoyo a personal de farmacia en contextos de aprendizaje, con registro de la plantilla de chat, sin compromiso de exactitud.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 17-18 GB solo para pesos, mas margen para KV cache; con contexto largo el requisito crece de forma proporcional a la longitud efectiva.
- Cuantizacion INT8: alrededor de 9-10 GB de pesos; cuantizacion de 4 bits: alrededor de 5-6 GB, ambos con margen para activaciones y KV cache relacionado con el contexto.
- GPUs recomendadas: A100 40/80 GB y H100 80 GB para despliegues con contexto largo y batching; RTX 4090 (24 GB) viable en BF16 para contexto moderado o en cuantizaciones de 8/4 bits.
- Consumer GPU: cabe en GPUs de 24 GB en BF16 con contexto limitado; en 16 GB solo con cuantizacion; en 12 GB o menos, cuantizacion de 4 bits y contextos cortos.
- Opciones de despliegue: transformers nativo (formato safetensors), `text-generation-inference` por compatibilidad declarada; conversiones a GGUF para llama.cpp/Ollama no estan publicadas en el repositorio y dependen de herramientas externas.
- La model card no publica cifras de latencia ni de throughput; no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `stardust-eques/llmjp42-pharma2b-ta-w1` | 8,59 B | no disponible | sin benchmarks publicados | no disponible en el Hub (remite a upstream) | Hugging Face, 0 descargas, 0 likes |
| `llm-jp/llm-jp-4-8b-base` | 8 B (familia) | no disponible | no disponible en esta ficha | no disponible | Hub |
| `llm-jp/llm-jp-4.2-8b-thinking` | 8 B (familia) | no disponible | no disponible en esta ficha | no disponible | Hub |
| `stardust-eques/llmjp4-pharma2b-hf` | no disponible (nombre sugiere 2 B) | no disponible | no disponible | no disponible | Hub |

La comparativa cuantitativa no es posible con los datos de esta ficha: no hay tablas de benchmarks ni de licencias para ninguna de las variantes.

## Limitaciones y advertencias
- La model card indica de forma explicita que el modelo es experimental, no evaluado para uso clinico y sin afirmaciones de rendimiento clinico. No debe utilizarse en decisiones medicas, de prescripcion o de farmacovigilancia.
- Riesgo de alucinacion elevado en dominio farmaceutico: la fusion no aporta garantias de exactitud y el CPT subyacente no tiene validacion documentada.
- Incoherencia entre el identificador "pharma2b" y el tamano declarado de 8,59 B: verificar siempre el checkpoint y el tokenizador antes de integrarlo.
- La fusion asume ancestria comun de checkpoints y la propia model card advierte que dimensiones de tensor identicas no prueban dicha ancestria; el comportamiento resultante de razonamiento y CPT puede degradarse.
- Se conserva la plantilla de chat y los archivos Python personalizados del modelo de origen; esto implica dependencia de codigo remoto y de confianza en el repositorio upstream.
- No se documentan idiomas soportados ni contexto; no asumir cobertura multilingue ni ventanas largas sin una evaluacion propia.
- Licencia y condiciones de atribucion: no disponibles en el Hub; la model card remite a las licencias de los modelos upstream, por lo que el uso comercial debe verificarse caso por caso.
- Estado del repositorio recien publicado en el momento de la ficha, con 0 descargas y 0 likes: sin evidencia de uso o validacion comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/stardust-eques/llmjp42-pharma2b-ta-w1
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4-8b-base
- Modelo de razonamiento: https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking
- Checkpoint CPT farmaceutico: https://huggingface.co/stardust-eques/llmjp4-pharma2b-hf
- Revision base: eb7a6efc0e28d180ad1efb26a399f340042f51eb
- Revision thinking: 505077473272386be3de44eea539cb3fbda72dc3
- Revision cpt: dc49bd9a04f127ca501c1edb1da131aa65176152
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion proporcionada.
