# SpaceAiJupiter/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado bajo licencia Apache 2.0 y distribuido en Hugging Face por el usuario SpaceAiJupiter, que replica la arquitectura y configuración de la familia Qwen4 de Alibaba. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, complementado con 20.000 millones de parámetros en embeddings de n-gramas y 2.000 millones en un módulo MTP (multi-token prediction). Su ventana de contexto nativa alcanza 1.048.576 tokens.

La arquitectura combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) en un esquema híbrido de 40 capas, lo que reduce drásticamente la huella de caché KV en secuencias largas. Está orientado a cargas de trabajo agénticas de largo horizonte, generación de código y tareas profesionales que requieren contexto extenso, con soporte declarado para Transformers, vLLM, SGLang y TokenSpeed.

El repositorio ocupa 113,7 GB y contiene pesos en safetensors con 56.823.261.843 parámetros totales según los metadatos del propio repositorio (cifra que incluye los embeddings de n-gramas y el módulo MTP, no solo el LM de 35B). Es relevante ahora porque representa la primera disponibilidad abierta de la arquitectura Qwen4 en un tamaño desplegable en hardware de gama alta, tras el lanzamiento del modelo insignia Qwen4-Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), MoE, con codificador de visión |
| Parametros totales | 35B en el LM (3B activos) + 20B en embeddings de n-gramas + 2B en MTP; 56.823.261.843 parámetros reportados en safetensors |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible (el repositorio solo distribuye pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo emplea un layout de 40 capas organizado como 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguido de 1 × (Qwen Sparse Attention → MoE). La dimensión oculta es 2048 y el vocabulario tiene 248.320 entradas (con padding). Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens.

La capa MoE contiene 256 expertos con dimensión intermedia de 512, activando 8 enrutados más 1 compartido. Incorpora además un mecanismo de residual con compuertas de 4 ramas y rango de cuello de botella 256, y un módulo MTP de una capa entrenado con múltiples pasos para decodificación especulativa. Los embeddings de n-gramas (bigramas y trigramas) se insertan en la capa 2 con 10 millones de entradas, mejorando la calidad sin coste adicional de cómputo o memoria de acelerador. El modelo ha pasado por preentrenamiento y postentrenamiento; la model card no detalla el volumen de tokens ni la composición del dataset, ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, con niveles de esfuerzo de pensamiento diferenciados y más concisos que en generaciones anteriores.
- Comprensión de imágenes mediante codificador de visión (pipeline image-text-to-text), incluyendo gráficos y documentos visuales.
- Generación de código, con énfasis declarado en desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas multi-paso y ejecución sostenida de tareas largas, orientadas a flujos de trabajo de conocimiento profesional.
- Eficiencia de tokens mejorada: menos rondas de interacción y pensamiento más breve por ronda.
- Contexto nativo de 1.048.576 tokens con caché KV reducida gracias a la atención lineal.
- Compatibilidad con motores de servicio como vLLM, SGLang y TokenSpeed, y con Transformers.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque la orientación agéntica y la mención de herramientas integradas en Qwen Cloud lo sugieren.
- Capacidades multilingües: no disponible.

## Casos de uso

- Análisis de repositorios completos: con 1.048.576 tokens de contexto, el modelo puede ingerir un monorepositorio entero o varios módulos y responder preguntas de arquitectura, dependencias y deuda técnica sin fragmentar el código.
- Desarrollo frontend asistido: generación de componentes, maquetación y corrección de estilos a partir de capturas de pantalla, aprovechando el codificador de visión y la capacidad de código declarada para entregables visuales.
- Agentes autónomos de larga duración: tareas que requieren decenas de pasos (investigación, extracción de datos, generación de informes) se benefician del contexto extenso y de la eficiencia de tokens, que reduce el número de rondas necesarias.
- Atención al cliente con historial largo: conversaciones multi-turno con documentación de producto y tickets previos dentro de la misma ventana, manteniendo coherencia sin recuperación externa.
- Procesamiento de documentos extensos con imagen: contratos, informes anuales o papers con figuras y tablas, combinando OCR implícito vía visión y razonamiento sobre el texto completo.
- Asistencia en modelado 3D y pipelines de creación de juegos: generación de scripts para herramientas profesionales y razonamiento sobre escenas descritas en imagen, según las capacidades declaradas en la model card.
- Despliegue self-hosted en producción: al ser Apache 2.0 y compatible con vLLM y SGLang, puede servirse en infraestructura propia para cargas con requisitos de privacidad, con 3B parámetros activos que abaratan el coste por token frente a modelos densos de tamaño similar.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en formato texto en la información proporcionada. No se han publicado resultados de benchmarks en formato tabular en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors suman 113,7 GB, por lo que en BF16 se requieren al menos 2 GPU de 80 GB (A100/H100) para cargar el modelo completo. Con cuantización a 8 bits podría caber en una sola GPU de 80 GB; a 4 bits, en torno a 30-35 GB, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas: H100 80 GB, H200, A100 80 GB o MI300X para servicio en producción; configuraciones multi-GPU para BF16.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16; requeriría cuantización agresiva (4 bits o inferior) no distribuida oficialmente. El contexto de 1M tokens incrementa además la memoria de caché KV, aunque la atención lineal la reduce sustancialmente.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, con cookbooks y recetas publicadas por SGLang y vLLM. La model card recomienda SGLang, vLLM y TokenSpeed para cargas de producción o alto throughput.
- Latencia y throughput: no disponibles. Con 3B parámetros activos se espera un throughput por token notablemente superior al de un modelo denso de 35B, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B LM + 20B n-gram + 2B MTP | 3B | 1.048.576 | Apache 2.0 | Hugging Face (este repo) |
| Qwen3-30B-A3B (generación anterior) | 30B | 3B | 262.144 (típico) | Apache 2.0 | Hugging Face |
| Qwen4-Max | no disponible | no disponible (ultra-sparse) | no disponible | no disponible | API Qwen Cloud |

La comparación con Qwen3-30B-A3B se basa en la categoría (MoE de ~30B con ~3B activos) y en datos públicos de esa generación; los valores exactos de contexto de Qwen3 pueden variar según la variante. No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y el autor (SpaceAiJupiter) no es el equipo oficial de Qwen: la procedencia de los pesos no está verificada y conviene contrastarla con los repositorios oficiales antes de usarla en producción.
- La model card no especifica idiomas soportados, composición del dataset de entrenamiento ni si se aplicaron RLHF o DPO, lo que dificulta evaluar sesgos y calidad multilingüe.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad en la información disponible.
- El contexto de 1M tokens puede degradar la calidad en el extremo de la ventana si no se gestiona adecuadamente; no se publican curvas de rendimiento por longitud.
- Aunque la licencia es Apache 2.0 (permite uso comercial), la falta de verificación del origen de los pesos es un riesgo legal y de seguridad que debe evaluarse.
- El tamaño del repositorio (113,7 GB) y la ausencia de cuantizaciones oficiales complican el despliegue en hardware de consumo.
- No se confirma explícitamente el soporte de tool calling ni de function calling en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SpaceAiJupiter/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- Receta de vLLM para Qwen4-35B-A3B: https://vllm.ai/
- SGLang: https://www.sglang.io/
- Artificial Analysis (fuente de benchmarks citados): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
