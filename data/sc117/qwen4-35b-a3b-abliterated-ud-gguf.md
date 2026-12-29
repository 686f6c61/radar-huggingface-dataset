# SC117/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

SC117/Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantización dinámica en formato GGUF (Unsloth Dynamic, "UD") de un modelo Qwen4 de 35.000 millones de parámetros totales con 3.000 millones activos por token (arquitectura MoE), sometido a un proceso de "abliteration" para eliminar total o parcialmente la alineación de seguridad del modelo original. El trabajo lo publica el usuario SC117 a partir del checkpoint cuantizado unsloth/Qwen4-35B-A3B-GGUF, que actúa como modelo base, y se distribuye con licencia Apache-2.0.

La ficha se publica en formato GGUF para su uso con llama.cpp y la familia de herramientas derivadas (Ollama, LM Studio, etc.), e incluye la totalidad de los 12 niveles de cuantización ("tiers") más un adaptador LoRA P3. La pipeline declarada es image-text-to-text y los idiomas soportados según la model card son inglés y chino.

Su relevancia actual reside en tres factores: el tamaño activo reducido (A3B) permite inferencia MoE con coste de cómputo relativamente bajo pese a los 35B totales; la versión "abliterated" está orientada a red-teaming, análisis de seguridad y evaluación de salvaguardas; y el enchufe directo con llama.cpp facilita despliegues locales. No obstante, la información pública disponible sobre el modelo original Qwen4 y sobre benchmarks es muy escasa, por lo que muchos datos de esta ficha figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; detalles de capas y expertos no disponibles |
| Parametros totales | 35.000 millones (35B), segun nomenclatura del ID; no verificado |
| Parametros activos | 3.000 millones (3B) por token, segun nomenclatura del ID |
| Longitud de contexto | no disponible (la model card etiqueta el modelo como "long-context" sin cifras) |
| Tipos de cuantizacion | GGUF dinámico Unsloth (UD) con 12 niveles o "tiers"; nombres y bits exactos por nivel no disponibles; incluye adaptador LoRA P3 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); cuantizaciones dinámicas UD |

Datos adicionales: repositorio de 668,7 GB; pipeline `image-text-to-text`; 12.236.714 descargas y 2.160 "likes" en el momento de la consulta; creado el 2026-12-04 y actualizado el 2026-12-28.

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos de 35B parámetros totales con 3B activos por token, lo que implica que solo una fracción de los expertos se activa en cada paso de inferencia. Las etiquetas de la model card confirman las categorías MoE, mixture-of-experts, long-context, reasoning y lora, además de la relación `quantized` respecto a su base `unsloth/Qwen4-35B-A3B-GGUF`. No se dispone de información detallada sobre el número de expertos, el ratio de activación, la dimensión de las capas o el mecanismo de enrutamiento del modelo original Qwen4.

El modificador "abliterated" indica que se aplicó una técnica de abliteración (normalmente ortogonalización de direcciones de rechazo en las matrices de pesos) para eliminar o atenuar los mecanismos de rechazo de contenido. La card etiqueta asimismo "tensor-transplant" y "lora", lo que sugiere una reconstrucción o trasplante de tensores combinada con un adaptador LoRA para reproducir el comportamiento abliterado tras la cuantización. No se documentan detalles del dataset de entrenamiento, número de tokens, fases de RLHF/DPO ni proceso de cuantización más allá del nombre "UD" (Unsloth Dynamic).

## Capacidades

- Generación de texto y razonamiento multi-paso, según las etiquetas "reasoning" y "long-context".
- Capacidad de visión/entrada de imágenes, deducida del pipeline `image-text-to-text` de Hugging Face.
- Soporte multilingüe limitado a inglés y chino (en, zh).
- Cuantización dinámica para ejecución local vía llama.cpp y ecosistema GGUF.
- Comportamiento sin alineación de seguridad ("uncensored", "abliterated") diseñado para red-teaming y evaluación de salvaguardas.
- No se confirma en la información disponible la presencia de tool calling, function calling o modo "thinking"; la model card menciona etiquetas think únicamente como posible mecanismo de razonamiento indirecto por las etiquetas "reasoning" y "long-context".

## Casos de uso

