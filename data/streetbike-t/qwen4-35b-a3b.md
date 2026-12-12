# streetbike-T/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado por el equipo Qwen (Alibaba) bajo licencia Apache 2.0. Se trata de un modelo de mezcla de expertos (MoE) de la familia Qwen4, diseñado para inferencia eficiente en despliegues autoalojados. El modelo combina 35.000 millones de parámetros en el language model con 3.000 millones activados por token, a los que se suman 20.000 millones de parámetros de n-gram embeddings y 2.000 millones correspondientes al módulo de predicción multi-token (MTP), lo que eleva el total real a 56.823.261.843 parámetros según los safetensors del repositorio.

La arquitectura Qwen4 se apoya en una hibridación de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), con el objetivo de reducir el coste computacional y la huella de caché en secuencias largas. Esto le permite ofrecer una ventana de contexto nativa de 1.048.576 tokens. El modelo está orientado a tareas agénticas de horizonte largo, generación de código, desarrollo frontend, modelado 3D y flujos de trabajo profesionales que requieren múltiples pasos e interacción con herramientas.

El pipeline declarado es image-text-to-text, por lo que admite entradas multimodales de imagen y texto. El repositorio, alojado por el usuario streetbike-T, contiene pesos en formato Transformers (safetensors) y es compatible con motores de servicio como vLLM, SGLang y TokenSpeed. El modelo no registra descargas ni valoraciones en el momento de la consulta, y la model card no detalla la composición del dataset de entrenamiento ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador de visión |
| Parametros totales | 56.823.261.843 (35B language model + 20B n-gram embedding + 2B MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo emplea un layout de 40 capas organizado en 10 bloques de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. La dimensión oculta es de 2048. Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, dimensión de RoPE de 64 y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto de 512. Incorpora además un residual con compuerta de 4 ramas y rango de cuello de botella 256.

El vocabulario de salida y de embedding es de 248.320 tokens (con padding). La innovación principal es la inclusión de n-gram embeddings (bigramas y trigramas en la capa 2) con 10 millones de entradas, que mejoran la calidad del modelo sin coste adicional de cómputo ni memoria de acelerador. El módulo MTP de 1 capa, entrenado con múltiples pasos, acelera la generación mediante decodificación especulativa. La model card indica que el modelo ha pasado por pre-entrenamiento y post-entrenamiento, pero no especifica el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso con distintos niveles de esfuerzo de pensamiento (etiquetas think), según la model card.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante codificador de visión.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de horizonte largo: ejecución sostenida de tareas con múltiples rondas de interacción y uso de herramientas.
- Soporte de tool calling y function calling, con herramientas integradas en el servicio oficial Qwen Cloud.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso por ronda.
- Contexto largo nativo de 1M tokens para documentos extensos y conversaciones prolongadas.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales extensos gracias a su ventana de 1.048.576 tokens, manteniendo el contexto de toda la relación con el cliente sin truncamientos.
- Generación de código en producción: su soporte de tool calling y su orientación a tareas agénticas permiten integrarlo en pipelines de CI/CD para revisión de código, generación de tests y corrección automática de errores.
- Desarrollo frontend asistido: la model card destaca su rendimiento en entregables visuales y creativos, por lo que encaja en flujos de generación de interfaces y componentes web a partir de descripciones o capturas de imagen.
- Agentes autónomos de investigación: con 1M de contexto y capacidades multi-paso, puede procesar corpus documentales completos, sintetizar información y ejecutar secuencias de consultas con herramientas externas.
- Análisis de documentos con imágenes: al aceptar entradas image-text-to-text, sirve para extraer información de informes escaneados, gráficos y diagramas combinados con texto.
- Asistente de productividad profesional: la model card menciona benchmarks propios de flujos de trabajo industriales y profesionales (Work360), lo que lo sitúa para automatizar tareas de conocimiento sostenidas.
- Modelado 3D y desarrollo de juegos: puede asistir en la generación de scripts y assets dentro de herramientas profesionales, según las capacidades declaradas por el autor.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero no proporciona los valores numéricos en texto. Los benchmarks citados son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA (fuente: Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark interno) y ChartoGraphy. No se han publicado los valores numéricos en la información disponible, por lo que no se presenta tabla comparativa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 113,7 GB en safetensors, lo que da una referencia del peso en precisión original.
- GPU recomendadas: no disponible. La model card recomienda motores de servicio como SGLang, vLLM y TokenSpeed para cargas de producción y alto throughput.
- Compatibilidad con GPU de consumo: no disponible. Con 3B de parámetros activos y arquitectura MoE, el modelo está diseñado para inferencia eficiente, pero no se especifican requisitos mínimos.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed, según la model card.
- Latencia y throughput estimados: no disponible. La model card menciona que el módulo MTP actualizado mejora la velocidad de generación, sin cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento numéricos ni de especificaciones de modelos comparables en la información proporcionada. Se indica a continuación una comparación estructural con alternativas de la misma categoría (MoE de tamaño medio con capacidades agénticas), limitada a los datos disponibles:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B (incl. n-gram y MTP) | 3B | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta en la model card; como modelo generativo, es inherente y debe mitigarse con verificación externa en producción.
- Limitaciones de contexto o idioma: la ventana es de 1M tokens, pero no se especifican los idiomas soportados ni su calidad relativa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del servicio Qwen Cloud si se utiliza la API oficial.
- El repositorio no registra descargas ni valoraciones, y el autor es un usuario individual (streetbike-T), no el equipo oficial de Qwen; conviene verificar la procedencia de los pesos antes de usarlos en producción.
- La model card no detalla la composición del dataset de entrenamiento ni los procesos de alineación (RLHF/DPO), lo que limita la evaluación de riesgos.
- Los benchmarks se presentan solo como imagen, sin valores numéricos verificables en texto.

## Enlaces

- Hugging Face: https://huggingface.co/streetbike-T/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Overview del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
