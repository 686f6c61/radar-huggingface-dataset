# satgojo/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado bajo el identificador `satgojo/Qwen4-35B-A3B`, que sigue la arquitectura Qwen4 de la familia Qwen. Combina un transformer híbrido con capas de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), junto con una mezcla de expertos (MoE) de 256 expertos y 8+1 activados, más un módulo de predicción multi-token (MTP) y embeddings de n-gramas. El modelo declara 35B de parámetros activos sobre un total nominal de 35B más 20B de embeddings de n-gramas y 2B de MTP; el recuento real de pesos en safetensors asciende a 56.823.261.843 parámetros.

La propuesta central es la eficiencia en inferencia de secuencias largas: la ventana de contexto nativa alcanza 1.048.576 tokens, con una huella de caché reducida gracias a la atención lineal y dispersa, y un diseño orientado a cargas agénticas de largo horizonte. El modelo se distribuye en formato Transformers (safetensors) y es compatible con motores de servicio como vLLM, SGLang y TokenSpeed, además de ofrecerse a través de la API Qwen Cloud bajo el nombre `qwen4-35b-a3b`.

Es relevante ahora porque la serie Qwen4 llega al ecosistema abierto tras el lanzamiento de Qwen4-Max, trasladando técnicas de la arquitectura frontier (atención híbrida, MTP, embeddings de n-gramas) a un modelo que puede autoalojarse. La licencia Apache 2.0 facilita su adopción comercial, aunque conviene señalar que el repositorio no incluye información sobre idiomas soportados ni resultados de benchmarks en formato textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), MoE, MTP y embeddings de n-gramas |
| Parametros totales | 56.823.261.843 (recuento real en safetensors); nominal: 35B activos + 20B n-gram embedding + 2B MTP |
| Parametros activos | 3B (35B con 3B activados, según model card) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

Otros datos de arquitectura recogidos en la model card: dimensión oculta 2048, 40 capas, layout oculto 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)), token embedding de 248.320 (con padding), n-gram embedding de 10.000.000 (bigramas/trigramas en la capa 2), 256 expertos con 8 enrutados + 1 compartido y dimensión intermedia de experto 512, Gated Residual con 4 ramas y rango de cuello de botella 256, y MTP de 1 capa entrenado con múltiples pasos.

## Arquitectura y entrenamiento

El modelo es un transformer causal con codificador de visión, entrenado en dos etapas (pre-entrenamiento y post-entrenamiento). La columna vertebral alterna bloques de Gated DeltaNet (atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128) y bloques de Qwen Sparse Attention (16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de 64 dimensiones, indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, presupuesto de 512 bloques o 2048 tokens). Cada bloque va seguido de una capa MoE de 256 expertos.

La innovación principal es la combinación de atención lineal y dispersa para reducir el coste de caché y acelerar la inferencia en secuencias largas, habilitando el contexto nativo de 1.048.576 tokens. A ello se suman los embeddings de n-gramas (bigramas y trigramas en la capa 2), que mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador, y un módulo MTP de una capa entrenado con múltiples pasos que acelera la generación. La model card indica que el módulo MTP se actualizó el 2026/12/07 para mejorar la velocidad de generación sin cambiar los pesos principales. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de propósito general en un modelo causal con codificador de visión.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), incluyendo tareas visuales como interpretación de gráficos (la model card menciona ChartoGraphy con `min_pixels` de 4096×32×32).
- Capacidades agénticas de largo horizonte: la model card destaca mejoras sustanciales en tareas que exigen entrega sostenida a lo largo del tiempo y en eficiencia de tokens (menos rondas de interacción y razonamiento más conciso).
- Codificación orientada a entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Soporte de tool calling y function calling: la API oficial Qwen Cloud incluye herramientas integradas, y el modelo se sirve con motores compatibles con flujos agénticos (SGLang, vLLM, TokenSpeed).
- Razonamiento multi-paso y modos de esfuerzo: la model card menciona niveles de esfuerzo de razonamiento claramente separados y mayor eficiencia de tokens.
- Capacidades multilingües: no disponible (la model card no detalla idiomas).
- Modo de pensamiento: la model card alude a "thinking" más conciso por nivel de esfuerzo, sin detallar etiquetas específicas.

