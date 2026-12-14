# SourceHat-Labs/Inkling-2-Mini-Derisked-EXL3-8.29bpw

## Resumen

Inkling-2-Mini-Derisked-EXL3-8.29bpw es una conversión cuantizada en formato EXL3 del modelo Blackfrost-AI/Inkling-2-Mini-Derisked, que a su vez deriva de Inkling 2 Mini de thinkingmachines. La conversión, publicada por SourceHat-Labs, no añade entrenamiento: parte de un checkpoint ya empaquetado en NVFP4 y MXFP8 mixtos y lo reempaqueta en EXL3 con precisión variable por capas. El resultado es un checkpoint de solo pesos (weight-only) de 27,4 GB con una precisión efectiva de 8,29 bits por peso (bpw).

La relevancia de esta ficha es acotada: se trata de un artefacto de cuantización de nicho, con 0 descargas y 0 likes en el momento de la consulta, pensado para un runtime específico consciente de Inkling. No es un modelo base ni una versión oficial; es una derivación técnica cuyo interés principal radica en el esquema de cuantización mixta y en los requisitos de despliegue. La información disponible sobre arquitectura, datos de entrenamiento, benchmarks y capacidades del modelo original es escasa en la model card, por lo que muchos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la model card; el tag `inkling2_loop` y la referencia a un "fixed three-pass decoder" sugieren un decodificador de tres pasadas con bucle, pero no se detalla |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado y no debe inferirse del tamaño de los pesos) |
| Parametros activos | No disponible (no se indica que sea MoE, aunque se mencionan "routed experts") |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 con precisión mixta: 8,0 bpw en expertos enrutados de capas 0-19 y 22-23; 4,0 bpw en capas 20-21; cabeza de salida en BF16 original; 8,291218 bpw efectivos |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (el modelo fuente añade además su Model Acceptable Use Policy) |
| Formato de pesos | safetensors (EXL3, weight-only; payload de tensores de 27.346.940.928 bytes) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo original más allá de referencias indirectas: el tag `inkling2_loop`, la mención a un "fixed three-pass decoder" y la existencia de "routed experts" en capas concretas. Esto apunta a un transformer con algún tipo de bucle o decodificación en varias pasadas y a un diseño con mezcla de expertos, pero no hay datos sobre número de capas totales, dimensión oculta, número de cabezas de atención ni mecanismo de atención. Tampoco se documenta si el modelo original incluye visión o audio, aunque la model card menciona que el runtime debe soportar "vision and native DSpark", lo que indica que el modelo tiene capacidades de visión y una función nativa denominada DSpark.

No hay información sobre datos de entrenamiento: número de tokens, composición del dataset, uso de RLHF, DPO u otras técnicas de alineación. La conversión EXL3 en sí no añade entrenamiento; parte de un checkpoint ya cuantizado en NVFP4 y MXFP8 mixtos y lo reempaqueta. La innovación técnica destacable de esta ficha es el esquema de cuantización por capas: 8,0 bpw en la mayoría de los expertos enrutados y 4,0 bpw en las capas 20-21, con la cabeza de salida mantenida en BF16. Este patrón sugiere que las capas 20-21 son menos sensibles a la cuantización agresiva, pero la model card no ofrece justificación empírica.

## Capacidades

- Generación de texto: capacidad esperada por ser un modelo de lenguaje, aunque no se documenta en la model card.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Visión: la model card indica que el runtime debe soportar "vision", por lo que el modelo parece tener capacidades multimodales de imagen, sin más detalle.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas está vacío).
- Capacidad especial: "native DSpark", una función nativa del modelo cuyo propósito no se describe en la información disponible.
- Decodificación en tres pasadas fijas ("fixed three-pass decoder"): característica arquitectónica del decodificador, no una capacidad de usuario final.

## Casos de uso

