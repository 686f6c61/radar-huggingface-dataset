# Nodzeeee/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado bajo licencia Apache 2.0 y distribuido en el repositorio de Hugging Face `Nodzeeee/Qwen4-35B-A3B`. Según la model card, se trata de un modelo de la familia Qwen4 con arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), disenada para inferencia eficiente en secuencias largas y con una ventana de contexto nativa de 1.048.576 tokens.

El modelo combina un backbone Mixture of Experts (MoE) de 256 expertos con 8 expertos enrutados más 1 compartido activados por token, un módulo de embeddings n-gram de 10.000.000 de entradas y una capa MTP (multi-token prediction). La model card declara 35B de parámetros con 3B activados, más 20B de embeddings n-gram y 2B de MTP; los safetensors del repositorio suman 56.823.261.843 parámetros totales, lo que incluye esos componentes adicionales.

Es relevante por su enfoque en cargas de trabajo agénticas de largo horizonte, eficiencia de tokens y despliegue autoalojado, con compatibilidad declarada con Transformers, vLLM, SGLang y TokenSpeed. No obstante, el repositorio no presenta descargas ni likes, y la información pública disponible es limitada más allá de la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Causal LM con codificador de visión; híbrido de Gated DeltaNet (atención lineal) y Qwen Sparse Attention, con MoE |
| Parámetros totales | 56.823.261.843 (safetensors); la model card declara 35B + 20B de embeddings n-gram + 2B de MTP |
| Parámetros activos | 3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con codificador de visión y un layout híbrido de 40 capas organizado como 10 bloques de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. La dimensión oculta es 2048, con embedding de tokens de 248.320 (padded) y un embedding n-gram de 10.000.000 entradas (bigramas/trigramas) en la capa 2. Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida, con presupuesto de 512 bloques o 2048 tokens.

El bloque MoE tiene 256 expertos, activando 8 enrutados más 1 compartido, con dimensión intermedia de experto 512. Incorpora Gated Residual con 4 ramas y rango de cuello de botella 256, y una capa MTP entrenada con múltiples pasos. La model card indica que el modelo ha pasado por preentrenamiento y postentrenamiento, pero no detalla el número de tokens, la composición del dataset ni si se usaron RLHF o DPO. Tampoco se especifican innovaciones como decodificación especulativa más allá de la MTP.

## Capacidades

- Generación de texto y razonamiento de propósito general.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con codificador de visión.
- Capacidades agénticas de largo horizonte, orientadas a tareas sostenidas y flujos de trabajo profesionales.
- Codificación para entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso por nivel de esfuerzo.
- Ventana de contexto de 1.048.576 tokens para documentos y conversaciones extensas.
- Compatibilidad con motores de servicio como vLLM, SGLang y TokenSpeed.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.
- Modo thinking con etiquetas think y niveles de esfuerzo: mencionado de forma genérica en la model card, sin detalle de parámetros.

## Casos de uso

- Asistencia agéntica de largo horizonte: el modelo puede mantener tareas de múltiples pasos durante sesiones prolongadas gracias a su contexto nativo de 1.048.576 tokens y a su arquitectura híbrida de atención, adecuada para flujos de trabajo profesionales sostenidos.
- Análisis de documentos extensos: con un millón de tokens de contexto, permite procesar libros, expedientes o bases de código completas en una sola pasada sin truncamiento.
- Desarrollo frontend y creativo: la model card destaca su rendimiento en entregables visuales y creativos, por lo que encaja en generación de interfaces, prototipos y componentes de UI.
- Modelado 3D y desarrollo de videojuegos asistido: su capacitación en herramientas profesionales y su codificador de visión permiten interpretar capturas o diagramas y generar código o assets asociados.
- Despliegue autoalojado en producción: compatible con vLLM, SGLang y TokenSpeed, lo que facilita servir el modelo en infraestructura propia con motores de alto throughput.
- Procesamiento multimodal imagen-texto: al ser un pipeline `image-text-to-text`, puede emplearse en tareas de descripción, extracción de información o respuesta a preguntas sobre imágenes.
- Automatización de flujos de trabajo de conocimiento: su enfoque en eficiencia de tokens y menor número de rondas de interacción reduce el coste por tarea completada.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en el texto proporcionado.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 113,7 GB en safetensors, por lo que la inferencia en precisión completa requiere hardware de clase servidor.
- Al ser un MoE con 3B de parámetros activos, el coste computacional por token es bajo, pero la memoria necesaria para alojar todos los pesos es elevada.
- GPU recomendadas: no disponible de forma explícita; por el tamaño del repositorio, se requieren GPU profesionales (A100, H100 o similares) para servir el modelo completo.
- ¿Cabe en GPU de consumo? No disponible; con cuantización agresiva podría ser posible en GPUs de gama alta, pero no hay datos confirmados.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face, vLLM, SGLang, TokenSpeed |
| Qwen4-Max | no disponible | no disponible | no disponible | Referenciado en el blog de Qwen |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de especificaciones de modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no registra descargas ni likes, y la model card no detalla el dataset de entrenamiento ni los procesos de alineación, lo que dificulta evaluar sesgos.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluación publicada al respecto en la información disponible.
- Idiomas soportados no especificados; se desconoce la cobertura multilingüe real.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de uso comercial y las posibles restricciones de los componentes de terceros.
- El tamaño del repositorio (113,7 GB) y la necesidad de alojar todos los pesos limitan el despliegue en hardware de consumo.
- La información sobre cuantizaciones, latencia y throughput es insuficiente para planificar producción con garantías.
- No se confirma explícitamente el soporte de tool calling ni de modo thinking con parámetros concretos.

## Enlaces

- [Hugging Face: Nodzeeee/Qwen4-35B-A3B](https://huggingface.co/Nodzeeee/Qwen4-35B-A3B)
- [Qwen Cloud: Qwen4-35B-A3B](https://www.qwencloud.com/models/qwen4-35b-a3b)
- [Blog de Qwen4-Max](https://qwen.ai/blog?id=qwen4-max)
- [SGLang](https://www.sglang.io/)
- [Cookbook de SGLang para Qwen4-35B-A3B](https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B)
- [vLLM](https://vllm.ai/)
- [Artificial Analysis](https://artificialanalysis.ai/)
- [Leaderboard APEX-Agents de Mercor](https://www.mercor.com/apex/apex-agents-leaderboard/)
