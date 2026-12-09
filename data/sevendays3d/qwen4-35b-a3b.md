# SevenDays3D/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por Qwen Team (Alibaba) y publicado en diciembre de 2026. Se trata de un modelo híbrido de arquitectura MoE (Mixture of Experts) que combina atención lineal y atención dispersa, con 35B parámetros totales y 3B activos por token, más 20B parámetros de embeddings n-gram y 2B adicionales de MTP (Multi-Token Prediction). Su rasgo más destacado es un contexto nativo de 1.048.576 tokens, pensado para tareas agénticas de larga duración y para inferencia eficiente en producción.

La ficha que nos ocupa corresponde a una cuantización GGUF publicada por el usuario SevenDays3D, no al modelo original. El repositorio contiene pesos cuantizados en formato GGUF derivados del modelo base Qwen/Qwen4-35B-A3B, con licencia Apache 2.0 y declaración de idioma ruso. El dato de parámetros reales en safetensors asciende a 56.376.690.560, coherente con la suma de los 35B del transformer más los 20B de embeddings n-gram y los 2B de MTP.

Es relevante ahora porque combina contexto de un millón de tokens, un modo de razonamiento configurable (`reasoning_effort` con niveles xhigh/high/low/off) y soporte para despliegue en vLLM, SGLang, llama.cpp, Ollama y MLX, lo que lo sitúa como candidato para pipelines agénticos y de generación de código de gran ventana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention, MoE con 256 expertos (8+1 activos), 40 capas |
| Parametros totales | 56.376.690.560 (35B transformer + 20B embeddings n-gram + 2B MTP) |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | GGUF (variantes no especificadas en la model card del repositorio) |
| Idiomas soportados | Ruso (declarado en el repositorio); idiomas del modelo base no detallados |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de cuantización); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida de 40 capas que combina Gated DeltaNet, un mecanismo de atención lineal, con Qwen Sparse Attention. La capa MoE contiene 256 expertos con 8+1 expertos activos por token, lo que permite un cómputo efectivo de 3B parámetros sobre un total de 35B en el transformer. A esto se suman 20B parámetros de embeddings n-gram y 2B de MTP, orientados a mejorar la eficiencia por token y a reducir el coste del caché KV en contextos largos.

La model card menciona mejoras en eficiencia de tokens y reducción del caché, así como soporte para el parámetro `reasoning_effort` con cuatro niveles (xhigh, high, low, off). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificación especulativa más allá del componente MTP.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable mediante `reasoning_effort` (xhigh/high/low/off).
- Codificación y generación de código, con especial énfasis en frontend según la model card.
- Capacidades de visión gracias al codificador visual integrado.
- Tareas de razonamiento agéntico multi-paso y de larga duración.
- Contexto nativo de 1M tokens para documentos y conversaciones extensas.
- Aplicaciones declaradas en 3D y desarrollo de videojuegos.
- Compatibilidad con tool calling y function calling (implícita en el enfoque agéntico del modelo base; no detallada explícitamente en la información disponible).
- Soporte multilingüe del modelo base no detallado; el repositorio declara únicamente ruso.

## Casos de uso

- Análisis de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir bases de código extensas y responder preguntas de arquitectura o refactorización sin trocear el código en fragmentos.
- Agentes autónomos de larga duración: el modo `reasoning_effort` permite ajustar el coste cognitivo por paso, y el contexto de 1M tokens mantiene el historial de acciones y observaciones sin truncar.
- Generación de frontend: la model card destaca el uso en frontend, por lo que encaja en pipelines que generan componentes UI, maquetación y estilos a partir de especificaciones.
- Asistencia en desarrollo de videojuegos y 3D: generación de lógica de juego, scripts y descripciones de escenas, con soporte de visión para interpretar capturas o referencias visuales.
- Procesamiento de documentación técnica masiva: resumen y extracción de información de manuales, normativas o contratos de cientos de miles de tokens en una sola pasada.
- Despliegue local en estaciones de trabajo: la disponibilidad de GGUF permite ejecutar el modelo cuantizado con llama.cpp u Ollama en hardware de gama alta sin GPU de datacenter.
- Atención al cliente con contexto largo: conversaciones multi-turno con historial extenso e integración de herramientas mediante function calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio GGUF ocupa 260,2 GB, lo que da una idea del tamaño de los pesos cuantizados agregados; la variante concreta de cuantización no se detalla.
- Con 35B parámetros en el transformer y 3B activos, la VRAM necesaria para inferencia depende fuertemente de la cuantización elegida; no se dispone de cifras oficiales.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del repositorio, se requiere hardware de gama alta o múltiples GPU.
- Encaje en GPU de consumo: no confirmado; el volumen de pesos (260 GB) sugiere que las variantes de menor cuantización podrían requerir varias GPU de consumo o una GPU profesional con suficiente VRAM.
- Opciones de despliegue declaradas: Transformers, vLLM, SGLang, TokenSpeed, llama.cpp, Ollama y MLX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El repositorio es una cuantización de terceros (SevenDays3D), no la distribución oficial de Qwen; la fidelidad respecto al modelo base no está verificada en la información disponible.
- La model card del repositorio declara únicamente el idioma ruso, lo que puede implicar un rendimiento degradado en castellano u otros idiomas respecto al modelo base.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de fiabilidad en la información disponible.
- No se detallan sesgos conocidos ni evaluaciones de seguridad.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B antes de uso comercial.
- El contexto de 1M tokens puede degradar la calidad en el extremo superior de la ventana; no se aportan datos de rendimiento por longitud.
- El tamaño del repositorio (260 GB) complica el despliegue en entornos con almacenamiento limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SevenDays3D/Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
