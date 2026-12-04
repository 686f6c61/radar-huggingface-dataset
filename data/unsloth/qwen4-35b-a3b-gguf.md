# unsloth/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba), publicado bajo licencia Apache 2.0. Se trata de un modelo de arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y una capa de mezcla de expertos (MoE) de 256 expertos con 8 enrutados y 1 compartido activados por token. Con 35.000 millones de parámetros totales y solo 3.000 millones activos por token, está diseñado para inferencia eficiente en despliegues locales y autoalojados.

La versión aquí descrita es la cuantización GGUF publicada por Unsloth (`unsloth/Qwen4-35B-A3B-GGUF`), que emplea la técnica Dynamic 3.0 GGUF de Unsloth para preservar la precisión en cuantizaciones de baja precisión. El modelo incorpora una ventana de contexto nativa de 1.048.576 tokens, gracias a la combinación de atención lineal y dispersa que reduce drásticamente la huella de caché KV. Además, incluye una tabla de embeddings n-gram de 10 millones de entradas y una capa MTP (Multi-Token Prediction) para decodificación especulativa.

El modelo está orientado a cargas de trabajo agénticas de largo horizonte, generación de código para entregables visuales (frontend, modelado 3D, desarrollo de videojuegos) y tareas que requieren eficiencia de tokens. Su naturaleza multimodal (image-text-to-text) y su contexto extremo lo posicionan como una opción relevante para asistentes de trabajo sostenido y pipelines que necesitan procesar documentos o conversaciones muy extensas sin degradación de caché.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador de visión y capa MTP |
| Parametros totales | 35B (35.000 millones) en el modelo base; 56.376.690.560 en safetensors según el repositorio (incluye embeddings n-gram y MTP) |
| Parametros activos | 3B activados por token (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | GGUF Dynamic 3.0 de Unsloth (múltiples niveles de cuantización; el repo ocupa 719,4 GB en total) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura de Qwen4-35B-A3B se organiza en 40 capas con una dimensión oculta de 2048 y un layout de 10 bloques compuestos por 3 subcapas de Gated DeltaNet seguidas de 1 subcapa de Qwen Sparse Attention, cada una acompañada de su correspondiente capa MoE. Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention utiliza 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, dimensión de RoPE de 64 y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La capa MoE cuenta con 256 expertos de dimensión intermedia 512, de los cuales se activan 8 enrutados más 1 compartido. El modelo incluye además un residual con compuerta de 4 ramas y rango de cuello de botella 256.

El modelo incorpora una tabla de embeddings n-gram de 10.000.000 de entradas (bigramas y trigramas en la capa 2) que mejora la calidad sin coste adicional de cómputo ni memoria de acelerador, y una capa MTP entrenada con múltiples pasos para decodificación especulativa. El vocabulario es de 248.320 tokens (con padding). El entrenamiento consta de fases de preentrenamiento y postentrenamiento, aunque la model card no detalla el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card indica que los resultados de benchmarks están pendientes de finalización.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante codificador de visión.
- Generación de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas de conocimiento con múltiples pasos e interacciones.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso en todos los niveles de esfuerzo, con niveles claramente separados.
- Decodificación especulativa mediante capa MTP integrada en cada cuantización de Unsloth.
- Intercambio de la tabla de embeddings n-gram para ajustar memoria frente a precisión (guía "Mix-n-match the engram" de Unsloth).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso conversacional.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de trabajo de largo horizonte: el modelo puede mantener tareas de conocimiento sostenidas durante múltiples rondas de interacción gracias a su contexto nativo de 1.048.576 tokens y a la reducción de la huella de caché KV que permiten la atención lineal y dispersa.
- Análisis de documentos extensos y conversaciones multi-turno: la ventana de contexto permite procesar corpus completos, historiales largos o bases de código sin truncamiento, con un coste de caché drásticamente menor que un transformer de atención completa.
- Generación de código para entregables visuales: adecuado para desarrollo frontend, modelado 3D y prototipado de videojuegos, donde el modelo puede integrarse en pipelines de CI/CD y herramientas profesionales.
- Despliegue local y autoalojado: la cuantización GGUF Dynamic 3.0 de Unsloth, junto con los 3B de parámetros activos, permite ejecutar el modelo en hardware de consumo mediante llama.cpp o Unsloth Desktop, reduciendo costes de infraestructura.
- Procesamiento multimodal de documentos: al combinar codificador de visión y contexto largo, puede extraer información de capturas, diagramas o documentos escaneados junto con texto de referencia extenso.
- Agentes autónomos con tool calling: la eficiencia de tokens y el razonamiento multi-paso lo hacen adecuado para agentes que encadenan llamadas a funciones y requieren pocas rondas de interacción para completar tareas.
- Servicio de alto rendimiento en producción: con SGLang, vLLM o TokenSpeed se puede desplegar para cargas concurrentes aprovechando la arquitectura MoE de activación dispersa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados de Qwen4-35B-A3B "están siendo finalizados y se actualizarán en esta sección".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo MoE de 35B totales con cuantización GGUF de 4 bits requiere del orden de 20-24 GB de VRAM para los pesos, más la caché KV (reducida por la atención lineal y dispersa) y el estado del codificador de visión.
- GPU recomendadas: no disponibles en la información proporcionada. Para despliegue en producción con SGLang o vLLM se recomiendan GPU de datacenter (A100, H100) por la naturaleza MoE y el contexto de 1M tokens.
- Cabe en GPU de consumo: probable en GPUs con 24 GB o más (RTX 4090, RTX 3090) usando cuantizaciones GGUF de 4 bits, aunque no hay confirmación oficial en la información disponible.
- Opciones de despliegue: llama.cpp, Unsloth Desktop (app de escritorio), SGLang, vLLM y TokenSpeed, según la model card.
- Latencia y throughput estimados: no disponibles. La model card señala que la eficiencia y el throughput varían significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este) | 35B / 3B | 1.048.576 | Apache 2.0 | GGUF, safetensors | Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Blog de Qwen |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Los resultados de benchmarks no están publicados, por lo que no se puede verificar el rendimiento real frente a modelos comparables.
- No se detalla la composición del dataset de entrenamiento ni si se aplicaron técnicas de RLHF o DPO, lo que limita la evaluación de sesgos.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fidelidad factual.
- Idiomas soportados no disponibles: se desconoce el grado de cobertura multilingüe y la calidad en idiomas distintos del inglés y el chino.
- El repositorio GGUF ocupa 719,4 GB, lo que implica un coste de almacenamiento considerable si se descargan todas las cuantizaciones.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los términos del modelo base y de las dependencias de inferencia (SGLang, vLLM, llama.cpp).
- El contexto de 1M tokens puede degradar la calidad en los extremos de la ventana; no se han publicado evaluaciones de recuperación en contexto largo.
- El modelo está marcado como `endpoints_compatible`, pero no se especifican los proveedores de endpoints compatibles.

## Enlaces

- Hugging Face (GGUF de Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guía de Unsloth para ejecutar Qwen4-35B-A3B: https://unsloth.ai/docs/models/qwen4
- Guía de GGUF Dynamic 3.0 de Unsloth: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía de decodificación especulativa MTP: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Guía de intercambio del engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth en GitHub: https://github.com/unslothai/unsloth
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/ (referencia parcial en la model card)
