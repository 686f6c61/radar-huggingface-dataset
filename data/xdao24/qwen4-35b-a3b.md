# xdao24/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión, publicado en el Hub por el usuario xdao24 bajo el identificador `xdao24/Qwen4-35B-A3B` y licencia Apache 2.0. Según la model card, se trata de un modelo de la familia abierta Qwen4, construido sobre una arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y una capa de mezcla de expertos (MoE) de 256 expertos con 8 enrutados más 1 compartido. El modelo declara 35.000 millones de parámetros con 3.000 millones activos, más 20.000 millones de parámetros de embeddings n-gram y 2.000 millones adicionales en un módulo de predicción multi-token (MTP).

Su relevancia radica en la ventana de contexto nativa de 1.048.576 tokens y en el enfoque de eficiencia orientado a despliegue local y autoalojado, con un coste de caché reducido gracias a la atención lineal. La model card lo posiciona para cargas agénticas de largo horizonte y para tareas de código con entregables visuales (desarrollo frontend, modelado 3D, desarrollo de videojuegos). El repositorio ocupa 113,7 GB y los metadatos del Hub informan de 56.823.261.843 parámetros totales en los pesos, cifra que no coincide con los 35B declarados en la model card y que conviene verificar antes de planificar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention), MoE y codificador de vision |
| Parametros totales | 35B declarados en la model card (56.823.261.843 segun metadatos del Hub); incluye 20B de embeddings n-gram y 2B de MTP |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang y TokenSpeed) |

## Arquitectura y entrenamiento

El modelo usa un diseño híbrido de 40 capas con un patrón de repetición `10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE))`. La dimensión oculta es de 2048 y el vocabulario de tokens de 248.320 (con padding). La Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention usa 16 cabezas de consulta y 2 de clave-valor, dimensión de cabeza 256, dimensión de RoPE de 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimensión 128), con un presupuesto de 512 bloques o 2048 tokens.

La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de 512 por experto. Se añade un módulo de residual con compuerta de 4 ramas y rango de cuello de botella 256, además de 10.000.000 de embeddings n-gram (bigramas y trigramas) en la capa 2, que según la model card mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador. El módulo MTP tiene 1 capa y se entrenó con múltiples pasos; una actualización de diciembre de 2026 mejoró su velocidad de generación sin modificar los pesos principales.

La model card indica que el modelo pasó por preentrenamiento y postentrenamiento, pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. Tampoco se especifican los datos de entrenamiento del codificador de visión.

## Capacidades

- Generación de texto y razonamiento en modo de pensamiento con niveles de esfuerzo configurables, según la model card con una separación más clara entre niveles.
- Comprensión de imagen y texto (pipeline `image-text-to-text`) mediante codificador de visión integrado.
- Generación de código, con énfasis declarado en frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: la model card destaca la ejecución sostenida de tareas y la reducción del número de rondas de interacción.
- Eficiencia de tokens: la model card afirma que las tareas requieren menos rondas y que el razonamiento es más conciso en todos los niveles de esfuerzo.
- Contexto largo nativo de hasta 1.048.576 tokens.
- Compatibilidad con motores de servicio que soportan el formato Transformers (vLLM, SGLang, TokenSpeed).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el Hub no lista idiomas.

## Casos de uso

- Asistente de conocimiento de largo horizonte: el modelo puede mantener el estado de una tarea profesional durante muchas rondas gracias a su ventana de 1.048.576 tokens y a la atención lineal, que reduce el coste de caché en secuencias largas.
- Desarrollo frontend asistido: la model card destaca el rendimiento en entregables visuales y creativos, por lo que encaja en generación y revisión de código de interfaz con soporte de imagen para comparar capturas o maquetas.
- Modelado 3D y desarrollo de videojuegos con herramientas: el modelo puede operar sobre flujos de trabajo con software profesional, según la descripción del autor.
- Análisis de documentos extensos con imágenes: al combinar codificador de visión y contexto de un millón de tokens, es adecuado para extraer información de informes, planos o capturas junto a texto largo.
- Automatización de flujos agénticos en autoalojamiento: con 3B parámetros activos y soporte en vLLM, SGLang y TokenSpeed, puede desplegarse en infraestructura propia para tareas de múltiples pasos con coste de inferencia contenido.
- Atención al cliente multi-turno con historial largo: el contexto nativo permite conservar conversaciones extensas y adjuntar imágenes del usuario sin truncar el historial.
- Evaluación y prototipado de modelos: útil para investigadores que necesiten probar arquitecturas híbridas de atención lineal y dispersa con pesos abiertos bajo Apache 2.0.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (`score.png`) y cita fuentes externas: Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark propio) y ChartoGraphy (con `min_pixels` fijado a 4096×32×32). Los valores numéricos no están disponibles en formato texto en la información proporcionada, por lo que no se reproducen.

No se han publicado resultados de benchmarks en formato tabular en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, el repositorio ocupa 113,7 GB en safetensors; con cuantización a 8 bits el peso rondaría los 57 GB y a 4 bits unos 28 GB, pero son estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, el despliegue en precisión completa requiere múltiples aceleradores de gama alta (A100/H100 de 80 GB o superiores).
- Cabe en GPU de consumo: no disponible; con el tamaño indicado no es viable en una única GPU de consumo sin cuantización agresiva.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed, según la model card. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la información proporcionada. La model card menciona Qwen4-Max como modelo insignia de la misma familia y Qwen3.8-Flash-Next como referencia anterior, pero sin cifras que permitan una comparación cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Discrepancia de parámetros: la model card declara 35B totales, pero los metadatos del Hub informan de 56.823.261.843 parámetros en los pesos; hay que verificar la configuración real antes de dimensionar hardware.
- El repositorio tiene 24 descargas y 0 likes, y fue creado y actualizado el mismo día (21 de diciembre de 2026); se trata de una publicación reciente sin validación comunitaria.
- El autor del repositorio es `xdao24`, no una organización oficial de Qwen; conviene confirmar la procedencia de los pesos.
- No se detallan idiomas soportados, sesgos conocidos ni tasas de alucinación.
- No se especifican los datos de entrenamiento ni si hubo RLHF o DPO, lo que limita la evaluación de riesgos.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni términos de uso aceptable.
- El soporte de tool calling y function calling no está confirmado en la información disponible.
- La model card recomienda servir mediante la API de Qwen Cloud para cargas gestionadas; el autoalojamiento requiere frameworks actualizados y hardware de gama alta.

## Enlaces

- Hugging Face: https://huggingface.co/xdao24/Qwen4-35B-A3B
- Qwen Cloud (modelo): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la información proporcionada)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