- Evaluación de esquemas de cuantización EXL3: este checkpoint sirve como caso de estudio para investigadores que comparan precisión mixta por capas (8,0 bpw frente a 4,0 bpw) en expertos enrutados, midiendo el impacto en calidad frente al checkpoint BF16/NVFP4 original.
- Despliegue en servidores con 48 GiB de VRAM: la model card indica como objetivo de servicio dos peticiones activas en 48 GiB, lo que lo hace adecuado para entornos de inferencia con GPU de gama alta y carga moderada.
- Despliegue en servidores con 64 GiB de VRAM: el objetivo declarado es de cuatro peticiones activas, útil para servicios internos con concurrencia baja.
- Integración en pipelines con runtime personalizado: al requerir un runtime consciente de Inkling (no carga en Transformers ni ExLlamaV3 estándar), encaja en proyectos que ya dispongan de ese runtime y quieran reducir huella de pesos.
- Investigación sobre decodificadores de múltiples pasadas: el "fixed three-pass decoder" lo convierte en un objeto de estudio para quienes analizan arquitecturas con bucle o pasadas repetidas.
- Pruebas de capacidades de visión en modelos cuantizados: si el runtime soporta visión, permite evaluar cómo afecta la cuantización EXL3 a tareas de imagen en un modelo con cabeza BF16 preservada.
- Benchmarking de DSpark: para equipos que investiguen la función nativa DSpark, este checkpoint ofrece una variante cuantizada para comparar latencia y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el payload de tensores es de 27,4 GB (27.346.940.928 bytes), por lo que se necesita al menos esa cantidad de memoria para los pesos, más overhead de activaciones y KV cache. La model card no ofrece mediciones de memoria CUDA.
- Objetivos de servicio declarados: dos peticiones activas en 48 GiB de VRAM y cuatro peticiones activas en 64 GiB de VRAM.
- GPU recomendadas: no se especifican modelos concretos; por capacidad de memoria, encajaría en GPU de 48 GiB o más (por ejemplo, A6000, L40S, A100 80GB, H100), pero es una inferencia a partir del tamaño, no un dato de la model card.
- ¿Cabe en consumer GPU? No hay datos oficiales. Con 27,4 GB de pesos, no cabría en GPU de 24 GB (RTX 3090/4090) sin offloading; en GPU de 32 GB o más podría ser posible, pero no está confirmado.
- Opciones de despliegue: requiere un runtime consciente de Inkling que soporte el decodificador de tres pasadas fijas, expertos EXL3, visión y DSpark nativo. Stock Transformers y ExLlamaV3 no cargan este pack directamente. El runtime no se incluye.
- Latencia y throughput estimados: no disponibles. La model card indica que las mediciones de servicio y evaluación emparejada son independientes de la publicación de pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Derisked-EXL3-8.29bpw (este) | No disponible | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas |
| Blackfrost-AI/Inkling-2-Mini-Derisked (modelo base) | No disponible | No disponible | Sin datos en esta ficha | Apache 2.0 (según fuente) | Hugging Face |
| thinkingmachines/Inkling-2-Mini (modelo original) | No disponible | No disponible | Sin datos en esta ficha | Apache 2.0 + Model Acceptable Use Policy | Hugging Face |

No se dispone de datos suficientes para comparar parámetros, contexto ni rendimiento con alternativas de la misma categoría. La comparativa se limita a la relación de derivación entre los tres checkpoints.

## Limitaciones y advertencias

- Checkpoint de solo pesos: no incluye runtime y no carga en Transformers ni ExLlamaV3 estándar; requiere un runtime específico consciente de Inkling.
- La model card advierte que las mediciones de servicio y evaluación emparejada son independientes de la publicación de pesos; no hay garantías de rendimiento publicadas.
- El recuento de parámetros del repo no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Licencia Apache 2.0, pero el modelo fuente añade su Model Acceptable Use Policy, que puede imponer restricciones adicionales al uso comercial; conviene revisarla antes de producción.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones de idioma.
- El modelo es una derivación no oficial de un tercero (SourceHat-Labs sobre Blackfrost-AI sobre thinkingmachines); no hay respaldo del autor original en esta ficha.
- Con 0 descargas y 0 likes, no hay evidencia comunitaria de funcionamiento ni soporte.
- La cuantización agresiva a 4,0 bpw en capas 20-21 puede degradar la calidad frente al checkpoint original, pero no hay datos que lo confirmen o desmientan.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/SourceHat-Labs/Inkling-2-Mini-Derisked-EXL3-8.29bpw
- Modelo base: https://huggingface.co/Blackfrost-AI/Inkling-2-Mini-Derisked
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