## Casos de uso

- Asistencia agéntica de largo horizonte: el modelo puede mantener tareas de conocimiento prolongadas con contexto de hasta 1.048.576 tokens, lo que permite conservar historial extenso, documentos y resultados intermedios sin truncar, reduciendo rondas de interacción.
- Análisis de documentos extensos y multimodal: con su codificador de visión y ventana de un millón de tokens, puede procesar informes con gráficos, tablas e imágenes y responder preguntas sobre ellos en una sola pasada.
- Desarrollo frontend y creativo: la model card destaca su rendimiento en frontend, 3D y desarrollo de videojuegos con herramientas profesionales; encaja en pipelines que generan código y artefactos visuales asistidos por tool calling.
- Automatización de flujos de trabajo profesionales: la evaluación Work360 de la model card apunta a flujos industriales y profesionales; el modelo puede orquestar pasos multi-etapa con herramientas externas en entornos de producción.
- Servicio autoalojado de alto rendimiento: al ser compatible con vLLM, SGLang y TokenSpeed y tener solo 3B de parámetros activos, es adecuado para despliegues con throughput alto y coste controlado en una infraestructura propia.
- Atención al cliente y asistentes conversacionales multi-turno: el contexto largo y la eficiencia de caché permiten mantener conversaciones prolongadas con historial completo y menor coste por turno.
- Evaluación de gráficos y datos visuales: el soporte de ChartoGraphy con `min_pixels` configurable sugiere uso en extracción y razonamiento sobre visualizaciones de datos.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados (`score.png`) pero no presenta los valores en formato textual. Los benchmarks citados son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA (fuente: Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark interno) y ChartoGraphy. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud, el repositorio ocupa 113,7 GB en safetensors (probablemente en BF16/FP16), por lo que la inferencia en precisión completa requiere varios aceleradores; con cuantización a 8 bits o 4 bits el requisito se reduce considerablemente, aunque no se publican cifras oficiales.
- GPU recomendadas: no disponible. La model card no detalla GPU concretas; dado el tamaño de pesos, los despliegues en precisión completa requerirían GPUs de centro de datos (A100, H100, H200) repartidas en varios dispositivos.
- ¿Cabe en GPU de consumo? No hay datos oficiales. Por el volumen de pesos, no es esperable que quepa en una única GPU de consumo en precisión completa; con cuantización agresiva podría ser viable en GPUs de gama alta con suficiente VRAM, pero es una estimación no confirmada.
- Opciones de despliegue: Transformers, vLLM, SGLang, TokenSpeed y la API gestionada Qwen Cloud. La model card recomienda las versiones más recientes de cada framework para garantizar compatibilidad y rendimiento.
- Latencia y throughput: no disponibles. La model card afirma mejoras de velocidad por la actualización del módulo MTP y por la arquitectura de atención híbrida, pero no publica cifras.

## Comparativa con modelos similares

No se dispone de datos verificables de modelos comparables en la información proporcionada. La model card menciona Qwen4-Max como modelo insignia de la misma serie (ultra-esparso, orientado a aplicaciones agénticas de largo horizonte) y Qwen3.8-Flash-Next como predecesor de la arquitectura, pero no incluye especificaciones numéricas de estos modelos que permitan una comparación rigurosa. Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos específicos.
- Riesgo de alucinación: no cuantificado en la información disponible; como modelo generativo, es esperable, pero no hay evaluación publicada.
- Limitaciones de contexto o idioma: el contexto es de 1.048.576 tokens, pero no se detallan limitaciones de idioma ni cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos de los componentes de terceros y de la API Qwen Cloud si se usa el servicio gestionado.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo día (2026-12-12), lo que sugiere que se trata de una publicación reciente o de un espejo comunitario; conviene verificar la procedencia de los pesos antes de desplegarlos. La model card no incluye resultados numéricos de benchmarks ni especificaciones de cuantización, y el rendimiento de inferencia varía significativamente entre frameworks según el propio autor.
- El identificador del autor (`satgojo`) no coincide con una organización oficial de Qwen, por lo que la autoría y la integridad de los pesos deben validarse de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/satgojo/Qwen4-35B-A3B
- Qwen Cloud (modelo `qwen4-35b-a3b`): https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
