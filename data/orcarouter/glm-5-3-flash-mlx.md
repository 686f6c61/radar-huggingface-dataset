# orcarouter/GLM-5.3-Flash-MLX

## Resumen

GLM-5.3-Flash-MLX es una compilación cuantizada en formato MLX del modelo oficial `zai-org/GLM-5.3-Flash`, desarrollado originalmente por Z.ai (Zhipu AI) y adaptado por OrcaRouter para su ejecución en Apple Silicon y en el backend CUDA de MLX. Se trata de un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) con 320 mil millones de parámetros totales y 18 mil millones activos por token, siendo el primer modelo de la serie GLM-5 con capacidades multimodales nativas (visión-lenguaje).

El modelo se apoya en la arquitectura híbrida `glm5_next`, que combina atención dispersa con atención lineal y conexiones hiperbólicas restringidas por variedad (Manifold-Constrained Hyper-Connections). Esta combinación busca reducir el coste computacional del contexto largo manteniendo la calidad de razonamiento. El pipeline declarado es `image-text-to-text`, lo que confirma su orientación multimodal.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de escala frontera (320B) en hardware de Apple mediante cuantización selectiva OrcaSAQ, con cinco variantes de precisión (2bit-lite, 2, 3, 4 y 6 bits) y licencia MIT, lo que facilita su evaluación e integración en entornos de desarrollo sin depender de infraestructura de GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido `glm5_next` (atención dispersa + atención lineal, Manifold-Constrained Hyper-Connections) |
| Parámetros totales | 347.872.975.710 (≈347,9B según safetensors; la model card declara 320B totales) |
| Parámetros activos | 18B (por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 2bit-lite, 2-bit, 3-bit, 4-bit, 6-bit (OrcaSAQ, sensitivity-aware); tensores sensibles en BF16 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | MLX (safetensors), con vision tower e indexer en BF16 |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash emplea la arquitectura `glm5_next`, una variante híbrida que mezcla capas de atención dispersa (sparse attention) con 34 capas de atención lineal, e incorpora Manifold-Constrained Hyper-Connections para estabilizar el flujo de información entre capas. Es un MoE con 320B parámetros totales y 18B activos, y constituye el primer modelo nativamente multimodal de la familia GLM-5, incorporando una torre de visión para el procesamiento de imágenes.

La compilación MLX de OrcaRouter aplica OrcaSAQ (Sensitivity-Aware Quantization), un método sin calibración y consciente de la arquitectura: los tensores sensibles reciben más bits (expertos compartidos +2 bits, `down_proj` +1 bit), mientras que todos los tensores que no estaban en FP8 en la release original —las 34 capas de atención lineal, el indexador disperso, las hyper-connections, las normas, `embed_tokens`, `lm_head` y toda la torre de visión— se mantienen en BF16. Las cuatro proyecciones de los bloques de atención dispersa, que sí estaban en FP8 en el modelo original, se cuantizan a la anchura base. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con soporte declarado de modo de razonamiento (tag `reasoning`).
- Comprensión de imágenes y texto combinados (pipeline `image-text-to-text`), gracias a la torre de visión integrada.
- Capacidades multimodales: entrada de imagen junto con texto para tareas de descripción, análisis visual y respuesta a preguntas sobre imágenes.
- Conversación multi-turno (tag `conversational`).
- Soporte multilingüe limitado a inglés y chino.
- No se documenta explícitamente soporte de tool calling, function calling ni uso como agente autónomo en la información disponible.
- No se documenta soporte de audio ni de otras modalidades distintas de texto e imagen.

## Casos de uso

- Análisis de documentos escaneados con imágenes: el modelo puede recibir capturas o fotos de documentos junto con instrucciones textuales y extraer información estructurada, aprovechando la torre de visión en BF16 para preservar calidad en la lectura de caracteres.
- Asistentes conversacionales multilingües inglés-chino: adecuado para productos dirigidos a mercados de habla inglesa y china, con conversaciones multi-turno mantenidas en MLX sobre Apple Silicon.
- Evaluación local de modelos frontera en estaciones de trabajo Mac: investigadores que necesiten probar un MoE de 320B sin acceso a clústeres de GPU pueden usar las variantes de 2 o 3 bits para iterar rápidamente en un Mac Studio con memoria unificada amplia.
- Prototipado de aplicaciones de visión-lenguaje: desarrollo de demos de captioning, VQA (visual question answering) o moderación de imágenes con texto asociado, ejecutando el modelo íntegramente en local.
- Razonamiento asistido en entornos con requisitos de privacidad: al ejecutarse en hardware propio, permite procesar datos sensibles (imágenes médicas, documentos internos) sin enviarlos a una API externa.
- Investigación sobre cuantización: comparación de las cinco variantes (2bit-lite, 2, 3, 4, 6 bits) para estudiar el impacto de la precisión en tareas multimodales y de razonamiento, dado que OrcaSAQ preserva selectivamente tensores en BF16.
- Integración en pipelines de CI/CD para revisión de código: el autor enlaza OrcaCode Review como herramienta de revisión de pull requests, aunque no se detalla el soporte de tool calling en esta compilación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo completo ocupa 1610,4 GB, pero cada variante cuantizada es un subdirectorio independiente. La variante de 2 bits debería rondar los 80-100 GB, la de 4 bits en torno a 160-180 GB y la de 6 bits aproximadamente 240-260 GB (estimaciones orientativas a partir del tamaño del modelo; no confirmadas en la información disponible).
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M2/M3/M4 Ultra con 192 GB o más) para las variantes de 4 y 6 bits; las variantes de 2 y 3 bits podrían caber en configuraciones de 64-128 GB. El backend CUDA de MLX permitiría GPUs NVIDIA, aunque no se especifican modelos concretos.
- No cabe en GPUs de consumo convencionales (RTX 4090 con 24 GB) en ninguna de las variantes publicadas, dado el tamaño del modelo.
- Opciones de despliegue: MLX (librería nativa), con soporte del backend CUDA de MLX. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| GLM-5.3-Flash-MLX (esta ficha) | ≈347,9B / 18B | no disponible | Texto + imagen | MIT | MLX (safetensors) |
| zai-org/GLM-5.3-Flash (base) | 320B / 18B | no disponible | Texto + imagen | MIT | safetensors (FP8/BF16) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos de la misma categoría (MoE multimodal de escala 300B+) con la que establecer una comparación cuantitativa rigurosa. La comparación más directa es con el modelo base sin cuantizar, que ofrece la misma arquitectura con precisión FP8/BF16 y mayor huella de memoria.