- Evaluación de salvaguardas y red-teaming: el modelo se presta a analizar respuestas de un sistema sin alineación de seguridad y compararlas con el modelo Qwen4 original, útil para auditorías de filtros de contenido y pruebas de robustez.
- Investigación en abliteración y mecánica interpretable: permite estudiar cómo la ortogonalización de direcciones de rechazo afecta a la calidad del modelo y qué trade-offs introduce, sirviendo de referencia reproducible en GGUF.
- Despliegues locales con recursos moderados: al ser MoE con 3B activos, se puede ejecutar en estaciones de trabajo con llama.cpp o Ollama, aunque la VRAM concreta dependa del tier cuantizado elegido.
- Aplicaciones de visión y texto: su pipeline image-text-to-text permite tareas de descripción de imágenes o razonamiento sobre capturas, siempre que el usuario acepte la ausencia de salvaguardas.
- Experimentación con cuantizaciones dinámicas: los 12 tiers permiten comparar precisión vs. tamaño para el mismo modelo y elegir el punto de equilibrio en función del hardware.
- Generación de código y texto en contextos no restringidos: al no existir rechazo automático, encaja en pipelines experimentales donde las restricciones de seguridad gestionan por otra capa (filtros externos, revisión humana).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión. Al ser MoE con 35B totales y sólo 3B activos, la inferencia recorre los expertos activados, pero el modelo completo debe caber en memoria. Para una cuantización Q4 típica de 35B se espera un rango aproximado de 18-24 GB, aunque el dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, serían candidatas tarjetas con 24 GB o más (RTX 4090, RTX 5090, A6000, A100, H100), pero es una estimación no documentada.
- Compatibilidad con GPU de consumo: depende del tier GGUF elegido; los tiers más agresivos podrían caber en 16-24 GB, dato no confirmado.
- Opciones de despliegue: llama.cpp y cualquier runtime compatible con GGUF (Ollama, LM Studio, KoboldCpp, text-generation-webui con backend llama.cpp), más los adaptadores LoRA publicados (P3).
- Latencia y throughput: no disponibles.
- Nota: la regla de Hugging Face indica que el recuento de parámetros no está verificado y no se debe inferir el tamaño de los pesos ni la VRAM a partir él; por tanto las cifras anteriores son orientativas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B / 3B (MoE) | no disponible | Apache-2.0 | Versión abliterated en GGUF UD con 12 tiers y LoRA P3 |
| unsloth/Qwen4-35B-A3B-GGUF | 35B / 3B (MoE) | no disponible | Apache-2.0 (según base) | Modelo base cuantizado, con alineación de seguridad original |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B / 3B (MoE) | no disponible | Apache-2.0 | Variante GSQ-RCO del mismo proceso de abliteración |
| SC117/Qwen4-35B-A3B-abliterated-Strata | 35B / 3B (MoE) | no disponible | Apache-2.0 | Variante Strata de la misma familia abliterada |
| SC117/Qwen4-35B-A3B-abliterated-Basalt | 35B / 3B (MoE) | no disponible | Apache-2.0 | Variante Basalt de la misma familia |
| SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B / 3B (MoE) | no disponible | Apache-2.0 | Variante "Swift" de la familia |

Comparativa frente a otros modelos externos (familia Qwen3 MoE, Mixtral, DeepSeek, Gemma MoE, etc.): no disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: elimina o reduce filtros de rechazo del modelo original. Puede generar contenido dañino, ilegal o sensible sin aviso; se recomienda no usarlo en producción de cara al público sin capas de moderación externas.
- Riesgo elevado de alucinación y degradación de calidad tras la abliteración: la modificación de tensores de rechazo puede afectar a razonamiento general y factualidad, aunque no se publican benchmarks que lo cuantifiquen.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni evaluado.
- Longitud de contexto declarada de forma cualitativa ("long-context") sin cifra publicada; los límites reales son desconocidos.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base se publica como cuantización de un checkpoint de terceros (Qwen4); conviene revisar la licencia original del modelo fuente antes de utilizarlo en producción.
- En materia de alineación, responsabilidad legal y cumplimiento normativo (p. ej. EU AI Act), el uso de un modelo sin salvaguardas en contextos empresariales requiere evaluación de riesgo documentada.
- El recuento de parámetros no está verificado y la VRAM exacta depende del tier cuantizado concreto; no se garantiza un funcionamiento correcto sin pruebas locales.
- El tamaño del repo (668,7 GB) implica que almacena todos los tiers a la vez; descargar el repositorio completo no es necesario para el uso individual de un tier.

## Enlaces

- Hugging Face: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
- Perfil del autor: https://huggingface.co/SC117

No se han encontrado papers, blogs oficiales ni demos adicionales en la información proporcionada.