## Limitaciones y advertencias

- Idiomas: solo se declaran inglés y chino; el rendimiento en castellano no está garantizado y probablemente sea inferior.
- Riesgo de alucinación: inherente a los modelos de lenguaje de gran escala; la cuantización agresiva (2 bits) puede incrementar la degradación en tareas de razonamiento y matemáticas.
- La cuantización a 2 y 3 bits, aunque preserva tensores sensibles en BF16, puede degradar la calidad respecto al modelo base; se recomienda validar la variante elegida en las tareas objetivo.
- Longitud de contexto no documentada: no es posible planificar casos de uso que dependan de ventanas largas sin verificación empírica.
- Aunque la licencia es MIT, conviene revisar las condiciones del modelo base `zai-org/GLM-5.3-Flash` por si impusieran restricciones adicionales que prevalezcan sobre la licencia de la compilación.
- El tamaño del repositorio (1610,4 GB) implica una descarga considerable; debe seleccionarse únicamente el subdirectorio de la variante deseada.
- No se documenta soporte de tool calling ni de agentes; no asumir su disponibilidad en producción sin pruebas.
- El modelo está etiquetado con `region:us`, lo que puede implicar consideraciones de cumplimiento normativo según la jurisdicción de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orcarouter/GLM-5.3-Flash-MLX
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Paper de referencia: arxiv:2602.15763
- API alojada de GLM-5.3-Flash: https://www.orcarouter.ai/models/z-ai/glm-5.3-flash
- Catálogo de modelos OrcaRouter: https://www.orcarouter.ai/models
- Sitio web de OrcaRouter: https://www.orcarouter.ai
- GitHub de OrcaRouter: https://github.com/Continuum-AI-Corp
- OrcaCode Review: https://github.com/Continuum-AI-Corp/Orca-Code-Review
- Discord: https://discord.gg/yAh6Tex6kx
- X (Twitter): https://x.com/OrcaRouter
